---
name: weak-model-router
description: >
  Generic multi-model routing pattern for delegating bounded, repetitive,
  evidence-verifiable text microtasks and 3-8 step staging worker jobs to fast,
  low-cost local or small models while keeping judgment, strategy, live writes,
  compliance, and final acceptance on stronger models or humans.
---

# Weak-Model Router Pattern / 弱模型路由与分层协同规范

## Purpose

Cut token spend and latency without sacrificing decision quality by routing mechanical, schema-verifiable tasks to smaller/cheaper models (e.g., local 7B–14B models or low-cost cloud tiers) while keeping strategic reasoning, ambiguity resolution, production mutations, and final sign-off on a strong coordinator model or human reviewer.

- **Coordinator stays in charge**: The parent workflow selects the task, prepares exact inputs, validates receipts, and decides whether to promote any output.
- **No silent escalation or guessing**: Missing or ambiguous evidence must produce `abstain`, `needs_review`, or `blocked` — never invented facts.

---

## Step 1: Choose the Lightest Execution Tier

Always pick the lowest-complexity tier that solves the step reliably:

| Tier | Execution Mode | When to Use | Examples |
| :-: | :--- | :--- | :--- |
| **0** | **Deterministic Script** | Zero semantic judgment required | CSV parsing, regex extraction, frontmatter splitting, math formulas, date/currency checks |
| **1** | **Single-Step Weak Model** | One bounded semantic operation with strict JSON schema | Classification, fixed-label tagging, structured field extraction, RAG snippet compression, single-field drafts |
| **2** | **Bounded Staging Worker (`3–8` steps)** | Repeatable multi-step lookup + approved script call + staging file output | Batch document triage, exception-list drafting, semantic duplicate candidate mining |
| **3** | **Strong Coordinator / Human** | Judgment, open-ended investigation, external writes, or final approval | Strategy, pricing/bid decisions, compliance sign-off, live API writes, visual evaluation |

> **Preprocess first**: Run deterministic parsing before calling any weak model. Normalize empty fields, slice relevant sections, hash source inputs, and assign numbered `evidence_id` handles so the weak model selects IDs rather than re-typing quotes.

---

## Step 2: Provider Precedence & Fallback Rules

Enforce deterministic routing between local and cloud small models:

1. **Local-first by default (`auto`)**: Try the local inference endpoint first (e.g., local Ollama / vLLM small model).
2. **Explicit cloud opt-in only**: Route to a secondary cloud small/mid model **only** when **all** of the following hold:
   - Local endpoint is unreachable or unavailable (connection/availability error).
   - The task profile explicitly sets `cloud_allowed: true`.
   - The runtime invocation explicitly passes an opt-in flag (e.g., `--allow-cloud`).
   - Credentials exist in local process environment variables (never hardcoded in repos, prompts, or CLI flags).
3. **Never retry logic failures on cloud**: If the local model returns a schema violation, missing evidence ID, or contract failure, **stop and return the failed receipt** — do not silently retry on cloud.
4. **Never leak secrets**: Keep API keys outside shared folders and vaults; never pass secrets to the model context or command-line arguments.

---

## Step 3: Allowed vs. Prohibited Task Boundaries

| Allowed (Weak Model / Staging Worker) | Prohibited (Must Stay on Strong Model / Human) |
| :--- | :--- |
| Fixed-label classification & triage | Live API writes, store edits, ad bid/budget commits |
| Evidence-quoted field extraction (`evidence_id`) | Unrestricted shell commands or model-authored scripts |
| Context & snippet compression (with fact-retention check) | Final legal, tax, or platform compliance approval |
| Semantic duplicate candidate flagging | Open-ended root-cause investigation & strategy |
| Single-field template drafting into staging | Modifying production files, databases, or source-of-truth docs |
| Calling pre-approved read-only/validation command IDs | Visual aesthetics judgment or business-effect attribution |

---

## Step 4: Controller-Owned Worker Contract (Tier 2 Only)

When delegating a repeatable `3–8` step job to a weak model, **the controller — never the model — owns tool execution and permissions**.

### Permitted Action Surface (5 Actions Max)
1. `search`: Fixed-string search strictly inside declared read-only root directories.
2. `read_file`: Bounded UTF-8 text read (e.g., `<= 200` lines per call, capped total chars).
3. `run_command`: Invoke **only** a pre-registered `command_id` whose exact `argv` array was built by the coordinator. The model cannot supply or append arguments.
4. `write_staging`: Atomic file write strictly inside a dedicated, isolated `staging_root` (disjoint from all read roots).
5. `finish`: Emit `completed`, `needs_review`, or `blocked` with observed evidence IDs and SHA-256 artifact hashes.

### Mandatory Safety Contract (Fail-Closed)
Reject any worker job unless all five flags are explicitly declared:

```json
{
  "job_id": "example-triage-2026-01-15",
  "objective": "Scan selected markdown reports, list schema inconsistencies in staging, and run validator.",
  "safety": {
    "risk_level": "low",
    "omissions_recoverable": true,
    "source_immutable": true,
    "staging_only": true,
    "allow_inference": false
  },
  "cloud_allowed": false,
  "allowed_read_roots": [
    { "id": "reports", "path": "/path/to/readonly/reports" }
  ],
  "staging_root": "/path/to/isolated/staging/example-triage-2026-01-15",
  "commands": [
    {
      "id": "validate_output",
      "argv": ["python3", "/path/to/validate.py", "/path/to/isolated/staging/example-triage-2026-01-15/out.json"],
      "timeout": 60,
      "env_keys": []
    }
  ],
  "limits": {
    "max_steps": 8,
    "max_read_chars": 12000
  }
}
```

### Hard Controller Enforcement Rules
- Reject path traversal (`..`), symlinks escaping roots, and arbitrary absolute paths from model output.
- Never execute with `shell=True`; block shell interpreters (`sh`, `bash`, `zsh`) and inline code flags (`python -c`).
- Cap total steps (`<= 8`) and tool output size; redact any declared `env_keys` values from captured stdout/stderr.
- Require every `write_staging` and `finish` payload to cite already-observed evidence references (`evidence_only_no_inference`).

---

## Step 5: Receipt Verification & Promotion Gate

Every weak-model call or worker run emits an immutable JSON receipt:

```json
{
  "job_id": "example-triage-2026-01-15",
  "provider": "local",
  "model": "small-local-model",
  "status": "passed | failed | needs_review | blocked",
  "steps_used": 4,
  "artifacts": [
    { "path": "staging/out.json", "sha256": "..." }
  ],
  "evidence_refs": ["ev_01", "ev_02"],
  "validation_exit_code": 0
}
```

### Acceptance Discipline
- Accept **only** `status == "passed"` for downstream inspection.
- **Boundary proof != business proof**: `status == "passed"` only proves schema compliance, tool confinement, and valid evidence pointers. The strong coordinator (or human reviewer) must still inspect artifact content, deterministic validation results, and domain rules before promoting staging output into production or source-of-truth files.
- Keep **one shared gateway** with modular JSON task profiles — do not spawn a separate custom writer or rogue agent per workflow.
