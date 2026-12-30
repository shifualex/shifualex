---
name: ecommerce-weekly-monthly-report
description: >
  Standalone ecommerce weekly and monthly business reporting skill using local
  CSV or Excel exports. Enforces Principle Zero (date, granularity, and currency
  verification) before generating Weekly Full + Executive reports and Monthly
  slide/summary outlines aligned to Annual Goal -> Monthly Plan -> Weekly Execution -> Daily Check.
---

# Ecommerce Weekly & Monthly Report / 跨平台电商周报与月报生成规范

## Purpose

Turn local marketplace sales exports, ad summaries, return logs, and brief team notes into structured weekly and monthly operating reports without requiring proprietary ERP connectors or live API credentials.

- **Offline & tool-agnostic**: Works purely from user-supplied CSV/Excel files and plain-text notes.
- **No fabricated figures**: If a channel, ad report, or return log is missing, mark it `Not Provided` and state the exact coverage gap in the report footer.

---

## Principle Zero: Data Date, Granularity & Currency Check (Mandatory)

**Never calculate a single metric before verifying the input file's time window, granularity, and currency. A wrong time window invalidates every conclusion.**

### 5-Step Pre-Flight Verification
1. **Inspect filename**: Check the exported date span (e.g., `sales_2026-03-01_to_2026-04-30.csv`).
2. **Inspect headers**: Confirm column structure, whether a `Date` column exists, and what any "Selected Period" vs. "Comparison Period" columns represent.
3. **Inspect first & last data rows**: Verify the actual earliest and latest timestamps present in the rows (do not trust the filename alone).
4. **Inspect currency & FX**: Confirm whether all monetary columns share one currency or mix symbols (`$`, `€`, `£`, `¥`, `CA$`, etc.). Never add mixed currencies raw; convert using one explicit, dated FX rate table and record it in the footer.
5. **Confirm scope & log it**: State the verified date range, comparison baseline, row granularity, and FX assumptions explicitly in the report header/footer (ask the user if ambiguous).

### Common Data Traps to Guard Against

| Trap | Failure Mode | Required Safeguard |
| :--- | :--- | :--- |
| **2-Month Window Treated as 1 Month** | Exporting a 60-day file and reading the aggregate "Current Period" column as a single calendar month. | Always inspect min/max dates and filter strictly to the target period before summing. |
| **Daily vs. Aggregate / Rolling Mismatch** | Mixing a daily-row export with a store-level aggregate file, or summing daily rolling-7-day snapshots into a weekly total (inflating spend/sales severalfold). | Prefer **daily-granularity rows** as the source of truth; use aggregate exports only for SKU/store metadata mapping. Never sum rolling snapshots. |
| **Wrong MoM / WoW Baseline** | Treating a "Prior Period" column as last calendar month when it actually covers the prior 60 days or an overlapping window. | Confirm whether the comparison column is prior calendar week/month, prior equal-length period, or YoY, and label the exact dates. |
| **Mixed Currencies Summed Directly** | Adding USD, EUR, GBP, JPY, or CNY revenue together, or comparing a local-currency target against USD actuals. | Convert every monetary column into one reporting currency using an explicit FX table before computing totals or target attainment. |

### Hard Rules
- Check date range, granularity, and currency **before** any analysis.
- When uncertain, ask the user instead of guessing.
- Daily-granularity data takes precedence over pre-aggregated summaries.
- Write the verification summary (date span, missing days, FX rates) into the **Data Notes** block of every report.

---

## Target Alignment Chain

Keep weekly and monthly cadences cleanly separated so each report stays focused:

```text
Annual Goal  -->  Monthly Plan  -->  Weekly Execution  -->  Daily Check
```

- **Daily Check**: Fast anomaly triage (stockouts, Buy Box drops, runaway ad spend).
- **Weekly Report**: 7-day closed-window execution (`Sat–Fri` or `Mon–Sun`, ending `<= T-2` to avoid reporting lag). References the Monthly Plan internally to prioritize workstreams, but **does not repeat heavy MTD/annual attainment tables** every week.
- **Monthly Report**: Full calendar-month closeout with **Actual vs. Target** attainment, advertising efficiency, monthly routine audits (returns, pricing/deals, aging inventory, VOC), and next-month targets.

