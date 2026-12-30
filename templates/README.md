# Operating Spreadsheet Templates / 经营分析表格模板说明

Companion appendix templates for *No Repeat, No Profit.*, 《复购为王》, and 《盈利为本》 — free to use standalone（配套附录模板，可独立免费使用 · [shifualex.com](https://shifualex.com)）.

All templates in this directory use UTF-8 CSV or standard `.xlsx` format so they open cleanly in Microsoft Excel, Google Sheets, Apple Numbers, LibreOffice Calc, or WPS Spreadsheets on any OS.

> **Illustrative Model Notice / 测算示例说明**：Every pre-filled row is explicitly tagged **`Illustrative Model`** (or documented as simulated 2027 data inside the `.xlsx` workbook). Replace those rows with your own single-currency settlement figures before making live inventory or ad decisions.

---

## 1. [`single-sku-annual-ops-workbook/`](single-sku-annual-ops-workbook/)
- **File**: `annual-ops-handbook-folding-camping-table.xlsx` + bilingual walkthrough `README.md`
- **What it covers**: An 8-sheet single-SKU annual operating workbook covering Monthly Action, Experiment Log, 12-Month P&L & Traffic, 30/90/180/365-Day Cohort Repeat Tracking, Competitor Listing Evidence, 5-Factor Keyword Scoring, Weekly Competitor Tracking, and Launch/Restock Planning (70/20/10 ad budget split).
- **Best for**: Reviewing one complete connected example showing how keyword selection, listing changes, ad spend, and repeat cohorts tie back to monthly net cash.

## 2. [`unit-economics-and-ad-loan-ledger.csv`](unit-economics-and-ad-loan-ledger.csv)
- **What it covers**:
  1. **Unit-Economics Profit Floor** (`UNIT_ECONOMICS`): Separates your day-one **Tax-Inclusive Base Profit Floor** (`43.00%` in the illustrative `$50.00` SKU) from your post-settlement **Full-Scope Profit Floor** (`34.00%` after returns, storage, coupons, and FX loss).
  2. **Borrow-and-Repay Ad Loan Ledger** (`AD_LOAN_LEDGER`): Limits launch investment to `Expected Mature Monthly Profit × Allowed Payback Months`, tracks negative cashflow months as borrowed principal, and requires full payback before taking dividends.
- **Formulas documented in**: [`../playbooks/01-clear-math-formulas.md`](../playbooks/01-clear-math-formulas.md)

## 3. [`cohort-repeat-purchase-tracker.csv`](cohort-repeat-purchase-tracker.csv)
- **What it covers**: Shows why mature-marketplace unit economics hinge on repeat purchase. In the 4 illustrative 100-buyer scenarios (`CAC = $18`, `First-Order Contribution = $14`, `Repeat Contribution = $20`), `0%` or `10%` repeat loses money, `20%` breaks even (`$0`), and `30%` generates `+$200` net contribution (`+$2.00` per acquired buyer).
- **Discipline rule**: Only calculate a window's repeat rate (e.g., 90-day or 365-day) using cohorts that have **fully matured** through that window, and count separate-day repeat orders rather than same-cart multi-unit add-ons.

## 4. [`worst-case-unit-economics-illustrative.csv`](worst-case-unit-economics-illustrative.csv)
- **What it covers**: Three side-by-side **Illustrative Model / 测算示例** USD pricing tiers (unadjusted for fixed overhead) comparing pre-ad contribution and post-ad net margin across price points:
  - **`$18.00` Generic**: `$2.70` referral (`15%`), `$4.50` FBA, `$4.50` landed (`25%`), `$0.90` return (`5%`) -> `$5.40` pre-ad (`30.0%`), `$3.60` TACoS (`20%`) -> **`$1.80` net (`10.0%`)**
  - **`$39.00` Standard**: `$5.85` referral (`15%`), `$6.50` FBA, `$9.75` landed (`25%`), `$1.95` return (`5%`) -> `$14.95` pre-ad (`38.3%`), `$5.85` TACoS (`15%`) -> **`$9.10` net (`23.3%`)**
  - **`$59.90` Micro-Innovation**: `$8.99` referral (`15%`), `$7.50` FBA, `$12.00` landed (`20%`), `$3.00` return (`5%`) -> `$28.41` pre-ad (`47.4%`), `$7.19` TACoS (`12%`) -> **`$21.22` net (`35.4%`)** *(still `29.4%` net margin at `18%` launch TACoS)*
- **Paired quick reference**: Check US promo, Deal, Vine, and Creator fees in [`../playbooks/05-2025-us-promo-fees-quick-ref.md`](../playbooks/05-2025-us-promo-fees-quick-ref.md) before applying discounts.
