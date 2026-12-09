# Step-by-Step Workflow Guide

[English](step-by-step-guide.md) | [简体中文](step-by-step-guide.zh-CN.md)

A 4-step runnable workflow connecting every script, CSV template, and AI Skill in this repository. All commands run locally from the repo root with **Python 3.9+** (zero third-party dependencies).

---

## Step 1: Run Unit-Economics & CPC Calculations

- **Input**: Single-currency SKU figures (`price`, `target-acos`, `cvr`, `pre-ad-margin`, `tacos`, `annual-fixed-cost`, `unit-gross-profit`).
- **Command** (Illustrative Model: `$50` SKU, `34%` pre-ad profit floor, `18%` TACoS, `25%` target ACoS):

```bash
# 1. Max Allowable CPC
python3 scripts/clear_math_calc.py cpc --price 50 --target-acos 0.25 --cvr 0.12

# 2. Post-Ad Net Margin (pre-overhead)
python3 scripts/clear_math_calc.py net-margin --pre-ad-margin 0.34 --tacos 0.18

# 3. Monthly Breakeven Units ($18,000/yr fixed cost, $8.00 unit contribution)
python3 scripts/clear_math_calc.py breakeven --annual-fixed-cost 18000 --unit-gross-profit 8.00

# 4. Daily Testable Keywords ($50/day budget, $1.25 avg CPC)
python3 scripts/clear_math_calc.py daily-keywords --daily-budget 50 --avg-cpc 1.25
```

*(Append `--json` to any subcommand for structured JSON output.)*

- **Output**: `Max Allowable CPC: 1.50` · `Post-Ad Net Margin (Pre-Overhead): 16.00% [HEALTHY_PRE_OVERHEAD]` · `188 units/month (~6.25/day)` · `4 keyword(s)`.
- **Next file**: Enter your actual settlement figures into the `Template Blank` rows of [`templates/unit-economics-and-ad-loan-ledger.csv`](../templates/unit-economics-and-ad-loan-ledger.csv). Formula definitions live in [`playbooks/01-clear-math-formulas.md`](../playbooks/01-clear-math-formulas.md).

---

## Step 2: Run VOC & Listing Audits via AI Skills

- **Input**:
  - **VOC**: Local exports or pasted text from 1–3 sources — marketplace reviews (`1–3★` and `5★`), FBA return-reason CSV with buyer comments, and buyer threads (Reddit, YouTube comments, Q&A).
  - **Listing Audit**: Product page copy/screenshots (title, price, rating, bullets, image slot descriptions, A+, Q&A) plus the VOC output above.
- **Tool**: Load each `SKILL.md` in Claude Code, Cursor, Codex, or Antigravity alongside your local files:
  1. Run [`skills/voc-pain-point-miner/SKILL.md`](../skills/voc-pain-point-miner/SKILL.md) on your feedback exports.
  2. Run [`skills/listing-conversion-audit/SKILL.md`](../skills/listing-conversion-audit/SKILL.md) on your product page content and VOC report.
- **Output**:
  - Ranked 5-dimension VOC report (pain points, positive drivers, unmet demand gaps, return root causes, 6–10 buyer questions).
  - Read-only 6-layer conversion scorecard with a `P0` / `P1` / `P2` prioritized fix list.
- **Next file**: Record competitor evidence and keyword priorities in [`templates/single-sku-annual-ops-workbook/`](../templates/single-sku-annual-ops-workbook/).

---

## Step 3: Triage Search Term CSVs Locally

- **Input**: UTF-8 CSV with 7 required columns:
  `search_term,days_observed,impressions,clicks,spend,orders,sales`
  (See [`scripts/sample_data/sample_search_terms.csv`](../scripts/sample_data/sample_search_terms.csv) for exact formatting.)
- **Command**:

```bash
# Check the 0-order kill-click threshold first
python3 scripts/clear_math_calc.py kill-clicks --price 50 --target-acos 0.25 --cpc 1.25

# Run local search-term triage (optional: --min-days 7 --multiplier 2.0 --output-csv triage_out.csv --json)
python3 scripts/ad_search_term_triage.py \
  --input scripts/sample_data/sample_search_terms.csv \
  --price 50 \
  --target-acos 0.25
```

- **Output**: Prints total spend/sales, 0-order spend share, and classifies every search term into 3 buckets:
  - **`STOP`**: `days_observed >= 7`, `orders == 0`, and `clicks >=` kill-click threshold -> candidate for pause or exact negative.
  - **`SCALE`**: `days_observed >= 7`, `orders >= 2`, and `ACoS <= target-acos` -> candidate for exact-match scaling.
  - **`OBSERVE`**: Incomplete window (`< 7d`), below kill-click threshold, single early order, or converting with `ACoS > target-acos` (prints target Max CPC for bid trim).
- **Next file**: Save with `--output-csv` or pass the summary into Step 4.

---

## Step 4: Run Weekly Review & Cohort Tracking

- **Input**: T-2 settled 7-day / 30-day metrics (revenue, ad spend, coupons/creator spend, orders, sessions, inventory days of cover), SKU profit floor from Step 1, and triage output from Step 3.
- **Tool**: Load [`skills/clear-math-weekly-review/SKILL.md`](../skills/clear-math-weekly-review/SKILL.md) in your AI agent with the weekly exports.
- **Output**: Read-only traffic-light summary (`Post-Ad Contribution Margin`, `0-Order Spend Share`, inventory cover alerts) plus a human sign-off table (no automated live edits).
- **Next files**:
  - Track matured 30/90/180/365-day repeat cohorts in [`templates/cohort-repeat-purchase-tracker.csv`](../templates/cohort-repeat-purchase-tracker.csv).
  - Maintain monthly P&L, experiment logs, and restock cadence in [`templates/single-sku-annual-ops-workbook/`](../templates/single-sku-annual-ops-workbook/).
  - Reconcile monthly settlement fees with [`playbooks/02-hidden-profit-leaks-checklist.md`](../playbooks/02-hidden-profit-leaks-checklist.md).

---

## Verify Local Setup

```bash
python3 -m unittest discover -s scripts/tests -v
```