---

## Required & Optional Inputs

| Input | Format | Required For |
| :--- | :--- | :--- |
| **Sales Export** (daily preferred) | CSV / Excel (`date, platform, store, sku/asin, units, revenue, currency`) | Weekly & Monthly |
| **Team / Meeting Notes** | Plain text / Markdown bullets | Weekly & Monthly |
| **Ad Summary Export** | CSV / Excel (`date, campaign/store, impressions, clicks, spend, ad_sales, ad_orders`) | Monthly (optional for Weekly) |
| **Return & Aging Inventory Logs** | CSV / Excel | Monthly (optional for Weekly) |
| **Annual / Monthly Target Table** | CSV / Markdown (`channel, target_revenue, target_tacos, key_milestones`) | Monthly (background reference for Weekly) |

---

## Step 1: Normalize Facts & Enforce De-Duplication

Before drafting prose, compress raw meeting notes into atomic **Fact Cards**: `Topic | Status | Quantified Outcome | Next Step`.

- **One fact, one home**: Each initiative appears by name in **one primary section only** (do not repeat the same SKU issue in Summary, Progress, Blockers, and Next Week).
- **Result over process**: Lead with measurable outcomes (`Paused 3 campaigns > 35% ACoS, saving $180/wk`), not activity filler (`Continued optimizing ads`).
- **Compress routine ops**: Recurring chores (daily customer support, routine shipments) get one concise line unless there is a measurable spike or incident.
- **3-State Outcome Tags**: `✅ Done` | `🔄 Partial` | `❌ Dropped / Stopped`.
- **5-Category Issue Taxonomy**: Tag every blocker with exactly one root-cause class: `Resource` | `Coordination` | `Execution` | `Expectation` | `Incident`.
- **SMART Action Standard**: Every next-period item follows `[Priority] | [Workstream] | [Action + Target Metric] | [Owner] | [Deadline]`.

---

## Output 1: Weekly Full Report (6 Sections)

Save as `weekly-report-{YYYY-WXX}-full.md`:

```markdown
# Weekly Ecommerce Business Report ({Start Date} – {End Date})

> **TL;DR**: {1–2 sentences covering overall revenue/trend + top operational takeaway.}
> **Data Notes**: Period `{Start}..{End}` vs. `{Prev Start}..{Prev End}` | Granularity: Daily CSV | Currency: USD (FX: EUR=1.08, GBP=1.27, JPY=1/150) | Missing Data: {None / list gaps}

## 1. Sales & Channel Performance
- **Platform Summary Table**: `Platform | Units | Revenue | WoW % | Key Signal (1 line)`
- **Baseline & Trend Context**: Separate seasonal/market demand shifts (historical weekly avg, rank/price snapshots if supplied) from internal execution drivers.
- **Top 10 SKU Performance Table**: `Product Name (SKU/ASIN) | Channel/Store | Units | Revenue | WoW % | Trend Note` (do not add a duplicate store-level table if already shown in this column).

## 2. Key Execution Progress
- 4–6 bullets, `<= 1` line each, bold workstream prefix (`Ads`, `Channels`, `Content/Creators`, `Supply Chain`, `Compliance/Finance`) followed by quantified results and status tag (`✅/🔄/❌`).

## 3. Competitor & Market Signals
- 2–4 concise bullets covering competitor price moves, Buy Box / hijacker alerts, return/quality signals, or category rank shifts.

## 4. Next Week Plan
- **Core Objectives** (3–4 outcome-oriented numbered goals)
- **Prioritized Action List** (grouped `P0 / P1 / P2` bullets in SMART format; no redundant table duplicating the list).

## 5. Blockers, Support Needed & Improvements
- **Current Blockers**: Fact-based, separating external/market factors from internal execution gaps; tag each with 1 of the 5 issue categories.
- **Support / Escalations Needed**: State exactly *what* is needed, *from whom*, and *by when*.
- **Corrections & Process Fixes**: Concrete corrective action already taken or scheduled.

## 6. Strategic Takeaways
- 2–3 forward-looking, data-backed observations.
```

