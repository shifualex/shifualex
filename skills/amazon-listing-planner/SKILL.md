---
name: amazon-listing-planner
description: >
  Standalone Amazon product listing planning skill. Runs an 8-dimension input
  teardown, locks conversion priorities, produces an 11-item Amazon listing
  deliverable (Title, Item Highlights, Search Terms, Bullets 1-5, Product
  Description, Image Plan, Pricing Strategy), checks basic policy compliance,
  and outputs structured Markdown and JSON schemas from local inputs.
---

# Amazon Listing Planner / 亚马逊商品 Listing 策划与合规输出规范

## Purpose

Generate a complete, conversion-focused, policy-checked Amazon listing plan from standalone inputs—without requiring private databases, proprietary scrapers, or live seller APIs.

- **Read-only draft & spec**: Produces ready-to-review Markdown and JSON deliverables. Never pushes live edits to Seller Central without explicit human approval.
- **Evidence-traceable**: Every claim, spec, and keyword must trace back to the user's product brief, keyword export, competitor set, or review/return data. Flag any unverified assumption as `UNVERIFIED_INPUT`.

---

## Standalone Inputs

Ask the user for what they have (only the Product Brief or existing listing text is strictly required; optional CSVs raise precision):

| Input | Required | Formats & Contents |
| :--- | :---: | :--- |
| **Product Brief or ASIN/URL Copy** | Yes | Brand, model, exact specs (dimensions, weight, material, capacity/load), included parts, compatible devices/uses, target cost/price |
| **Keyword / Search-Term CSV** | Optional | Exported search terms with orders, clicks, impressions, or search volume |
| **Reviews / VOC / Return Logs** | Optional | Raw customer reviews, return comments, or output from `voc-pain-point-miner` |
| **Competitor Snapshot Table** | Optional | 3–5 direct competitors (price, rating, review count, key specs, strengths/weaknesses) |

---

## Stage 1: 8-Dimension Input Teardown

Extract and normalize all inputs into eight structured dimensions before writing any copy:

| # | Dimension | What to Extract | Preferred Source |
| :-: | :--- | :--- | :--- |
| **1** | **Category Keywords** | Core high-intent product nouns & converting long-tail phrases | Converting search-term CSV > SERP/title analysis |
| **2** | **Competitor ASINs** | 3–5 direct conversion & benchmark rivals | Competitor table or category top listings |
| **3** | **Function Terms** | Core mechanism & capability phrases (e.g., quick-lock, leak-proof) | Product brief + competitor comparison |
| **4** | **4W Scenarios** | **Who / Where / When / Why** real usage contexts | Reviews / VOC / community discussions |
| **5** | **Verifiable Attributes** | Exact numeric specs (material, dimensions, weight, load, compatibility) | Product spec sheet |
| **6** | **Buyer Motivations** | Ranked reasons buyers purchase; classify each as `True` (3+ independent mentions), `Weak` (1–2 mentions), or `Unverified` (brand claim only) | Reviews / VOC / buyer Q&A |
| **7** | **Buyer Pain Points** | Top recurring complaints & return root causes against existing options | 1–3 star reviews + return logs |
| **8** | **Provable Differentiators** | Measurable advantages over competitors that can be verified on the page | Spec-by-spec competitor comparison |

---

## Stage 2: Conversion Priority Locking (Mandatory Gate)

Do not draft copy until these four strategy decisions are locked:

1. **Single `hero_claim` (No Dual-Hook Dilution)**:
   - Lock **one** primary conversion axis (e.g., *Ultralight Portability* OR *Heavy-Duty Load Capacity* OR *Value Tier*) supported by exact `proof_specs[]`.
   - Assign a distinct `secondary_conversion_claim` to Bullet 3/4 so it supports rather than competes with Bullet 1.
   - Define `do_not_claim[]`: explicit boundaries, incompatible heavy-duty scenarios, and policy redlines.
2. **Conversion Factor Ranking**:
   - Rank the category's top 4–5 purchase drivers (`P0` / `P1`) and assign each to its exact landing slot (`Title`, `B1–B5`, `Image Slot`).
3. **Competitor Response & Targeting Tiers**:
   - Classify each competitor as `attack` (provable advantage at similar price), `defend` (protect core keywords), `observe`, or `exclude`.
   - **Visible Comparison Rule**: Translate at least one provable differentiator into non-naming comparative language inside **B1 or B2** (e.g., *"30% lighter than standard 2.5 lb travel models"*). Never put competitor brand names in Title, Bullets, or Search Terms.
