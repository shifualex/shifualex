---
name: voc-pain-point-miner
description: >
  Three-source Voice of Customer (VOC) clustering and pain-point synthesis skill for
  ecommerce founders and product operators. Use when analyzing customer reviews,
  return-reason logs, and unfiltered buyer community discussions to extract ranked
  pain points, winning product benefits, unmet demand gaps, and buyer questions for
  listing optimization or product iteration.
---

# VOC Pain-Point Miner / 三源买家声音（VOC）聚类与痛点提炼规范

## Purpose

Turn raw, scattered customer feedback into a structured, evidence-backed VOC profile that directly guides:
1. Product micro-innovation and QC fixes
2. Listing copy, visual callouts, and buyer-question coverage
3. Return-rate reduction and repeat-purchase accessory ideas

This skill is **tool-agnostic and offline-friendly**: it operates solely on user-provided exports (CSV, spreadsheet, Markdown, or pasted text) without requiring any specific scraper, browser plugin, or third-party API.

---

## Required & Optional Inputs

Ask the user for whichever of the three channels they currently have (1 source works; 2–3 sources raise confidence):

| Channel | Source Tag | Source Weight | Acceptable Formats |
| :--- | :--- | :---: | :--- |
| **1. Marketplace Reviews** | `marketplace_review` | `1.0` | Exported review CSV (1–2 star critical, 5 star praise, recent reviews) or pasted review batches |
| **2. Return-Reason Logs** | `return_log` | `1.2` | Marketplace FBA/fulfillment return CSV with customer return comments (strongest behavioral signal) |
| **3. Buyer Communities** | `community_consumer` | `0.8` | Real buyer discussions from Reddit, YouTube comments, niche forums, or Q&A threads |

### Source Hygiene Redline (Mandatory)

- **Exclude promotional noise**: Tag official brand copy (`brand_content`) and sponsored/media articles (`editorial`) with weight **`0`**. Never mix them into consumer pain-point or benefit counts. When unsure whether a post is organic or sponsored, classify as `editorial` and keep it out of frequency totals.
- **Low-sample disclosure**: If total verified consumer records across all sources are `< 15`, display a prominent `LOW_SAMPLE_WARNING` at the top of the report and treat findings as directional hypotheses rather than statistical proof.
- **No fabricated quotes**: Every verbatim quote in the output must come directly from the provided input text in its original language.

---

## Step-by-Step Workflow

### Step 1: Channel Inventory & Confidence Score

Inspect available inputs and compute the profile confidence header:
- `1` consumer source available -> `confidence = 0.5`
- `2` consumer sources available -> `confidence = 0.8`
- `3` consumer sources available -> `confidence = 1.0`

State clearly if any channel is missing (e.g., "Return log not provided — Dimension 4 marked Unevaluated").

### Step 2: Unified Theme Clustering

Cluster each consumer comment into clean negative and positive themes (adapt theme names to the product category):

| Polarity | Typical Theme Buckets | Default Severity |
| :--- | :--- | :---: |
| Negative | Structural / Durability Failure (loose, broken, flimsy) | `1.0` |
| Negative | Core Mechanism / Performance Defect (slips, leaks, fails under load) | `1.0` |
| Negative | Compatibility / Sizing Mismatch (does not fit, wrong dimensions) | `0.9` |
| Negative | Expectation / Description Gap (looks different from photos, misleading specs) | `0.8` |
| Negative | Missing Parts / Assembly Friction (missing hardware, unclear manual) | `0.7` |
| Negative | Usability / Learning Curve (hard to set up, awkward ergonomics) | `0.6` |
| Negative | Shipping / Packaging Damage (arrived dented, late delivery) | `0.3` |
| Positive | Core Job Done Well (sturdy, accurate, solves primary use case) | `0.0` |
| Positive | Value for Money (fair price, outperforms higher-priced alternatives) | `0.0` |
| Positive | Scenario Fit (travel, outdoor, compact storage, giftable) | `0.0` |

### Step 3: Weighted Cross-Source Scoring

For every negative theme:
1. `frequency_score`: Normalize total cross-channel mentions to a `0–10` scale relative to the highest-frequency theme (`10.0`).
2. `weighted_severity`: Average `(source_weight * theme_severity)` across the channels mentioning that theme, scaled to `0–10`.
3. `composite_score = (frequency_score * 0.5) + (weighted_severity * 0.5)`.
4. **Conflict flagging**: If two sources disagree sharply (e.g., reviews complain about durability while return logs point mainly to sizing mismatch), keep both themes separate and flag `SIGNAL_DIVERGENCE` with a short explanation.

### Step 4: Generate the 5-Dimension VOC Profile

Output a clean Markdown report containing all five sections below:

#### Dimension 1: Top 5 Pain Points (Ranked)
Columns: `Rank | Theme | Mentions | Severity (High/Med/Low) | Composite (/10) | Source Breakdown | Verbatim Quote | Recommended Fix (Product vs. Listing)`

#### Dimension 2: Top 5 Positive Value Drivers
Columns: `Rank | Benefit Theme | Mentions | Verbatim Quote | Where to Highlight (Main Image / Bullet / A+)`

#### Dimension 3: Unmet Demand Gaps
Extract explicit "wish it had" or recurring missing-feature requests.
Columns: `Demand Gap | Evidence Source | Competitor Coverage (if known) | Opportunity (Accessory / Bundle / V2 Spec)`

#### Dimension 4: Return Root-Cause Breakdown
Populate only when `return_log` data is provided; otherwise write `Unevaluated (no return log provided)`. Separate controllable product/listing defects from uncontrollable buyer-remorse or carrier issues.

#### Dimension 5: Priority Buyer Questions (for Listing & AI Search / GEO)
Produce 6–10 concrete pre-purchase questions derived directly from the pain points and demand gaps (e.g., exact load limit, exact compatibility dimensions, weather resistance, included accessories). Each question should list the verifiable spec or proof needed so an operator can answer it clearly in bullets, images, and FAQ sections.
