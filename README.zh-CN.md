# 跨境老师傅（Shifu Alex）— 明白账与精益经营开源工具箱

**算清时间账、流量账和利润账，把生意做成可持续的正现金流。**

[English](README.md) | [简体中文](README.zh-CN.md)

《复购为王》《盈利为本》官方开源伴生工具箱 · 配套在线工具与直链下载见 [shifualex.com](https://shifualex.com)。

一套开源经营明白账工具箱：包含可复算公式手册、分析表格、纯本地零依赖 Python 脚本与通用 AI Agent Skills，把电商算账、排查与日常巡检变成清晰、可复用的工具。

后台有单并不自动等于赚到活钱——隐性费用、无账推广、慢周转库存与一次性冷流量，常常在不经意间吃掉净现金。这个仓库把算账公式、每周体检动作和可复用的 AI 巡检规则直接摊在桌面上，方便投钱之前先用计算器验证每一笔账。

> **推荐阅读入口（Start Here）**：直接按 **[《2027 跨境电商实战分步指引》](guides/step-by-step-guide.zh-CN.md)** 上手 —— 零返佣、开源 × AI 原生工作流（`目标 → 输入 → 命令/工具/Skill → 输出 → 下一步文件`），按 **选品调研 → 盈利测算与供应链风控 → 新品冷启动与广告投放 → 日常 AI 巡检与复购现金流 → 2027 零返佣开源工具清单** 串起全仓工具（另有 [English Version](guides/step-by-step-guide.md)）。

---

## 按问题找工具（Tool Index）

| 你要解决什么问题？ | 直接打开文件 / 运行命令 |
| :--- | :--- |
| 按标准流程从头串一遍选品、算账、投放与周度巡检 | [`guides/step-by-step-guide.zh-CN.md`](guides/step-by-step-guide.zh-CN.md) |
| 对比 `$18 / $39 / $59.90` 三档客单价的广告前与广告后利润空间（测算示例） | [`templates/worst-case-unit-economics-illustrative.csv`](templates/worst-case-unit-economics-illustrative.csv) |
| 速查 2025 美国站 Coupon、Deal、PED、Vine、达人对接与联盟基础费率 | [`playbooks/05-2025-us-promo-fees-quick-ref.md`](playbooks/05-2025-us-promo-fees-quick-ref.md) |
| 算允许最高 CPC、0 单判死点击线、日可测词数、广告后净利或月保本销量 | `python3 scripts/clear_math_calc.py --help` · [`playbooks/01-clear-math-formulas.md`](playbooks/01-clear-math-formulas.md) |
| 用 7 天归因 + 2 倍点击止损规则本地分流搜索词 CSV | `python3 scripts/ad_search_term_triage.py --input scripts/sample_data/sample_search_terms.csv --price 49.99 --target-acos 0.25` |
| 核算含税盈亏底线并给新品推广设“借—还”预算上限 | [`templates/unit-economics-and-ad-loan-ledger.csv`](templates/unit-economics-and-ad-loan-ledger.csv) |
| 排查 8 大隐藏利润暗坑与现金转换周期（CCC） | [`playbooks/02-hidden-profit-leaks-checklist.md`](playbooks/02-hidden-profit-leaks-checklist.md) |
| 搭一套“慢环定约束 + 快环有界步进调价”的双速广告出价控制架构 | [`playbooks/06-dual-speed-bid-control.md`](playbooks/06-dual-speed-bid-control.md) |
| 核对 200–500 件小批试单、完整交期、安全库存与补货点（ROP）及出货品控 | [`playbooks/07-supply-chain-and-inventory-checklist.md`](playbooks/07-supply-chain-and-inventory-checklist.md) |
| 复盘 5 类已淘汰运营旧范式（广告、日报、采集、AI 分层、Listing）与当前替代架构 | [`playbooks/08-evolution-and-retired-patterns.md`](playbooks/08-evolution-and-retired-patterns.md) |
| 规划从零散对话 AI 到混合过渡期与协同多 Agent 组织的 3 阶段演进与 4 条护栏 | [`playbooks/09-hybrid-agent-org-playbook.md`](playbooks/09-hybrid-agent-org-playbook.md) |
| 追踪 12 个月同批复购率与累计现金回正点 | [`templates/cohort-repeat-purchase-tracker.csv`](templates/cohort-repeat-purchase-tracker.csv) |
| 从评论、退货日志与社媒讨论里聚类买家痛点与复购钩子（AI Skill） | [`skills/voc-pain-point-miner/SKILL.md`](skills/voc-pain-point-miner/SKILL.md) |
| 投广告前按 6 层结构给商品详情页做转化体检（AI Skill） | [`skills/listing-conversion-audit/SKILL.md`](skills/listing-conversion-audit/SKILL.md) |
| 用八维拆解产出 11 项 Amazon Listing 策划与合规核查（AI Skill） | [`skills/amazon-listing-planner/SKILL.md`](skills/amazon-listing-planner/SKILL.md) |
| 分析本地 SP/SB/SD 广告 CSV/Excel 报告，输出 ACoS/ROAS 诊断与竞价/预算建议（AI Skill） | [`skills/amazon-ads-report-analysis/SKILL.md`](skills/amazon-ads-report-analysis/SKILL.md) |
| 按周做只读明白账与止损复盘（AI Skill） | [`skills/clear-math-weekly-review/SKILL.md`](skills/clear-math-weekly-review/SKILL.md) |
| 基于本地 CSV/Excel 先做时间口径校验再生成周报与月报（AI Skill） | [`skills/ecommerce-weekly-monthly-report/SKILL.md`](skills/ecommerce-weekly-monthly-report/SKILL.md) |
| 审计跨境产品认证（EU/US/UK/CN）、海关申报单证与平台政策红线（AI Skill） | [`skills/compliance-check/SKILL.md`](skills/compliance-check/SKILL.md) |
| 把机械提取/分类/格式化任务路由给本地或低成本小模型，保留强模型决策与验收（AI Skill） | [`skills/weak-model-router/SKILL.md`](skills/weak-model-router/SKILL.md) |
| 按输出类型路由双模视觉规范与 HCI 清单排版报告/看板/PPT（AI Skill） | [`skills/report-design-director/SKILL.md`](skills/report-design-director/SKILL.md) |

---

## 核心模块总览

| 模块 | 目录 | 解决什么真实卡点 | 3 秒上手 |
| :--- | :--- | :--- | :--- |
| **0. 2027 实战分步指引** | [`guides/`](guides/) | 4 步实战流程 + 2027 零返佣开源工具清单（选品调研 → 盈利与供应链风控 → 冷启动投放 → 日常 AI 巡检与复购）。 | 打开 [`step-by-step-guide.zh-CN.md`](guides/step-by-step-guide.zh-CN.md) |
| **1. 公开知识库骨架** | [`playbooks/`](playbooks/) | 9 份速查手册：可复算公式、8 暗坑与供应链品控清单、周期飞轮图、术语表、2025 美国站促销费率、双速出价架构、运营演进淘汰卡与混合式 AI Agent 组织架构卡。 | 打开 [`playbooks/README.md`](playbooks/README.md) |
| **2. 经营分析表格模板** | [`templates/`](templates/) | 直接套用单品年度运营 8 表样板、三档价位压力测算表、含税盈亏与广告“借—还”台账、12 个月复购追踪表。 | 打开 [`templates/README.md`](templates/README.md) |
| **3. 轻量本地脚本** | [`scripts/`](scripts/) | 零第三方依赖、不连任何店铺 API，一键算 5 条明白账公式并自动分流搜索词 CSV。 | `python3 scripts/clear_math_calc.py --help` |
| **4. 通用 AI Agent Skills** | [`skills/`](skills/) | 9 套独立规范，覆盖 VOC 聚类、详情页体检、Listing 策划、SP/SB/SD 广告分析、周度止损对账、周月报生成、跨境合规审计、弱模型路由与报告视觉排版。 | 将任意 `SKILL.md` 载入你的 AI Agent 工具 |

---

## 仓库目录结构

```text
shifualex/
├── README.md                                  # 英文主门面
├── README.zh-CN.md                            # 简体中文门面（当前文档）
├── LICENSE                                    # 代码与模板 MIT；指南、方法论与 Skills 采用 CC BY-NC-SA 4.0
├── guides/
│   ├── step-by-step-guide.md                  # 2027 Ecommerce Operations Step-by-Step Guide（英文版）
│   └── step-by-step-guide.zh-CN.md            # 2027 跨境电商实战分步指引（简体中文版）
├── playbooks/
│   ├── README.md                              # 按问题直达的手册速查索引（中英双语）
│   ├── 01-clear-math-formulas.md              # 5 条广告明白账公式 + 7 条盈亏底线公式（中英对照）
│   ├── 02-hidden-profit-leaks-checklist.md    # 8 个隐藏利润暗坑 + 现金流/供应链/合规自查清单
│   ├── 03-four-cycles-and-flywheel-map.md     # 电商四层周期论 + 排名/内容飞轮速查图谱
│   ├── 04-ecommerce-growth-glossary.md        # 跨境增长与流量核心术语中英速查表
│   ├── 05-2025-us-promo-fees-quick-ref.md     # 2025 美国站 Coupon、Deal、PED、Vine 与达人费率速查
│   ├── 06-dual-speed-bid-control.md           # 双速广告出价控制架构速查卡（慢环约束 + 快环有界步进）
│   ├── 07-supply-chain-and-inventory-checklist.md # 小批试单、交期拆解、补货点（ROP）与品控速查清单
│   ├── 08-evolution-and-retired-patterns.md   # 5 类已淘汰运营范式与当前替代架构速查卡
│   └── 09-hybrid-agent-org-playbook.md        # 混合式 AI Agent 组织架构速查卡（三阶段演进蓝图）
├── templates/
│   ├── README.md                              # 4 套表格的使用说明与口径提示
│   ├── unit-economics-and-ad-loan-ledger.csv  # 单品含税盈亏底线 + 流量“借—还”台账模板
│   ├── cohort-repeat-purchase-tracker.csv     # 12 个月同批复购率与累计现金流回正追踪表
│   ├── worst-case-unit-economics-illustrative.csv # $18 / $39 / $59.90 三档客单价单品经济压力测算示例
│   └── single-sku-annual-ops-workbook/        # 单品年度运营 8 表脱敏样板包（含教学模拟示例）
├── scripts/
│   ├── clear_math_calc.py                     # 5 条明白账公式 CLI 与函数库
│   ├── ad_search_term_triage.py               # 搜索词本地分流脚本（7 天归因 + 2 倍判死点击线）
│   ├── sample_data/sample_search_terms.csv    # 纯虚构脱敏测算示例 CSV
│   └── tests/test_scripts.py                  # 自动化单元测试（Python 标准库 unittest）
└── skills/
    ├── voc-pain-point-miner/SKILL.md             # 三源买家声音（VOC）聚类与痛点提炼规范
    ├── listing-conversion-audit/SKILL.md         # 商品详情页 6 层转化体检规范
    ├── amazon-listing-planner/SKILL.md           # 亚马逊八维拆解与 11 项 Listing 策划规范
    ├── amazon-ads-report-analysis/SKILL.md       # 亚马逊 SP/SB/SD 广告 CSV/Excel 报告分析规范
    ├── clear-math-weekly-review/SKILL.md         # 每周明白账与止损复盘规范
    ├── ecommerce-weekly-monthly-report/SKILL.md  # 跨平台电商周报与月报生成规范
    ├── compliance-check/SKILL.md                 # 跨境产品认证、海关申报与平台政策合规审计规范
    ├── weak-model-router/SKILL.md                # 弱模型分层路由与受控暂存 Worker 模式规范
    └── report-design-director/SKILL.md           # 报告与视觉输出双模设计及 HCI 规范
```

---

## 快速上手

### 1. 运行明白账计算器（Python 3.9+，零第三方依赖）

```bash
# 计算允许最高 CPC（测算示例：售价 $49.99、目标 ACoS 25%、转化率 12%）
python3 scripts/clear_math_calc.py cpc --price 49.99 --target-acos 0.25 --cvr 0.12

# 计算 0 单关键词否词前的判死点击线
python3 scripts/clear_math_calc.py kill-clicks --price 49.99 --target-acos 0.25 --cpc 1.25

# 计算小预算每天最多集中测试几个词
python3 scripts/clear_math_calc.py daily-keywords --daily-budget 30 --avg-cpc 1.20

# 计算广告后真实净利率 与 一人公司月保本销量
python3 scripts/clear_math_calc.py net-margin --pre-ad-margin 0.32 --tacos 0.18
python3 scripts/clear_math_calc.py breakeven --annual-fixed-cost 18000 --unit-gross-profit 12.50
```

### 2. 本地分流搜索词报表 CSV

强制执行两条纪律：先满 **7 天归因窗口**，再按 **2 倍单件目标广告费对应的点击数且 0 单** 决定是否止损，避免刚点几次就误杀潜力词，也避免只烧不出单的词一直流血。

```bash
python3 scripts/ad_search_term_triage.py \
  --input scripts/sample_data/sample_search_terms.csv \
  --price 49.99 \
  --target-acos 0.25
```

### 3. 运行单元测试验证

```bash
python3 -m unittest discover -s scripts/tests -v
```

### 4. 使用通用 AI Agent Skills

[`skills/`](skills/) 下的 9 个目录均为独立、干净的 `SKILL.md` 规范，可直接放进 Claude Code、Codex、Cursor 或你自己的 Agent 工作流中使用。只需喂入你导出的评论、退货、销量或广告 CSV，或粘贴产品资料，即可按统一标准输出结论：

- [`skills/voc-pain-point-miner/SKILL.md`](skills/voc-pain-point-miner/SKILL.md) — 三源买家声音（VOC）聚类与痛点提炼
- [`skills/listing-conversion-audit/SKILL.md`](skills/listing-conversion-audit/SKILL.md) — 商品详情页 6 层转化体检
- [`skills/amazon-listing-planner/SKILL.md`](skills/amazon-listing-planner/SKILL.md) — 八维素材拆解、11 项 Listing 策划与合规核查
- [`skills/amazon-ads-report-analysis/SKILL.md`](skills/amazon-ads-report-analysis/SKILL.md) — 本地 SP/SB/SD 广告 CSV/Excel 报告分析、关键词分流与竞价/预算建议
- [`skills/clear-math-weekly-review/SKILL.md`](skills/clear-math-weekly-review/SKILL.md) — 每周明白账与搜索词止损复盘
- [`skills/ecommerce-weekly-monthly-report/SKILL.md`](skills/ecommerce-weekly-monthly-report/SKILL.md) — 跨平台电商周报与月报生成（含第零原则时间/粒度/币种校验）
- [`skills/compliance-check/SKILL.md`](skills/compliance-check/SKILL.md) — 跨境产品认证、海关申报单证与平台政策合规审计
- [`skills/weak-model-router/SKILL.md`](skills/weak-model-router/SKILL.md) — 机械/提取任务路由到本地或低成本小模型，保留强模型决策与验收
- [`skills/report-design-director/SKILL.md`](skills/report-design-director/SKILL.md) — 输出类型路由、浅深双模视觉规范与 HCI 清单

- **分工原则**：**机器守规矩，人定方向。** AI 负责每日巡检、算账、聚类与标红异常；所有动钱的调价、加预算与下架动作，必须由人审核后拍板。

---

## 配套原则

1. **广告不是为了赚广告的钱，是为了买自然排名**：在成熟平台的广告费夹缝里，把一次性客户转化为复购客户，才是长期稳定盈利的出口。
2. **时间是优先成本**：不冒进（省资金成本），不拖沓（抓成功窗口），用清晰的数据标准替代情绪化操作。
3. **所有示例均可计算器复算**：仓库内所有演示数据均显式标注「测算示例 / *Illustrative Model*」，方便你替换成自己的真实结算单数据逐行核验。

---

## 延伸阅读与配套资源

| 资源 | 定位 | 包含内容 |
| :--- | :--- | :--- |
| **本开源仓库（免费）** | 执行工具箱 | 可本地运行的 Python 脚本、CSV/Excel 经营台账、AI Agent Skills 与公式速查表。 |
| **配套图书** | 完整体系 | 完整推导逻辑、69 张图表与全链路案例（中文《复购为王》+《盈利为本》；英文 *No Repeat, No Profit.*）。 |

- **在线明白账计算器、表格直链下载与图书主页**：[shifualex.com](https://shifualex.com)
- **X / Twitter**：[@shifualexxu](https://x.com/shifualexxu)

## 开源协议

- `scripts/` 与 `templates/`：**MIT License**（可自由用于自身业务与二次开发）
- `guides/`、`playbooks/` 与 `skills/`：**CC BY-NC-SA 4.0**（允许学习、署名分享与自用，禁止未经授权的商业搬运与打包售卖）

完整条款见 [`LICENSE`](LICENSE)。