4. **Choice Closure & Traffic Capture**:
   - Define `choose_this_when[]` (ideal buyer/scenario) and `choose_other_model_when[]` (when to step up/down to a sibling SKU) to prevent expectation-gap returns.
   - Map how the page catches four traffic types: Brand/Catalog traffic, Competitor-detail traffic, Compatibility traffic, and 4W Scenario traffic.

---

## Stage 3: 11-Item Amazon Listing Deliverable

Produce all 11 items with exact character/byte counts verified:

| # | Deliverable | Limit / Target | Core Construction Rules |
| :-: | :--- | :--- | :--- |
| **1** | **Title** | Target `55–70` chars (`<= 75` char concise cap; confirm category max if higher) | Identity badge: `Brand + Continuous Core Category Phrase + At Most 1 Grammatical Spec Wedge` (e.g., `with 22 lbs Load` or `Ultralight 1.8 lbs`). Prioritize conversion -> relevance -> volume. Never cluster two bare numbers (`1.8 lbs 22 lbs`), no parentheses, no `&` (use `and`), no promotional words, no competitor brands. |
| **2** | **Item Highlights** | `<= 125` chars | Coverage layer for secondary keywords, materials, folded size, finish, and modifiers offloaded from Title. Concise phrase list. |
| **3** | **Search Terms (ST)** | `<= 250` bytes (UTF-8) | Space-separated synonyms, regional spelling variants, and long-tail 4W terms **not** repeated from Title/Bullets. Zero punctuation, zero ASINs, zero third-party or competitor brand names. |
| **4** | **Bullet 1 (B1)** | `10–255` chars (ideal `180–230`) | Delivers `hero_claim` + visible non-naming comparison + concrete buyer outcome (`[LABEL] — Feature -> Verifiable Proof -> Outcome`). |
| **5** | **Bullet 2 (B2)** | `10–255` chars (ideal `180–230`) | Spec conversion framework proving B1 with exact dimensions, weight, capacity, or material grade. |
| **6** | **Bullet 3 (B3)** | `10–255` chars (ideal `180–230`) | Compatibility & usage boundaries: explicit compatible devices/sizes plus honest limits so wrong-fit buyers self-select out. |
| **7** | **Bullet 4 (B4)** | `10–255` chars (ideal `180–230`) | `secondary_conversion_claim` + 4W real-world scenario solving top VOC pain point. |
| **8** | **Bullet 5 (B5)** | `10–255` chars (ideal `180–230`) | Included accessories, build durability, and responsive customer support—**zero warranty/refund/guarantee wording**. |
| **9** | **Product Description (PD)** | `<= 2,000` chars | Natural scenario narrative, differentiation story, and choice-closure guidance (`Who this is built for` vs. `When to choose another spec`). Plain text or basic `<br>`, `<b>`, `<i>` only. |
| **10** | **Image & Media Plan** | Main + 6 Secondary + Video (+ optional A+) | **Main**: Pure white `RGB(255,255,255)`, product `>= 85%` frame, zero text/watermarks. **Slots 2–7**: Dimensions/specs callout, real-world scenario, compatibility guide, material/mechanism close-up, visual comparison, what's in the box. **Video**: 30–90s setup + real use. |
| **11** | **Pricing Strategy** | — | Competitor price-band table (low / median / premium), margin-floor check, launch vs. steady-state price, and compliant coupon/promo anchor. |

### AI Shopping Search (GEO / Semantic) Support Checks
- **Bullet Style**: Write natural noun phrases answering *"Why does this spec matter in real use?"* rather than stuffing raw keyword strings.
- **Backend Structured Attributes**: Output a short table of mandatory Seller Central attributes (`Material`, `Item Weight`, `Item Dimensions`, `Compatible Devices`, `Special Features`, `Included Components`, `Target Audience`) so AI shopping assistants do not filter out the SKU.
- **Optional 5-Item Q&A Plan**: Draft 5 pre-purchase Q&As covering compatibility, top VOC pain point, exact spec confirmation, scenario fit, and objective comparison.

---

## Stage 4: Basic Compliance Checklist (Hard Gate)

Scan all generated copy before finalizing. **Zero `P0` failures are allowed**—rewrite and re-check until clean:

### Title
- [ ] Character count `<= 75` (target `55–70` for AI-rewrite buffer; verify category cap).
- [ ] Zero promotional/subjective claims (`Best`, `Sale`, `Free Shipping`, `Buy Now`, `#1`, `Amazon's Choice`).
- [ ] Zero ALL-CAPS words (except registered brand name), zero HTML, zero disallowed symbols (`! @ # $ % ^ & * ~ _ { } ? ™ ® ©` or emojis).
- [ ] Zero competitor or third-party brand names.

