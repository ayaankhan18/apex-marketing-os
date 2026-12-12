# Script Patching & Defensive Standards (`script-patching.md`)

Master defensive coding patterns and self-healing protocols to prevent the 5 Golden Traps across all Apex Marketing OS Python scripts and agents.

---

## The 5 Golden Traps & Automated Defense Patterns

### Trap 1: Zero-Brand Null Path Trap
- **Symptom:** `TypeError: expected str, bytes or os.PathLike object, not NoneType`
- **Root Cause:** Script executes before any brand is created (e.g., initial onboarding URL extraction), causing `get_active_brand()` to return `None`.
- **Defensive Standard:**
  ```python
  # Always provide an unassigned defensive fallback
  active_brand = brand or get_active_brand(base_dir) or "unassigned"

  # Guard brand-scoped writers
  if not brand:
      return  # Silently skip writing brand claims/memories until container exists
  ```

---

### Trap 2: CLI Flag & Alias Mismatch Trap
- **Symptom:** `error: unrecognized arguments: --status`
- **Root Cause:** User expects intuitive CLI inspection flags (`--status`, `--list`, `--current`) that were not bound in `argparse`.
- **Defensive Standard:**
  ```python
  parser.add_argument("--status", action="store_true", help="Alias for --current and active brand health")
  # Route --status to status display without throwing errors
  if args.status or args.current:
      show_active_brand_status(base_dir)
  ```
  Additionally, provide standalone shortcut scripts (e.g., `scripts/switch_brand.py`) that forward directly to the main script.

---

### Trap 3: Windows Console Encoding & Charmap Trap
- **Symptom:** `UnicodeEncodeError: 'charmap' codec can't encode character '\u20b9'` (₹, —, ✓)
- **Root Cause:** Windows cmd/powershell defaults to legacy CP1252 codepage instead of UTF-8.
- **Defensive Standard:**
  Inject the UTF-8 reconfigure standard at the very top of every CLI script:
  ```python
  import sys
  if hasattr(sys.stdout, "reconfigure"):
      try:
          sys.stdout.reconfigure(encoding="utf-8")
          sys.stderr.reconfigure(encoding="utf-8")
      except Exception:
          pass

  # All file I/O operations must explicitly enforce utf-8:
  with open(filepath, "r", encoding="utf-8", errors="replace") as f:
      ...
  ```

---

### Trap 4: Slide Scaling & Microscopic Typography Trap
- **Symptom:** PowerPoint slides export with tiny, unreadable 10pt text on massive canvases, or garish unstyled rectangles.
- **Root Cause:** Third-party templates (e.g. Canva) default to 20" x 11.25" canvas sizes while `python-pptx` hardcodes 10pt–12pt body text.
- **Defensive Standard:**
  - Enforce standard 16:9 Widescreen dimensions: `13.333" x 7.5"` (`Pt(13.333)` by `Pt(7.5)`).
  - Adopt strict typographic hierarchy:
    - Cover Title: `28pt–32pt Bold`
    - Slide Title: `22pt Bold`
    - Metric Callouts: `36pt–40pt Bold Accent`
    - Card Headers: `13.5pt–15pt Bold`
    - Body Bullets: `11pt–11.5pt Regular`
    - Tags / So-What Labels: `8.5pt–9pt Bold Secondary`
  - Dynamic Layout Engine: Auto-route content to 3-Card Grid, Split Comparison, Stat Triad, or Table based on slide density.

---

### Trap 5: Directory Invariant & `.gitkeep` Eviction Trap
- **Symptom:** `FileNotFoundError: [Errno 2] No such file or directory` after cloning a clean repository.
- **Root Cause:** Git does not track empty directories; folders like `temp/scratch/`, `.agents/training-output/`, or `scratch/` vanish.
- **Defensive Standard:**
  Run `python scripts/self_heal.py` on startup or pre-flight to auto-scaffold missing directories and plant `.gitkeep` anchors.
