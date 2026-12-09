---
name: listing-conversion-audit
description: >
  Six-layer ecommerce product listing conversion audit skill for small business
  owners and lean operators. Use when diagnosing why a product page gets clicks
  but under-converts, reviewing a launch listing before turning on paid ads, or
  benchmarking an existing product page against buyer questions and AI shopping
  assistant readability.
---

# Listing Conversion Audit / 商品详情页 6 层转化体检规范

## Purpose

Deliver a structured, evidence-based conversion diagnosis of any ecommerce product listing (Amazon, Shopify DTC, TikTok Shop, or other retail detail page) before spending more ad budget.

- **Read-only by default**: This skill diagnoses page weaknesses and outputs a prioritized fix plan. It does not publish live edits automatically.
- **No fabricated scores**: Distinguish clearly between *"Not observed on the page"* and *"Data not provided"*. When evidence for a layer is missing, mark that layer **`Unevaluated`** rather than inventing a zero or guessing a composite total.

---

## Inputs Needed From the User

1. **Product Page Content** (paste text, structured export, or screenshots): Title, price & list price, star rating & review count, bullet points / highlights, image slot descriptions (and whether video exists), A+ / rich description content, and Q&A summary.
2. **Optional Context** (improves accuracy): Top converting keywords, VOC pain-point summary (from `voc-pain-point-miner`), and 2–3 direct competitor offers (price, rating, key spec).

---

## The 6-Layer Conversion Diagnostic Framework

Score each evaluated layer from `0` to `10` using observable page evidence. Note that layer scores measure **page readiness**, not a forecast of live CTR or CVR.

### Layer 1: Exposure & 3-Second Click Appeal (Weight: 15%)
*Core Question: In a crowded search result, does this listing earn a click within 3 seconds?*
- Main image clarity, subject fill, and instant use-case comprehension
- Front-loaded title clarity (first 60–80 characters read naturally on mobile)
- Price positioning vs. visible category anchors
- Rating trust foundation (apply **New-Product Adjustment** when reviews `< 50`: evaluate rating quality and visual clarity rather than penalizing low count)
- Platform badges or delivery promises (record truthfully; tag platform-controlled badges as `controllable: platform`)

### Layer 2: Interest — Above the Fold (Weight: 15%)
*Core Question: Once clicked, does the first screen hold buyer attention?*
- Clear value anchor (regular price, bundle value, or honest promotional discount)
- Delivery speed and clear return/warranty assurance
- Clear variation naming (size, color, pack count without confusion)
- Brand clarity and visual coherence

### Layer 3: Consideration — Buyer-Question & AI Search (GEO) Coverage (Weight: 20%)
*Core Question: Does the page answer the buyer's 6–8 decisive pre-purchase questions clearly for both humans and AI assistants?*
- List 6–8 category-specific buyer questions (compatibility, exact dimensions/weight, durability limit, what is in the box, care/cleaning, warranty)
- Check coverage across three channels: Bullets (`40%`), Secondary/Infographic Images (`40%`), and Q&A / Spec Table (`20%`)
- **AI Shopping Readiness (GEO) Check**:
  - Are bullets structured as *Scenario/Problem -> Verifiable Proof -> Concrete Outcome*?
  - Are key numeric specs stated consistently across title, bullets, and spec table?
  - Are compatible models or use cases named explicitly rather than vaguely?

### Layer 4: Emotion & Scenario Proof (Weight: 15%)
*Core Question: Can the shopper picture this product solving their problem in real life?*
- Real-world usage photography showing scale and context
- Honest before/after or problem-resolution visuals tied to verified VOC pain points
- Clear audience fit ("Built for...") rather than generic filler adjectives
- Authentic brand narrative in A+ / rich description

### Layer 5: Engagement & Social Proof Depth (Weight: 20%)
*Core Question: Do existing reviews, media, and Q&A remove final hesitation?*
- Review volume & star distribution (for new listings `< 50` reviews, emphasize review depth, helpful photos, and Q&A responsiveness instead of raw volume)
- Presence of short product demonstration video and authentic buyer photos (UGC)
- Proactive, accurate seller answers to recurring pre-purchase questions

### Layer 6: Conversion Triggers & Friction Removal (Weight: 15%)
*Core Question: Is the path from hesitation to checkout frictionless and compliant?*
- Compliant merchandising anchors (verified list-price comparison, clippable coupon, multi-pack savings, or clear bundle value)
- Explicit warranty terms and accessible post-purchase support promise
- Zero contradictory specs between images, bullets, and spec table
- **Compliance Redline**: Never recommend fake urgency, fabricated scarcity, incentivized reviews, or exaggerated claims.

---

## Additional Diagnostic Checks

### A. Keyword & Intent Bucket Coverage
Check whether the listing naturally covers five search-intent buckets (if keywords were provided):
1. **Core Product Noun** (e.g., `folding camping table`)
2. **Primary Function** (e.g., `collapsible`, `height adjustable`)
3. **Verifiable Attributes** (e.g., `aluminum`, `ultralight`, exact load rating)
4. **Target Scenarios** (e.g., `backpacking`, `tailgate`, `beach`)
5. **Natural Buyer Synonyms**

Mark each bucket as `Strong (Title + Bullets)`, `Partial (Bullets/Backend only)`, `Missing`, or `Unevaluated (no keyword list provided)`.

### B. Post-Purchase Retention Readiness (`L1`–`L4`)
- **L1 (One-Time Transaction)**: No warranty clarity, no compatible add-ons, no follow-up path.
- **L2 (Basic Assurance)**: Clear warranty statement, passive retention.
- **L3 (Support-Driven Trust)**: Clear warranty + setup guide + spare-part path that prevents unnecessary returns.
- **L4 (Repeat Ecosystem)**: Compatible consumables, refills, or modular accessories clearly linked on the page.

---

## Required Output Structure

1. **Product Snapshot & Missing-Data Disclosure** (list what was provided vs. `Unevaluated`)
2. **6-Layer Scorecard Table** (`Layer | Weight | Score (/10) | Weighted Score | Key Evidence`)
3. **Buyer-Question & GEO Coverage Matrix** (Question -> Answered / Partial / Missing -> Exact Fix)
4. **Keyword Intent & Retention Tier Summary**
5. **ROI-Prioritized Issue List**:
   - `P0 (Fix Immediately)`: Broken compliance, contradictory specs, missing core product identity, or severe visual confusion blocking conversion.
   - `P1 (High-Leverage Conversion Lift)`: Missing top buyer questions, weak main image or secondary infographics, unaddressed top VOC pain points, missing core keywords.
   - `P2 (Polish & Retention)`: A+ comparison chart upgrades, video polish, cross-sell accessory chart.
   - Every issue must state: `Priority | Layer | Observed Evidence | Controllability (full / partial / platform) | Concrete Action | Success Metric`.
