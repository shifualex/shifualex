#!/usr/bin/env python3
"""Clear-Math Calculator CLI & Library (zero third-party dependencies).

Implements the 5 core advertising and solopreneur unit-economics formulas from
playbooks/01-clear-math-formulas.md and https://shifualex.com.

All rates (--target-acos, --cvr, --pre-ad-margin, --tacos) are entered as
decimals (for example, 0.25 for 25%).
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from typing import Any


def _require_positive(name: str, value: float) -> None:
    if value <= 0:
        raise ValueError(f"{name} must be greater than 0 (got {value}).")


def _require_rate(name: str, value: float, allow_zero: bool = False) -> None:
    low = 0.0 if allow_zero else 1e-12
    if value < low or value > 1.0:
        bound = "[0, 1]" if allow_zero else "(0, 1]"
        raise ValueError(
            f"{name} must be a decimal ratio in {bound}, e.g. 0.25 for 25% (got {value})."
        )


def calc_max_allowable_cpc(price: float, target_acos: float, cvr: float) -> dict[str, Any]:
    """Max Allowable CPC = Retail Price * Target ACoS * CVR."""
    _require_positive("price", price)
    _require_rate("target_acos", target_acos)
    _require_rate("cvr", cvr)
    max_cpc = price * target_acos * cvr
    return {
        "formula": "max_allowable_cpc = price * target_acos * cvr",
        "price": round(price, 4),
        "target_acos": target_acos,
        "cvr": cvr,
        "max_allowable_cpc": round(max_cpc, 4),
    }


def calc_kill_click_threshold(
    price: float,
    target_acos: float,
    cpc: float,
    multiplier: float = 2.0,
) -> dict[str, Any]:
    """Kill-Click Threshold = (Retail Price * Target ACoS * multiplier) / CPC."""
    _require_positive("price", price)
    _require_rate("target_acos", target_acos)
    _require_positive("cpc", cpc)
    _require_positive("multiplier", multiplier)

    target_ad_cost_per_order = price * target_acos
    tolerance_spend = target_ad_cost_per_order * multiplier
    exact_clicks = tolerance_spend / cpc
    kill_clicks = math.ceil(exact_clicks)
    return {
        "formula": "kill_clicks = ceil((price * target_acos * multiplier) / cpc)",
        "price": round(price, 4),
        "target_acos": target_acos,
        "cpc": round(cpc, 4),
        "multiplier": multiplier,
        "target_ad_cost_per_order": round(target_ad_cost_per_order, 4),
        "tolerance_spend": round(tolerance_spend, 4),
        "exact_clicks": round(exact_clicks, 4),
        "kill_clicks": kill_clicks,
        "attribution_guardrail": "Wait at least 7 full days of attribution before negating.",
    }


def calc_daily_testable_keywords(
    daily_budget: float,
    avg_cpc: float,
    min_clicks_per_keyword: int = 10,
) -> dict[str, Any]:
    """Daily Testable Keywords = floor(Daily Budget / Average CPC / Min Clicks per Keyword)."""
    _require_positive("daily_budget", daily_budget)
    _require_positive("avg_cpc", avg_cpc)
    if min_clicks_per_keyword <= 0:
        raise ValueError(
            f"min_clicks_per_keyword must be a positive integer (got {min_clicks_per_keyword})."
        )

    daily_clicks = daily_budget / avg_cpc
    raw_keywords = daily_clicks / min_clicks_per_keyword
    testable_keywords = math.floor(raw_keywords)
    return {
        "formula": "daily_testable_keywords = floor(daily_budget / avg_cpc / min_clicks_per_keyword)",
        "daily_budget": round(daily_budget, 4),
        "avg_cpc": round(avg_cpc, 4),
        "min_clicks_per_keyword": min_clicks_per_keyword,
        "estimated_daily_clicks": round(daily_clicks, 2),
        "raw_keyword_capacity": round(raw_keywords, 4),
        "daily_testable_keywords": testable_keywords,
    }


def calc_post_ad_net_margin(pre_ad_margin: float, tacos: float) -> dict[str, Any]:
    """Post-Ad Net Margin (Pre-Overhead) = Pre-Ad Gross Margin - TACoS."""
    _require_rate("pre_ad_margin", pre_ad_margin, allow_zero=True)
    _require_rate("tacos", tacos, allow_zero=True)

    post_ad_margin = pre_ad_margin - tacos
    if post_ad_margin <= 0:
        status = "LOSS_BEFORE_OVERHEAD"
    elif post_ad_margin < 0.10:
        status = "THIN_MARGIN_WATCH"
    else:
        status = "HEALTHY_PRE_OVERHEAD"

    return {
        "formula": "post_ad_net_margin = pre_ad_margin - tacos",
        "pre_ad_margin": pre_ad_margin,
        "tacos": tacos,
        "post_ad_net_margin": round(post_ad_margin, 6),
        "post_ad_net_margin_pct": round(post_ad_margin * 100.0, 2),
        "status": status,
    }


def calc_solo_monthly_breakeven_units(
    annual_fixed_cost: float,
    unit_gross_profit: float,
) -> dict[str, Any]:
    """Monthly Breakeven Units = ceil((Annual Fixed Cost / 12) / Unit Gross Profit)."""
    _require_positive("annual_fixed_cost", annual_fixed_cost)
    _require_positive("unit_gross_profit", unit_gross_profit)

    monthly_fixed_cost = annual_fixed_cost / 12.0
    exact_units = monthly_fixed_cost / unit_gross_profit
    breakeven_units = math.ceil(exact_units)
    return {
        "formula": "monthly_breakeven_units = ceil((annual_fixed_cost / 12) / unit_gross_profit)",
        "annual_fixed_cost": round(annual_fixed_cost, 2),
        "monthly_fixed_cost": round(monthly_fixed_cost, 2),
        "unit_gross_profit": round(unit_gross_profit, 4),
        "exact_monthly_units": round(exact_units, 4),
        "monthly_breakeven_units": breakeven_units,
        "daily_breakeven_units": round(exact_units / 30.0, 2),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="clear_math_calc.py",
        description=(
            "Shifu Alex Clear-Math Calculator (zero dependencies). "
            "Pass rates as decimals (e.g., 0.25 for 25 percent)."
        ),
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print structured JSON output.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_cpc = sub.add_parser("cpc", help="Calculate Max Allowable CPC.")
    p_cpc.add_argument("--price", type=float, required=True, help="Retail selling price.")
    p_cpc.add_argument("--target-acos", type=float, required=True, help="Target ACoS (decimal, e.g. 0.25).")
    p_cpc.add_argument("--cvr", type=float, required=True, help="Listing conversion rate (decimal, e.g. 0.12).")

    p_kill = sub.add_parser("kill-clicks", help="Calculate 0-order Kill-Click Threshold.")
    p_kill.add_argument("--price", type=float, required=True, help="Retail selling price.")
    p_kill.add_argument("--target-acos", type=float, required=True, help="Target ACoS (decimal, e.g. 0.25).")
    p_kill.add_argument("--cpc", type=float, required=True, help="Observed or expected CPC.")
    p_kill.add_argument(
        "--multiplier",
        type=float,
        default=2.0,
        help="Tolerance multiple of target ad cost per order (default: 2.0).",
    )

    p_kw = sub.add_parser("daily-keywords", help="Calculate Daily Testable Keywords for a daily budget.")
    p_kw.add_argument("--daily-budget", type=float, required=True, help="Daily ad budget.")
    p_kw.add_argument("--avg-cpc", type=float, required=True, help="Average CPC.")
    p_kw.add_argument(
        "--min-clicks",
        type=int,
        default=10,
        help="Minimum clicks per keyword per day (default: 10).",
    )

    p_margin = sub.add_parser("net-margin", help="Calculate Post-Ad Net Margin (pre-overhead).")
    p_margin.add_argument(
        "--pre-ad-margin",
        type=float,
        required=True,
        help="Pre-ad unit profit floor ratio (decimal, e.g. 0.32).",
    )
    p_margin.add_argument("--tacos", type=float, required=True, help="TACoS ratio (decimal, e.g. 0.18).")

    p_be = sub.add_parser("breakeven", help="Calculate Solopreneur Monthly Breakeven Units.")
    p_be.add_argument("--annual-fixed-cost", type=float, required=True, help="Annual fixed overhead.")
    p_be.add_argument(
        "--unit-gross-profit",
        type=float,
        required=True,
        help="Post-ad contribution profit per unit.",
    )
    return parser


def _format_human(command: str, result: dict[str, Any]) -> str:
    if command == "cpc":
        return (
            f"Max Allowable CPC: {result['max_allowable_cpc']:.2f}\n"
            f"  Formula: {result['price']:.2f} * {result['target_acos']:.2%} * {result['cvr']:.2%}"
        )
    if command == "kill-clicks":
        return (
            f"Kill-Click Threshold: {result['kill_clicks']} clicks (exact {result['exact_clicks']:.2f})\n"
            f"  Tolerance Spend: {result['tolerance_spend']:.2f} "
            f"({result['multiplier']:.1f}x target ad cost {result['target_ad_cost_per_order']:.2f})\n"
            f"  Guardrail: {result['attribution_guardrail']}"
        )
    if command == "daily-keywords":
        return (
            f"Daily Testable Keywords: {result['daily_testable_keywords']} keyword(s)\n"
            f"  Daily Clicks: ~{result['estimated_daily_clicks']:.1f} "
            f"(at {result['min_clicks_per_keyword']} min clicks/keyword/day)"
        )
    if command == "net-margin":
        return (
            f"Post-Ad Net Margin (Pre-Overhead): {result['post_ad_net_margin_pct']:.2f}% "
            f"[{result['status']}]\n"
            f"  Formula: {result['pre_ad_margin']:.2%} - {result['tacos']:.2%}"
        )
    if command == "breakeven":
        return (
            f"Solopreneur Monthly Breakeven: {result['monthly_breakeven_units']} units/month "
            f"(~{result['daily_breakeven_units']:.2f}/day)\n"
            f"  Monthly Fixed Cost: {result['monthly_fixed_cost']:.2f} / "
            f"Unit Profit: {result['unit_gross_profit']:.2f}"
        )
    return json.dumps(result, indent=2)


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "cpc":
            result = calc_max_allowable_cpc(args.price, args.target_acos, args.cvr)
        elif args.command == "kill-clicks":
            result = calc_kill_click_threshold(
                args.price, args.target_acos, args.cpc, args.multiplier
            )
        elif args.command == "daily-keywords":
            result = calc_daily_testable_keywords(
                args.daily_budget, args.avg_cpc, args.min_clicks
            )
        elif args.command == "net-margin":
            result = calc_post_ad_net_margin(args.pre_ad_margin, args.tacos)
        elif args.command == "breakeven":
            result = calc_solo_monthly_breakeven_units(
                args.annual_fixed_cost, args.unit_gross_profit
            )
        else:
            parser.error(f"Unknown command: {args.command}")
            return 2
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(_format_human(args.command, result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
