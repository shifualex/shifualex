# 2027 Ecommerce Operations Step-by-Step Guide (Open-Source Tools & AI Workflows)

[English](step-by-step-guide.md) | [简体中文](step-by-step-guide.zh-CN.md)

A 2027 open-source, AI-native operations workflow replacing outdated 2018-style FBA affiliate tutorials — zero affiliate links, zero API keys, and zero third-party dependencies (**Python 3.9+**). Every step runs locally from the repo root in a fixed sequence: **Goal -> Inputs -> Runnable Command / Tool / Skill -> Output -> Next File**.

## Quick Navigation

| Section | Focus | Local Open-Source Tools & Files |
| :--- | :--- | :--- |
| **[Step 1](#step-1-product-research)** | Product Research (Cycle Check × 3-Source VOC × Listing Audit) | `03-four-cycles-and-flywheel-map.md`, `voc-pain-point-miner`, `listing-conversion-audit` |
| **[Step 2](#step-2-unit-economics--sourcing-check)** | Unit Economics & Sourcing Check (Profit Floor × Cash Timing × Batch Cap) | `unit-economics-and-ad-loan-ledger.csv`, `02-hidden-profit-leaks-checklist.md`, `clear_math_calc.py` |
| **[Step 3](#step-3-product-launch--ppc-triage)** | Product Launch & PPC Triage (Max CPC × Ad-Loan Ledger × Search-Term Triage) | `clear_math_calc.py`, `ad_search_term_triage.py`, `sample_search_terms.csv` |
| **[Step 4](#step-4-ongoing-operations--repeat-cashflow)** | Ongoing Operations & Repeat Cashflow (AI Weekly Audit × 12M Cohort × Annual Ops) | `clear-math-weekly-review`, `cohort-repeat-purchase-tracker.csv`, `single-sku-annual-ops-workbook/` |
| **[Best Tools 2027](#best-ecommerce-tools-2027--open-source--ai-native)** | Best Ecommerce Tools 2027 — Open-Source & AI-Native | Local Python CLI + CSV/XLSX + AI Skills + `shifualex.com` |

---

## Step 1: Product Research

- **Goal**: Confirm market/platform/product cycle fit, mine 3-source buyer voice for real pain points and repeat-wedge hooks, and audit Page 1 listings before committing inventory capital.
- **Inputs**: Category stage notes, exported `1–3★` and `5★` marketplace reviews, FBA return-reason logs with buyer comments, community threads (Reddit, YouTube comments, Q&A), and Page 1 competitor or draft listing copy/screenshots.
- **Tool / Skill**:
  1. Check market, platform, and SKU lifecycle posture in [`playbooks/03-four-cycles-and-flywheel-map.md`](../playbooks/03-four-cycles-and-flywheel-map.md).
  2. Load [`skills/voc-pain-point-miner/SKILL.md`](../skills/voc-pain-point-miner/SKILL.md) in Claude Code, Cursor, Codex, or Antigravity with your exported feedback.
  3. Load [`skills/listing-conversion-audit/SKILL.md`](../skills/listing-conversion-audit/SKILL.md) with Page 1 listing copy and the VOC report.
- **Output**:
  - Cycle stage decision (`Launch` / `Growth` / `Maturity` / `Decline` posture).
  - Ranked 5-dimension VOC report (top pain points, positive drivers, repeat-wedge accessory/consumable opportunities, return root causes, 6–10 buyer questions).
  - Read-only 6-layer conversion scorecard with `P0` / `P1` / `P2` listing fixes.
- **Next File**: Log competitor evidence and keyword priorities in [`templates/single-sku-annual-ops-workbook/`](../templates/single-sku-annual-ops-workbook/), then verify margin and sourcing risk in Step 2.
- **Companion reading**: Full framework & case studies in *No Repeat, No Profit.* (Ch. 1–7) · [shifualex.com](https://shifualex.com)

---

## Step 2: Unit Economics & Sourcing Check

- **Goal**: Lock in a tax-inclusive pre-ad profit floor, verify cash-conversion timing, and cap first-batch inventory exposure before wiring factory deposits.
- **Inputs**: Single-currency actuals — realized retail price, referral/fulfillment fees, tax-inclusive COGS, first-mile freight/duty/placement fees, return/storage/promo/FX estimates, supplier lead time & payment terms, target TACoS, and annual fixed overhead.
- **Runnable Command / Tool**:
  1. Fill the `Template Blank` rows in [`templates/unit-economics-and-ad-loan-ledger.csv`](../templates/unit-economics-and-ad-loan-ledger.csv) (formulas in [`playbooks/01-clear-math-formulas.md`](../playbooks/01-clear-math-formulas.md)).
  2. Run the 8-leak and cash-velocity check in [`playbooks/02-hidden-profit-leaks-checklist.md`](../playbooks/02-hidden-profit-leaks-checklist.md):
     - **Profit first**: Confirm full-scope pre-ad margin covers target TACoS plus fixed overhead before quoting a PO.
     - **Cash conversion timing (`CCC = DIO + DSO − DPO`)**: Balance inventory days, 14-day payout reserves, and earned supplier terms so cash does not lock up in ocean containers.
     - **First-batch volume & compliance cap**: Keep launch orders to `45–60` days of cover; lock supplier MOQ on shared raw materials rather than finished seasonal SKUs; budget IP/safety/tax compliance and transparent freight upfront.
  3. Verify Post-Ad Net Margin and Monthly Breakeven locally (Illustrative Model: `$50` SKU, `34%` pre-ad floor, `18%` TACoS, `$8.00` unit contribution, `$18,000/yr` fixed overhead):

```bash
# 1. Post-Ad Net Margin (pre-overhead)
python3 scripts/clear_math_calc.py net-margin --pre-ad-margin 0.34 --tacos 0.18

# 2. Monthly Breakeven Units ($18,000/yr fixed overhead, $8.00 unit contribution)
python3 scripts/clear_math_calc.py breakeven --annual-fixed-cost 18000 --unit-gross-profit 8.00
```

*(Append `--json` to any `clear_math_calc.py` subcommand for structured JSON output.)*

- **Output**:
  - Tax-inclusive pre-ad profit floor, Launch Ad Credit Limit, and capped first-batch PO plan.
  - `Post-Ad Net Margin (Pre-Overhead): 16.00% [HEALTHY_PRE_OVERHEAD]` · `Monthly Breakeven: 188 units/month (~6.25/day)`.
- **Next File**: Carry verified retail price, target ACoS, and ad credit cap into Step 3.
- **Companion reading**: Full unit-economics model & 8 hidden leaks in *Profit by Design* (《盈利为本》, Ch. 1–5) · [shifualex.com](https://shifualex.com)

---

## Step 3: Product Launch & PPC Triage

- **Goal**: Cap launch "borrow-and-repay" ad risk by math — calculate Max Allowable CPC and daily testable keywords, then triage Search Term CSVs locally under 7-day + 2x kill-click rules.
- **Inputs**: Step 2 margin floor and target ACoS, expected CVR, daily ad budget, plus an exported UTF-8 7-column Search Term Report CSV (`search_term,days_observed,impressions,clicks,spend,orders,sales`; sample format: [`scripts/sample_data/sample_search_terms.csv`](../scripts/sample_data/sample_search_terms.csv)).
- **Runnable Command / Tool**:

```bash
# 1. Max Allowable CPC ($50 price, 25% target ACoS, 12% CVR)
python3 scripts/clear_math_calc.py cpc --price 50 --target-acos 0.25 --cvr 0.12

# 2. Daily Testable Keywords ($50/day budget, $1.25 avg CPC)
python3 scripts/clear_math_calc.py daily-keywords --daily-budget 50 --avg-cpc 1.25

# 3. 0-Order 2x Kill-Click Threshold ($50 price, 25% target ACoS, $1.25 CPC)
python3 scripts/clear_math_calc.py kill-clicks --price 50 --target-acos 0.25 --cpc 1.25

# 4. Local Search-Term Triage (optional: --min-days 7 --multiplier 2.0 --output-csv triage_out.csv --json)
python3 scripts/ad_search_term_triage.py \
  --input scripts/sample_data/sample_search_terms.csv \
  --price 50 \
  --target-acos 0.25
```

- **Output**:
  - `Max Allowable CPC: 1.50` · `Daily Testable Keywords: 4 keyword(s)` · `Kill-Click Threshold: 20 clicks`.
  - Local 3-bucket triage report:
    - **`STOP`**: `days_observed >= 7`, `orders == 0`, and `clicks >=` kill-click threshold -> pause or exact negative candidate.
    - **`SCALE`**: `days_observed >= 7`, `orders >= 2`, and `ACoS <= target-acos` -> exact-match scaling candidate.
    - **`OBSERVE`**: Window `< 7d`, below kill clicks, single early order, or converting with `ACoS > target-acos` (prints target Max CPC for bid trim).
  - Borrowed vs. repaid ad balance logged in [`templates/unit-economics-and-ad-loan-ledger.csv`](../templates/unit-economics-and-ad-loan-ledger.csv).
- **Next File**: Save triage output (`--output-csv`) and pass it into Step 4 for weekly review.
- **Companion reading**: Ranking flywheel & borrow-and-repay ad ledger in *No Repeat, No Profit.* (Ch. 8–12) · [shifualex.com](https://shifualex.com)

---

## Step 4: Ongoing Operations & Repeat Cashflow

- **Goal**: Run a read-only weekly AI audit with human sign-off, verify 12-month cohort repeat payback, and maintain one auditable full-year operating record per SKU.
- **Inputs**: Settled `T-2` 7-day / 30-day sales, ad spend, promos/creator spend, sessions, inventory days of cover, Step 3 triage output, matured `30 / 90 / 180 / 365`-day first-order buyer cohorts, and monthly settlement statements.
- **Tool / Skill & Template**:
  1. Load [`skills/clear-math-weekly-review/SKILL.md`](../skills/clear-math-weekly-review/SKILL.md) in Claude Code, Cursor, Codex, or Antigravity for weekly Red / Yellow / Green anomaly detection (zero blind auto-bidding or automated live write-backs).
  2. Track matured repeat buyer cohorts in [`templates/cohort-repeat-purchase-tracker.csv`](../templates/cohort-repeat-purchase-tracker.csv) (never mix immature cohorts into window denominators).
  3. Maintain monthly P&L, experiment logs, keyword scoring, competitor tracking, and restock cadence in [`templates/single-sku-annual-ops-workbook/`](../templates/single-sku-annual-ops-workbook/) (see [`templates/README.md`](../templates/README.md)), reconciling monthly fees against [`playbooks/02-hidden-profit-leaks-checklist.md`](../playbooks/02-hidden-profit-leaks-checklist.md).
- **Output**:
  - Read-only weekly traffic-light summary (`Post-Ad Contribution Margin`, `0-Order Spend Share`, stock-cover alerts) + human-approval action sheet.
  - 12-month cohort payback timeline, cumulative repeat net contribution ledger, and full-year single-SKU operating record.
- **Next File**: Feed quarterly cohort payback and controlled experiment takeaways back into Step 1 for the next listing refresh, product upgrade, or repeat-wedge accessory launch.
- **Companion reading**: 12-month repeat cohorts & cashflow payback in *No Repeat, No Profit.* (Ch. 13–15) · [shifualex.com](https://shifualex.com)

---

## Best Ecommerce Tools 2027 — Open-Source & AI-Native

Zero affiliate links, zero mandatory paid SaaS bundles. Every workflow stage maps directly to free local files in this repository plus free web calculators at [shifualex.com](https://shifualex.com):

| Workflow Stage | Free Local Open-Source Tools (This Repo) | Online Companion |
| :--- | :--- | :--- |
| **1. Product Research & Listing Audit** | [`playbooks/03-four-cycles-and-flywheel-map.md`](../playbooks/03-four-cycles-and-flywheel-map.md) · [`skills/voc-pain-point-miner/SKILL.md`](../skills/voc-pain-point-miner/SKILL.md) · [`skills/listing-conversion-audit/SKILL.md`](../skills/listing-conversion-audit/SKILL.md) | Claude Code / Cursor / Codex / Antigravity |
| **2. Unit Economics & Cash-Leak Audit** | [`scripts/clear_math_calc.py`](../scripts/clear_math_calc.py) · [`templates/unit-economics-and-ad-loan-ledger.csv`](../templates/unit-economics-and-ad-loan-ledger.csv) · [`playbooks/01-clear-math-formulas.md`](../playbooks/01-clear-math-formulas.md) · [`playbooks/02-hidden-profit-leaks-checklist.md`](../playbooks/02-hidden-profit-leaks-checklist.md) | [shifualex.com](https://shifualex.com) online calculators |
| **3. Launch PPC & Search-Term Triage** | [`scripts/clear_math_calc.py`](../scripts/clear_math_calc.py) · [`scripts/ad_search_term_triage.py`](../scripts/ad_search_term_triage.py) · [`scripts/sample_data/sample_search_terms.csv`](../scripts/sample_data/sample_search_terms.csv) | Local Python 3.9+ CLI (offline, zero API keys) |
| **4. Weekly AI Ops Audit** | [`skills/clear-math-weekly-review/SKILL.md`](../skills/clear-math-weekly-review/SKILL.md) · [`playbooks/04-ecommerce-growth-glossary.md`](../playbooks/04-ecommerce-growth-glossary.md) | Read-only AI audit + human sign-off |
| **5. 12-Month Repeat Cohort & Annual Ops** | [`templates/cohort-repeat-purchase-tracker.csv`](../templates/cohort-repeat-purchase-tracker.csv) · [`templates/single-sku-annual-ops-workbook/`](../templates/single-sku-annual-ops-workbook/) · [`templates/README.md`](../templates/README.md) | [shifualex.com](https://shifualex.com) direct template downloads |

---

## Verify Local Setup

```bash
python3 -m unittest discover -s scripts/tests -v
```
