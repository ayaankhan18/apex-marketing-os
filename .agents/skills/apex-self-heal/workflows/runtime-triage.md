# Runtime Triage Protocol (`runtime-triage.md`)

Step-by-step operational procedure when any script or tool encounters an unhandled exception or non-zero exit code.

---

## Step 1: Traceback Isolation
1. Identify the failing file name and exact line number from the stderr output.
2. Inspect the input arguments passed to the script.
3. Check whether the failure stems from:
   - File system absence (missing folder or file).
   - Variable type mismatch (passing `None` to `os.path.join`).
   - Unhandled encoding (printing Unicode characters on Windows).
   - Missing CLI argument in `argparse`.

---

## Step 2: Idempotent Patching Standards
- **Defensive Defaulting:** Never allow `get_active_brand()` to cause downstream `TypeError`. Always wrap with `active_brand = brand or get_active_brand() or "unassigned"`.
- **Directory Auto-Creation:** Precede file write operations with `os.makedirs(os.path.dirname(filepath), exist_ok=True)`.
- **UTF-8 Hardening:** All open calls must explicitly pass `encoding="utf-8"`.
- **Console Reconfiguration:** Ensure Python scripts writing symbols (`₹`, `—`, `✓`) include:
  ```python
  import sys
  if hasattr(sys.stdout, "reconfigure"):
      try:
          sys.stdout.reconfigure(encoding="utf-8")
          sys.stderr.reconfigure(encoding="utf-8")
      except Exception:
          pass
  ```

---

## Step 3: Verification & Health Check
1. Re-run the failing command with the original inputs.
2. Execute `python scripts/self_heal.py` to ensure zero compilation or invariant regressions.
3. Continue the user's high-level task without asking the user to intervene.
