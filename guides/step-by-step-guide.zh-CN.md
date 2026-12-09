# 2027 跨境电商实战分步指引（开源工具 × AI 工作流）

[English](step-by-step-guide.md) | [简体中文](step-by-step-guide.zh-CN.md)

面向 2027 年跨境电商日常经营的开源 × AI 原生操作指南，替代过时的 2018 返佣式教程——零返佣链接、不连任何店铺 API、纯本地零依赖运行（**Python 3.9+**）。按真实经营先后顺序拆成 4 步实操 + 1 份开源工具清单，每一步严格执行：**目标 → 输入 → 可运行命令/工具/Skill → 输出 → 下一步文件**。

## 快速导航

| 环节 | 核心动作 | 对应本地开源工具与文件 |
| :--- | :--- | :--- |
| **[第 1 步](#第-1-步选品调研周期核对--三源-voc--竞品页面体检)** | 选品调研｜周期核对 × 三源 VOC × 竞品页面体检 | `03-four-cycles-and-flywheel-map.md`、`voc-pain-point-miner`、`listing-conversion-audit` |
| **[第 2 步](#第-2-步盈利测算与供应链风控先定利润--三流时间差--首批控量)** | 盈利测算与供应链风控｜先定利润 × 三流时间差 × 首批控量 | `unit-economics-and-ad-loan-ledger.csv`、`02-hidden-profit-leaks-checklist.md`、`clear_math_calc.py` |
| **[第 3 步](#第-3-步新品冷启动与广告投放允许-cpc--借还台账--搜索词分流)** | 新品冷启动与广告投放｜允许 CPC × 借还台账 × 搜索词分流 | `clear_math_calc.py`、`ad_search_term_triage.py`、`sample_search_terms.csv` |
| **[第 4 步](#第-4-步日常-ai-巡检与复购现金流周度复盘--12-个月复购--年度台账)** | 日常 AI 巡检与复购现金流｜周度复盘 × 12 个月复购 × 年度台账 | `clear-math-weekly-review`、`cohort-repeat-purchase-tracker.csv`、`single-sku-annual-ops-workbook/` |
| **[2027 工具清单](#2027-零返佣开源工具清单)** | 2027 零返佣开源工具清单 | 本地 Python 脚本 + 表格模板 + AI Skills + `shifualex.com` |

---

## 第 1 步：选品调研｜周期核对 × 三源 VOC × 竞品页面体检

- **目标**：下单备货前，先判定品类与单品所处周期，再从三类真实买家数据挖出痛点与复购切口，并完成首页竞品及自身详情页体检。
- **输入**：品类阶段观察笔记、导出的 `1–3★` / `5★` 评论、含买家留言的 FBA 退货日志、社区讨论（Reddit / YouTube 评论 / Q&A），以及首页竞品或拟上架详情页文案与截图。
- **工具 / Skill**：
  1. 对照 [`playbooks/03-four-cycles-and-flywheel-map.md`](../playbooks/03-four-cycles-and-flywheel-map.md) 判定市场、平台与单品周期阶段。
  2. 在 Claude Code、Cursor、Codex 或 Antigravity 中载入 [`skills/voc-pain-point-miner/SKILL.md`](../skills/voc-pain-point-miner/SKILL.md) 处理三源反馈。
  3. 载入 [`skills/listing-conversion-audit/SKILL.md`](../skills/listing-conversion-audit/SKILL.md) 结合首页文案与 VOC 报告做页面体检。
- **输出**：
  - 周期阶段判定（新品期 / 推广期 / 销售期 / 衰退期对应打法）。
  - 按优先级排序的 5 维度 VOC 报告（高频痛点、正向卖点、复购配件/耗材切口、退货归因、6–10 个高频买家问题）。
  - 只读 6 层转化体检表及 `P0` / `P1` / `P2` 修改清单。
- **下一步文件**：将竞品证据与关键词优先级同步到 [`templates/single-sku-annual-ops-workbook/`](../templates/single-sku-annual-ops-workbook/)，随后进入第 2 步核定盈亏底线与首批风险。
- **配套阅读**：完整方法与案例见《复购为王》第 1–7 章 / *No Repeat, No Profit.* Ch. 1–7 · [shifualex.com](https://shifualex.com)

---

## 第 2 步：盈利测算与供应链风控｜先定利润 × 三流时间差 × 首批控量

- **目标**：打工厂定金前，先锁死含税全口径盈亏底线、核查三流时间差与现金周转，并把首批备货量与合规风险关进笼子。
- **输入**：单一币种实数——实际成交价、平台佣金与履约费、含票采购成本（COGS）、头程关税与入库配置费、退货/仓储/促销/汇损分摊、交期与账期、预期 TACoS、年度固定成本。
- **可运行命令 / 工具**：
  1. 填写 [`templates/unit-economics-and-ad-loan-ledger.csv`](../templates/unit-economics-and-ad-loan-ledger.csv) 的 `Template Blank` 行（公式口径见 [`playbooks/01-clear-math-formulas.md`](../playbooks/01-clear-math-formulas.md)）。
  2. 对照 [`playbooks/02-hidden-profit-leaks-checklist.md`](../playbooks/02-hidden-profit-leaks-checklist.md) 执行 8 暗坑与供应链现金流核查：
     - **先定利润**：先验证含税广告前毛利能否覆盖目标 TACoS 与固定开销，算不过关不下单。
     - **三流时间差（`CCC = DIO + DSO − DPO`）**：把库存周转天数（货流）、平台 14 天回款与预留（资金流）、工厂应付账期（账流）对表核算，防止活钱锁死在海运货柜。
     - **首批控量与合规前置**：新品首批严控在 `45–60` 天可售量，供应商 MOQ 优先锁通用原料而非季节成品；专利/认证/税务与透明合规头程事前计入成本。
  3. 本地运行脚本核验广告后贡献毛利率与月保本销量（测算示例：`$50` 单品、`34%` 广告前底线、`18%` TACoS、`$8.00` 单件贡献、`$18,000/年` 固定成本）：

```bash
# 1. 广告后贡献毛利率（扣固定费用前）
python3 scripts/clear_math_calc.py net-margin --pre-ad-margin 0.34 --tacos 0.18

# 2. 月保本销量（年固定成本 $18,000，单件贡献 $8.00）
python3 scripts/clear_math_calc.py breakeven --annual-fixed-cost 18000 --unit-gross-profit 8.00
```

*（`clear_math_calc.py` 任意子命令均可追加 `--json` 输出结构化 JSON。）*

- **输出**：
  - 含税全口径盈亏底线、冷启动推广借款授信上限与控量后的首批采购计划。
  - `Post-Ad Net Margin (Pre-Overhead): 16.00% [HEALTHY_PRE_OVERHEAD]` · 月保本销量 `188 units/month (~6.25/day)`。
- **下一步文件**：带着核准后的售价、目标 ACoS 与广告授信上限进入第 3 步。
- **配套阅读**：完整财务账本与 8 个隐性漏损见《盈利为本》第 1–5 章 · [shifualex.com](https://shifualex.com)

---

## 第 3 步：新品冷启动与广告投放｜允许 CPC × 借还台账 × 搜索词分流

- **目标**：用数学锁死新品冷启动“借—还”广告风险——算出允许最高 CPC 与每日可测词数，并在本地按 7 天归因 + 2 倍判死点击线自动分流搜索词。
- **输入**：第 2 步确定的利润底线与目标 ACoS、预期转化率（CVR）、日预算，以及导出的 7 列 UTF-8 搜索词报表 CSV（`search_term,days_observed,impressions,clicks,spend,orders,sales`；格式样例见 [`scripts/sample_data/sample_search_terms.csv`](../scripts/sample_data/sample_search_terms.csv)）。
- **可运行命令 / 工具**：

```bash
# 1. 允许最高 CPC（售价 $50，目标 ACoS 25%，转化率 12%）
python3 scripts/clear_math_calc.py cpc --price 50 --target-acos 0.25 --cvr 0.12

# 2. 每日可测词数（日预算 $50，平均 CPC $1.25）
python3 scripts/clear_math_calc.py daily-keywords --daily-budget 50 --avg-cpc 1.25

# 3. 0 单 2 倍判死点击线（售价 $50，目标 ACoS 25%，CPC $1.25）
python3 scripts/clear_math_calc.py kill-clicks --price 50 --target-acos 0.25 --cpc 1.25

# 4. 本地搜索词分流（可选参数：--min-days 7 --multiplier 2.0 --output-csv triage_out.csv --json）
python3 scripts/ad_search_term_triage.py \
  --input scripts/sample_data/sample_search_terms.csv \
  --price 50 \
  --target-acos 0.25
```

- **输出**：
  - `Max Allowable CPC: 1.50` · `Daily Testable Keywords: 4 keyword(s)` · `Kill-Click Threshold: 20 clicks`。
  - 本地 3 桶分流报告：
    - **`STOP`**：满 `7` 天、`0` 单且点击数 `>=` 判死点击线 → 暂停或精准否定候选。
    - **`SCALE`**：满 `7` 天、`orders >= 2` 且 `ACoS <= target-acos` → 精准匹配扩量候选。
    - **`OBSERVE`**：不满 `7` 天、未达判死点击线、仅 1 单，或有转化但 `ACoS` 超标（自动给出目标 Max CPC 供下调竞价参考）。
  - 广告“借—还”余额登记至 [`templates/unit-economics-and-ad-loan-ledger.csv`](../templates/unit-economics-and-ad-loan-ledger.csv)。
- **下一步文件**：用 `--output-csv` 导出分流表，送入第 4 步做周度 AI 巡检。
- **配套阅读**：排名飞轮与广告借还账见《复购为王》第 8–12 章 & 《盈利为本》第 8 章 · [shifualex.com](https://shifualex.com)

---

## 第 4 步：日常 AI 巡检与复购现金流｜周度复盘 × 12 个月复购 × 年度台账

- **目标**：每周跑一次只读 AI 异常巡检并由人拍板，按完整成熟窗口追踪 12 个月同批复购回本，持续沉淀单品全年可审计经营台账。
- **输入**：基于 `T-2` 稳定数据的 7 天 / 30 天销售额、广告花费、促销/寄样费、会话数、库存可售天数、第 3 步搜索词分流输出、走完 `30 / 90 / 180 / 365` 天观察期的首单买家批次与月度结算单。
- **工具 / Skill 与模板**：
  1. 在 Claude Code、Cursor、Codex 或 Antigravity 中载入 [`skills/clear-math-weekly-review/SKILL.md`](../skills/clear-math-weekly-review/SKILL.md) 输出红黄绿异常摘要（严禁无审核自动调价或改竞价）。
  2. 在 [`templates/cohort-repeat-purchase-tracker.csv`](../templates/cohort-repeat-purchase-tracker.csv) 更新已成熟批次复购数据（未成熟批次不混入分母）。
  3. 在 [`templates/single-sku-annual-ops-workbook/`](../templates/single-sku-annual-ops-workbook/) 维护月度损益、实验复盘、关键词评分、竞品追踪与补货节奏（口径见 [`templates/README.md`](../templates/README.md)），并每月对照 [`playbooks/02-hidden-profit-leaks-checklist.md`](../playbooks/02-hidden-profit-leaks-checklist.md) 核对结算费用。
- **输出**：
  - 只读红黄绿周报摘要（广告后贡献毛利、0 单花费占比、库存预警）与待人工确认执行表。
  - 12 个月同批客户回本时间线、复购累计净贡献台账与单品全年经营档案。
- **下一步文件**：按季度将复购回本与单变量实验结论反哺回第 1 步，驱动下一轮详情页迭代、产品升级或复购配件上新。
- **配套阅读**：12 个月复购与现金流回正见《复购为王》第 14–15 章 / *No Repeat, No Profit.* Ch. 13–15 · [shifualex.com](https://shifualex.com)

---

## 2027 零返佣开源工具清单

零返佣链接、零强制付费 SaaS 捆绑。每个经营环节直接对应本仓库可免费本地运行的开源工具与 [shifualex.com](https://shifualex.com) 在线免费入口：

| 经营环节 | 本地开源工具（本仓库免费直用） | 配套免费入口 |
| :--- | :--- | :--- |
| **1. 选品调研与页面体检** | [`playbooks/03-four-cycles-and-flywheel-map.md`](../playbooks/03-four-cycles-and-flywheel-map.md) · [`skills/voc-pain-point-miner/SKILL.md`](../skills/voc-pain-point-miner/SKILL.md) · [`skills/listing-conversion-audit/SKILL.md`](../skills/listing-conversion-audit/SKILL.md) | 适配 Claude Code / Cursor / Codex / Antigravity |
| **2. 盈利测算与供应链风控** | [`scripts/clear_math_calc.py`](../scripts/clear_math_calc.py) · [`templates/unit-economics-and-ad-loan-ledger.csv`](../templates/unit-economics-and-ad-loan-ledger.csv) · [`playbooks/01-clear-math-formulas.md`](../playbooks/01-clear-math-formulas.md) · [`playbooks/02-hidden-profit-leaks-checklist.md`](../playbooks/02-hidden-profit-leaks-checklist.md) | [shifualex.com](https://shifualex.com) 在线明白账计算器 |
| **3. 新品冷启动与搜索词分流** | [`scripts/clear_math_calc.py`](../scripts/clear_math_calc.py) · [`scripts/ad_search_term_triage.py`](../scripts/ad_search_term_triage.py) · [`scripts/sample_data/sample_search_terms.csv`](../scripts/sample_data/sample_search_terms.csv) | 纯本地 Python 3.9+ CLI（离线、零 API Key） |
| **4. 日常周度 AI 巡检** | [`skills/clear-math-weekly-review/SKILL.md`](../skills/clear-math-weekly-review/SKILL.md) · [`playbooks/04-ecommerce-growth-glossary.md`](../playbooks/04-ecommerce-growth-glossary.md) | 只读 AI 标红异常 + 人工拍板 |
| **5. 12 个月复购与年度经营台账** | [`templates/cohort-repeat-purchase-tracker.csv`](../templates/cohort-repeat-purchase-tracker.csv) · [`templates/single-sku-annual-ops-workbook/`](../templates/single-sku-annual-ops-workbook/) · [`templates/README.md`](../templates/README.md) | [shifualex.com](https://shifualex.com) 表格模板免翻墙直链下载 |

---

## 验证本地环境

```bash
python3 -m unittest discover -s scripts/tests -v
```
