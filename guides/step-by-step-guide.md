# Step-by-Step Workflow Guide

[English](step-by-step-guide.md) | [简体中文](step-by-step-guide.zh-CN.md)

A 4-step runnable workflow connecting every AI Skill, CSV template, and Python script in this repository. All CLI commands run locally from the repo root with **Python 3.9+** (zero third-party dependencies).

---

## Step 1: VOC & Listing Audit

- **Input**:
  - **VOC**: Local exports or pasted text from 1–3 sources — marketplace reviews (`1–3★` and `5★`), FBA return-reason CSV with buyer comments, and buyer threads (Reddit, YouTube comments, Q&A).
  - **Listing Audit**: Product page copy/screenshots (title, price, rating, bullets, image slot descriptions, A+, Q&A) plus the VOC output above.
- **Tool**: Load each `SKILL.md` in Claude Code, Cursor, Codex, or Antigravity alongside your local files:
  1. Run [`skills/voc-pain-point-miner/SKILL.md`](../skills/voc-pain-point-miner/SKILL.md) on your exported feedback.
  2. Run [`skills/listing-conversion-audit/SKILL.md`](../skills/listing-conversion-audit/SKILL.md) on your product page content and VOC report.
- **Output**:
  - Ranked 5-dimension VOC report (pain points, positive drivers, unmet demand gaps, return root causes, 6–10 buyer questions).
  - Read-only 6-layer conversion scorecard with a `P0` / `P1` / `P2` prioritized fix list.
- **Next file**: Log competitor evidence and keyword priorities in [`templates/single-sku-annual-ops-workbook/`](../templates/single-sku-annual-ops-workbook/), then establish your margin floor in Step 2.

---

## Step 2: Unit Economics, Margin Floor & Breakeven

- **Input**: Single-currency SKU actuals (realized price, referral/FBA fees, tax-inclusive COGS, freight/duty, return/storage/promo/FX allocations, expected TACoS, and annual fixed cost).
- **Tool & Command**:
  1. Fill the `Template Blank` rows in [`templates/unit-economics-and-ad-loan-ledger.csv`](../templates/unit-economics-and-ad-loan-ledger.csv) to derive your Pre-Ad Profit Floor and Launch Ad Credit Limit (formula reference: [`playbooks/01-clear-math-formulas.md`](../playbooks/01-clear-math-formulas.md)).
  2. Verify Post-Ad Net Margin and Monthly Breakeven Units locally (Illustrative Model: `$50` SKU, `34%` pre-ad floor, `18%` TACoS, `$8.00` unit contribution):

```bash
# 1. Post-Ad Net Margin (pre-overhead)
python3 scripts/clear_math_calc.py net-margin --pre-ad-margin 0.34 --tacos 0.18

# 2. Monthly Breakeven Units ($18,000/yr fixed cost, $8.00 unit contribution)
python3 scripts/clear_math_calc.py breakeven --annual-fixed-cost 18000 --unit-gross-profit 8.00
```

*(Append `--json` to any `clear_math_calc.py` subcommand for structured JSON output.)*

- **Output**: `Post-Ad Net Margin (Pre-Overhead): 16.00% [HEALTHY_PRE_OVERHEAD]` · `Solopreneur Monthly Breakeven: 188 units/month (~6.25/day)`.
- **Next file**: Carry your verified retail price and target ACoS into Step 3.

---

## Step 3: Ad Budget, CPC & Search Term Triage

- **Input**: Retail price and target ACoS from Step 2, expected CVR, daily ad budget, plus a local UTF-8 search-term CSV with 7 required columns:
  `search_term,days_observed,impressions,clicks,spend,orders,sales`
  (Sample format: [`scripts/sample_data/sample_search_terms.csv`](../scripts/sample_data/sample_search_terms.csv).)
- **Command**:

```bash
# 1. Max Allowable CPC ($50 price, 25% target ACoS, 12% CVR)
python3 scripts/clear_math_calc.py cpc --price 50 --target-acos 0.25 --cvr 0.12

# 2. Daily Testable Keywords ($50/day budget, $1.25 avg CPC)
python3 scripts/clear_math_calc.py daily-keywords --daily-budget 50 --avg-cpc 1.25

# 3. 0-Order Kill-Click Threshold ($50 price, 25% target ACoS, $1.25 CPC)
python3 scripts/clear_math_calc.py kill-clicks --price 50 --target-acos 0.25 --cpc 1.25

# 4. Local Search-Term Triage (optional: --min-days 7 --multiplier 2.0 --output-csv triage_out.csv --json)
python3 scripts/ad_search_term_triage.py \
  --input scripts/sample_data/sample_search_terms.csv \
  --price 50 \
  --target-acos 0.25
```

- **Output**: `Max Allowable CPC: 1.50` · `Daily Testable Keywords: 4 keyword(s)` · `Kill-Click Threshold: 20 clicks`, plus a triaged search-term report split into 3 buckets:
  - **`STOP`**: `days_observed >= 7`, `orders == 0`, and `clicks >=` kill-click threshold -> pause or exact negative candidate.
  - **`SCALE`**: `days_observed >= 7`, `orders >= 2`, and `ACoS <= target-acos` -> exact-match scaling candidate.
  - **`OBSERVE`**: Incomplete window (`< 7d`), below kill clicks, single early order, or converting with `ACoS > target-acos` (prints target Max CPC for bid trim).
- **Next file**: Save with `--output-csv` or pass the summary into Step 4.

---

## Step 4: Weekly Review & 12-Month Repeat Cohort Tracking

- **Input**: T-2 settled 7-day / 30-day metrics (revenue, ad spend, coupons/creator spend, orders, sessions, inventory days of cover), SKU profit floor from Step 2, and triage output from Step 3.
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