---

## Output 2: Weekly Concise Executive Version

Save as `weekly-report-{YYYY-WXX}-exec.md` (1-screen scannable digest; never a copy-paste of the full version):

```markdown
# Weekly Executive Summary ({YYYY-WXX}: {Start Date} – {End Date})

> {1-sentence headline result + primary focus.}

## Core Numbers
| Platform | Revenue | WoW | Key Signal |
| :--- | ---: | ---: | :--- |

## Key Outcomes (5–8 one-line bullets)
- ...

## Top Risks (2–3 max)
- 🔴 **High**: {1–2 sentences + owner}
- 🟡 **Watch**: {1–2 sentences + owner}

## Next Week Priorities (4–5 max, P0 first)
- ...
```

---

## Output 3: Monthly Slide / Summary Outline

Aligned to `Annual Goal -> Monthly Plan -> Weekly Execution -> Daily Check`. Render either as a structured Markdown report (`monthly-report-{YYYY-MM}.md`) or a 16:9 HTML slide deck (pair with [`skills/report-design-director/SKILL.md`](../report-design-director/SKILL.md), template `presentation`).

### Required 6-Module Flow

| Module | Slides / Sections | Mandatory Contents & Rules |
| :--- | :--- | :--- |
| **01. Executive KPIs & Trend** | Cover, KPI Grid, Daily Trend | 4 KPI cards (`Monthly Revenue`, `Target Attainment %`, `MoM %`, `YTD Progress`) — **every KPI card must show Actual vs. Target**. Daily revenue line chart with daily-average reference line. |
| **02. Channel & Product Mix** | Channel Comparison, Weekly Bars, Variance Waterfall | Platform/channel comparison table + bar chart; weekly trend bars; revenue variance waterfall decomposing top positive and negative SKU drivers. Totals must reconcile to zero discrepancy. |
| **03. Advertising Efficiency** | Ad Funnel & Channel Table | Aggregated from daily ad exports (`Impressions`, `Clicks`, `Spend`, `Ad Sales`, `CTR`, `CPC`, `ACoS`, `TACoS`, `CVR`) benchmarked against target TACoS/ACoS. Disclose exact days covered (`X / N days`). |
| **04. Monthly Routine Audits & SKU Deep Dive** | SKU Deep Dive + 4 Mandatory Routine Checks | 1) **Deep Dive** on the largest positive mover or steepest decliner; 2) **Return-Rate Audit** (return rate -> rank -> sales causality; kept separate from review sentiment); 3) **Pricing & Promo/Deal Review** (CVR vs. category median price + Deal/Coupon ROI); 4) **Aging / Overstock Inventory** clearance status; 5) **VOC Summary** (top review/return themes). |
| **05. Goal & Workstream Execution** | Strategic Goals + W1–W4 Workstream Grid | Track annual/monthly strategic goals with lifecycle stage (`Planned -> Active -> Done -> Dropped`), 3-state outcome tags (`✅/🔄/❌`), and 5-category root-cause tags for misses. |
| **06. Next-Month Plan** | Next-Month Revenue Targets + SMART Milestones | Channel/SKU sales targets in unified reporting currency; prioritized `P0–P3` SMART milestone table mapped to weekly execution checkpoints (`W1–W4`). |

---

## Final Verification Checklist
- [ ] Principle Zero completed and documented in **Data Notes** (verified dates, granularity, currency/FX, missing-file disclosures).
- [ ] All subtotals reconcile cleanly to grand totals with zero arithmetic drift.
- [ ] Zero duplicate mentions of the same initiative across Weekly sections.
- [ ] Every Monthly KPI card includes an explicit Target/Expected baseline (or is moved out of the KPI strip if no target exists).
- [ ] Every Next-Period item has a clear priority (`P0–P3`), measurable target, owner, and deadline.
