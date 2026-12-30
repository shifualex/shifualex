# 2025 US Amazon Promo & Ad Fee Quick Reference / 2025 美国站促销与站外推广费率速查

> **Scope / 口径说明**：Verified 2025 US marketplace fee rules for unit-economics stress testing. Rates vary by event, category, and program updates — confirm live terms in Seller Central before scheduling promotions.
>
> **Paired Templates / 配套模板**：[`../templates/worst-case-unit-economics-illustrative.csv`](../templates/worst-case-unit-economics-illustrative.csv) · [`../templates/unit-economics-and-ad-loan-ledger.csv`](../templates/unit-economics-and-ad-loan-ledger.csv) · [`01-clear-math-formulas.md`](01-clear-math-formulas.md)

---

## 1. On-Platform Promotion Fees (US, 2025) / 站内促销费率

| Promo Type / 促销类型 | Fee Structure / 收费结构 | Cap / 封顶 | Effective / Notes / 生效与核算要点 |
| :--- | :--- | :--- | :--- |
| **Coupon / 优惠券** | `$5.00` flat per coupon + `2.5%` of redeemed sales | Variable fee capped at `$2,000` (Nov 2025 US update) | Effective **2025-06-02**. Break-even inflection vs. old `$0.60/unit` fee sits around **`~$22–$25` retail price** (lower-priced SKUs generally pay less than before; higher-priced SKUs pay more per redemption). |
| **Lightning Deal (LD) — Non-Peak / 非旺季秒杀** | `$70/day` + `1%` of deal sales | Variable fee capped at `$2,000` | Replaces legacy flat non-peak fee; model both fixed daily fee and `1%` sales fee into promo margin. |
| **Best Deal (BD) — Non-Peak / 非旺季大促** | `$70/day` + `1%` of deal sales | Variable fee capped at `$2,000` | Multi-day duration multiplies the `$70/day` fixed charge regardless of velocity. |
| **Lightning / Best Deal — Peak Events / 旺季大促** | Higher fixed event fee: **`~$500` LD / `~$1,000` BD** | Varies by event rules | Applies to Prime Day, Prime Big Deal Days, Black Friday / Cyber Monday; verify exact event rate card in Seller Central before submission. |
| **Prime Exclusive Discount (PED) / Prime 专享折扣** | **`$100/event`** (up from `$50`) | Per event | Charged per Prime-event submission; check margin floor alongside required minimum discount depth. |

---

## 2. Review Seeding & Creator / Affiliate Programs / 评价冷启动与达人联盟费率

| Program / 项目 | Paid By / 付费方 | Fee / Commission Structure / 费用与佣金结构 | Key Accounting Distinction / 核算边界 |
| :--- | :--- | :--- | :--- |
| **Amazon Vine** *(per parent ASIN)* | Seller / 品牌方 | `1–2` units: **`$0`**<br>`3–10` units: **`$75`**<br>`11–30` units: **`$200`** | Enrollment fee only — add **product COGS + standard FBA fulfillment & referral fees** per claimed unit into launch budget. |
| **Creator Connections / 达人对接** | Seller / 品牌方 | Min **`10%`** brand commission (typical **`10%–30%+`**); min **`$5,000`** campaign budget cap | Paid out of brand margin on qualifying attributed sales. **Distinct from BRB** — do not confuse creator payout with Amazon's referral rebate. |
| **Brand Referral Bonus (BRB) / 品牌引流奖励** | Rebate from Amazon / 平台返还 | **`~10%`** average referral-fee credit on qualifying external-traffic orders | Applies to Brand Registered sellers using Amazon Attribution links (14-day attribution window); offsets referral fee rather than paying creators directly. |
| **Amazon Associates / 亚马逊联盟基础佣金** | Amazon / 平台出资 | Category base rate (`1.0%–10.0%`, see table below) | Paid by Amazon out of its referral fee; no extra seller charge beyond standard referral fee. |

---

## 3. Amazon Associates Base Commission Rates (US, Paid by Amazon) / 亚马逊联盟类目基础佣金参考

| Category / 类目 | Base Commission Rate / 基础佣金率 |
| :--- | :---: |
| **Luxury Beauty** / 高端美妆 | `10.0%` |
| **Kitchen / Automotive** / 厨房、汽配 | `4.5%` |
| **Apparel** *(incl. Shoes/Watches)* / 服饰 | `4.0%` |
| **Home / Tools / Outdoors** / 家居、工具、户外 | `3.0%` |
| **Grocery / Health & Personal Care** / 食品、个护健康 | `1.0%` |

---

## 4. Quick Pre-Promo Margin Check / 促销前快速核对

Before enabling any Coupon, Deal, PED, or Creator campaign, fold the exact fee line into your unit economics:

```text
Promo-Adjusted Net Margin = Full-Scope Profit Floor (%) − Promo Discount (%) − Promo/Creator Fee (%) − Ad TACoS (%)
```

- Check formulas: [`01-clear-math-formulas.md`](01-clear-math-formulas.md)
- Stress-test `$18 / $39 / $59.90` price tiers: [`../templates/worst-case-unit-economics-illustrative.csv`](../templates/worst-case-unit-economics-illustrative.csv)
