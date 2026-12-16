# Apex Marketing OS — Developer & Maintainer Guide (`docs/developer_guide.md`)

Complete engineering handbook for **maintainers and open-source contributors** developing new skills, scripts, validators, or releases for **Apex Marketing OS (`apex-marketing-os`)** — part of the **Apex Skills** series.

## Contents

- [1. Maintainer Quick Start (`scripts/dev_mode.py`)](#1-maintainer-quick-start-scriptsdev_modepy)
- [2. Non-Negotiable Architecture Rules](#2-non-negotiable-architecture-rules)
- [3. How to Add a New Tier A Domain Skill](#3-how-to-add-a-new-tier-a-domain-skill)
- [4. Testing, Validation & Readme Studio QA](#4-testing-validation--readme-studio-qa)
- [5. Release & Git Push Workflow](#5-release--git-push-workflow)
- [6. Licensing & Trademark Guidelines](#6-licensing--trademark-guidelines)

---

## 1. Maintainer Quick Start (`scripts/dev_mode.py`)

Never store working feature plans, harsh audit reports, release checklists, or throwaway test scripts inside public repository folders (`skills/`, `docs/`, or repo root). Instead, spin up the **100% gitignored `.dev/` workspace** with one command:

```bash
# 1. Bootstrap local developer workspace (.dev/INDEX.md, plans/, audits/, releases/, sandbox/)
python -B scripts/dev_mode.py init --feature <feature-slug>

# 2. Check version alignment, .gitignore guards, brand hygiene & active .dev/ files
python -B scripts/dev_mode.py status

# 3. Run the 4-part pre-push release gate (versions, hygiene, self_heal, 9/9 CI evals)
python -B scripts/dev_mode.py release-check

# 4. Wipe .dev/, temp/scratch/ & __pycache__/ in 1 click when finished
python -B scripts/dev_mode.py clean
```

### What Lives Inside `.dev/` (Gitignored — Invisible to End Users)

| Folder | Purpose |
|---|---|
| `.dev/INDEX.md` | Auto-generated navigation dashboard linking every active plan, audit, checklist & command |
| `.dev/plans/` | Feature specifications, skill architecture blueprints & upgrade plans (`_TEMPLATE_FEATURE_PLAN.md`) |
| `.dev/audits/` | Readme Studio diagnostics, harsh-editor audit reports & link/token audits |
| `.dev/releases/` | Release checklists & draft GitHub release notes (`_TEMPLATE_RELEASE_CHECKLIST.md`) |
| `.dev/sandbox/` | Temporary test scripts, adversarial linter tests & throwaway fixtures |

> **AI Agent Auto-Awareness:** Because Section 7 of [.agents/rules/AGENTS.md](../.agents/rules/AGENTS.md) codifies this workflow, any AI coding agent (Antigravity, Claude Code, Cursor, Codex, Windsurf) automatically bootstraps `.dev/` and keeps internal dev files out of public folders without needing repeated instructions.
>
> **Recommended Live Dev Companion — Readme Studio (Free):** Whenever you launch Developer Mode (`scripts/dev_mode.py init` or via your AI agent), it is recommended to connect **[Readme Studio (`https://readme.scribenovo.com`)](https://readme.scribenovo.com)** so you can inspect live routing graphs, link/token health scores, and line-by-line diffs seamlessly. Simply tell your agent **"connect Readme Studio"** and it will automatically publish/sync your live workspace and return your review URL.

---

## 2. Non-Negotiable Architecture Rules

Every PR or feature commit must preserve these core invariants (enforced automatically by [scripts/self_heal.py](../scripts/self_heal.py)):

1. **Strict Two-Tier Skill Boundary:**
   - **Tier A (`skills/`):** User-facing marketing domain skills (`apex-brand`, `apex-research`, `apex-strategy`, `apex-social`, `apex-email`, `apex-ads`, `apex-blog`, `apex-prompts`, `apex-simulation`). Never copy Tier A skills into `.agents/skills/`.
   - **Tier B (`.agents/skills/`):** Internal agent engine skills (`apex-interact`, `apex-self-heal`). Never copy Tier B skills into root `skills/`.
2. **Zero-Duplication Cross-Agent Entry Points:**
   - Root [SKILL.md](../SKILL.md), [AGENTS.md](../AGENTS.md), [CLAUDE.md](../CLAUDE.md), [GEMINI.md](../GEMINI.md), [.cursor/rules/apex-marketing-os.mdc](../.cursor/rules/apex-marketing-os.mdc), [.github/copilot-instructions.md](../.github/copilot-instructions.md), and [rules/AGENTS.md](../rules/AGENTS.md) are thin pointers/adapters only. All canonical rules live in [.agents/rules/AGENTS.md](../.agents/rules/AGENTS.md) and all intent routing lives in [ROUTING.md](../ROUTING.md). Never duplicate rules or copy Tier B skills into `skills/` (use `install.sh` / `install.ps1` to distribute only the 9 Tier A skills externally).
3. **100% Brand-Agnostic Engine:**
   - Zero hardcoded client names, domains, or unverified claims inside `skills/`, `scripts/`, `docs/`, or `evals/`.
   - Clean repository state always keeps `brands/.active_brand.json` set to `{"active_brand": null}` with zero client brand folders inside `brands/`.
4. **Hard Zero-Spend & No-Auto-Publish Safety:**
   - Paid ad and email workflows must never auto-publish live campaigns, alter bids/budgets, or fire live email blasts without explicit user approval.
5. **Prompt Vault Immutability:**
   - Files stamped `immutable: true` inside `.agents/prompt-library/vault/` must never be edited by automation or refactors.
6. **Zero Python Bytecode / Secret Leaks:**
   - Run scripts with `python -B` during development and never commit `.dev/`, `.readme-session.json`, `.env`, or `__pycache__/`.

---

## 3. How to Add a New Tier A Domain Skill

Follow this checklist whenever building a new marketing domain skill (for example, `apex-funnels`):

1. **Plan First in `.dev/`:**
   - Run `python -B scripts/dev_mode.py init --feature <feature-slug>` and draft your spec in `.dev/plans/<feature-slug>.md`.
2. **Create the Skill Package (`skills/<skill-slug>/`):**
   - `SKILL.md` with valid YAML frontmatter (`name` in kebab-case, `description` containing an explicit `"Use when..."` trigger cue), `## When to Activate`, `## Anti-Patterns`, and lean progressive-disclosure links to `workflows/`.
   - Modular `workflows/`, `frameworks/`, `templates/`, `platforms/`, `compliance/`, and `tools/mcp-requirements.md`.
3. **Add Governance & Operator Docs:**
   - Create `governance/<skill-slug>/` (`CHANGELOG.md`, `DECISION-LOG.md`, `OPERATING-STATE.md`, `README-USER.md`) and register it in [governance/README.md](../governance/README.md).
   - Create `docs/<domain>.md` and link it in [README.md](../README.md) and [docs/architecture.md](architecture.md).
4. **Add Channel Template (if applicable):**
   - Add `brands/channels.template/brand-<channel>.template.md` and `.agents/training-references/<channel>/HOW_TO_USE.md`.
5. **Wire Routing, Commands & Validators:**
   - Register intent routes in [ROUTING.md](../ROUTING.md), slash commands in [commands/COMMANDS.md](../commands/COMMANDS.md), and Tier A roster in [skills/README.md](../skills/README.md).
   - Add deterministic platform/policy validation in [scripts/validate_draft.py](../scripts/validate_draft.py) and winner promotion channel support in [scripts/manage_memory.py](../scripts/manage_memory.py).
6. **Add CI Evaluation Suite:**
   - Create `evals/golden_sets/<domain>_golden_set.json` and `evals/rubrics/<domain>_rubric.json`.
   - Confirm `python -B scripts/run_evals.py --all` discovers and passes the new suite at `100.0/100`.

---

## 4. Testing, Validation & Readme Studio QA

Before opening a PR or tagging a release, run all three verification layers:

```bash
# 1. Autonomous invariant, Two-Tier boundary & Python AST check (all 24 scripts)
python -B scripts/self_heal.py

# 2. Full CI regression suite across all domain golden sets & rubrics
python -B scripts/run_evals.py --all

# 3. Preview Git-ready hygiene without deleting anything
python -B scripts/cleanup_workspace.py --git-ready --dry-run
```

- **Adversarial Testing:** Write throwaway edge-case tests inside `.dev/sandbox/<feature>/` (e.g., testing forbidden claims, character overflows, or bold-colon Markdown edge cases against `validate_draft.py`) and verify Exit Code `1` on violations and Exit Code `0` on clean drafts.
- **Visual Routing & Link Health Audit:** Open the workspace in **[Readme Studio (`readme.scribenovo.com`)](https://readme.scribenovo.com)** to confirm `0` missing file references, `0` broken `#anchor` links, `0` orphaned Markdown files, and healthy token budgets across all entry files.

---

## 5. Release & Git Push Workflow

1. **Keep Versions Unified:**
   - For the initial public release, keep all files aligned at **`v1.0.0`**.
   - For future releases (`v1.0.1`, `v1.1.0`, `v2.0.0`), preview and sync SemVer across `plugin.json`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `SKILL.md`, and `README.md` with:
     ```bash
     python -B scripts/dev_mode.py bump <X.Y.Z> --dry-run
     python -B scripts/dev_mode.py bump <X.Y.Z>
     ```
2. **Run the Full Automated Pre-Push Gate:**
   ```bash
   python -B scripts/dev_mode.py release-check
   ```
   Confirm **`VERDICT: READY TO TAG & PUSH`** (all 4 gates passing).
3. **Clean Temporary Artifacts (Optional — `.dev/` Is Already Gitignored):**
   ```bash
   python -B scripts/dev_mode.py clean
   ```
4. **Verify `git status` & Push with Annotated Tag:**
   ```bash
   git status
   git add .
   git commit -m "Release v<X.Y.Z>: <concise summary>"
   git tag -a v<X.Y.Z> -m "Apex Marketing OS v<X.Y.Z>"
   git push -u origin main --tags
   ```

---

## 6. Licensing & Trademark Guidelines

- All contributions are licensed under the **Apache License, Version 2.0** ([LICENSE](../LICENSE)).
- Redistributors and forks must retain [LICENSE](../LICENSE) and [NOTICE](../NOTICE) intact per Apache-2.0 Section 4(d).
- Per Apache-2.0 Section 6 and [NOTICE](../NOTICE), software contributions do not grant trademark rights to **"Scribenovo"**, **"Readme Studio"**, **"Fahm"**, **"Apex Skills"**, or **"Apex Marketing OS"**.
