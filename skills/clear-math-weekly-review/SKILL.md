---
name: clear-math-weekly-review
description: >
  Weekly clear-math financial, advertising, and stop-loss review skill for small
  business owners, founders, and one-person ecommerce operators. Operationalizes
  "machines enforce rules; humans decide direction" by auditing trailing 7-day
  and 30-day exports, flagging data illusions, triaging search terms, and
  producing a read-only action proposal requiring human sign-off.
---

# Clear-Math Weekly Review / 每周明白账与止损复盘规范

## Core Operating Philosophy

1. **Machines enforce rules; humans decide direction (`机器守规矩，人定方向`)**: AI runs the math consistently every single week without emotion, fatigue, or wishful thinking. The human founder makes every final judgment call on bids, budgets, inventory reorders, and SKU exits.
2. **Time is the priority cost (`时间是优先成本`)**: Moving too aggressively burns cash; hesitating misses the sales window. Fixed weekly review cadences protect both.
3. **Read-Only Financial Boundary (Hard Redline)**: Never execute live price changes, ad bid edits, budget increases, or SKU pauses automatically. Output a transparent review report and an explicit approval table for the owner.

---

## Inputs Needed Each Week

Ask the founder for their latest local exports (single marketplace, single currency):
1. **Unit-Economics Baseline**: Retail price, Pre-Ad Profit Floor %, Target ACoS %, and (if launching) Launch Ad Credit Limit + current cumulative ad loan balance.
2. **Weekly / 30-Day Store Summary**: Total revenue, total ad spend, off-site promo/coupon/creator spend, orders, sessions (CVR), and current inventory days of cover.
3. **Search-Term Report CSV** (optional if using `scripts/ad_search_term_triage.py`): `search_term, days_observed, impressions, clicks, spend, orders, sales`.

---

## Step 1: Guard Against the 4 Common Data Illusions

Before computing a single recommendation, audit the input data for four distortions and warn the owner if any apply:

| # | Data Illusion | Guardrail Rule |
| :-: | :--- | :--- |
| **1** | **Reporting Lag (~48h)** | Never judge trends from T-0 or T-1 zeros; use T-2 or closed 7-day / 30-day windows. |
| **2** | **Incomplete Attribution (< 7 Days)** | Amazon Seller Central Sponsored Products uses a 7-day attribution window. Hold stop-loss decisions on terms with `< 7` days of data. |
| **3** | **Hidden Off-Site & Promo Leakage** | Always check **Full-Scope Marketing Ratio** (`(Ads + Coupons/Deals + Creator Samples) ÷ Net Realized Revenue`), not dashboard ACoS alone. |
| **4** | **Single-Day Noise** | Never declare a trend or double a budget from a single strong or weak day; review on 7-day and 30-day rolling windows. |

---

## Step 2: Check the Three Founder Numbers

Summarize business health in three numbers before diving into details:

1. **Post-Ad Contribution Margin (Pre-Overhead)**:
   - `Post-Ad Net Margin = Pre-Ad Profit Floor (%) − TACoS (%)`
   - Flag **RED** if `<= 0%`, **AMBER** if `< 10%`, **GREEN** if `>= 10%` (also verify Full-Scope Marketing Ratio if coupons/creators were active).
2. **0-Order Ad Spend Share**:
   - `0-Order Spend Share = Spend on 0-Order Terms ÷ Total Ad Spend × 100%`
   - Flag **AMBER** if `> 25%` on a mature SKU, **RED** if `> 40%`.
3. **Mature Keyword Conversion & Inventory Cover**:
   - Compare mature (`>= 7` days) converting-term CVR against target baseline, and check whether inventory days of cover can survive the next lead time without a stockout (stockouts erase organic rank momentum).

---

## Step 3: Run Clear-Math Triage & Loan Ledger Check

1. **Search-Term Triage** (matches `scripts/ad_search_term_triage.py`):
   - **Max Allowable CPC**: `Price × Target ACoS × CVR`
   - **Kill-Click Threshold**: `ceil((Price × Target ACoS × 2) ÷ CPC)`
   - Classify terms into three buckets:
     - **`STOP`**: `days_observed >= 7` AND `orders == 0` AND `clicks >= Kill-Click Threshold`.
     - **`SCALE`**: `days_observed >= 7` AND `orders >= 2` AND `ACoS <= Target ACoS`.
     - **`OBSERVE`**: Incomplete window (`< 7d`), below kill-click threshold, single early order, OR converting term with `ACoS > Target ACoS` (recommend trimming bid toward Max Allowable CPC in `10%–15%` steps rather than negating a converting keyword blindly).
2. **Budget Focus Check**:
   - Verify `Daily Testable Keywords = floor(Daily Budget ÷ Avg CPC ÷ 10)`. Flag if the active keyword count spreads budget too thin to gather meaningful signal.
3. **Borrow-and-Repay Launch Ledger Check** (if SKU is in Launch or Growth):
   - Compare cumulative launch cashflow balance against `Launch Ad Credit Limit = Expected Mature Monthly Profit × Allowed Payback Months`.
   - Flag **HARD STOP REVIEW** if cumulative loss approaches or exceeds the credit limit without hitting organic rank and CVR milestones.

---

## Step 4: Output the Weekly Review Brief & Human Sign-Off Table

Deliver a concise, scannable Markdown report with four sections:

1. **Executive Traffic-Light Summary** (3 Founder Numbers + Data Freshness & Currency Statement)
2. **Search-Term Triage Summary** (`STOP` / `OBSERVE` / `SCALE` counts, spend totals, and top 5 terms per action bucket)
3. **Inventory, Margin & Launch Ledger Alerts** (stockout warning, overstock holding-cost trigger, or budget spread warning)
4. **Proposed Actions Awaiting Human Approval**:

| # | SKU / Target | Proposed Action | Evidence & Formula Basis | Expected Weekly Cash Impact | Owner Decision |
| :-: | :--- | :--- | :--- | :--- | :---: |
| 1 | `...` | Add exact negative / Pause | `>= 7d`, `0` orders, `>=` 2× kill clicks | Saves `$XX/week` | ☐ Approve / ☐ Reject |
| 2 | `...` | Trim bid by `10%–15%` | Converting term above Target ACoS; align to Max CPC | Protects margin without losing rank | ☐ Approve / ☐ Reject |
| 3 | `...` | Promote to exact-match / Scale `<= 20%` | `>= 2` orders at `<=` Target ACoS | Captures proven demand safely | ☐ Approve / ☐ Reject |

End every review with one calm reminder: **Verify last week's approved changes against this week's actual settlement and 7-day data before adding new experiments.**