### Bullets (B1–B5)
- [ ] Every bullet within `10–255` characters (with spaces).
- [ ] **P0 Redline — Zero warranty/refund/guarantee phrasing**: Never use `warranty`, `refund`, `full refund`, `money back`, `guarantee`, `guaranteed`, `free replacement`, `no questions asked`, or `satisfaction guaranteed` inside bullets (move warranty terms to dedicated backend fields or PD if permitted).
- [ ] **P0 Redline — Zero restricted environmental/health claims**: No `eco-friendly`, `sustainable`, `antibacterial`, `antimicrobial`, `antifungal`, `disinfectant`, `repellent`, `Made from Bamboo/Soy`, or medical/disease claims without verified certification.
- [ ] Zero prices, shipping promises, external URLs, or seller contact info.

### Search Terms & Product Description & Images
- [ ] Search Terms `<= 250` UTF-8 bytes; zero competitor/third-party brands, zero ASINs, zero duplicates from Title.
- [ ] Product Description `<= 2,000` chars; no advanced HTML, pricing, or external links.
- [ ] Main image strictly pure white background, `>= 85%` subject fill, zero text/badges/watermarks; all images `>= 1000x1000px` (`2000x2000px` recommended).

---

## Stage 5: Markdown & JSON Output Schema

Always deliver both a human-readable **Markdown Plan** and a machine-readable **JSON Payload** (kept 100% consistent with each other):

### Markdown Report Outline
1. Product Snapshot & Input Provenance (explicitly mark missing optional sources)
2. 8-Dimension Teardown Table
3. Conversion Strategy Lock (`hero_claim`, competitor tiers, choice closure, bullet mapping)
4. 11-Item Listing Deliverable (with live char/byte counts) + Backend Attributes & Q&A
5. Compliance Checklist Results (`PASS` / `FIXED` / `MANUAL_VERIFY`)

### JSON Output Schema

```json
{
  "schema_version": "amazon-listing-plan-v1",
  "product": {
    "asin": "OPTIONAL_OR_TBD",
    "brand": "BrandName",
    "product_name": "Product Name",
    "marketplace": "US"
  },
  "planning_strategy": {
    "hero_claim": "Single primary conversion axis",
    "primary_conversion_claim": "Mapped to B1 with visible non-naming comparison",
    "secondary_conversion_claim": "Mapped to B3/B4",
    "proof_specs": ["exact spec 1", "exact spec 2"],
    "conversion_factor_order": [
      { "priority": "P0", "factor": "Weight", "target_slots": ["Title", "B1", "Image 2"] }
    ],
    "competitor_response": [
      { "competitor": "Rival A", "tier": "attack", "angle": "Provable spec edge", "landing_slot": "B1" }
    ],
    "choice_closure": {
      "choose_this_when": ["Scenario/buyer fit"],
      "choose_other_model_when": ["Heavier or alternative need"]
    },
    "do_not_claim": ["Excluded claim or incompatible use"]
  },
  "content": {
    "title": "",
    "item_highlights": "",
    "search_terms": "",
    "bullets": ["B1", "B2", "B3", "B4", "B5"],
    "product_description": "",
    "attributes": {
      "material": "",
      "item_weight": "",
      "item_dimensions": "",
      "compatible_devices": [],
      "included_components": []
    },
    "image_plan": [
      { "slot": "main", "goal": "", "visual_spec": "", "callout_copy": "" }
    ],
    "pricing_strategy": {
      "currency": "USD",
      "competitor_median": 0,
      "launch_price": 0,
      "target_price": 0,
      "promo_anchor": ""
    },
    "qa_pairs": [
      { "purpose": "compatibility", "question": "", "answer": "" }
    ]
  },
  "char_counts": {
    "title_chars": 0,
    "item_highlights_chars": 0,
    "search_terms_bytes": 0,
    "bullets_chars": [0, 0, 0, 0, 0],
    "product_description_chars": 0
  },
  "compliance_check": {
    "p0_violations": 0,
    "status": "PASS",
    "manual_verifications": ["Confirm physical specs against final packaging"]
  },
  "data_provenance": {
    "keywords_source": "provided_csv | inferred_from_brief",
    "voc_source": "provided_reviews | not_provided",
    "competitors_source": "provided_table | not_provided"
  }
}
```
