# Shifu Alex — Clear Math & Lean Ops Toolkit

**Own Your Time, Math, and Margin.**

[English](README.md) | [简体中文](README.zh-CN.md)

Official open-source companion toolkit for *No Repeat, No Profit.* and [shifualex.com](https://shifualex.com).

Open-source formulas, spreadsheets, zero-dependency Python scripts, and AI Agent Skills that turn ecommerce unit economics, ad diagnostics, and weekly checks into clear, verifiable math.

Revenue can look busy on a dashboard while hidden fees, unmeasured ad spend, slow inventory turnover, and one-time cold traffic quietly drain net cash. This repository puts the operating formulas, weekly checklists, and repeatable workflows on the table so every dollar can be checked with a calculator before it is committed.

> **Start Here**: Follow the **[2027 Ecommerce Operations Step-by-Step Guide](guides/step-by-step-guide.md)** — a zero-affiliate-link, AI-native workflow (`Goal -> Inputs -> Command/Tool/Skill -> Output -> Next File`) covering **Product Research -> Unit Economics & Sourcing Check -> Product Launch & PPC Triage -> Ongoing Operations & Repeat Cashflow -> Best Ecommerce Tools 2027**.

---

## Tool Index — What Problem Are You Solving?

| What problem are you solving? | Open this file / Run this command |
| :--- | :--- |
| Run the full ops workflow end to end (Research -> Margin -> Launch -> Weekly Ops) | [`guides/step-by-step-guide.md`](guides/step-by-step-guide.md) |
| Compare unit economics across `$18 / $39 / $59.90` price tiers (pre-overhead) | [`templates/worst-case-unit-economics-illustrative.csv`](templates/worst-case-unit-economics-illustrative.csv) |
| Look up 2025 US Amazon Coupon, Deal, PED, Vine, Creator Connections & Associates fees | [`playbooks/05-2025-us-promo-fees-quick-ref.md`](playbooks/05-2025-us-promo-fees-quick-ref.md) |
| Compute Max CPC, 0-order kill-click line, daily testable keywords, net margin, or breakeven | `python3 scripts/clear_math_calc.py --help` · [`playbooks/01-clear-math-formulas.md`](playbooks/01-clear-math-formulas.md) |
| Triage an Amazon search-term CSV with 7-day attribution + 2x stop-loss rules | `python3 scripts/ad_search_term_triage.py --input scripts/sample_data/sample_search_terms.csv --price 49.99 --target-acos 0.25` |
| Lock a tax-inclusive profit floor & cap launch ad debt (Borrow-and-Repay ledger) | [`templates/unit-economics-and-ad-loan-ledger.csv`](templates/unit-economics-and-ad-loan-ledger.csv) |
| Audit 8 hidden profit leaks & cash conversion cycle (`CCC`) | [`playbooks/02-hidden-profit-leaks-checklist.md`](playbooks/02-hidden-profit-leaks-checklist.md) |
| Design a slow-loop vs. fast-loop bounded bid controller with safety guardrails | [`playbooks/06-dual-speed-bid-control.md`](playbooks/06-dual-speed-bid-control.md) |
| Plan a 200–500 unit test run, lead time, reorder point (`ROP`), and supplier QA | [`playbooks/07-supply-chain-and-inventory-checklist.md`](playbooks/07-supply-chain-and-inventory-checklist.md) |
| Review 5 retired ops patterns (ads, reporting, scraping, AI routing, listing) and what replaced them | [`playbooks/08-evolution-and-retired-patterns.md`](playbooks/08-evolution-and-retired-patterns.md) |
| Transition from ad-hoc AI chat to a guarded hybrid & multi-agent ops org (3-stage blueprint) | [`playbooks/09-hybrid-agent-org-playbook.md`](playbooks/09-hybrid-agent-org-playbook.md) |
| Model 12-month repeat cohorts & payback break-even | [`templates/cohort-repeat-purchase-tracker.csv`](templates/cohort-repeat-purchase-tracker.csv) |
| Mine reviews, return logs & community threads for pain points (AI Skill) | [`skills/voc-pain-point-miner/SKILL.md`](skills/voc-pain-point-miner/SKILL.md) |
| Audit a product page across 6 conversion layers before scaling ads (AI Skill) | [`skills/listing-conversion-audit/SKILL.md`](skills/listing-conversion-audit/SKILL.md) |
| Plan an 11-item Amazon listing with 8-dimension teardown & compliance checks (AI Skill) | [`skills/amazon-listing-planner/SKILL.md`](skills/amazon-listing-planner/SKILL.md) |
| Analyze SP/SB/SD ad CSV/Excel reports for ACoS, ROAS, bid & budget actions (AI Skill) | [`skills/amazon-ads-report-analysis/SKILL.md`](skills/amazon-ads-report-analysis/SKILL.md) |
| Run a read-only weekly clear-math & stop-loss review (AI Skill) | [`skills/clear-math-weekly-review/SKILL.md`](skills/clear-math-weekly-review/SKILL.md) |
| Build verified weekly & monthly ecommerce reports from local CSV/Excel exports (AI Skill) | [`skills/ecommerce-weekly-monthly-report/SKILL.md`](skills/ecommerce-weekly-monthly-report/SKILL.md) |
| Audit cross-border product certifications, customs docs & platform policies (AI Skill) | [`skills/compliance-check/SKILL.md`](skills/compliance-check/SKILL.md) |
| Route mechanical/extraction tasks to fast local/small models with guardrails (AI Skill) | [`skills/weak-model-router/SKILL.md`](skills/weak-model-router/SKILL.md) |
| Route & format reports, dashboards, slides, and visual briefs with HCI checks (AI Skill) | [`skills/report-design-director/SKILL.md`](skills/report-design-director/SKILL.md) |

---

## What Is Inside

| Module | Path | What Problem It Solves | Quick Start |
| :--- | :--- | :--- | :--- |
| **0. 2027 Operations Guide** | [`guides/`](guides/) | 4-step workflow + 2027 zero-affiliate-link tool stack (`Product Research -> Unit Economics & Sourcing -> Launch & PPC -> Ongoing Ops & Repeat`). | Open [`step-by-step-guide.md`](guides/step-by-step-guide.md) |
| **1. Playbooks** | [`playbooks/`](playbooks/) | 9 quick-reference guides: verifiable formulas, profit-leak & supply-chain checklists, cycle maps, glossary, 2025 US promo fees, dual-speed bid control, retired-pattern evolutions, and hybrid AI agent org architecture. | Open [`playbooks/README.md`](playbooks/README.md) |
| **2. Templates** | [`templates/`](templates/) | Turns single-SKU unit economics, price-tier stress tests, ad payback ledgers, and repeat cohorts into ready-to-use tables. | Open [`templates/README.md`](templates/README.md) |
| **3. Python Scripts** | [`scripts/`](scripts/) | Runs clear-math checks and search-term stop-loss triage locally with zero API keys or dependencies. | `python3 scripts/clear_math_calc.py --help` |
| **4. AI Agent Skills** | [`skills/`](skills/) | 9 standalone skills covering VOC mining, listing audits & planning, SP/SB/SD ad analysis, weekly stop-loss & reporting, compliance audits, weak-model routing, and report visual design. | Load any `SKILL.md` into your coding or ops agent |

---

## Directory Map

```text
shifualex/
├── README.md                                  # English guide (this file)
├── README.zh-CN.md                            # Simplified Chinese guide (跨境老师傅)
├── LICENSE                                    # MIT (code & templates) + CC BY-NC-SA 4.0 (guides, playbooks & skills)
├── guides/
│   ├── step-by-step-guide.md                  # 2027 Ecommerce Operations Step-by-Step Guide (English)
│   └── step-by-step-guide.zh-CN.md            # 2027 跨境电商实战分步指引（简体中文）
├── playbooks/
│   ├── README.md                              # Problem-oriented playbooks index (Bilingual)
│   ├── 01-clear-math-formulas.md              # 5 Ad Clear-Math + 7 Profit-Floor Formulas (Bilingual)
│   ├── 02-hidden-profit-leaks-checklist.md    # 8 Hidden Profit Leaks + Cash/Supply/Compliance Self-Check
│   ├── 03-four-cycles-and-flywheel-map.md     # Four-Cycle Map + Ranking & Content Momentum Flywheels
│   ├── 04-ecommerce-growth-glossary.md        # Bilingual Growth & Traffic Metric Glossary
│   ├── 05-2025-us-promo-fees-quick-ref.md     # 2025 US Coupon, Deal, PED, Vine & Creator Fee Quick-Ref
│   ├── 06-dual-speed-bid-control.md           # Slow-Loop vs. Fast-Loop Bounded Bid Control Card
│   ├── 07-supply-chain-and-inventory-checklist.md # Small-Batch PO, Lead-Time, ROP & Supplier QA Checklist
│   ├── 08-evolution-and-retired-patterns.md   # 5 Retired Ops Patterns -> Current Architectures Card
│   └── 09-hybrid-agent-org-playbook.md        # Hybrid Agent Organization 3-Stage Transition Blueprint
├── templates/
│   ├── README.md                              # How to use all 4 templates
│   ├── unit-economics-and-ad-loan-ledger.csv  # Tax-inclusive floor + Borrow-and-Repay ad ledger
│   ├── cohort-repeat-purchase-tracker.csv     # 12-month repeat cohort & cumulative cash payback tracker
│   ├── worst-case-unit-economics-illustrative.csv # $18 / $39 / $59.90 USD pricing-tier stress-test CSV
│   └── single-sku-annual-ops-workbook/        # 8-sheet annual single-SKU ops workbook (illustrative model)
├── scripts/
│   ├── clear_math_calc.py                     # CLI & library for the 5 Clear-Math formulas
│   ├── ad_search_term_triage.py               # Local CSV triage (7-day attribution + 2x kill-click rule)
│   ├── sample_data/sample_search_terms.csv    # 100% fictional illustrative sample CSV
│   └── tests/test_scripts.py                  # Automated unit tests (Python stdlib unittest)
└── skills/
    ├── voc-pain-point-miner/SKILL.md             # 3-source Voice of Customer clustering spec
    ├── listing-conversion-audit/SKILL.md         # 6-layer product page conversion audit spec
    ├── amazon-listing-planner/SKILL.md           # 8-dimension teardown & 11-item Amazon listing planner
    ├── amazon-ads-report-analysis/SKILL.md       # Standalone SP/SB/SD CSV/Excel ad analysis & bid spec
    ├── clear-math-weekly-review/SKILL.md         # Weekly clear-math & stop-loss review spec
    ├── ecommerce-weekly-monthly-report/SKILL.md  # Verified weekly & monthly CSV/Excel reporting spec
    ├── compliance-check/SKILL.md                 # Cross-border product cert, customs & platform audit
    ├── weak-model-router/SKILL.md                # Multi-model routing & controller-owned worker pattern
    └── report-design-director/SKILL.md           # Output-type routing, dual-mode design & HCI checklist
```

---

## Quick Start

### 1. Run the Clear-Math Calculator (Python 3.9+, zero dependencies)

```bash
# Calculate Max Allowable CPC (Illustrative Model: $49.99 price, 25% target ACoS, 12% CVR)
python3 scripts/clear_math_calc.py cpc --price 49.99 --target-acos 0.25 --cvr 0.12

# Calculate Kill-Click Threshold before negating a 0-order keyword
python3 scripts/clear_math_calc.py kill-clicks --price 49.99 --target-acos 0.25 --cpc 1.25

# Check how many keywords a lean daily budget can truly test
python3 scripts/clear_math_calc.py daily-keywords --daily-budget 30 --avg-cpc 1.20

# Calculate Post-Ad Net Margin and Solopreneur Monthly Breakeven Units
python3 scripts/clear_math_calc.py net-margin --pre-ad-margin 0.32 --tacos 0.18
python3 scripts/clear_math_calc.py breakeven --annual-fixed-cost 18000 --unit-gross-profit 12.50
```

### 2. Triage a Search-Term CSV Locally

Enforces two core guardrails before cutting any keyword: wait for a full **7-day attribution window** and require **2x target ad cost per unit in clicks with 0 orders** before moving a term to stop-loss.

```bash
python3 scripts/ad_search_term_triage.py \
  --input scripts/sample_data/sample_search_terms.csv \
  --price 49.99 \
  --target-acos 0.25
```

### 3. Run the Unit Tests

```bash
python3 -m unittest discover -s scripts/tests -v
```

### 4. Use the AI Agent Skills

Each of the 9 folders under [`skills/`](skills/) contains a standalone `SKILL.md` with clear inputs, scoring rules, redlines, and output formats. Copy a skill folder into your preferred AI agent workspace (Claude Code, Codex, Cursor, or custom agent runner) and provide your own exported CSVs, product briefs, or product page text:

- [`skills/voc-pain-point-miner/SKILL.md`](skills/voc-pain-point-miner/SKILL.md) — 3-source VOC clustering & pain-point synthesis
- [`skills/listing-conversion-audit/SKILL.md`](skills/listing-conversion-audit/SKILL.md) — 6-layer product page conversion audit
- [`skills/amazon-listing-planner/SKILL.md`](skills/amazon-listing-planner/SKILL.md) — 8-dimension teardown, 11-item Amazon listing deliverable & compliance checklist
- [`skills/amazon-ads-report-analysis/SKILL.md`](skills/amazon-ads-report-analysis/SKILL.md) — Standalone SP/SB/SD CSV/Excel report analysis, term classification & bid/budget rules
- [`skills/clear-math-weekly-review/SKILL.md`](skills/clear-math-weekly-review/SKILL.md) — Weekly clear-math & search-term stop-loss review
- [`skills/ecommerce-weekly-monthly-report/SKILL.md`](skills/ecommerce-weekly-monthly-report/SKILL.md) — Date/currency-verified weekly & monthly business reporting
- [`skills/compliance-check/SKILL.md`](skills/compliance-check/SKILL.md) — Cross-border product certification, customs declaration & platform policy audit
- [`skills/weak-model-router/SKILL.md`](skills/weak-model-router/SKILL.md) — Local-first weak-model routing & controller-owned staging worker pattern
- [`skills/report-design-director/SKILL.md`](skills/report-design-director/SKILL.md) — Output-type routing, dual-mode visual spec & HCI checklist

- **Principle**: *Machines enforce rules; humans decide direction.* Never let an automated workflow change live prices, bids, or budgets without explicit human sign-off.

---

## Operating Principles Behind This Toolkit

1. **Paid ads are not meant to profit on their own** — on mature marketplaces, paid ads buy organic rank and initial velocity; repeat purchase and organic rank deliver lasting net margin.
2. **Time is the priority cost** — moving too aggressively wastes cash; hesitating misses the sales window. Clear rules protect both.
3. **Every number must survive a calculator** — all illustrative scenarios in this repository are explicitly labeled **Illustrative Model** so you can plug in your own actual settlement figures and verify every line.

---

## Further Reading & Tools

| Resource | Role | What You Get |
| :--- | :--- | :--- |
| **This Open-Source Repo (Free)** | Execution tools | Runnable Python scripts, CSV/Excel ledgers, AI Agent skills, and formula quick-references. |
| **Companion Books** | Full framework | Full reasoning, 69 charts, and end-to-end case studies (*No Repeat, No Profit.* in English; 《复购为王》 + 《盈利为本》 in Chinese). |

- **Online Calculators & Book Hub**: [shifualex.com](https://shifualex.com)
- **X / Twitter**: [@shifualexxu](https://x.com/shifualexxu)

## License

- `scripts/` and `templates/`: **MIT License**
- `guides/`, `playbooks/`, and `skills/`: **CC BY-NC-SA 4.0**

See [`LICENSE`](LICENSE) for full terms.
