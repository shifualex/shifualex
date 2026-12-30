# Dual-Speed Bid Control Architecture (Quick-Reference Card) / 双速广告出价控制架构速查卡

> **Scope / 定位**：A 1-page generic control-loop architecture separating weekly strategic targets (**Slow Loop**) from bounded intraday/rolling bid adjustments (**Fast Loop**) inside `[bid_floor, bid_ceiling]`. Platform-agnostic and API-independent — apply via manual review queues, bulk sheets, or your own guarded automation.
>
> **Paired Tools / 配套工具**：[`01-clear-math-formulas.md`](01-clear-math-formulas.md) · [`../scripts/ad_search_term_triage.py`](../scripts/ad_search_term_triage.py) · [`../skills/amazon-ads-report-analysis/SKILL.md`](../skills/amazon-ads-report-analysis/SKILL.md)

---

## 1. Slow Loop vs. Fast Loop Separation / 慢环与快环分工

Raise and lower are two directions of **one single controller** operating under constraints set by the Slow Loop:

```text
Slow Loop (Weekly)  ──► Sets candidate pool, target position, acos_cap, cvr_baseline, [bid_floor, bid_ceiling]
                           │
                           ▼
Fast Loop (Rolling) ──► Adjusts BID ONLY inside [bid_floor, bid_ceiling]:
                        • Below target position + ACoS headroom + solid CVR  ──► Step RAISE (offense)
                        • Holding target position + clicks stable + high ACoS ──► Step LOWER (cost discovery)
                        • Position lost OR clicks breach click_guard          ──► ROLLBACK to prev_bid & LOCK
```

| Layer / 层级 | Cadence / 节奏 | Owns / 负责内容 | Never Touches / 严禁越权 |
| :--- | :--- | :--- | :--- |
| **Slow Loop / 慢环** | Weekly / 14–30d | Keyword pool selection, `target_position`, `acos_cap`, `cvr_baseline`, `tacos_target`, budget caps, negations & structural pauses | Intraday micro bid stepping |
| **Fast Loop / 快环** | 1–2h (high-volume) or rolling multi-day window (sparse terms) | Bounded bid raises, cost-floor lowering, rollback-and-lock on click/rank drop | Adding/pausing keywords, changing match types, overriding Slow Loop edits |

> **Sparse-Data Rule / 稀疏数据提醒**：True hourly stepping only works on high-traffic head terms. For typical long-tail keywords (`~1–3` clicks/day), evaluate the Fast Loop on a **rolling multi-day window** until click confidence is met.

---

## 2. Core Parameters Table / 核心参数速查表

| Parameter / 参数 | Default / 默认值 | Role & Trigger Logic / 作用与触发逻辑 |
| :--- | :--- | :--- |
| `check_interval_h` | `1–2h` *(or daily for sparse terms)* | Control evaluation interval |
| `conf_min_clicks` | `needed_clicks(cvr)` *(e.g. `>= 10–12`)* | Minimum click confidence threshold before moving bids |
| `step_raise` | **Large `+15%`** / **Mid `+10%`** / **Small `+5%`** | Tiered raise by ACoS headroom (`<= 50%` cap -> `+15%`; `<= 80%` -> `+10%`; `<= 100%` -> `+5%`; `> 100%` -> hold) |
| `step_lower` | **`-6%`** | Conservative fixed downward step for cost-floor discovery while defending rank |
| `tacos_damp` | `TACoS > target -> step × 0.5`<br>`TACoS > target × 1.3 -> 0` | Global P&L damping throttle; locks all raises when account/SKU TACoS breaches ceiling |
| `cvr_floor` | `baseline_cvr × 0.8` | Conversion quality gate; blocks bid raises if CVR falls below 80% of baseline |
| `click_guard` | `rolling_clicks >= baseline_clicks × 0.8` | Volume floor during lowering; breaching triggers immediate rollback to `prev_bid` |
| `acos_cap` | `= target_acos` | Hard ACoS ceiling above which no bid raises are permitted |
| `[bid_floor, bid_ceiling]` | Per-market / per-SKU band | Absolute hard clamp; bid can never exit this interval |
| `sat_eps` | `Δclicks <= +5%` | Saturation brake: if last action was `raise` and clicks rose `<= 5%`, stop raising |
| `cooldown_h` | `2h` *(or `N` cycles)* | Cooldown lock after rollback to prevent bid oscillation (whipsaw) |

