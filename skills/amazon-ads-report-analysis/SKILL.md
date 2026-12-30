---
name: amazon-ads-report-analysis
description: >
  Standalone Amazon advertising report analysis skill for Sponsored Products (SP),
  Sponsored Brands (SB), and Sponsored Display (SD) CSV/Excel exports. Normalizes
  report headers, computes ACoS, ROAS, CTR, CVR, and CPC, classifies keywords and
  search terms, proposes bounded bid/budget adjustments, and outputs a prioritized
  read-only optimization report.
---

# Amazon Ads Report Analysis / 亚马逊广告报告分析规范

## Purpose

Analyze local Amazon Ads CSV/Excel exports (SP, SB, SD) without requiring live API connectors, third-party SaaS credentials, or store tokens.

- **Read-only boundary**: Outputs prioritized recommendations and an approval table only. Never applies live bid, budget, or negative-keyword changes without human sign-off.
- **Data guardrails**: Account for ~48h reporting lag (avoid judging T-0/T-1 zeros), respect the 7-day SP attribution window (14-day for SB/SD), and never sum mixed currencies without an explicit dated FX table.

---

## Standalone Inputs

Ask the user for:
1. **Report file(s)** (CSV or Excel): Sponsored Products (SP), Sponsored Brands (SB), or Sponsored Display (SD) Search Term / Targeting / Campaign report.
2. **Operating targets**: `target_acos` (or `pre_ad_margin`), currency, date range covered, and optional `daily_budget` per campaign.

---

## Core Metric Formulas & Benchmarks

| Metric | Formula | Reference Benchmark | Notes |
| :--- | :--- | :--- | :--- |
| **ACoS** | `Spend ÷ Ad Sales × 100%` | `< Pre-Ad Margin` (or `< Target ACoS`) | Efficiency of ad-attributed sales only |
| **ROAS** | `Ad Sales ÷ Spend` | `> 3.0` (category-dependent) | Inverse of ACoS (`1 ÷ ACoS`) |
| **CTR** | `Clicks ÷ Impressions × 100%` | `> 0.3%` (SP search) | Measures relevance, main image, price, and rating |
| **CVR** | `Orders ÷ Clicks × 100%` | `> 10%` (category-dependent) | Measures listing conversion & search-intent match |
| **CPC** | `Spend ÷ Clicks` | `<= Price × Target ACoS × CVR` | Compare against Max Allowable CPC |
| **TACoS** *(if total sales supplied)* | `Spend ÷ Total Store/SKU Sales × 100%` | `< Pre-Ad Margin − Target Net Margin` | Tracks true P&L drag including organic halo |

---

## Report Type Field Mappings

### 1. Sponsored Products (SP)
- `Campaign Name`, `Ad Group Name`, `Targeting` (keyword or ASIN), `Match Type` (`Broad` / `Phrase` / `Exact`), `Customer Search Term`
- `Impressions`, `Clicks`, `Spend`, `7 Day Total Sales`, `7 Day Total Orders (#)`

### 2. Sponsored Brands (SB)
- Shared fields plus: `New-to-brand Orders`, `New-to-brand Sales`, `14 Day Total Sales`, `14 Day Total Orders (#)`, `Video Views` / `5 Second Views` (SB Video)

### 3. Sponsored Display (SD)
- Shared fields plus: `Targeting Expression`, `Viewable Impressions`, `View-Through Orders`, `14 Day Total Sales`, `Click-Through Rate for Views (vCTR)`

---

## Analysis Workflow

### Step 1: Preprocess & Normalize CSV/Excel

