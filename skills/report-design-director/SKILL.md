---
name: report-design-director
description: >
  Output-type routing, dual-mode visual design specification, and HCI readability
  checklist for ecommerce reports, operational dashboards, slide decks, Markdown
  summaries, and product visual briefs. Use when formatting data reports, building
  HTML/slide deliverables, or auditing visual clarity before stakeholder review.
---

# Report Design Director / 报告与视觉输出设计规范

## Purpose

Provide a deterministic visual routing and layout specification for turning raw tables, audits, and strategy notes into scannable HTML reports, dashboards, slide decks, Markdown briefs, or product visual plans.

- **Brand-neutral by default**: All color tokens and layout rules are generic and themeable. Override only the CSS custom properties when applying a specific brand palette.
- **Clarity over decoration**: Every visual element must accelerate scanning or highlight a decision threshold. Remove decorative gradients, chart junk, and redundant boxes.

---

## Step 1: Output-Type Routing

Classify the deliverable before writing markup or copy, then load the matching template and visual mode:

| Output Type | Template ID | Default Mode | Typical Use Cases |
| :--- | :--- | :--- | :--- |
| **Data Report** | `report-data` | Dark Mode (or Light for print) | Return analysis, ad diagnostics, margin audits, financial deep dives |
| **Operational Dashboard** | `dashboard` | Dark Mode | Daily/weekly KPI monitoring, anomaly boards, inventory alerts |
| **Periodic Report** | `report-periodic` | Light Mode | Weekly/monthly executive reports, quarterly operating reviews |
| **Presentation / Slides** | `presentation` | Light or Dark (pick one per deck) | 16:9 stakeholder briefings, monthly reviews, launch pitches |
| **Markdown Summary** | `md-only` | Plain Text / Markdown | Fast internal briefs, issue logs, Git/wiki documentation |
| **Product Visuals** | `product-visual` | Light Mode | Main/secondary listing image plans, A+ layout wireframes, ad creative briefs |

---

## Step 2: Dual-Mode Visual Specification

Choose **either Light Mode or Dark Mode** per deliverable. Do not mix dark analytical panels and light editorial panels randomly inside the same view (an intentional single dark callout footer card at the end of a light report is the only permitted contrast anchor).

### Mode A: Light Mode (Product Showcase / Editorial / Executive Comparison)

Use for product visual briefs, competitor comparisons, periodic stakeholder reports, and anything likely to be printed or exported to PDF.

```css
:root {
  --bg-canvas:    #F8FAFC;
  --bg-surface:   #FFFFFF;
  --bg-subtle:    #F1F5F9;
  --ink-primary:  #1A1B1E;
  --ink-secondary:#4B5563;
  --ink-muted:    #6B7280;
  --border-light: rgba(15, 23, 42, 0.08);
  --accent:       #2563EB;  /* Primary highlight; keep <= 2%–5% of viewport area */
  --status-ok:    #15803D;
  --status-warn:  #B45309;
  --status-alert: #B91C1C;
}
```

- **Typography**: Geometric sans-serif (`Inter`, `-apple-system`, `Segoe UI`, `PingFang SC`, sans-serif); tabular numerals (`font-variant-numeric: tabular-nums`) on all data tables.
- **Color Cap**: Maximum **3 functional colors** per screen (neutral ink/surface + 1 primary data hue + 1 restrained accent/alert hue).
- **Surface Separation**: Use subtle `1px` hairline borders (`--border-light`) and soft elevation (`0 2px 10px rgba(15,23,42,0.05)`) rather than heavy drop shadows.

### Mode B: Dark Mode (Data-Dense / Analytical Reports & Dashboards)

Use for high-density operational dashboards, ad/search-term diagnostics, listing conversion audits, and anomaly monitors viewed primarily on screen.

```css
:root {
  --bg-canvas:    #0F172A;
  --bg-surface:   #1E293B;
  --bg-subtle:    #283548;
  --ink-primary:  #F8FAFC;
  --ink-secondary:#CBD5E1;
  --ink-muted:    #94A3B8;
  --border-dark:  rgba(248, 250, 252, 0.10);
  --data-primary: #4A8FE7;  /* Single-hue bar/line color for normal series */
  --accent:       #F97316;  /* Reserved for P0 tags, key deltas, and breaches */
  --status-ok:    #22C55E;
  --status-warn:  #EAB308;
  --status-alert: #EF4444;
}
```

