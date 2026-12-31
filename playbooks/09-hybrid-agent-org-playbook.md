# Hybrid Agent Organization Playbook (3-Stage Transition Blueprint) / 混合式 AI Agent 组织架构速查卡（三阶段演进蓝图）

> **Core Premise / 核心前提**：High-efficiency Agent orgs do not jump straight from manual work to full autonomy — they transition through a structured **Hybrid Phase** where deterministic scripts and AI handle repeatable execution while humans keep direction, exceptions, and approval gates.
>
> **Paired Tools / 配套工具**：[`../skills/weak-model-router/SKILL.md`](../skills/weak-model-router/SKILL.md) · [`08-evolution-and-retired-patterns.md`](08-evolution-and-retired-patterns.md) · [`06-dual-speed-bid-control.md`](06-dual-speed-bid-control.md)

---

## 1. 3-Stage Evolution Table / 三阶段演进对照表

| Stage / 阶段 | Operating Model / 运行模式 | Core Mechanism / 核心机制 | Strengths & Bottlenecks / 优势与瓶颈 |
| :-: | :--- | :--- | :--- |
| **Stage 1** | **Single Human + Ad-hoc AI**<br>单人 + 零散对话 AI | Chat-driven prompts, manual copy/paste between tools and spreadsheets | Fast prototyping; high noise, low repeatability, unlogged decisions |
| **Stage 2**<br>*(The Bridge)* | **Hybrid Transition**<br>混合过渡期（必经桥梁） | Deterministic scripts for fetching & validation; AI for drafting, triage & anomaly checks; explicit human-in-the-loop approval before any live write; single source of truth for logs/ledger | Auditable, low-risk velocity; exposes real edge cases before scaling autonomy |
| **Stage 3** | **Coordinated Multi-Agent Org**<br>协同多 Agent 组织 | Clear role separation (**Coordinator** / **Specialist Executors** / **Independent Read-Only Evaluator**); weak-model routing for mechanical tasks; event-driven handoffs instead of polling; strict read-back verification after writes | High throughput with bounded blast radius; requires mature schemas & guardrails proven in Stage 2 |

---

## 2. 4 Guardrails That Make the Hybrid Phase Work / 混合期跑通的 4 条核心护栏

| Guardrail / 护栏 | Operational Rule / 执行规则 | Failure Prevented / 拦截的故障 | Repo Reference / 仓库参考 |
| :--- | :--- | :--- | :--- |
| **Single-writer ledger**<br>单写者台账 | Only one designated coordinator or script mutates shared state, ledgers, or live configs; workers write strictly to staging outputs. | Conflicting edits, race conditions, and silent overwrites across agents. | [`06-dual-speed-bid-control.md`](06-dual-speed-bid-control.md) |
| **Executor never self-grades**<br>执行与验收分离 | Separate read-only evaluation from execution: an independent script or read-only evaluator verifies outputs against raw source evidence. | Self-confirming hallucinations, quiet schema drift, and unverified completion claims. | [`08-evolution-and-retired-patterns.md`](08-evolution-and-retired-patterns.md) |
| **Weak-model routing**<br>弱模型分层路由 | Route mechanical extraction, cleaning, tagging, and formatting to fast/cheap models; reserve strong models for strategy, exceptions, and approval. | Runaway token spend, slow turnaround, and inconsistent formatting. | [`../skills/weak-model-router/SKILL.md`](../skills/weak-model-router/SKILL.md) |
| **Preview-then-approve live writes**<br>写回先预览后审批 | Stay read-only by default and emit dry-run previews; require explicit human approval before live writes, then verify live state by read-back. | Unintended price/bid/inventory mutations and unconfirmed partial writes. | [`06-dual-speed-bid-control.md`](06-dual-speed-bid-control.md) · [`../skills/weak-model-router/SKILL.md`](../skills/weak-model-router/SKILL.md) |

---

## 3. Stage-Gate Graduation Checklist / 升级自动化前的 5 项门禁自检

Before promoting any workflow from Stage 1 -> Stage 2 or Stage 2 -> Stage 3, all 5 checks must be **Yes**:

- [ ] **Deterministic inputs & schema (`Yes / No`)**: Are raw inputs fetched and validated by deterministic scripts with fixed schemas before AI touches them?
- [ ] **Bounded blast radius (`Yes / No`)**: Are hard numeric limits (bid floors/ceilings, budget caps, cooldown locks) enforced in code rather than prompts? *(See [`06-dual-speed-bid-control.md`](06-dual-speed-bid-control.md))*
- [ ] **Single source of truth & audit trail (`Yes / No`)**: Does every run record a timestamped receipt in one single-writer ledger with reproducible inputs?
- [ ] **Independent read-only verification (`Yes / No`)**: Can an independent check verify staged outputs and post-write live state by read-back without trusting the executor's summary?
- [ ] **Tiered model routing & escalation (`Yes / No`)**: Are mechanical sub-steps routed to scripts or weak models, with explicit `blocked` / `needs_review` escalation instead of guessing? *(See [`../skills/weak-model-router/SKILL.md`](../skills/weak-model-router/SKILL.md) · [`08-evolution-and-retired-patterns.md`](08-evolution-and-retired-patterns.md))*
