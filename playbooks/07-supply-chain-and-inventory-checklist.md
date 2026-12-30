# Supply Chain & Inventory Quick-Reference Checklist / 供应链与库存周转速查清单

> **Scope / 定位**：A 1-page operational checklist for small-batch product launches, lead-time modeling, reorder points, stockout vs. overstock alerts, and pre-shipment supplier QA. Plug your own SKU velocity and freight quotes into every formula.
>
> **Paired Tools / 配套工具**：[`02-hidden-profit-leaks-checklist.md`](02-hidden-profit-leaks-checklist.md) · [`../templates/unit-economics-and-ad-loan-ledger.csv`](../templates/unit-economics-and-ad-loan-ledger.csv)

---

## 1. Small-Batch Test Run (`200–500` Units) / 小批量试单规则

Validate real conversion rate, defect rate, and return reasons before committing full production capital:

- [ ] **Cap initial PO at `200–500` units** (or `45–60` days of conservative projected sales, whichever is smaller).
- [ ] **Negotiate raw-material MOQ, not finished-SKU MOQ**: Lock supplier MOQ on shared components/materials while producing smaller color/size/version batches.
- [ ] **Split first-mile transport on launches**: Send `15%–25%` by fast air/express to start listing velocity & reviews early, and `75%–85%` by ocean/standard freight to protect unit margin.
- [ ] **Set a Reorder Gate before Batch 2**: Do not wire Deposit #2 until Batch 1 confirms live CVR, defect/return rate (`< 3%–5%`), and real landed unit margin.

---

## 2. Lead Time Breakdown / 完整交期拆解表

Never estimate replenishment using factory production days alone — sum **every link** from PO confirmation to sellable warehouse inventory:

```text
Total Lead Time (LT) = Production + QC & Rework + First-Mile Transit + Customs & Port + Warehouse Receiving + Buffer
```

| Stage / 环节 | Typical Range / 参考区间 | What to Verify / 核对要点 |
| :--- | :---: | :--- |
| **1. Production / 生产周期** | `15–35 days` | Raw-material lead time, peak factory calendar, statutory holidays |
| **2. Pre-Shipment QC & Rework / 质检与返工** | `3–7 days` | Inspection scheduling + rework buffer if defects exceed AQL |
| **3. First-Mile Transit / 头程运输** | Air `7–12d` / Fast Sea `18–25d` / Slow Sea `30–45d` | Port-to-port sailing + vessel cutoff schedule |
| **4. Customs & Port Clearance / 清关提柜** | `3–10 days` | HS code readiness, compliance certs, port congestion |
| **5. Warehouse Check-In / 仓库上架** | `5–14 days` | Fulfillment-center appointment wait + receiving queue (longer in Q4) |
| **6. Disruption Buffer / 异常缓冲** | `7–14 days` | Weather, customs exam, carrier rollover, peak-season surges |

---

## 3. Safety Stock & Reorder Point (ROP) Formulas / 安全库存与补货点公式

Use trailing **30-day adjusted daily velocity** (excluding stockout days and one-off flash-sale spikes):

```text
Safety Stock Days (SS)   = Peak Velocity Buffer + Lead-Time Variance Buffer  (typical: 14–30 days)
Reorder Point (ROP)      = Daily Sales Velocity × (Total Lead Time Days + Safety Stock Days)
Net Inventory Position   = Sellable On-Hand + Reserved/Transferring + Confirmed In-Transit
Suggested Reorder Qty    = (Daily Sales Velocity × Target Stock Cover Days) − Net Inventory Position
```

- **Worked Illustrative Example / 测算示例** *(Illustrative Model — plug in your own numbers)*:
  - Daily velocity = `15 units/day` | Total Lead Time (`LT`) = `45 days` | Safety Stock (`SS`) = `20 days`
  - **ROP** = `15 × (45 + 20)` = **`975 units`** -> Trigger next PO as soon as `Net Inventory Position <= 975 units`.
  - If current Net Inventory Position = `950` and Target Cover = `90 days` (`1,350` units) -> **Suggested Reorder Qty** = `1,350 − 950` = **`400 units`** (round up to master-carton multiple).

---

## 4. Stockout vs. Overstock Warning Thresholds / 断货与滞销预警阈值

Track **Days of Cover (`DOC = Net Inventory Position ÷ Daily Sales Velocity`)** weekly for every active SKU:

| Status / 状态 | Days of Cover (`DOC`) | Risk Type / 风险类型 | Immediate Action / 立即动作 |
| :---: | :--- | :--- | :--- |
| 🔴 **Critical Low** | `DOC < LT` | **Imminent Stockout** (rank collapse) | Expedite air bridge batch, trim non-core ad spend, gently raise price `5%–10%` to stretch stock |
| 🟡 **Reorder Trigger** | `LT <= DOC <= LT + SS` | **At Reorder Point** | Issue PO immediately; confirm raw materials and vessel cutoff |
| 🟢 **Healthy Band** | `LT + SS < DOC <= 90d` | **Optimal Cash & Rank** | Maintain normal ad velocity and replenishment cadence |
| 🟡 **Slow-Moving Watch** | `91d < DOC <= 150d` | **Cash Tie-Up / Low Turn** | Freeze reorders, audit listing CVR & pricing, run targeted coupon/promo test |
| 🔴 **Overstock / Aged** | `DOC > 150–180d` | **Aged-Inventory Surcharge** | Pause unprofitable ads, run Expected Holding Cost stop-loss, bundle or liquidate before aged-storage fee tier hits |

---

## 5. Supplier & Pre-Shipment QA Checklist / 供应商与出货前品控清单

Complete before releasing final balance payment (standard split: **`30%` deposit / `70%` only after passing pre-shipment QC**):

### Commercial & Production Controls
- [ ] **Signed Golden Sample**: Sealed physical reference sample held by both buyer and factory; all mass-production tolerances measured against it.
- [ ] **Written Spec Sheet & Defect Clause**: Explicit materials, dimensions, weight, color tolerance, packaging specs, and rework responsibility in the PO.
- [ ] **Payment & IP Protection**: Clear milestone payment terms, mold/tooling ownership clause, and non-disclosure / non-resale terms where custom tooling exists.

### Pre-Shipment Inspection (AQL Standard)
- [ ] **Random Sampling**: Inspect finished, packed goods (`>= 80%` packed in export cartons) using AQL (`0%` Critical / `1.5%–2.5%` Major / `4.0%` Minor defects).
- [ ] **Functional & Stress Check**: Test moving parts, load/seal/electrical function, and accessory completeness against the listing's "What's in the Box" claim.
- [ ] **Drop & Packaging Test**: Verify inner polybag suffocation warnings (where required), foam/insert protection, and ISTA-style carton drop resistance.
- [ ] **Barcode & Label Scan Test**: Physically scan FNSKU / UPC / EAN barcodes with a scanner (not just visual check); verify country-of-origin (`Made in ...`) and mandatory market safety marks.
- [ ] **Master Carton Specs**: Verify carton dimensions (`<=` fulfillment-center max length/girth), gross weight (`<= 50 lb / 22.7 kg` unless team-lift labeled), and clear shipping marks on at least two opposite faces.