- **Contrast Discipline**: Never place pure `#FFFFFF` text on pure `#000000` for body copy; keep body text on `#0F172A` / `#1E293B` surfaces to avoid eye strain.
- **Single-Hue Charts**: Render standard bar/line charts in one primary data hue (`--data-primary`); reserve accent/red strictly for threshold breaches or negative outliers.
- **Numeric Precision**: Apply monospace (`JetBrains Mono`, `Roboto Mono`, `SFMono-Regular`, monospace) for KPI figures, deltas, and financial columns.

---

## Step 3: Layout Blueprints by Template

### 1. Data Report (`report-data`)
- **Structure**: Optional fixed left outline (`200px`, hidden `< 900px` and in `@media print`) + main container (`max-width: 1080px`).
- **Required Blocks**: Hero summary header (title, date range, source, currency) -> KPI strip (`<= 6` cards) -> Sectioned evidence (inline SVG chart + compact sortable/striped table) -> Two-column conclusion (Root Cause | Financial Summary & P0/P1/P2 Action Table).

### 2. Operational Dashboard (`dashboard`)
- **Structure**: Full-width, no sidebar, high information density.
- **Required Blocks**: Top KPI row (`4–6` cards with delta badges) -> Split middle row (7D/30D sparkline trend | Red/Amber Anomaly Feed) -> Full-width detail table with tabular numbers.

### 3. Periodic Report (`report-periodic`)
- **Structure**: Single-column executive flow (`max-width: 960px`).
- **Required Blocks**: Period header + currency/FX note -> Core KPI cards (Actual vs. Target & WoW/MoM delta) -> Two-column Wins vs. Risks (`3` bullets each) -> Channel/SKU summary tables -> Prioritized Next-Period Plan.

### 4. Presentation / Slides (`presentation`)
- **Structure**: Fixed `16:9` (`1280x720px`) slide frames, 1 core conclusion per slide, bottom footer (`Section Title` left, `Slide #` right).
- **Density Limit**: Maximum `4` KPI cards per row or `1` chart + `3` concise takeaway bullets per slide; never paste raw multi-paragraph essays onto a slide.

### 5. Markdown Summary (`md-only`)
- **Structure**: H1 title + 1-line TL;DR blockquote -> Compact Markdown tables (`<= 6` columns) -> Bullet lists (`<= 1–2` lines per bullet) -> Action table.

### 6. Product Visuals (`product-visual`)
- **Structure**: Light Mode spec grid mapping each image slot (`Main`, `Slot 2–7`, `Video`, `A+ Modules`) with `Goal | Subject/Composition | Callout Copy (<= 8 words) | Visual Proof / Spec`. Enforce `<= 3` colors per image frame and alternate close-up detail shots with real-world usage scenarios.

---

## Step 4: HCI Visual & Readability Checklist (Mandatory Gate)

Verify every deliverable against these five HCI rules before finalizing:

| # | Rule | Pass Standard |
| :-: | :--- | :--- |
| **1** | **5-Second Hero Takeaway** | The top hero block answers **"What happened?"** and **"What needs action?"** within 5 seconds of scanning. |
| **2** | **Clear Information Hierarchy** | Strict flow: **Summary -> Data/Evidence -> Action Plan**. Never bury action items inside background paragraphs. |
| **3** | **Data-First Discipline** | Every claim cites an exact number, comparison baseline, date window, data source, and currency. Zero vague claims like "sales dropped significantly." |
| **4** | **3-Element Action Items** | Every action row specifies: **Priority (`P0/P1/P2`) | Owner | Concrete Action | Deadline** (plus expected metric impact when known). |
| **5** | **Clean SVG / Table Density & Visual Anchors** | `<= 6` KPI cards per row; `<= 7` columns per table; single-hue charts; reserve `🔴 / 🟡 / 🟢` or red/amber fills strictly for anomalies and threshold breaches (leave normal rows neutral). |

### Final Technical Self-Check (HTML Deliverables)
- [ ] Inline SVG charts include clear axis labels, units, and value annotations (no external CDN dependency required to render offline).
- [ ] Numbers use `tabular-nums`, consistent decimal places, and explicit currency symbols (never sum mixed currencies).
- [ ] Responsive breakpoint (`@media (max-width: 900px)`) collapses multi-column grids cleanly and hides sidebars.
- [ ] Print stylesheet (`@media print`) hides navigation chrome and forces readable dark-on-light contrast when printed.