```python
import pandas as pd

# Load CSV or Excel export
df = pd.read_csv("report.csv")  # or pd.read_excel("report.xlsx")
df.columns = [c.strip() for c in df.columns]

# Normalize common Seller Central column variants across SP / SB / SD
column_mapping = {
    "Campaign Name": "campaign",
    "Ad Group Name": "ad_group",
    "Targeting": "targeting",
    "Match Type": "match_type",
    "Customer Search Term": "search_term",
    "Impressions": "impressions",
    "Clicks": "clicks",
    "Spend": "spend",
    "7 Day Total Sales": "sales",
    "14 Day Total Sales": "sales",
    "7 Day Total Orders (#)": "orders",
    "14 Day Total Orders (#)": "orders",
}
df = df.rename(columns={k: v for k, v in column_mapping.items() if k in df.columns})

# Strip currency symbols/commas and coerce numeric fields
for col in ["spend", "sales"]:
    df[col] = (
        df[col].astype(str).str.replace(r"[^0-9.\-]", "", regex=True)
        .replace("", "0").astype(float)
    )
for col in ["impressions", "clicks", "orders"]:
    df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)
```

### Step 2: Compute Core Metrics Safely

```python
import numpy as np

df["acos"] = np.where(df["sales"] > 0, (df["spend"] / df["sales"] * 100).round(2), np.nan)
df["roas"] = np.where(df["spend"] > 0, (df["sales"] / df["spend"]).round(2), 0.0)
df["ctr"]  = np.where(df["impressions"] > 0, (df["clicks"] / df["impressions"] * 100).round(2), 0.0)
df["cvr"]  = np.where(df["clicks"] > 0, (df["orders"] / df["clicks"] * 100).round(2), 0.0)
df["cpc"]  = np.where(df["clicks"] > 0, (df["spend"] / df["clicks"]).round(2), 0.0)
```

### Step 3: Classify Terms & Targets

Before flagging a 0-order term for stop-loss, verify the report covers at least a full attribution window (`>= 7` days for SP) and enough clicks to pass the stop-loss line (`kill_clicks = ceil((Price × Target ACoS × 2) ÷ CPC)`).

| Segment | Rule / Condition | Recommended Action |
| :--- | :--- | :--- |
| **Winners (Scale)** | `ACoS <= Target` AND `Orders >= 2` (or `Clicks >= 10`) | Isolate into Exact Match, raise bid in bounded steps (`+10%–20%`), protect budget |
| **Bleeders (Stop / Cut)** | `Orders == 0` AND `Clicks >= Kill-Click Line` (or `ACoS > Target × 1.5`) | Add Exact Negative (search term) or reduce bid / pause (target) |
| **High-CTR / Low-CVR** | `CTR >= 0.4%` AND `CVR < Category Baseline` | Hold bid increases; audit listing price, reviews, images, and search-intent fit |
| **High-Impr / Low-CTR** | High `Impressions` AND `CTR < 0.2%` | Audit main image, title relevance, price competitiveness, or placement multiplier |
| **Long-Tail Gems** | Low `Clicks` (`3–9`) AND high `CVR` (`Orders >= 1–2`) | Harvest into dedicated Exact Match test campaign |
| **Low-Sample (Observe)** | `Clicks < 10` AND `Orders == 0` (or window `< 7d`) | Keep observing; do not overreact to sparse noise |

---

## Bounded Bid & Budget Optimization Rules

### Bid Adjustment Formula (ACoS-Anchored)

```python
def suggest_bid_adjustment(row, target_acos_pct, min_clicks=10, bid_floor=0.10):
    clicks = row["clicks"]
    acos = row["acos"]
    cpc = row["cpc"]

    if clicks < min_clicks or pd.isna(acos) or acos == 0:
        return "OBSERVE (insufficient sample or 0 orders — apply kill-click rule)"

    ratio = target_acos_pct / acos
    if ratio > 1.3:
        new_bid = min(cpc * 1.20, cpc + 0.50)
        return f"RAISE -> {new_bid:.2f} (+20% cap)"
    elif ratio < 0.7:
        new_bid = max(cpc * 0.80, bid_floor)
        return f"LOWER -> {new_bid:.2f} (-20% cap)"
    return "HOLD (within target band)"
```

### Bid Lookup Table

