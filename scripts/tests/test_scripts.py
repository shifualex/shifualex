"""Unit and CLI smoke tests for clear_math_calc.py and ad_search_term_triage.py."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import ad_search_term_triage as triage  # noqa: E402
import clear_math_calc as calc  # noqa: E402


class TestClearMathCalc(unittest.TestCase):
    def test_max_allowable_cpc(self) -> None:
        res = calc.calc_max_allowable_cpc(price=50.0, target_acos=0.25, cvr=0.12)
        self.assertAlmostEqual(res["max_allowable_cpc"], 1.50, places=4)

    def test_kill_click_threshold(self) -> None:
        res = calc.calc_kill_click_threshold(price=50.0, target_acos=0.25, cpc=1.25)
        self.assertAlmostEqual(res["target_ad_cost_per_order"], 12.50, places=4)
        self.assertAlmostEqual(res["tolerance_spend"], 25.00, places=4)
        self.assertEqual(res["kill_clicks"], 20)

    def test_kill_click_threshold_rounds_up(self) -> None:
        res = calc.calc_kill_click_threshold(price=49.99, target_acos=0.25, cpc=1.25)
        self.assertEqual(res["kill_clicks"], 20)

    def test_daily_testable_keywords(self) -> None:
        res = calc.calc_daily_testable_keywords(daily_budget=30.0, avg_cpc=1.20)
        self.assertAlmostEqual(res["estimated_daily_clicks"], 25.0, places=2)
        self.assertEqual(res["daily_testable_keywords"], 2)

    def test_post_ad_net_margin(self) -> None:
        res = calc.calc_post_ad_net_margin(pre_ad_margin=0.32, tacos=0.18)
        self.assertAlmostEqual(res["post_ad_net_margin_pct"], 14.0, places=2)
        self.assertEqual(res["status"], "HEALTHY_PRE_OVERHEAD")

        loss = calc.calc_post_ad_net_margin(pre_ad_margin=0.20, tacos=0.24)
        self.assertAlmostEqual(loss["post_ad_net_margin_pct"], -4.0, places=2)
        self.assertEqual(loss["status"], "LOSS_BEFORE_OVERHEAD")

    def test_solo_monthly_breakeven_units(self) -> None:
        res = calc.calc_solo_monthly_breakeven_units(
            annual_fixed_cost=18000.0, unit_gross_profit=12.50
        )
        self.assertAlmostEqual(res["monthly_fixed_cost"], 1500.0, places=2)
        self.assertEqual(res["monthly_breakeven_units"], 120)

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            calc.calc_max_allowable_cpc(price=50.0, target_acos=25.0, cvr=0.12)
        with self.assertRaises(ValueError):
            calc.calc_kill_click_threshold(price=-10.0, target_acos=0.25, cpc=1.0)
        with self.assertRaises(ValueError):
            calc.calc_daily_testable_keywords(daily_budget=30.0, avg_cpc=0.0)
        with self.assertRaises(ValueError):
            calc.calc_solo_monthly_breakeven_units(annual_fixed_cost=12000.0, unit_gross_profit=0.0)


class TestAdSearchTermTriage(unittest.TestCase):
    def test_attribution_guard_prevents_early_stop(self) -> None:
        row = {
            "search_term": "early high clicks zero orders",
            "days_observed": 4,
            "impressions": 500,
            "clicks": 30,
            "spend": 36.0,
            "orders": 0,
            "sales": 0.0,
        }
        res = triage.triage_row(row, price=49.99, target_acos=0.25)
        self.assertEqual(res["bucket"], "OBSERVE")
        self.assertIn("Attribution window incomplete", res["reason"])

    def test_mature_zero_order_hits_stop(self) -> None:
        row = {
            "search_term": "mature bleeder",
            "days_observed": 14,
            "impressions": 1000,
            "clicks": 25,
            "spend": 30.0,
            "orders": 0,
            "sales": 0.0,
        }
        res = triage.triage_row(row, price=49.99, target_acos=0.25)
        self.assertEqual(res["kill_clicks"], 21)
        self.assertEqual(res["bucket"], "STOP")

    def test_mature_converting_low_acos_hits_scale(self) -> None:
        row = {
            "search_term": "winning exact term",
            "days_observed": 14,
            "impressions": 1800,
            "clicks": 40,
            "spend": 44.0,
            "orders": 6,
            "sales": 299.94,
        }
        res = triage.triage_row(row, price=49.99, target_acos=0.25)
        self.assertEqual(res["bucket"], "SCALE")
        self.assertLessEqual(res["acos_pct"], 25.0)

    def test_converting_high_acos_trims_instead_of_stop(self) -> None:
        row = {
            "search_term": "expensive converting term",
            "days_observed": 14,
            "impressions": 1600,
            "clicks": 34,
            "spend": 47.60,
            "orders": 3,
            "sales": 149.97,
        }
        res = triage.triage_row(row, price=49.99, target_acos=0.25)
        self.assertEqual(res["bucket"], "OBSERVE")
        self.assertIn("trim bid", res["reason"])

    def test_sample_csv_end_to_end(self) -> None:
        sample_csv = SCRIPTS_DIR / "sample_data" / "sample_search_terms.csv"
        report = triage.triage_csv(sample_csv, price=49.99, target_acos=0.25)
        buckets = report["summary"]["buckets"]
        self.assertEqual(report["summary"]["total_terms"], 9)
        self.assertEqual(buckets["STOP"]["count"], 2)
        self.assertEqual(buckets["SCALE"]["count"], 2)
        self.assertEqual(buckets["OBSERVE"]["count"], 5)

        with tempfile.TemporaryDirectory() as tmpdir:
            out_csv = Path(tmpdir) / "triaged.csv"
            triage.write_output_csv(out_csv, report["results"])
            self.assertTrue(out_csv.exists())
            lines = out_csv.read_text(encoding="utf-8").strip().splitlines()
            self.assertEqual(len(lines), 10)  # 1 header + 9 data rows


class TestCliSmoke(unittest.TestCase):
    def test_clear_math_cli_json(self) -> None:
        proc = subprocess.run(
            [
                sys.executable,
                str(SCRIPTS_DIR / "clear_math_calc.py"),
                "--json",
                "cpc",
                "--price",
                "49.99",
                "--target-acos",
                "0.25",
                "--cvr",
                "0.12",
            ],
            capture_output=True,
            text=True,
            check=True,
        )
        payload = json.loads(proc.stdout)
        self.assertAlmostEqual(payload["max_allowable_cpc"], 1.4997, places=4)

    def test_triage_cli_json(self) -> None:
        sample_csv = SCRIPTS_DIR / "sample_data" / "sample_search_terms.csv"
        proc = subprocess.run(
            [
                sys.executable,
                str(SCRIPTS_DIR / "ad_search_term_triage.py"),
                "--input",
                str(sample_csv),
                "--price",
                "49.99",
                "--target-acos",
                "0.25",
                "--json",
            ],
            capture_output=True,
            text=True,
            check=True,
        )
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["summary"]["buckets"]["STOP"]["count"], 2)
        self.assertEqual(payload["summary"]["buckets"]["SCALE"]["count"], 2)


if __name__ == "__main__":
    unittest.main()
