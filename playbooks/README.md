# Playbooks Index / 实战速查手册索引

Concise, verifiable reference docs (9 playbooks) for ecommerce unit economics, profit leaks, cycle positioning, terminology, 2025 US promo fees, dual-speed bid control, supply-chain inventory checks, retired-pattern evolutions, and hybrid AI agent org architecture.

---

## Tool Index — Find by Problem / 按问题直达对应手册

| What problem are you solving? / 你要解决什么问题？ | Open this file / 直接打开 | Paired Template / Script / 配套工具 |
| :--- | :--- | :--- |
| Calculate Max CPC, 0-order kill-click line, daily testable keywords, post-ad margin, or monthly breakeven / 算最高 CPC、0 单判死点击线、日可测词数、广告后净利或月保本销量 | [`01-clear-math-formulas.md`](01-clear-math-formulas.md) | `python3 scripts/clear_math_calc.py --help` |
| Find where cash is leaking across freight, returns, storage, promos, tax, or inventory turns (CCC) / 排查运费、退货、仓储、促销、税费与现金周转（CCC）暗坑 | [`02-hidden-profit-leaks-checklist.md`](02-hidden-profit-leaks-checklist.md) | [`../templates/unit-economics-and-ad-loan-ledger.csv`](../templates/unit-economics-and-ad-loan-ledger.csv) |
| Check market, platform, seller, and SKU lifecycle fit before committing launch budget / 判断市场、平台与单品周期定位，避免错配打法 | [`03-four-cycles-and-flywheel-map.md`](03-four-cycles-and-flywheel-map.md) | [`../guides/step-by-step-guide.md`](../guides/step-by-step-guide.md) |
| Align metric definitions across team & reports (`ACoS`, `TACoS`, `SQP`, `GEO`, `VOC`, `BRB`, `CCC`) / 统一团队与报表的核心指标定义口径 | [`04-ecommerce-growth-glossary.md`](04-ecommerce-growth-glossary.md) | [`../scripts/ad_search_term_triage.py`](../scripts/ad_search_term_triage.py) |
| Look up 2025 US Amazon Coupon, Deal, PED, Vine, Creator Connections, BRB, and Associates fee rules / 速查 2025 美国站 Coupon、Deal、PED、Vine、达人对接与联盟费率 | [`05-2025-us-promo-fees-quick-ref.md`](05-2025-us-promo-fees-quick-ref.md) | [`../templates/worst-case-unit-economics-illustrative.csv`](../templates/worst-case-unit-economics-illustrative.csv) |
| Design a slow-loop vs. fast-loop bounded bid controller with safety guardrails / 搭一套慢环定约束 + 快环有界步进调价的双速出价控制架构 | [`06-dual-speed-bid-control.md`](06-dual-speed-bid-control.md) | [`../skills/amazon-ads-report-analysis/SKILL.md`](../skills/amazon-ads-report-analysis/SKILL.md) |
| Plan a 200–500 unit test run, full lead time, safety stock, ROP, and supplier QA / 核对 200–500 件小批试单、完整交期、安全库存补货点与出货品控 | [`07-supply-chain-and-inventory-checklist.md`](07-supply-chain-and-inventory-checklist.md) | [`../templates/unit-economics-and-ad-loan-ledger.csv`](../templates/unit-economics-and-ad-loan-ledger.csv) |
| Review 5 retired ops patterns (ads, reporting, scraping, AI routing, listing) and what replaced them / 复盘 5 类已淘汰运营旧范式与当前替代架构 | [`08-evolution-and-retired-patterns.md`](08-evolution-and-retired-patterns.md) | [`06-dual-speed-bid-control.md`](06-dual-speed-bid-control.md) · [`../skills/weak-model-router/SKILL.md`](../skills/weak-model-router/SKILL.md) |
| Transition from ad-hoc AI chat to a guarded hybrid & multi-agent ops org (3-stage blueprint) / 规划从零散对话 AI 到混合过渡期与协同多 Agent 组织的 3 阶段演进与 4 条护栏 | [`09-hybrid-agent-org-playbook.md`](09-hybrid-agent-org-playbook.md) | [`../skills/weak-model-router/SKILL.md`](../skills/weak-model-router/SKILL.md) · [`08-evolution-and-retired-patterns.md`](08-evolution-and-retired-patterns.md) · [`06-dual-speed-bid-control.md`](06-dual-speed-bid-control.md) |

---

## Back to Root / 返回仓库入口

- [English README](../README.md) · [简体中文 README](../README.zh-CN.md)
- [2027 Step-by-Step Guide (EN)](../guides/step-by-step-guide.md) · [2027 实战分步指引 (ZH)](../guides/step-by-step-guide.zh-CN.md)