---

## 3. Dual-Direction Decision Funnel / 双向决策漏斗

### A. Offense — 4-Gate Raise Funnel (加价四重门)
1. **Clicks / CTR Gate**: High impressions (`>= 50`) + `0` clicks -> **HOLD** (CTR/relevance issue, not a bid issue). Very low impressions (`< 50`) + `0` clicks -> small `+5%` wake-up probe only.
2. **Conversion Gate**: `CVR < cvr_floor` -> **HOLD** (never buy more traffic for a non-converting term).
3. **ACoS Headroom Step**: Pick `+15% / +10% / +5%` from `step_raise` tiers; if `ACoS > acos_cap`, **HOLD**.
4. **TACoS Throttle & Saturation Brake**: Apply `tacos_damp`; if prior raise yielded `Δclicks <= sat_eps`, **HOLD** (auction saturated). Clamp result to `bid_ceiling`.

### B. Defense — Position & Click-Floor Lowering (守位降价探底)
1. **Position Check**: If rank / Top-of-Search share drops below `target_position` -> **ROLLBACK** to `prev_bid` and **LOCK**.
2. **Click Guard**: If `rolling_clicks < baseline_clicks × click_guard` -> **ROLLBACK** to `prev_bid` and **LOCK** (you found the minimum clearing bid).
3. **Core Protection & Step Down**: If still holding position and volume, step down by `step_lower (-6%)` clamped to `bid_floor`. Core (`harvest`) keywords hold at `bid_floor` and are never auto-paused by the Fast Loop.

---

## 4. State Machine Concept (Explore / Exploit) / 状态机概念

For sparse keywords where tiny incremental steps converge too slowly, wrap each candidate keyword in a bounded state machine persisted per target (`last_bid`, `prev_bid`, `last_action`, `baseline_clicks`, `baseline_cvr`, `locked`, `cooldown_until`):

```text
  ┌─────────────────────────────────────────────────────────────────────┐
  ▼                                                                     │
HOLD ──(eligible & in peak window)──► PROBE ──► OBSERVE                 │
                                                   │                    │
                     ┌────(orders > 0 & ACoS OK)───┴───(0 orders × N)───┐
                     ▼                                                   ▼
                  SETTLE                                              RETREAT
         (step down to find min                                 (demote toward floor
          clearing bid & defend)                                 + enter COOLDOWN)
                     │                                                   │
                     └──────────────► COOLDOWN ◄─────────────────────────┘
                                         │
                                         └──(cooldown expired / Slow Loop review)──┘
```

- **Demote before delete / 降格不误杀**: When a probe gets clicks without orders on attempt 1, decay the test bid (e.g., `× 0.85`) for a longer low-cost observation window before demoting toward `bid_floor`; reserve permanent negation/pause for the Slow Loop.

---

## 5. Mandatory Safety Guardrails / 必须保留的 6 道安全护栏

| # | Guardrail / 护栏 | Rule / 硬规则 |
| :-: | :--- | :--- |
| **1** | **Daily Budget = Bankroll Cap** | Campaign/ad-group daily budgets cap maximum financial exposure; pair with `acos_cap` + `cvr_floor` so budget is not burned at poor efficiency. |
| **2** | **Hard `[floor, ceiling]` Clamp** | Reject and alert on any computed bid outside configured bounds. |
| **3** | **Single-Surface Conflict Resolution** | Before applying a Fast Loop edit, check whether a human or Slow Loop already edited that entity in the same cycle; skip on conflict (one decision surface per entity). |
| **4** | **Immutable `from -> to` Rollback Log** | Persist every bid change with timestamp, `from_bid`, `to_bid`, and reason so rollback always restores the exact `prev_bid`. |
| **5** | **Whipsaw Lock & Cooldown** | Enforce `locked` + `cooldown_h` after any rollback; never raise and lower the same target in back-to-back cycles. |
| **6** | **Preview-First Discipline** | Default to dry-run / preview diff -> human sign-off -> commit. Limit execution to a curated candidate pool, never the entire account blindly. |
