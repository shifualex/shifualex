# 工具箱分步实操指引

[English](step-by-step-guide.md) | [简体中文](step-by-step-guide.zh-CN.md)

一份按「输入 → 命令/工具 → 输出 → 下一步文件」整理的 4 步可执行流程，按真实运营顺序串起本仓库全部 AI Agent Skills、CSV 模板与 Python 脚本。所有命令均在仓库根目录本地运行，仅需 **Python 3.9+**（零第三方依赖）。

---

## 第 1 步：查痛点与页面体检（VOC & Listing Audit）

- **输入**：
  - **VOC**：本地导出的 1–3 类原始反馈（平台 `1–3★` / `5★` 评论、含买家留言的 FBA 退货 CSV、Reddit / YouTube / Q&A 真实讨论）。
  - **页面体检**：商品页面文案或截图（标题、价格、评分、五点、各图位内容、A+、Q&A），配合上一步 VOC 报告。
- **工具**：在 Claude Code、Cursor、Codex 或 Antigravity 中载入对应 `SKILL.md` 并附上本地材料：
  1. 载入 [`skills/voc-pain-point-miner/SKILL.md`](../skills/voc-pain-point-miner/SKILL.md) 处理导出的评论与退货反馈。
  2. 载入 [`skills/listing-conversion-audit/SKILL.md`](../skills/listing-conversion-audit/SKILL.md) 评估页面与 VOC 匹配度。
- **输出**：
  - 5 维度 VOC 报告（高频痛点排序、正向卖点、需求缺口、退货归因、6–10 个买家高频问题）。
  - 只读 6 层转化体检表及 `P0` / `P1` / `P2` 修改清单。
- **下一步文件**：将竞品证据与关键词优先级同步到 [`templates/single-sku-annual-ops-workbook/`](../templates/single-sku-annual-ops-workbook/)，随后进入第 2 步核算盈亏底线。

---

## 第 2 步：填单品盈亏账与保本线

- **输入**：单一币种单品实数（实际成交价、平台佣金/FBA 费、含票 COGS、头程关税、退货/仓储/促销/汇损分摊、预期 TACoS、年度固定成本）。
- **工具与命令**：
  1. 先填写 [`templates/unit-economics-and-ad-loan-ledger.csv`](../templates/unit-economics-and-ad-loan-ledger.csv) 的 `Template Blank` 行，算出广告前全口径盈亏底线与推广借款授信上限（公式口径见 [`playbooks/01-clear-math-formulas.md`](../playbooks/01-clear-math-formulas.md)）。
  2. 本地运行脚本核验广告后贡献毛利率与月保本销量（测算示例：`$50` 单品、`34%` 广告前底线、`18%` TACoS、`$8.00` 单件贡献）：

```bash
# 1. 广告后贡献毛利率（扣固定费用前）
python3 scripts/clear_math_calc.py net-margin --pre-ad-margin 0.34 --tacos 0.18

# 2. 月保本销量（年固定成本 $18,000，单件贡献 $8.00）
python3 scripts/clear_math_calc.py breakeven --annual-fixed-cost 18000 --unit-gross-profit 8.00
```

*（`clear_math_calc.py` 任意子命令均可追加 `--json` 输出结构化 JSON。）*

- **输出**：`Post-Ad Net Margin (Pre-Overhead): 16.00% [HEALTHY_PRE_OVERHEAD]` · `Solopreneur Monthly Breakeven: 188 units/month (~6.25/day)`。
- **下一步文件**：带着核准后的售价与目标 ACoS 进入第 3 步算广告与分流搜索词。

---

## 第 3 步：算允许 CPC、可测词数与搜索词分流

- **输入**：第 2 步确定的售价与目标 ACoS、预期转化率（CVR）、日预算，以及包含 7 个必需列的本地 UTF-8 搜索词 CSV：
  `search_term,days_observed,impressions,clicks,spend,orders,sales`
  （格式样例见 [`scripts/sample_data/sample_search_terms.csv`](../scripts/sample_data/sample_search_terms.csv)。）
- **命令**：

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

- **输出**：`Max Allowable CPC: 1.50` · `Daily Testable Keywords: 4 keyword(s)` · `Kill-Click Threshold: 20 clicks`，以及按 3 个动作桶分类的搜索词报告：
  - **`STOP`**：满 `7` 天、`0` 单且点击数 `>=` 判死点击线 → 暂停或精准否定候选。
  - **`SCALE`**：满 `7` 天、`orders >= 2` 且 `ACoS <= target-acos` → 精准匹配扩量候选。
  - **`OBSERVE`**：不满 `7` 天、未达判死点击线、仅 1 单，或有转化但 `ACoS` 超标（自动给出目标 Max CPC 供下调竞价参考）。
- **下一步文件**：用 `--output-csv` 导出分流表，或直接把汇总结果送入第 4 步。

---

## 第 4 步：周度复盘与 12 个月同批复购追踪

- **输入**：基于 T-2 稳定数据的 7 天 / 30 天汇总（销售额、广告费、促销/寄样费、订单、会话数、库存可售天数）、第 2 步盈亏底线与第 3 步分流结果。
- **工具**：在 AI Agent 中载入 [`skills/clear-math-weekly-review/SKILL.md`](../skills/clear-math-weekly-review/SKILL.md) 并喂入上述周度导出。
- **输出**：只读红黄绿摘要（广告后贡献毛利、0 单花费占比、库存预警）及待人工确认的执行表（不自动改价或改竞价）。
- **下一步文件**：
  - 在 [`templates/cohort-repeat-purchase-tracker.csv`](../templates/cohort-repeat-purchase-tracker.csv) 记录已完整走完 30/90/180/365 天观察期的同批复购数据。
  - 在 [`templates/single-sku-annual-ops-workbook/`](../templates/single-sku-annual-ops-workbook/) 持续维护月度损益、实验记录与补货计划。
  - 每月结算对账对照 [`playbooks/02-hidden-profit-leaks-checklist.md`](../playbooks/02-hidden-profit-leaks-checklist.md) 核验各项费用。

---

## 验证本地环境

```bash
python3 -m unittest discover -s scripts/tests -v
```
