---
name: compliance-check
description: >
  Standalone cross-border ecommerce compliance audit skill covering product
  certifications (EU/US/UK/CN), customs declaration and logistics documentation,
  and marketplace/DTC platform policies. Use before launching a new SKU, entering
  a new market, changing suppliers/materials, or responding to platform policy warnings.
---

# Cross-Border Compliance Audit / 跨境电商合规审计规范

## Purpose

Run a structured pre-launch or periodic compliance audit across three pillars — **Product Certification & Labeling**, **Customs & Logistics**, and **Platform / DTC Policies** — using standalone product specifications.

- **Risk-screening tool, not legal counsel**: Flags mandatory certifications, documentation gaps, and policy redlines early. Always confirm final HS classification, statutory tariff/de minimis rules, and test-lab scopes with a licensed customs broker, accredited lab, or compliance counsel before shipping.

---

## Trigger Conditions

Run this audit whenever any of the following occurs:
- Launching a new product or variation (especially electronics, batteries, toys, cosmetics, food-contact, textiles, or children's goods)
- Expanding into a new destination market (`EU` / `US` / `UK` / `CN` / other) or new sales channel
- Changing supplier, bill of materials (BOM), firmware/wireless module, or packaging/labeling
- Receiving a marketplace compliance notice, customs hold, or policy update

---

## Step 1: Collect Audit Intake Data

Confirm these fields before running the checklist (flag missing items as `UNVERIFIED — MUST CONFIRM`):

```text
Compliance Intake Checklist:
- [ ] Product name, function, and category
- [ ] Target market(s): EU / US / UK / CN / Other
- [ ] Sales channel(s): Amazon / eBay / AliExpress / DTC Storefront / Other
- [ ] Materials / chemicals / food-contact / battery / wireless modules (Wi-Fi, Bluetooth, RF)
- [ ] Intended age group (general adult vs. children <= 12 / <= 14 years)
- [ ] Unit FOB / declared transaction value & currency
- [ ] Country of origin (manufacturing location) & Incoterms (FOB / CIF / DDP)
```

---

## Step 2: Pillar 1 — Product Certification & Labeling Matrix

### Market Overview

| Market | Core Product Regimes | Mandatory Labeling & Representation | Tax / Registration |
| :--- | :--- | :--- | :--- |
| **EU** | CE (LVD / EMC / RED / MD / Toys), REACH (SVHC > 0.1% SCIP), RoHS, WEEE, GPSR | CE mark (`>= 5mm`), manufacturer + **EU Authorized Representative (EU Rep)** address, model/batch, `Made in ...`, local-language manual & warnings | VAT / IOSS (`<= €150` B2C), EPR (packaging, WEEE, batteries) |
| **US** | FCC (SDoC / ID), UL/ETL (safety), FDA (food/cosmetics/medical), CPSC / CPSIA (children's <= 12y), CA Prop 65 | English warnings, country of origin, permanent tracking label (children's), Prop 65 warning if applicable | State Sales Tax / Marketplace Facilitator rules |
| **UK** | UKCA (Great Britain; CE accepted for many goods—verify current scope), UK REACH, UK RoHS, UK GPSR | UKCA/CE mark, **UK Responsible Person / Rep** address, English technical docs & warnings | UK VAT (`<= £135` B2C rules) |
| **CN** | CCC (mandatory electrical/toys/safety), SRRC (RF/Bluetooth/Wi-Fi), NMPA (cosmetics), GB standards | Simplified Chinese label, product name, origin, local importer/agent info, standard code, Chinese manual | Customs Duty + Import VAT / CBEC rules |

### Category Quick-Check

| Category | EU | US | UK | CN |
| :--- | :--- | :--- | :--- | :--- |
| **Electronics / RF** | CE (LVD/EMC/RED), RoHS, WEEE | FCC (SDoC or Certification), UL/ETL | UKCA, RoHS, WEEE | CCC, SRRC |
| **Lithium Batteries** | UN38.3, MSDS, EU Battery Reg | UN38.3, MSDS, UL 2054/62133 | UN38.3, MSDS | UN38.3, MSDS, CCC (selected cells/packs) |
| **Toys / Children's** | CE, EN 71 series | CPSIA, ASTM F963, **CPC** (3rd-party lab) | UKCA, EN 71 | CCC, GB 6675 |
| **Cosmetics** | CPNP notification, CPSR | FDA MoCRA facility & product listing | SCPN notification | NMPA filing/registration |
| **Food / Food-Contact** | EU Food Contact (EC 1935/2004), LFGB | FDA facility reg, FSVP, FDA food-contact | UK FSA rules | GACC registration, GB food-contact |
| **Textiles / Apparel** | REACH (azo dyes/restricted), fiber label | FTC Care/Fiber label, CPSIA (if youth) | UK REACH, fiber label | GB 18401 safety class & label |

---

## Step 3: Pillar 2 — Customs & Logistics Compliance

### Core Customs Checklist
- [ ] **HS Code Accuracy**: Classify using the 6 General Rules of Interpretation (specific heading -> essential character -> last numerical heading); verify full 8–10 digit destination tariff code and any Section 301 / anti-dumping / countervailing duties.
- [ ] **Declared Value Integrity**: Declare true arm's-length transaction value (verify **CIF** vs. **FOB** customs valuation basis by market). Never under-declare, split shipments artificially to evade thresholds, or falsify freight/insurance lines.
- [ ] **De Minimis & Tax Thresholds**: Check current statutory rules before shipping (tariff and de minimis exemptions change frequently — verify live thresholds for EU `€150` IOSS, UK `£135`, and current US Section 321 / tariff rules with your broker).
- [ ] **Country of Origin (COO)**: Substantiate wholly obtained or substantial transformation (tariff shift / regional value content) before claiming preferential origin certificates (`CO`, `Form A`, `RCEP`, `EUR.1`, `USMCA`).
- [ ] **Prohibited / Restricted Screen**: Screen against destination import bans, sanctions, CITES wildlife/wood rules, and dual-use/hazmat restrictions.

### Mandatory Shipping Document Pack
- [ ] Commercial Invoice (seller/buyer legal names & addresses, invoice #/date, detailed English description, qty, unit & total value, currency, Incoterms, COO, HS code)
- [ ] Packing List (carton count, net/gross weight, dimensions)
- [ ] Bill of Lading (`B/L`) or Air Waybill (`AWB`)
- [ ] Certificate of Origin & applicable test reports / compliance certificates (CE DoC, FCC, CPC, UN38.3, MSDS)

---

## Step 4: Pillar 3 — Platform & DTC Policy Audit

| Channel | Key Account Health & Policy Redlines | Required Readiness Checks |
| :--- | :--- | :--- |
| **Amazon** | ODR `< 1%`, Late Shipment `< 4%`, Pre-fulfillment Cancel `< 2.5%`, Valid Tracking `> 95%`; zero review manipulation, zero IP/patent infringement, zero unverified medical/pesticide claims | Brand Registry trademark docs, category compliance docs (UL/CPC/UN38.3/MSDS), authentic invoices, A-to-Z response within 3 days |
| **eBay** | VeRO IP enforcement, strict item-condition accuracy (`New` / `Refurbished` / `Used`), truthful shipping & defect disclosure | Brand authorization or explicit `Compatible with` phrasing, original photos, clear return terms |
| **AliExpress** | Strict trademark/patent/copyright strikes, restricted/prohibited category bans, 5-day dispute response window | Verified brand authorization, original creatives, tracking proof |
| **DTC Storefront** | Privacy Policy, Terms of Service, Return/Refund Policy, Shipping Policy, Cookie Consent (EU GDPR 72h breach & DPA rules), PCI DSS / 3DS2 payment compliance | 14-day EU/UK statutory cooling-off disclosure, FTC claim substantiation (US), transparent total landed checkout pricing |

---

## Step 5: High-Risk Redline Matrix

| Risk Behavior | Severity | Typical Consequence |
| :--- | :---: | :--- |
| Under-declaring customs value or misclassifying HS code | 🔴 Critical | Fines, cargo seizure, importer-of-record audit/blacklist |
| Selling without required safety certification (CPC/FCC/CE/UN38.3) | 🔴 Critical | Listing suppression, inventory disposal/recall, civil/legal liability |
| Trademark, design/utility patent, or image copyright infringement | 🔴 Critical | Account suspension, funds freeze, TRO / litigation |
| Restricted listing claims (unverified medical, antimicrobial, eco claims) | 🔴 Critical | Automated listing takedown / regulatory penalty |
| Missing mandatory labels (origin, EU/UK Rep, Prop 65, suffocation) | 🟡 High | Customs hold, warehouse rejection, forced relabeling/return |
| Fake reviews, incentivized feedback, or multi-account linkage | 🔴 Critical | Permanent account ban |

---

## Output Format: Compliance Audit Report

Always return a structured report separating confirmed compliance from items needing verification or remediation:

```markdown
# Compliance Audit Report — [Product Name]

## 1. Audit Scope
- **Product**: [Name / Model / Key Materials or Modules]
- **Target Markets**: [EU / US / UK / CN]
- **Sales Channels**: [Amazon / eBay / DTC / ...]
- **Audit Date**: [YYYY-MM-DD]
- **Missing Inputs**: [None / list UNVERIFIED fields]

## 2. Audit Findings
### 🟢 Compliant / Confirmed
- [Requirement verified with document or spec]

### 🟡 Pending Verification (Action Before Shipment)
- [Item requiring lab quote, broker HS confirmation, or supplier doc]

### 🔴 Non-Compliant / High-Risk Blockers (Do Not Ship Until Resolved)
- [Mandatory certification, label, IP clearance, or platform redline gap]

## 3. Prioritized Remediation Plan
| Priority | Pillar | Action Required | Owner | Target Gate |
| :---: | :--- | :--- | :--- | :--- |
| P0 | Product / Customs / Platform | [Concrete fix] | [Supplier / Ops / Broker] | Before PO / Before Shipment / Before Listing |

## 4. Reference Standards & Verification Note
- [List applicable directives/standards by code, e.g., FCC Part 15, EN 71, CPSIA, EU GPSR]
- *Note: Final tariff classification, duty/de minimis eligibility, and lab test scope must be verified against current destination regulations by a licensed broker or accredited testing lab.*
```
