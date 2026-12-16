# 🔄 Apex Marketing OS (`apex-marketing-os`) — Safe Update & Upgrade Guide

This guide details how to update your Apex Marketing OS engine to the latest official release without risking your client data, custom brand settings, or generated deliverables.

## Contents

- [The Golden Rule: Your Data Is Never Overwritten](#the-golden-rule-your-data-is-never-overwritten)
- [Method 1: The Safe Side-by-Side Clone (Recommended for Major Releases)](#method-1-the-safe-side-by-side-clone-recommended-for-major-releases)
- [Method 2: In-Place Git Update (For Minor Upgrades)](#method-2-in-place-git-update-for-minor-upgrades)
- [Method 3: Instant Workspace Reset & Git-Ready Publish](#method-3-instant-workspace-reset--git-ready-publish)
- [4. Adding Future Skills & Maintaining the Two-Tier Boundary](#4-adding-future-skills--maintaining-the-two-tier-boundary)
- [5. Maintainer & Developer Mode (`scripts/dev_mode.py`)](#5-maintainer--developer-mode-scriptsdev_modepy)

---

## The Golden Rule: Your Data Is Never Overwritten

Your workspace is physically partitioned into three distinct planes:
1. **The Skill Engine (`skills/`, `scripts/`, `docs/`):** Universal, brand-agnostic SOPs and execution scripts maintained by the creator.
2. **The Creator Training Suite (`skills/apex-strategy/benchmarks/`):** Permanent gold-standard training decks, viral hooks, and SEO guides.
3. **The User Workspace (`brands/`, `.agents/training-references/`, and `~/Downloads/Apex User/`):** Your private client configurations, claims ledgers, memory logs, and client deliverables.

When upgrading, **Plane 3 is 100% protected.**

---

## Method 1: The Safe Side-by-Side Clone (Recommended for Major Releases)

When a major new release of Apex Marketing OS is published (e.g. `v1.0` $\rightarrow$ `v2.0`), the safest path is to clone the new release side-by-side on your computer.

### Step-by-Step Sequence:
1. **Clone the new version:**
   Download or git-clone the new repository into your computer's Downloads section:
   `Downloads/apex-marketing-os-v2/`
2. **Migrate your Brand Memory:**
   Copy your custom client containers from your old folder to the new folder:
   ```bash
   cp -r Old-Folder/brands/ Downloads/apex-marketing-os-v2/brands/
   ```
3. **Start working in the new folder:**
   Open `Downloads/apex-marketing-os-v2/` in Antigravity. All your client voices, learned rules, and claims ledgers will immediately load with the upgraded skill intelligence.
4. **Clean up when ready:**
   Your old folder remains completely untouched. Before deleting your old folder, verify you have not left any critical deliverables in `.agents/training-output/` or `~/Downloads/Apex User/outputs/`.

---

## Method 2: In-Place Git Update (For Minor Upgrades)

If you are running Apex Marketing OS as a Git repository and want to pull the latest creator improvements without creating a new folder:

```bash
# Preview incoming changes
python scripts/update_skills.py --dry-run

# Execute clean update
python scripts/update_skills.py
```

Because `brands/` and user deliverables are protected and isolated, Git updates **only** the skill SOPs and tools. Your client files, custom prompts, and past deliverables remain completely intact.

---

## Method 3: Instant Workspace Reset & Git-Ready Publish

If you have completed testing or client sprints and want to wipe all temporary test folders, cache cards, and scratch files in one shot:

```bash
# Clean test clutter, cache & temp files while keeping your saved client brands
python scripts/cleanup_workspace.py --all --keep-brands

# Full Git-ready reset before pushing a clean public release (also wipes custom client brands & resets active_brand to null)
python scripts/cleanup_workspace.py --git-ready
```
Or simply tell the AI in chat:
> *"Clean all test outputs, cache, and scratch files."*

This restores your workspace to a pristine, zero-clutter state while protecting all core skills, templates, scripts, and governance files.

---

## 4. Adding Future Skills & Maintaining the Two-Tier Boundary

1. **Two-Tier Directory Rule (`self_heal.py` Enforced):**
   - Place all user-facing marketing domain skills in root `skills/<new-skill>/SKILL.md` (with `## When to Activate` and `## Anti-Patterns` sections).
   - Keep `.agents/skills/` strictly for internal agent engine skills (`apex-interact`, `apex-self-heal`). Both directories are bridged automatically via `.agents/skills.json`.
2. **Automatic Channel & `apex-simulation` Inheritance:**
   - Adding a new channel template `brands/channels.template/brand-<channel>.template.md` causes `python scripts/manage_brand.py --status` to automatically track `<channel>_channel: READY vs NEEDS_FIRST_TIME_HARVEST`.
   - Every new skill automatically inherits the **Hard Brand-First Gate**, **Multi-Brand Product Catalog (`products.json` via `--add-product` & `--update-logo`)**, **Winner Promotion (`promote-winner` / `top-social-winners.md`)**, and **Universal Pre-Save `apex-simulation` (3-Second Scroll-Stopper) Gate** defined in `.agents/rules/AGENTS.md`.
3. **Cross-Agent Root Entry Pointers (Zero-Duplication Standard):**
   - Root [`SKILL.md`](../SKILL.md), [`AGENTS.md`](../AGENTS.md), [`CLAUDE.md`](../CLAUDE.md), [`GEMINI.md`](../GEMINI.md), [`.cursor/rules/apex-marketing-os.mdc`](../.cursor/rules/apex-marketing-os.mdc), [`.github/copilot-instructions.md`](../.github/copilot-instructions.md), and [`rules/AGENTS.md`](../rules/AGENTS.md) are thin entry pointers/adapters only — never duplicate canonical rules from [`.agents/rules/AGENTS.md`](../.agents/rules/AGENTS.md) or routing from [`ROUTING.md`](../ROUTING.md). Use `install.sh` / `install.ps1` when deploying Tier A skills into external agent folders.

---

## 5. Maintainer & Developer Mode (`scripts/dev_mode.py`)

When pulling the repo fresh to add a new skill, run internal audits, test new scripts, or cut a new Git release without polluting end-user folders:

```bash
# 1. Spin up the 100% gitignored .dev/ workspace (creates .dev/INDEX.md, plans/, audits/, releases/, sandbox/)
python -B scripts/dev_mode.py init --feature apex-funnels

# 2. Check active dev files, version alignment & .gitignore guards
python -B scripts/dev_mode.py status

# 3. Bump SemVer consistently across plugin.json, .claude-plugin/*, SKILL.md & README.md
python -B scripts/dev_mode.py bump 1.1.0 --dry-run
python -B scripts/dev_mode.py bump 1.1.0

# 4. Run full pre-push gate (version alignment + hygiene + self_heal.py + 9/9 CI evals)
python -B scripts/dev_mode.py release-check

# 5. Wipe .dev/, temp/scratch/ & __pycache__/ in 1 click when finished
python -B scripts/dev_mode.py clean
```
