# Single-SKU Annual Operations Workbook (8-Sheet Illustrative Model)
# 单品年度运营手册（8 表全链路教学模拟样板）

> **Illustrative Model Notice / 教学模拟说明**：All 2027 sales, ad spend, customer IDs, accessory repeat purchases, and experiment results inside [`annual-ops-handbook-folding-camping-table.xlsx`](annual-ops-handbook-folding-camping-table.xlsx) are **Illustrative Model / 教学模拟数据** built for a US-market USD hero SKU (`T01`, Folding Camping Table). Yellow cells are editable inputs; formula cells recalculate automatically in Excel, LibreOffice Calc, or WPS Spreadsheets.

---

## Quick Walkthrough (Start in 5 Minutes) / 5 分钟上手演练

Open [`annual-ops-handbook-folding-camping-table.xlsx`](annual-ops-handbook-folding-camping-table.xlsx) and start on Tab 1 (`本月行动` / Monthly Action):

1. **Inspect August (`B4 = 8`)**: Through August 31, 400 first-time buyers from Jan–May have completed a full 90-day observation window; 21 bought an accessory (`5.25%` repeat rate vs. the `12%` case target).
2. **Log one controlled change in `行动复盘` (Action Review)**: Register a single storefront change before September launch (adding a table-and-accessory compatibility chart), including owner, launch date, review date, and confounding factors (discounts, stockouts, seasonality).
3. **Compare mature cohorts in December**: Comparing full 90-day mature cohorts, July (`24 / 160 = 15%`) and September (`28 / 140 = 20%`) lift repeat accessory net contribution per new customer from `$1.28` to `$1.70`.
4. **Inspect November (`B4 = 11`)**: Monthly net contribution drops to roughly `-3.32%`; the dashboard automatically switches the top priority to pausing incremental ad budget and auditing costs and organic orders.

---

## What Each of the 8 Sheets Does / 八张工作表分工

| # | Sheet Name (in Workbook) | English Equivalent | What the Operator Does | Where to Verify |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `本月行动` | Monthly Action | Switch month in cell `B4` to surface the #1 priority | Same-month actuals and margin in `年度经营` |
| 2 | `行动复盘` | Experiment & Action Log | Record one change at a time, owner, go-live date, review date, and confounders | Matched-window repeat buyers, net contribution, and go/no-go decision |
| 3 | `年度经营` | 12-Month P&L & Traffic | Back-fill monthly units, traffic, reviews, planned vs. actual ad spend | Budgets from Row 25, traffic from Row 43, ad ledger from Row 96 |
| 4 | `复购批次` | Cohort Repeat Tracker | Change cutoff date in `B4` to inspect 30 / 90 / 180 / 365-day windows | Window denominators from Row 25; simulated customer IDs from Row 71 |
| 5 | `竞品原文` | Competitor Listing Evidence | Review color-coded title structure and Who / When / Where / Why notes | Preserves verbatim snippets and pain-point hypotheses to test |
| 6 | `关键词` | Keyword Scoring Matrix | Split keywords into core, function, attribute, and scenario buckets; check sample eligibility | Score in `B29`, decision in `D29`, source windows from Row 43 |
| 7 | `竞品周追踪` | Weekly Competitor Tracker | Compare landed price, review velocity, and organic rank on an apples-to-apples weekly basis | Net 7-day gains normalized by actual days elapsed |
| 8 | `上新与备货` | Launch & Restock Planner | Check launch readiness, split 70/20/10 ad budget pools, calculate reorder quantities | End-of-month profit always reconciles back to `年度经营` |

---

## Reproducing a Keyword Decision / 复现一次关键词评分决策

In the `关键词` (Keywords) sheet (`B21:E21`), the illustrative search term has `120` clicks, `15` orders, `$180` spend, and `$899.85` attributed sales (`CVR = 12.5%`, `ACoS ≈ 20.0%`). Five scoring weights are applied: Order Stability `30%`, CVR `25%`, ACoS `20%`, Sales Contribution `15%`, and Organic Rank Potential `10%`.

- Save a copy and change `D21` (Ad Spend) from `180` to `540` while keeping all other inputs unchanged.
- The score drops from `90` to `80`, ACoS rises to ~`60%`, and the recommendation switches from scaling to fixing listing conversion and acquisition cost before retesting.

---

## Checking Full-Year Repeat Cohorts / 查看年度同批复购

- Default `复购批次` cell `B4` is set to `2028-12-31` so even the final 2027 monthly cohort completes a full 365-day window (`382 / 1,300 = 29.38%` repeat buyers).
- Change `B4` to `2027-08-31` to see how immature cohorts are excluded automatically: only `400` buyers have completed the 90-day window, and the 365-day column waits for maturity rather than distorting the rate.
