# Operational Evolution & Retired Patterns (Quick-Reference Card) / 运营演进与淘汰范式速查卡

> **Scope / 定位**：A concise reference card tracking 5 real operational approaches retired from production workflows and the leaner, auditable patterns that replaced them — no dead code, only what failed and what runs now.
>
> **Paired Tools / 配套工具**：[`06-dual-speed-bid-control.md`](06-dual-speed-bid-control.md) · [`../skills/ecommerce-weekly-monthly-report/SKILL.md`](../skills/ecommerce-weekly-monthly-report/SKILL.md) · [`../skills/weak-model-router/SKILL.md`](../skills/weak-model-router/SKILL.md) · [`../skills/amazon-listing-planner/SKILL.md`](../skills/amazon-listing-planner/SKILL.md)

---

## 1. Evolution Matrix (`Old Approach -> Why Retired -> Current Pattern`) / 演进对照表

| # | Area / 领域 | Old Approach (Retired) / 旧做法（已淘汰） | Why Retired / 淘汰原因 | Current Pattern / 当前范式 | Repo Reference / 仓库对应文件 |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | **Ads Optimization / 广告优化** | Fragmented single-purpose bid, noise-cleanup, and reporting scripts | High conflict risk across scripts, oscillating bids (whipsaw), and hard to audit | **Unified Dual-Speed Controller**: slow weekly targets & `acos_cap` + fast bounded steps + `TACoS` damping + rollback cooldown | [`06-dual-speed-bid-control.md`](06-dual-speed-bid-control.md) · [`../skills/amazon-ads-report-analysis/SKILL.md`](../skills/amazon-ads-report-analysis/SKILL.md) |
| **2** | **Daily Reporting / 日报汇报** | Heavy narrative daily summary reports written every day | High maintenance overhead and noisy short-term swings (48h data delay & 7-day attribution window) | **Automated `T-2` Anomaly Checks** + **Weekly Full / Concise Executive Report** | [`../skills/ecommerce-weekly-monthly-report/SKILL.md`](../skills/ecommerce-weekly-monthly-report/SKILL.md) · [`../skills/clear-math-weekly-review/SKILL.md`](../skills/clear-math-weekly-review/SKILL.md) |
| **3** | **Data Collection / 数据采集** | Full-page heavy browser scraping for everything | Fragile DOM selectors, slow throughput, and frequent rate-limiting | **Lightweight API / structured exports first**; reserve browser scraping strictly for deep reviews & Q&A | [`../skills/voc-pain-point-miner/SKILL.md`](../skills/voc-pain-point-miner/SKILL.md) · [`../scripts/ad_search_term_triage.py`](../scripts/ad_search_term_triage.py) |
| **4** | **AI Collaboration / AI 分层协作** | Sending every mechanical task to the most expensive model | Slow turnaround, unnecessary token spend, and inconsistent formatting | **Weak-Model Router**: fast/low-cost models for extraction, cleaning & formatting; strong models strictly for judgment, strategy & final approval | [`../skills/weak-model-router/SKILL.md`](../skills/weak-model-router/SKILL.md) |
| **5** | **Listing Optimization / Listing 优化** | Ad-hoc copywriting directly from gut feel | Unstructured, misses real buyer pain points, margin math, and compliance traps | **Fixed 4-Stage Pipeline**: VOC pain-point mining -> Unit economics check -> Structured 11-item Listing plan -> Conversion audit | [`../skills/voc-pain-point-miner/SKILL.md`](../skills/voc-pain-point-miner/SKILL.md) · [`../templates/unit-economics-and-ad-loan-ledger.csv`](../templates/unit-economics-and-ad-loan-ledger.csv) · [`../skills/amazon-listing-planner/SKILL.md`](../skills/amazon-listing-planner/SKILL.md) · [`../skills/listing-conversion-audit/SKILL.md`](../skills/listing-conversion-audit/SKILL.md) |

---

## 2. One-Line Lesson per Evolution / 每条演进的一句话复盘

1. **Ads Optimization**: One entity gets one decision surface — separate weekly strategy from bounded stepping, and lock after rollback so rules never fight each other. *(See [`06-dual-speed-bid-control.md`](06-dual-speed-bid-control.md))*
2. **Daily Reporting**: Match review cadence to attribution reality — alert on `T-2` anomalies daily, and reserve narrative decisions for 7-day+ weekly rollups. *(See [`../skills/ecommerce-weekly-monthly-report/SKILL.md`](../skills/ecommerce-weekly-monthly-report/SKILL.md))*
3. **Data Collection**: Use the lightest transport that carries the required fields — spend browser-automation complexity only on unstructured reviews and Q&A that APIs omit. *(See [`../skills/voc-pain-point-miner/SKILL.md`](../skills/voc-pain-point-miner/SKILL.md))*
4. **AI Collaboration**: Split mechanical throughput from judgment — cheap models extract and format into strict schemas while strong models review exceptions and approve actions. *(See [`../skills/weak-model-router/SKILL.md`](../skills/weak-model-router/SKILL.md))*
5. **Listing Optimization**: Lock the sequence before writing a single headline — buyer pain points, landed margin, and compliance rules constrain copy before conversion audits validate it. *(See [`../skills/amazon-listing-planner/SKILL.md`](../skills/amazon-listing-planner/SKILL.md) · [`../skills/compliance-check/SKILL.md`](../skills/compliance-check/SKILL.md))*
