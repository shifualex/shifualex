#!/usr/bin/env python3
"""Local Search-Term Triage Script (zero dependencies, zero network/API calls).

Reads a local search-term CSV and classifies each term into one of three
action buckets using Shifu Alex's Clear-Math guardrails:

  1. STOP    : Full attribution window reached (default >= 7 days), 0 orders,
               AND clicks >= Kill-Click Threshold (default 2x target ad cost).
  2. SCALE   : Full attribution window reached, orders >= min_scale_orders
               (default >= 2), AND observed ACoS <= target ACoS.
  3. OBSERVE : Attribution window incomplete, below kill-click threshold,
               single early order, or converting term with ACoS above target
               (trim bid toward Max Allowable CPC instead of negating blindly).

Expected CSV columns:
  search_term, days_observed, impressions, clicks, spend, orders, sales
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from pathlib import Path
from typing import Any

REQUIRED_COLUMNS = {
    "search_term",
    "days_observed",
    "impressions",
    "clicks",
    "spend",
    "orders",
    "sales",
}


def triage_row(
    row: dict[str, Any],
    *,
    price: float,
    target_acos: float,
    min_days: int = 7,
    multiplier: float = 2.0,
    min_scale_orders: int = 2,
) -> dict[str, Any]:
    """Classify one search-term record into STOP, OBSERVE, or SCALE."""
    if price <= 0:
        raise ValueError(f"price must be > 0 (got {price})")
    if target_acos <= 0 or target_acos > 1:
        raise ValueError(f"target_acos must be in (0, 1] (got {target_acos})")
    if min_days < 1:
        raise ValueError(f"min_days must be >= 1 (got {min_days})")
    if multiplier <= 0:
        raise ValueError(f"multiplier must be > 0 (got {multiplier})")
    if min_scale_orders < 1:
        raise ValueError(f"min_scale_orders must be >= 1 (got {min_scale_orders})")

    term = str(row["search_term"]).strip()
    days_observed = int(float(row["days_observed"]))
    impressions = int(float(row["impressions"]))
    clicks = int(float(row["clicks"]))
    spend = float(row["spend"])
    orders = int(float(row["orders"]))
    sales = float(row["sales"])

    cpc = (spend / clicks) if clicks > 0 else 0.0
    cvr = (orders / clicks) if clicks > 0 else 0.0
    acos = (spend / sales) if sales > 0 else None
    tolerance_spend = price * target_acos * multiplier
    kill_clicks = math.ceil(tolerance_spend / cpc) if cpc > 0 else None
    max_allowable_cpc = price * target_acos * cvr if orders > 0 else None

    if days_observed < min_days:
        bucket = "OBSERVE"
        reason = (
            f"Attribution window incomplete ({days_observed}d < {min_days}d); "
            "hold action until full window closes."
        )
    elif orders == 0:
        if kill_clicks is not None and clicks >= kill_clicks:
            bucket = "STOP"
            reason = (
                f"0 orders after {days_observed}d and {clicks} clicks "
                f"(>= {kill_clicks} kill-click threshold at CPC {cpc:.2f}); "
                "pause or add exact negative."
            )
        else:
            needed = f"{kill_clicks}" if kill_clicks is not None else "n/a"
            bucket = "OBSERVE"
            reason = (
                f"0 orders but {clicks} clicks is below {needed} kill-click threshold; "
                "continue observing."
            )
    else:
        if orders >= min_scale_orders and acos is not None and acos <= target_acos:
            bucket = "SCALE"
            reason = (
                f"{orders} orders at {acos:.1%} ACoS (<= {target_acos:.1%} target) "
                f"over {days_observed}d; candidate for exact-match scaling."
            )
        elif orders < min_scale_orders:
            bucket = "OBSERVE"
            reason = (
                f"Only {orders} order(s) (< {min_scale_orders} repeatability bar); "
                "keep active and verify repeat conversion."
            )
        else:
            acos_str = f"{acos:.1%}" if acos is not None else "n/a"
            bid_hint = (
                f"{max_allowable_cpc:.2f}" if max_allowable_cpc is not None else "n/a"
            )
            bucket = "OBSERVE"
            reason = (
                f"Converting ({orders} orders) but ACoS {acos_str} > {target_acos:.1%}; "
                f"do not negate blindly — trim bid toward Max CPC {bid_hint}."
            )

    return {
        "search_term": term,
        "days_observed": days_observed,
        "impressions": impressions,
        "clicks": clicks,
        "spend": round(spend, 2),
        "orders": orders,
        "sales": round(sales, 2),
        "cpc": round(cpc, 4),
        "cvr_pct": round(cvr * 100.0, 2),
        "acos_pct": round(acos * 100.0, 2) if acos is not None else None,
        "kill_clicks": kill_clicks,
        "max_allowable_cpc": round(max_allowable_cpc, 4) if max_allowable_cpc is not None else None,
        "bucket": bucket,
        "reason": reason,
    }


def triage_csv(
    csv_path: Path,
    *,
    price: float,
    target_acos: float,
    min_days: int = 7,
    multiplier: float = 2.0,
    min_scale_orders: int = 2,
) -> dict[str, Any]:
    """Read a local CSV file and return triaged rows plus summary counts."""
    with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError(f"CSV file has no header row: {csv_path}")
        headers = {h.strip() for h in reader.fieldnames if h}
        missing = sorted(REQUIRED_COLUMNS - headers)
        if missing:
            raise ValueError(f"CSV missing required column(s): {', '.join(missing)}")

        results = [
            triage_row(
                row,
                price=price,
                target_acos=target_acos,
                min_days=min_days,
                multiplier=multiplier,
                min_scale_orders=min_scale_orders,
            )
            for row in reader
            if any(str(v or "").strip() for v in row.values())
        ]

    bucket_order = {"STOP": 0, "SCALE": 1, "OBSERVE": 2}
    results.sort(key=lambda r: (bucket_order[r["bucket"]], -r["spend"]))

    summary = {
        "total_terms": len(results),
        "total_spend": round(sum(r["spend"] for r in results), 2),
        "total_sales": round(sum(r["sales"] for r in results), 2),
        "zero_order_spend": round(sum(r["spend"] for r in results if r["orders"] == 0), 2),
        "buckets": {},
    }
    for name in ("STOP", "OBSERVE", "SCALE"):
        items = [r for r in results if r["bucket"] == name]
        summary["buckets"][name] = {
            "count": len(items),
            "spend": round(sum(r["spend"] for r in items), 2),
            "sales": round(sum(r["sales"] for r in items), 2),
            "orders": sum(r["orders"] for r in items),
        }

    total_spend = summary["total_spend"]
    summary["zero_order_spend_share_pct"] = (
        round((summary["zero_order_spend"] / total_spend) * 100.0, 2)
        if total_spend > 0
        else 0.0
    )

    return {
        "parameters": {
            "price": price,
            "target_acos": target_acos,
            "min_days": min_days,
            "multiplier": multiplier,
            "min_scale_orders": min_scale_orders,
        },
        "summary": summary,
        "results": results,
    }


def write_output_csv(output_path: Path, results: list[dict[str, Any]]) -> None:
    fieldnames = [
        "bucket",
        "search_term",
        "days_observed",
        "impressions",
        "clicks",
        "spend",
        "orders",
        "sales",
        "cpc",
        "cvr_pct",
        "acos_pct",
        "kill_clicks",
        "max_allowable_cpc",
        "reason",
    ]
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for item in results:
            writer.writerow(item)


def format_report(report: dict[str, Any]) -> str:
    params = report["parameters"]
    summary = report["summary"]
    lines = [
        "=== Search-Term Triage Summary (Local Offline Analysis) ===",
        (
            f"Price: {params['price']:.2f} | Target ACoS: {params['target_acos']:.1%} | "
            f"Attribution Guard: >= {params['min_days']}d | Kill Multiplier: {params['multiplier']:.1f}x"
        ),
        (
            f"Terms: {summary['total_terms']} | Total Spend: {summary['total_spend']:.2f} | "
            f"Total Sales: {summary['total_sales']:.2f} | "
            f"0-Order Spend Share: {summary['zero_order_spend_share_pct']:.1f}%"
        ),
        "",
        f"{'BUCKET':<8} {'COUNT':>5} {'SPEND':>10} {'SALES':>10} {'ORDERS':>7}",
        "-" * 46,
    ]
    for name in ("STOP", "OBSERVE", "SCALE"):
        b = summary["buckets"][name]
        lines.append(
            f"{name:<8} {b['count']:>5} {b['spend']:>10.2f} {b['sales']:>10.2f} {b['orders']:>7}"
        )

    lines.extend(
        [
            "",
            f"{'BUCKET':<8} {'DAYS':>4} {'CLK':>4} {'ORD':>4} {'SPEND':>8} {'ACOS':>7} {'KILL':>5}  SEARCH TERM & ACTION",
            "-" * 96,
        ]
    )
    for r in report["results"]:
        acos_s = f"{r['acos_pct']:.1f}%" if r["acos_pct"] is not None else "n/a"
        kill_s = str(r["kill_clicks"]) if r["kill_clicks"] is not None else "n/a"
        lines.append(
            f"{r['bucket']:<8} {r['days_observed']:>4} {r['clicks']:>4} {r['orders']:>4} "
            f"{r['spend']:>8.2f} {acos_s:>7} {kill_s:>5}  {r['search_term']} — {r['reason']}"
        )
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ad_search_term_triage.py",
        description=(
            "Offline CSV search-term triage enforcing a 7-day attribution window "
            "and 2x Kill-Click Threshold before recommending stop-loss."
        ),
    )
    parser.add_argument("--input", required=True, type=Path, help="Path to local search-term CSV.")
    parser.add_argument("--price", required=True, type=float, help="Product retail selling price.")
    parser.add_argument(
        "--target-acos",
        required=True,
        type=float,
        help="Target ACoS as decimal (e.g., 0.25 for 25%%).",
    )
    parser.add_argument(
        "--min-days",
        type=int,
        default=7,
        help="Minimum attribution days before stop/scale judgment (default: 7).",
    )
    parser.add_argument(
        "--multiplier",
        type=float,
        default=2.0,
        help="Kill-click tolerance multiple of target ad cost per order (default: 2.0).",
    )
    parser.add_argument(
        "--min-scale-orders",
        type=int,
        default=2,
        help="Minimum orders required to enter SCALE bucket (default: 2).",
    )
    parser.add_argument("--output-csv", type=Path, help="Optional path to save triaged CSV.")
    parser.add_argument("--json", action="store_true", help="Print structured JSON output.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        report = triage_csv(
            args.input,
            price=args.price,
            target_acos=args.target_acos,
            min_days=args.min_days,
            multiplier=args.multiplier,
            min_scale_orders=args.min_scale_orders,
        )
        if args.output_csv:
            write_output_csv(args.output_csv, report["results"])
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(format_report(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
