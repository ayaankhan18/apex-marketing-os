---
name: apex-self-heal
description: Autonomous Diagnostic, Self-Healing, and Error Recovery Operating System for Apex Marketing OS. Lives strictly inside .agents/skills/ as an internal engine skill to safeguard platform resilience. Detects non-zero script exit codes, unhandled exceptions, null-pointer references, missing system directories, corrupt brand bindings, and Windows encoding issues, executing deterministic, idempotent repairs without stalling or dumping raw tracebacks. Use when a command fails with Exit Code 1, when filesystem invariants are breached, or when explicitly requested to diagnose/repair system health.
metadata:
  tier: agent-engine
  canonical_dir: .agents/skills/apex-self-heal/
---

# Apex Autonomous Self-Healing Operating System (`apex-self-heal`)

An autonomous resilience and self-repair engine engineered to eliminate runtime friction, command crashes, and broken state. 

Unlike user-facing marketing skills (`apex-ads`, `apex-blog`, `apex-brand`, `apex-email`, `apex-social`, `apex-prompts`, `apex-research`, `apex-simulation`, `apex-strategy`) which reside in root `skills/`, `apex-self-heal` lives strictly inside `.agents/skills/` as an internal operational capability of the Antigravity AI Agent.

---

## 🛑 The Zero-Deflection Mandate

When any internal Python script, CLI tool, or background command exits with a non-zero status (Exit Code 1):
1. **Never Deflect to User:** Never paste raw Python tracebacks, apologize helplessly, or tell the user to manually debug shell commands.
2. **Never Stall Execution:** Intercept the error immediately, diagnose the root cause using the Diagnostic Playbooks, and apply an idempotent fix.
3. **Always Verify Resolution:** Execute the repair, run `python scripts/self_heal.py`, confirm exit code 0, and resume the user's workflow seamlessly.

---

## ⚡ Autonomous Trigger Matrix

Automatically activate this skill when encountering:

| Failure Pattern | Root Cause | Automated Recovery Action |
| :--- | :--- | :--- |
| `TypeError: expected str, bytes... not NoneType` | Script called when `active_brand` is `null` | Route to `skills/apex-brand` onboarding first, or require explicit `--brand <slug>`. Never create a dummy `brands/<brand_slug>/` folder. |
| `Misplaced skill directory in skills/ or .agents/skills/` | Cross-copied domain or engine skill | Run `python scripts/self_heal.py` to enforce the Two-Tier Boundary (`9 domain skills in skills/`, `2 engine skills in .agents/skills/`). |
| `FileNotFoundError: [Errno 2] No such file or directory` | Missing system directory or absent `.gitkeep` | Execute `heal_directory_structure()` via `scripts/self_heal.py`. |
| `unrecognized arguments: --flag` | CLI missing expected ergonomic alias (e.g. `--status`) | Add parameter to argparse with backward-compatible defaults. |
| `json.decoder.JSONDecodeError` in `.active_brand.json` | Corrupted active brand JSON binding | Execute `heal_active_brand_binding()` to reset safely to `{"active_brand": null}`. |
| `UnicodeEncodeError: 'charmap' codec can't encode...` | Windows console CP1252 default encoding | Inject `sys.stdout.reconfigure(encoding="utf-8")` at top of script. |
| `ModuleNotFoundError: No module named 'x'` | Environment python mismatch | Route script execution to Python 3.14 (`python`). |

---

## 📁 Internal Architecture & File Map

```
.agents/skills/apex-self-heal/
  SKILL.md                        Master Self-Healing Specification & Invariant Definitions
  workflows/
    runtime-triage.md             Step-by-step triage protocol for script failures and exit code 1
    invariant-repair.md           Automated recovery for directory trees, .gitkeeps, and JSON bindings
    script-patching.md            Standards for defensive fallback patching and syntax validation
```

- **Diagnostic Playbooks:** [runtime-triage.md](workflows/runtime-triage.md) · [invariant-repair.md](workflows/invariant-repair.md) · [script-patching.md](workflows/script-patching.md)

---

## 🛠️ Operational Execution Flow

```mermaid
flowchart TD
    A["Script/Tool Exits with Code 1"] --> B["Intercept Error & Isolate Traceback"]
    B --> C{"Failure Category"}
    C -->|"Missing Dir / File"| D["Restore via scripts/self_heal.py"]
    C -->|"Zero-Brand Null State"| E["Patch Fallback: 'or brand-scoped' + brand guards"]
    C -->|"Missing Flag / Alias"| F["Add CLI Arg / Alias Script"]
    C -->|"Windows Encoding"| G["Add UTF-8 Console Reconfigure"]
    D --> H["Execute 'python scripts/self_heal.py'"]
    E --> H
    F --> H
    G --> H
    H --> I{"Exit Code 0?"}
    I -->|"Yes"| J["Resume User Workflow Transparently"]
    I -->|"No"| K["Escalate to Deep Syntax Inspection"]
```

---

## 📋 Direct CLI Commands

- `python scripts/self_heal.py` — Run full automated invariant check, compilation test, and user workspace sync.
- `python scripts/manage_brand.py --status` — Check active brand health and channel bindings.
- `python scripts/bridge_user_workspace.py sync` — Align external user surface in `~/Downloads/Apex User/`.

---

## When to Activate

- Any internal Python script or CLI command exits with a non-zero code (`Exit Code 1`), or when running `python scripts/self_heal.py` to verify repository invariants.

## Anti-Patterns

- Never dump raw Python tracebacks to the user or abandon a task on `Exit Code 1` without diagnosing and repairing the root cause.
