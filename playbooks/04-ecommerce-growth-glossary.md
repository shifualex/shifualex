# Ecommerce Growth & Traffic Glossary / 跨境增长与流量核心术语中英速查表

> **Scope Note / 说明**：A clean bilingual reference of core ecommerce growth, advertising, conversion, and retention metrics used across this repository. For deeper case studies and full operating frameworks, see companion books *No Repeat, No Profit.* (English) and 《复购为王》 / 《盈利为本》 (Chinese).

---

## 1. Traffic, Advertising & Unit-Economics Metrics / 流量、广告与单品经济指标

| Term | Full Name / 中文全称 | Formula / Core Definition | Practical Operator Rule / 实战口径 |
| :--- | :--- | :--- | :--- |
| **AOV** | Average Order Value / 客单价 | `Total Gross Revenue ÷ Total Orders` | Raising AOV via bundles or tiered packs expands dollar margin per order and directly raises Max Allowable CPC. |
| **LTV** | Customer Lifetime Value / 客户生命周期价值 | `First-Order Gross Margin + Cumulative Repeat-Order Gross Margin (e.g., 12M)` | Always calculate on a **gross-margin basis** over a fixed window; the brand with higher LTV can sustain higher acquisition costs profitably. |
| **CPM** | Cost Per Mille / 千次曝光成本 | `Ad Spend ÷ Impressions × 1,000` | Standard reach-cost benchmark for short-form video feeds, display placements, and creator-whitelisted ads. |
| **CPC** | Cost Per Click / 单次点击成本 | `Ad Spend ÷ Clicks` | Anchor bids against `Max Allowable CPC = Price × Target ACoS × CVR`; never bid blind. |
| **CPA** | Cost Per Acquisition / 单次获客成本 | `Total Promotion Spend ÷ New Customers Acquired` | Include creator commissions and direct promo discounts inside Total Promotion Spend for true cross-channel comparison. |
| **CTR** | Click-Through Rate / 点击率 | `Clicks ÷ Impressions × 100%` | Lever `a` of the Ranking Flywheel; driven by main image clarity, price anchor, review stars, and title hook. |
| **CVR** | Conversion Rate / 页面转化率 | `Orders (or Units) ÷ Sessions (or Clicks) × 100%` | Lever `b` of the Ranking Flywheel; fix offer, visual proof, and buyer-question coverage before scaling ad spend. |
| **ACoS** | Advertising Cost of Sales / 广告销售比 | `Ad Spend ÷ Ad-Attributed Sales × 100%` | Useful for keyword-level pruning, but incomplete on its own because it ignores organic rank lift. |
| **TACoS** | Total Advertising Cost of Sales / 总广告销售比 | `Ad Spend ÷ Total SKU or Store Sales × 100%` | Primary check proving whether paid ads are building organic rank and repeat sales. Compare directly against Pre-Ad Gross Margin. |

---

## 2. Search, AI Discovery & Conversion Terms / 搜索、AI 导购与转化术语

| Term | Full Name / 中文全称 | Practical Operator Rule / 实战口径 |
| :--- | :--- | :--- |
| **SQP** | Search Query Performance / 搜索词表现报表 | Official Amazon Brand Analytics report comparing your brand's impression, click, cart-add, and purchase share against category averages per exact query. Use SQP for market-share diagnostics and ad reports for bid control (their attribution scopes differ). |
| **GEO** | Generative Engine Optimization / 生成式引擎优化 | Structuring clear product attributes, explicit use cases, verifiable specifications, and authentic review themes so AI shopping assistants (such as Amazon Rufus and ChatGPT Shopping) accurately recommend your product. |
| **VOC** | Voice of Customer / 客户之声 | Structured pain-point and praise mining across **three sources**: marketplace reviews, return-reason logs, and unfiltered buyer communities (e.g., Reddit, YouTube comments). Guides micro-innovation and conversion copy. |
| **MAP** | Minimum Advertised Price / 最低指导零售价 | Cross-channel price floor maintained across Amazon, TikTok Shop, DTC stores, and wholesale partners to prevent off-platform undercutting from stripping your Featured Offer (Buy Box). |
| **UGC** | User-Generated Content / 用户共创内容 | Authentic unboxing photos, real-world usage clips, and reviews created by actual buyers; strengthens conversion trust on product pages and social feeds. |
| **Buy Box** | Featured Offer / 购物车 | The default "Add to Cart / Buy Now" box on a marketplace product page. Losing the Buy Box halts Sponsored Products eligibility and drops sales velocity immediately. |
| **BSR** | Best Sellers Rank / 类目畅销榜排名 | Category-level sales velocity indicator. Helpful for macro velocity tracking, while keyword-level **organic rank** matters more for daily margin. |

---

## 3. Retention, Cashflow & Operating Concepts / 留存、现金流与经营概念

| Term | Full Name / 中文全称 | Practical Operator Rule / 实战口径 |
| :--- | :--- | :--- |
| **Repeat Wedge** | Engineered Reason to Return / 复购钩子 | A physical compatibility hook (refills, wear-parts, modular accessories) designed into the hero SKU before production so buyers naturally return without full cold-traffic acquisition costs. |
| **Owned Audience** | Direct Permission-Based List / 自有客户池 | Email, SMS, or community subscribers who opted in via compliant warranty registration, setup guides, or DTC purchases; enables lower-cost launches and repeat sales. |
| **Borrow-and-Repay Ledger** | Launch Investment Payback Ledger / 流量“借—还”台账 | Tracks early launch ad losses as a capped, time-bound investment that must be repaid from mature monthly positive cashflow before distributing profits. |
| **CCC** | Cash Conversion Cycle / 现金转换周期 | `DIO (Inventory Days) + DSO (Payout Days) − DPO (Supplier Credit Days)`. Shorter CCC keeps more operating cash inside your own account. |
| **7-Day Attribution Window** | 7 天归因窗口 | Standard attribution window for Amazon Seller Central Sponsored Products (distinct from ~48h reporting lag and Vendor 14-day attribution). Wait for a full 7-day window before cutting a search term. |
| **BRB** | Brand Referral Bonus / 亚马逊品牌引流奖励计划 | Official Amazon program for Brand Registered sellers returning an average ~10% referral-fee credit on qualifying external traffic orders (14-day attribution window; check current Seller Central program terms). |

---

## Quick Verification / 快速配套使用

- Verify all 5 advertising formulas and 7 profit-floor formulas in [`01-clear-math-formulas.md`](01-clear-math-formulas.md).
- Run local search-term triage with [`../scripts/ad_search_term_triage.py`](../scripts/ad_search_term_triage.py).
