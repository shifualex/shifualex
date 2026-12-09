# Clear-Math Formulas Reference / 跨境经营与广告明白账公式手册

> **Scope & Currency Note / 口径说明**: Every formula below separates numerator, denominator, observation window, and currency. All worked numbers are labeled **Illustrative Model / 测算示例** so you can replace them with your own settlement figures and verify every line on a calculator.
>
> **Interactive Calculators / 在线计算器**: [https://shifualex.com](https://shifualex.com) · **Local CLI**: `python3 scripts/clear_math_calc.py --help`

---

## Part 1: 5 Advertising Clear-Math Formulas / 5 条广告明白账公式

### 1. Max Allowable CPC / 允许最高单次点击出价

```text
Max Allowable CPC = Retail Price × Target ACoS × Conversion Rate (CVR)
允许最高 CPC = 售价 × 目标 ACoS × 转化率（CVR）
```

- **Unit & Window / 口径**：`Retail Price` in listing currency (e.g., USD); `Target ACoS` and `CVR` as decimals measured over the same trailing 14–30 day window.
- **Illustrative Model / 测算示例**：
  - Retail Price = `$50.00`, Target ACoS = `25% (0.25)`, CVR = `12% (0.12)`
  - `Max Allowable CPC = $50.00 × 0.25 × 0.12 = $1.50`
- **Decision Rule / 判断标准**：If the live market CPC is `$2.10` while your Max Allowable CPC is `$1.50`, your ACoS target is mathematically unreachable at current conversion. Fix listing conversion, raise AOV, or adjust target ACoS before raising daily budget.

---

### 2. Kill-Click Threshold (0-Order Stop-Loss) / 0 单关键词判死点击线

```text
Kill-Click Threshold = (Retail Price × Target ACoS × 2) ÷ CPC
判死点击线 = (售价 × 目标 ACoS × 2) ÷ CPC
```

- **Precondition / 前置条件**：Always wait until the keyword completes a full **7-day attribution window** (for Amazon Seller Central Sponsored Products; account for ~48h reporting lag).
- **Illustrative Model / 测算示例**：
  - Retail Price = `$50.00`, Target ACoS = `25% (0.25)`, Actual CPC = `$1.25`
  - Target Ad Cost per Order = `$50.00 × 0.25 = $12.50`
  - 2× Tolerance Spend = `$12.50 × 2 = $25.00`
  - `Kill-Click Threshold = $25.00 ÷ $1.25 = 20 clicks`
- **Decision Rule / 判断标准**：Stop cutting every keyword blindly at 10 or 15 clicks. Only negate or pause a 0-order search term once it has **both** completed 7 full days of attribution **and** reached at least `20` clicks (2× target ad cost per order) with 0 orders.

---

### 3. Daily Testable Keywords / 小预算每日可测词数

```text
Daily Testable Keywords = floor(Daily Budget ÷ Average CPC ÷ Min Clicks per Keyword per Day)
每日可测词数 = 向下取整(日预算 ÷ 平均 CPC ÷ 单日单词最低点击数)
```

- **Standard Baseline / 常用基准**：Default `Min Clicks per Keyword per Day = 10` so each active keyword collects enough daily clicks to signal click-through and conversion within 7 days.
- **Illustrative Model / 测算示例**：
  - Daily Budget = `$30.00`, Average CPC = `$1.20`, Min Clicks/Day = `10`
  - Total Daily Clicks = `$30.00 ÷ $1.20 = 25 clicks`
  - `Daily Testable Keywords = floor(25 ÷ 10) = 2 keywords`
- **Decision Rule / 判断标准**：Splitting `$30/day` across 20 keywords buys barely 1 click per word per day and produces noise instead of decisions. Focus lean budgets on 2–3 high-relevance keywords at a time.

---

### 4. Post-Ad Contribution Margin (Pre-Overhead) / 广告后真实贡献毛利率

```text
Post-Ad Net Margin (Pre-Overhead) = Pre-Ad Gross Margin − TACoS
广告后贡献毛利率（扣固定费用前）= 广告前毛利率 − 全店总广告销售比（TACoS）
```

Where:
```text
TACoS = Total Ad Spend ÷ Total SKU or Store Revenue × 100%
```

- **Illustrative Model / 测算示例**：
  - Pre-Ad Gross Margin = `32.0%`, Total Revenue = `$20,000`, Ad Spend = `$3,600` (`TACoS = 18.0%`)
  - `Post-Ad Net Margin (Pre-Overhead) = 32.0% − 18.0% = 14.0%` (`$2,800` before fixed monthly overhead)
- **Decision Rule / 判断标准**：ACoS only looks at ad-attributed orders. Always pair ACoS with TACoS against your pre-ad gross margin so you see how much cash remains to cover fixed overhead and net profit.

---

### 5. Solopreneur Monthly Breakeven Units / 一人公司月保本销量

```text
Monthly Breakeven Units = ceil((Annual Fixed Cost ÷ 12) ÷ Unit Gross Profit)
月保本销量 = 向上取整((年度固定成本 ÷ 12) ÷ 单件贡献毛利)
```

- **Scope / 口径**：`Annual Fixed Cost` includes software, office/studio rent, compliance retainers, insurance, and base owner salary; `Unit Gross Profit` is post-ad net contribution per unit in the same currency.
- **Illustrative Model / 测算示例**：
  - Annual Fixed Cost = `$18,000` (`$1,500/month`), Unit Gross Profit = `$12.50/unit`
  - `Monthly Breakeven Units = $1,500 ÷ $12.50 = 120 units/month` (4 units/day)
- **Decision Rule / 判断标准**：Using AI workflows for repetitive monitoring keeps fixed overhead lean. Cutting annual fixed overhead from `$36,000` to `$18,000` cuts your monthly survival threshold in half.

---

## Part 2: 7 Unit-Economics & Profit-Floor Formulas / 7 条经营盈亏底线公式

### 6. Tax-Inclusive Base Profit Floor / 含税基础盈亏底线（当天可算）

```text
Base Profit Floor (%) = [1 − (Referral Fee + Fulfillment Fee + Tax-Inclusive COGS + Freight & Duty) ÷ Realized Selling Price] × 100%
含税基础底线 = [1 − (平台佣金 + FBA/尾程配送费 + 含票采购成本 + 头程关税分摊) ÷ 实际成交价] × 100%
```

- **Illustrative Model / 测算示例** (Single USD SKU):
  - Realized Selling Price = `$50.00`
  - Referral Fee = `$7.50` (15%), FBA Fulfillment = `$6.50`, Tax-Inclusive COGS = `$11.00`, Freight & Duty = `$3.50`
  - Direct Variable Cost = `$28.50`
  - `Base Profit Floor = (1 − 28.50 ÷ 50.00) × 100% = 43.0%` (`$21.50/unit`)

---

### 7. Full-Scope Profit Floor / 全口径盈亏底线（账期闭合回填）

```text
Full-Scope Profit Floor (%) = Base Profit Floor (%) − [(Net Return Loss + Storage & Aged Fee + Promo/Coupon Discount + FX Loss) ÷ Realized Selling Price] × 100%
全口径盈亏底线 = 含税基础底线 − [(真实退货净损 + 仓储/超龄分摊 + 促销/Coupon 折让 + 汇兑损耗) ÷ 实际成交价] × 100%
```

- **Illustrative Model / 测算示例** (Continuing the `$50.00` SKU above):
  - Base Profit Floor = `43.0%`
  - Net Return Loss = `$1.75`, Storage & Aged Allocation = `$0.75`, Coupon/Promo = `$1.50`, FX Loss = `$0.50` (Subtotal = `$4.50`, or `9.0%` of `$50.00`)
  - `Full-Scope Profit Floor = 43.0% − 9.0% = 34.0%` (`$17.00/unit` available for ads, fixed overhead, and net profit)

---

### 8. Full-Scope Marketing Ratio / 全口径营销费比（防站外漏算）

```text
Full-Scope Marketing Ratio (%) = (On-Platform Ad Spend + On/Off-Site Promo Discounts + Creator Commissions & Sample Costs) ÷ Net Realized Revenue × 100%
全口径营销费比 = (站内广告费 + 站内外折扣让利总额 + 红人/Deal 佣金与寄样费) ÷ 真实实收净销售额 × 100%
```

- **Illustrative Model / 测算示例** (30-Day Window, USD):
  - On-Platform Ad Spend = `$6,000`, Coupon & Deal Discounts = `$1,500`, Creator Commissions & Samples = `$900`, Net Realized Revenue = `$40,000`
  - `Full-Scope Marketing Ratio = ($6,000 + $1,500 + $900) ÷ $40,000 × 100% = 21.0%`
- **Why It Matters / 为什么必须算**：Dashboard ad reports show only `$6,000 ÷ $40,000 = 15.0%` TACoS, hiding 6 full percentage points of off-site discounts and samples.

---

### 9. FBA Split-Shipment Net Savings / FBA 分仓净省额平衡式

```text
Split-Shipment Net Savings = (Single-Point Placement Fee per Unit × Shipped Units) − (Multi-Warehouse Freight Total − Single-Warehouse Freight Total)
分仓净省额 = (单点入库配置费/件 × 发货件数) − (多仓头程总运费 − 单仓头程总运费)
```

- **Illustrative Model / 测算示例** (1,000-Unit Shipment, USD):
  - Single-Point Placement Fee = `$0.68/unit × 1,000 = $680.00`
  - Multi-Warehouse Freight = `$2,450.00`, Single-Warehouse Freight = `$2,050.00` (Freight Difference = `$400.00`)
  - `Split-Shipment Net Savings = $680.00 − $400.00 = +$280.00`
- **Decision Rule / 判断标准**：When net savings > `0`, split shipments (4+ warehouses or 3PL transshipment) beat single-point inbound.

---

### 10. Overstock Expected Holding Cost (Clearance Trigger) / 滞销库存预期持有成本止损线

```text
Expected Unit Holding Cost = Estimated Months to Clear × (Monthly Storage Fee + Monthly Aged Surcharge + Monthly Capital Cost)
单件预期持有成本 = 预计清空所需月数 × (单件月仓储费 + 月超龄附加费 + 月资金占用成本)
```

- **Illustrative Model / 测算示例** (Slow-Moving SKU, USD):
  - Estimated Months to Clear = `8 months`
  - Monthly Storage = `$0.45`, Aged Surcharge = `$0.60`, Capital Cost = `$0.15` (Monthly total = `$1.20/unit`)
  - `Expected Unit Holding Cost = 8 × $1.20 = $9.60/unit`
- **Decision Rule / 判断标准**：If expected net liquidation salvage is `$6.00/unit` (`$9.60 ≥ $6.00`), holding the inventory loses more cash every month than clearing or disposing of it today.

---

### 11. Launch Ad Borrowing Credit Limit / 新品推广借款授信上限

```text
Launch Ad Borrowing Limit = Expected Mature Monthly Net Profit × Allowed Payback Months
推广借款授信上限 = 成熟期预期月净利润 × 允许回本回收月数
```

- **Illustrative Model / 测算示例** (USD):
  - Expected Mature Monthly Net Profit = `$2,500`, Allowed Payback Months = `4`
  - `Launch Ad Borrowing Limit = $2,500 × 4 = $10,000`
- **Accounting Discipline / 记账纪律**：Treat launch net ad loss as a capped loan tracked in [`templates/unit-economics-and-ad-loan-ledger.csv`](../templates/unit-economics-and-ad-loan-ledger.csv). Do not distribute dividends until mature monthly cash flow repays the balance to zero; if milestones fail by the review deadline, write off the balance honestly instead of rolling it into endless hope.

---

### 12. Statutory Export VAT Rebate (China Export Reference) / 合规出口退税额（通用档位公式）

```text
Statutory Export VAT Rebate = Tax-Inclusive Purchase Total ÷ (1 + VAT Rate) × Export Rebate Rate
法定出口退税额 = 含税采购总额 ÷ (1 + 增值税率) × 出口退税率
```

- **Illustrative Model / 测算示例** (CNY):
  - Tax-Inclusive Purchase Total = `¥3,000,000`, VAT Rate = `13%`
  - At `13%` export rebate rate: `¥3,000,000 ÷ 1.13 × 0.13 = ¥345,132.74` (approx `¥34.51 万`)
  - At `9%` export rebate rate: `¥3,000,000 ÷ 1.13 × 0.09 = ¥238,938.05` (approx `¥23.89 万`)
- **Scope Note / 合规提示**：Exact rebate rates depend on product HS code and current customs/tax regulations; always confirm with a qualified customs broker or tax accountant.

---

## Companion Tools / 配套工具

- **Run Part 1 formulas locally**: `python3 scripts/clear_math_calc.py --help`
- **Plug Part 2 formulas into a spreadsheet**: [`templates/unit-economics-and-ad-loan-ledger.csv`](../templates/unit-economics-and-ad-loan-ledger.csv)
- **Full System Playbooks**: *No Repeat, No Profit.* (English KDP) · 《复购为王》 & 《盈利为本》 (Chinese)