| Current ACoS vs. Target | Action | Bounded Step |
| :--- | :--- | :---: |
| `< 50%` of target | Aggressive scale (if CVR solid & inventory healthy) | `+20% to +30%` |
| `50%–80%` of target | Moderate raise | `+10% to +15%` |
| `80%–120%` of target | Hold steady | `0%` |
| `120%–150%` of target | Moderate trim | `-10% to -20%` |
| `> 150%` of target | Steep trim or pause candidate | `-25% to -30%` / Pause |

### Budget Reallocation Formula

Allocate ~80% of budget to proven converting campaigns and 10%–20% to controlled keyword/placement testing:

```python
def suggest_budget_split(campaigns_df, total_budget):
    campaigns_df = campaigns_df.copy()
    campaigns_df["weight"] = campaigns_df["roas"].clip(lower=0) * campaigns_df["sales"].clip(lower=0)
    total_weight = campaigns_df["weight"].sum()
    if total_weight == 0:
        return campaigns_df
    campaigns_df["suggested_budget"] = (
        campaigns_df["weight"] / total_weight * total_budget
    ).round(2)
    return campaigns_df[["campaign", "spend", "roas", "sales", "suggested_budget"]]
```

---

## Diagnostic Troubleshooting Matrix

| Symptom | Likely Root Cause | Verification Check | Next Action |
| :--- | :--- | :--- | :--- |
| **ACoS spikes suddenly** | Rising CPC, promo end, lost Buy Box, or bad review | Compare period-over-period CPC and CVR separately | Trim bids on high-ACoS targets; fix listing/Buy Box if CVR fell |
| **Impressions collapse** | Out-of-budget early in day, bid below market floor, or OOS | Check campaign budget cap & active Buy Box status | Raise budget on profitable campaigns or test `+10%` bid step |
| **CTR drops** | Creative fatigue, price undercut by rivals, rating dip | Inspect SERP neighbors for price/coupon/star-rating gap | Refresh main image / SB creative or adjust price competitiveness |
| **CVR drops** | Listing issue, negative top review, stock/variant gap | Audit detail page, top reviews, and search-term relevance | Pause scaling ads; run `listing-conversion-audit` before raising bids |

---

## Prioritized Output Format

Always output a clean Markdown report with verified date range, currency, and a human sign-off action list:

```markdown
# Amazon Ads Report Analysis — [Date Range]

> **Scope**: Report Type (`SP/SB/SD`) | Window: `[Start]..[End]` | Currency: `[USD/EUR/...]` | Target ACoS: `[X%]`

## 1. Overall Performance Summary
| Metric | Current | Prior Period (if provided) | Status |
| :--- | ---: | ---: | :---: |
| Total Spend | $X,XXX | +X% | — |
| Total Ad Sales | $X,XXX | +X% | — |
| Overall ACoS | XX.X% | -X.X pp | 🟢/🟡/🔴 |
| Overall ROAS | X.XX | +X.XX | 🟢/🟡/🔴 |
| CTR / CVR / CPC | X.XX% / XX.X% / $X.XX | — | — |

## 2. Keyword & Search-Term Breakdown
### 🟢 Top Efficient Terms (Scale / Harvest to Exact)
| Search Term / Target | Campaign | Clicks | Orders | Spend | Sales | ACoS | ROAS | Proposed Action |

### 🔴 High-Spend Bleeders (Stop-Loss / Trim)
| Search Term / Target | Campaign | Clicks | Orders | Spend | Sales | ACoS | Proposed Action |

### 🟡 Diagnostic Watchlist (High CTR / Low CVR or Low Sample)
| Search Term / Target | Campaign | Impr | Clicks | CTR | CVR | Note |

## 3. Prioritized Optimization Plan (Awaiting Approval)
### P0 — Urgent (Execute This Week)
1. [Exact negative / pause / runaway bid cap + expected weekly spend saved]

### P1 — Important (Execute Within 2 Weeks)
1. [Exact-match harvest / budget reallocation / listing fix]

### P2 — Structural / Strategic
1. [Campaign segmentation / placement adjustment / seasonal prep]
```
