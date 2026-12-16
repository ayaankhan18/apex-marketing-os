<div align="center">

# Apex Marketing OS (`apex-marketing-os`)

### *The Cross-Agent, Deterministic Chief Marketing Officer Operating System · Part of the **Apex Skills** Series*

**9 Domain Skills · 2 Autonomous Engine Skills · 24 Python Validators & Compilers · Zero Hallucinations · Zero Unapproved Spend**

<p align="center" style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px;"><a href="plugin.json" style="display:inline-block;"><img src="https://img.shields.io/badge/version-1.0.0-5b46e8?style=for-the-badge" alt="Version 1.0.0" style="display:inline-block;margin:0;" /></a> <a href="LICENSE" style="display:inline-block;"><img src="https://img.shields.io/badge/License-Apache_2.0-f59e0b?style=for-the-badge" alt="License Apache 2.0" style="display:inline-block;margin:0;" /></a> <a href="skills/README.md" style="display:inline-block;"><img src="https://img.shields.io/badge/skills-9_Tier_A_+_2_Tier_B-10b981?style=for-the-badge" alt="9 Tier A + 2 Tier B Skills" style="display:inline-block;margin:0;" /></a> <a href="scripts/run_evals.py" style="display:inline-block;"><img src="https://img.shields.io/badge/CI_Evals-9%2F9_Suites_100%25-059669?style=for-the-badge" alt="CI Evals 9/9 Passing" style="display:inline-block;margin:0;" /></a> <a href="SKILL.md" style="display:inline-block;"><img src="https://img.shields.io/badge/Agents-Antigravity_%7C_Claude_%7C_Cursor_%7C_Codex-0f172a?style=for-the-badge" alt="Works with Antigravity, Claude Code, Cursor, Codex" style="display:inline-block;margin:0;" /></a> <a href="https://readme.scribenovo.com" style="display:inline-block;"><img src="https://img.shields.io/badge/Built_With-Readme_Studio_(Free)-7c3aed?style=for-the-badge" alt="Built with Readme Studio" style="display:inline-block;margin:0;" /></a> <a href="https://fahm.scribenovo.com" style="display:inline-block;"><img src="https://img.shields.io/badge/Ad_Math-Fahm_481_Formulas_(Free)-2563eb?style=for-the-badge" alt="Ad Math by Fahm" style="display:inline-block;margin:0;" /></a></p>

<p align="center"><a href="#quick-start-60-seconds">Quick Start</a> · <a href="#the-11-skill-operating-suite">The 11-Skill Suite</a> · <a href="#cross-agent-architecture">Cross-Agent Boot</a> · <a href="#production-guardrails">Safety Guardrails</a> · <a href="#documentation-and-manuals">Manuals &amp; CLI</a> · <a href="#workspace-hygiene-and-git-ready-reset">Git-Ready Reset</a></p>

</div>

---

> [!TIP]
> **Built & Audited with [Readme Studio](https://readme.scribenovo.com) — 100% Free:**  
> This entire multi-skill operating system was mapped, health-scored, and refined using **[Readme Studio (`readme.scribenovo.com`)](https://readme.scribenovo.com)**. If you are building AI skills, agent playbooks, or technical docs, try **[readme.scribenovo.com](https://readme.scribenovo.com)** completely free for live visual routing graphs, token-budget diagnostics, and two-way Highlight-to-Comment agent collaboration.

**Apex Marketing OS** turns **Antigravity, Claude Code, Cursor, OpenAI Codex, Gemini CLI, Windsurf, and GitHub Copilot** into a disciplined, multi-brand Chief Marketing Officer. Instead of bloated mega-prompts and generic AI copy, it enforces **Progressive Disclosure**, **Physical Multi-Brand Isolation**, a **Verified Claims Ledger**, **Hard Zero-Spend Ad/Email Safety**, **Deterministic Paid-Media Math via [Fahm](https://fahm.scribenovo.com)**, and **24 Python Validators**.

## Contents

- [Cross-Agent Architecture](#cross-agent-architecture)
- [The 11-Skill Operating Suite](#the-11-skill-operating-suite)
- [Quick Start (60 Seconds)](#quick-start-60-seconds)
- [Production Guardrails](#production-guardrails)
- [Dual-Plane Repository Layout](#dual-plane-repository-layout)
- [Workspace Hygiene and Git-Ready Reset](#workspace-hygiene-and-git-ready-reset)
- [Documentation and Manuals](#documentation-and-manuals)
- [Built With Scribenovo Tools](#built-with-scribenovo-tools)
- [License](#license)

---

## Cross-Agent Architecture

One canonical source of truth. Zero duplicated folders across agents. Thin root pointers auto-boot every major AI coding agent directly into [ROUTING.md](ROUTING.md) and [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md):

```mermaid
flowchart LR
  subgraph Entry["Zero-Duplication Root Entry Pointers & Plugin Bridges"]
    AG["AGENTS.md · GEMINI.md\nAntigravity · Gemini · Codex · Windsurf"]
    CL["CLAUDE.md · .claude-plugin/\nClaude Code & Marketplace"]
    ED[".cursor/ · .github/ · rules/\nCursor · Copilot · Global Plugin"]
    SK["SKILL.md\nSingle-Skill Loader · Readme Studio"]
  end

  subgraph Core["Single Source of Truth"]
    RT["ROUTING.md\nMaster Intent Switchboard"]
    RL[".agents/rules/AGENTS.md\nBrand Gate · Zero-Spend · Claims"]
  end

  subgraph Skills["Progressive-Disclosure Skills"]
    TA["Tier A (skills/)\n9 Domain Marketing Skills"]
    TB["Tier B (.agents/skills/)\napex-interact · apex-self-heal"]
  end

  subgraph Output["Dual-Plane Verification & Delivery"]
    PY["24 Python Engines\nvalidate_draft · run_evals · self_heal · dev_mode"]
    US["~/Downloads/Apex User/\nClient Dropzone & Deliverables"]
  end

  AG & CL & ED & SK --> RT & RL
  RT --> TA & TB
  TA & TB --> PY --> US
```

| Root Entry / Adapter File | Auto-Loaded By | Canonical Target |
|---|---|---|
| [SKILL.md](SKILL.md) | Single-folder skill installs, Claude Desktop, [Readme Studio](https://readme.scribenovo.com) | [ROUTING.md](ROUTING.md) & [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) |
| [AGENTS.md](AGENTS.md) | Antigravity, Cursor, OpenAI Codex, Windsurf, OpenCode, Cline, Roo | [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) & [ROUTING.md](ROUTING.md) |
| [CLAUDE.md](CLAUDE.md) | Claude Code | [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) & [ROUTING.md](ROUTING.md) |
| [GEMINI.md](GEMINI.md) | Gemini CLI / Antigravity (`@AGENTS.md` import) | [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) & [ROUTING.md](ROUTING.md) |
| [.cursor/rules/apex-marketing-os.mdc](.cursor/rules/apex-marketing-os.mdc) | Cursor (on-demand rule) | [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) & [ROUTING.md](ROUTING.md) |
| [.github/copilot-instructions.md](.github/copilot-instructions.md) | GitHub Copilot | [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) & [ROUTING.md](ROUTING.md) |
| [rules/AGENTS.md](rules/AGENTS.md) | Antigravity Global Plugin Mode (`~/.gemini/config/plugins/`) | Scoped bridge to [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md), [ROUTING.md](ROUTING.md) & Tier B |
| [.claude-plugin/](.claude-plugin/marketplace.json) | Claude Code `/plugin marketplace add` | [skills/](skills/) (9 Tier A domain skills) |

---

## The 11-Skill Operating Suite

### Tier A — 9 User-Facing Marketing Domain Skills (`skills/`)

| # | Skill | What It Executes | Manual |
|---:|---|---|---|
| 1 | **[apex-brand](skills/apex-brand/SKILL.md)** | 3-source live browser brand extraction (`Website <-> Social <-> Docs`), Brand DNA, 6 CMO voice archetypes, logo/SKU catalog & claims ledger | [docs/brand.md](docs/brand.md) |
| 2 | **[apex-research](skills/apex-research/SKILL.md)** | Live browser competitor teardowns, 1-to-5 star review mining, Schwartz awareness mapping & 10-Archetype VoC Angle Banks | [docs/research.md](docs/research.md) |
| 3 | **[apex-strategy](skills/apex-strategy/SKILL.md)** | 9-step CSO consulting continuum, TAM/SAM/SOM, "So What?" test, 70/20/10 channel mix, Google Slides / `.pptx` boardroom decks & gated handoffs | [docs/strategy.md](docs/strategy.md) |
| 4 | **[apex-social](skills/apex-social/SKILL.md)** | Viral hooks, 24 post skeletons, Reels/Shorts storyboards, Canva/Photoshop/HTML Carousel Studio (`1080x1350` PNG & LinkedIn PDF) | [docs/social_media.md](docs/social_media.md) |
| 5 | **[apex-email](skills/apex-email/SKILL.md)** | Automated lifecycle flows (Welcome, Cart, Launch, Win-Back), newsletters, plain-text B2B cold outbound, ESP/Gmail plugins & deliverability checks | [docs/email.md](docs/email.md) |
| 6 | **[apex-ads](skills/apex-ads/SKILL.md)** | Meta 3-2-2 packs, Google Search RSAs (`15x30ch`/`4x90ch`) & PMax, TikTok UGC scripts, LinkedIn B2B ads, policy shield & **[Fahm](https://fahm.scribenovo.com)** CFO math | [docs/ads.md](docs/ads.md) |
| 7 | **[apex-blog](skills/apex-blog/SKILL.md)** | 2,500+ word SEO & AEO/GEO pillar articles, Ayan Mode reasoning, separated JSON-LD `schema.json` & multi-channel repurposing | [docs/blog.md](docs/blog.md) |
| 8 | **[apex-prompts](skills/apex-prompts/SKILL.md)** | 6-pillar system prompts, coding-agent & agentic playbooks, multimodal image/video/audio craft, token compression & immutable vault | [docs/prompts.md](docs/prompts.md) |
| 9 | **[apex-simulation](skills/apex-simulation/SKILL.md)** | 5-persona adversarial market council (`CMO`, `Media Buyer`, `Psychologist`, `Skeptical Buyer`, `Compliance`) auto-wired as a pre-save gate | [docs/simulation.md](docs/simulation.md) |

### Tier B — 2 Internal Agent Engine Skills (`.agents/skills/`)

| # | Engine Skill | Responsibility | Manual |
|---:|---|---|---|
| 1 | **[apex-interact](.agents/skills/apex-interact/SKILL.md)** | Central inter-skill dispatch bus, handoff contracts, dynamic prompt routing & evidence-hierarchy contradiction guard | [docs/interact.md](docs/interact.md) |
| 2 | **[apex-self-heal](.agents/skills/apex-self-heal/SKILL.md)** | Zero-deflection error recovery, Two-Tier boundary enforcement, directory/brand self-repair & Python AST verification | [docs/flow.md](docs/flow.md) |

---

## Quick Start (60 Seconds)

### 1. Pull & Install for Your Agent

Choose **Workspace Mode** (full CMO workstation) or **Global Plugin / Skill Mode** (use inside any existing project):

| Platform / Mode | 1-Command Install | Scope Loaded |
|---|---|---|
| **Dedicated Workspace** *(Recommended)* | `git clone https://github.com/ayaankhan18/apex-marketing-os.git` | Full OS (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/`, `.github/`) |
| **Antigravity Global Plugin** | `git clone https://github.com/ayaankhan18/apex-marketing-os.git ~/.gemini/config/plugins/apex-marketing-os` *(or `./install.sh --target antigravity-plugin` / `.\install.ps1 -Target antigravity-plugin`)* | Full OS + scoped [`rules/AGENTS.md`](rules/AGENTS.md) + 9 Tier A skills + Tier B bridge |
| **Claude Code Marketplace** | `/plugin marketplace add ayaankhan18/apex-marketing-os` then `/plugin install apex-marketing-os@apex-skills` | 9 Tier A domain skills via [`.claude-plugin/`](.claude-plugin/marketplace.json) |
| **1-Command Tier A Installer** *(macOS/Linux/Git Bash)* | `./install.sh --target <agents\|claude\|gemini-config\|gemini\|cursor\|project> [--link]` | Copies or symlinks only the 9 Tier A skills from `skills/` |
| **1-Command Tier A Installer** *(Windows PowerShell)* | `.\install.ps1 -Target <agents\|claude\|gemini-config\|gemini\|cursor\|project> [-Link]` | Copies or links only the 9 Tier A skills from `skills/` |
| **Cross-Agent Skills CLI** | `npx skills add ayaankhan18/apex-marketing-os` | Cross-agent skill loader discovery |

#### Option A — Dedicated Workspace (Recommended)
Clone the repository, install Python dependencies, and open `apex-marketing-os/` in **Antigravity, Claude Code, Cursor, Codex, Gemini CLI, Windsurf, or GitHub Copilot**:

```bash
git clone https://github.com/ayaankhan18/apex-marketing-os.git
cd apex-marketing-os
pip install -r requirements.txt
```

#### Option B — Global Plugin or Standalone Skills Mode
- **Antigravity Global Plugin (Recommended for cross-project full OS):**
  ```powershell
  # Windows PowerShell
  git clone https://github.com/ayaankhan18/apex-marketing-os.git "$HOME\.gemini\config\plugins\apex-marketing-os"
  python -m pip install -r "$HOME\.gemini\config\plugins\apex-marketing-os\requirements.txt"
  ```
  ```bash
  # macOS / Linux
  git clone https://github.com/ayaankhan18/apex-marketing-os.git ~/.gemini/config/plugins/apex-marketing-os
  pip install -r ~/.gemini/config/plugins/apex-marketing-os/requirements.txt
  ```
  *(Or run `agy plugin install https://github.com/ayaankhan18/apex-marketing-os` — start a new conversation or check **Customizations -> Installed** for the newly added plugin to load.)*
- **Standalone Global Skills (9 Tier A skills only — preserves Two-Tier boundary):**
  ```bash
  # macOS / Linux / Git Bash (add --link to symlink instead of copy)
  ./install.sh --target gemini-config   # ~/.gemini/config/skills
  ./install.sh --target claude          # ~/.claude/skills
  ./install.sh --target cursor          # ~/.cursor/skills
  ./install.sh --target agents          # ~/.agents/skills
  ```
  ```powershell
  # Windows PowerShell (add -Link to symlink/junction instead of copy)
  .\install.ps1 -Target gemini-config
  .\install.ps1 -Target claude
  ```

### 2. Verify System Health & Run Full 9-Domain CI
```bash
# Verify directory invariants, Two-Tier skill boundary (9 Tier A + 2 Tier B), and all 24 Python scripts
python scripts/self_heal.py

# Run all 9 domain golden-set evaluation suites (ads, blog, brand, email, prompts, research, simulation, social, strategy)
python scripts/run_evals.py --all
```

### 3. Start Working (Natural Language or Slash Commands)
Just describe your goal — or use any shortcut from [commands/COMMANDS.md](commands/COMMANDS.md):
- *"Onboard my brand from https://example.com"* -> triggers `apex-brand` Brand-First Gate & live cross-channel harvest
- *"Build a 9-step marketing strategy and boardroom deck"* -> triggers `apex-strategy`
- *"Write a 5-email welcome sequence and 4-touch B2B cold outbound"* -> triggers `apex-email`
- *"Build a Meta 3-2-2 pack, Google Search RSA, and run a Fahm ROAS & Break-Even CPA report"* -> triggers `apex-ads` + [Fahm](https://fahm.scribenovo.com)
- *"Create a 7-slide LinkedIn carousel with our product packshot"* -> triggers `apex-social` + Sovereign SKU Packaging

---

## Production Guardrails

| Guardrail | What It Guarantees |
|---|---|
| **Hard Brand-First Gate** | Never writes generic copy when `brands/.active_brand.json` is `null`; onboards real Brand DNA, logo, SKUs & channel overlays once and binds silently forever. |
| **Zero-Hallucination Claims Ledger** | Every `%`, `$`, `x`, or customer metric must verify against `brands/<brand_slug>/claims_ledger.json` (`scripts/validate_draft.py` exits `1` on unverified stats). |
| **Hard Zero-Spend & No-Auto-Publish Rule** | Even when Meta Ads, Google Ads, TikTok Ads, LinkedIn Ads, Gmail, or ESP plugins are connected, the agent **never publishes live paid campaigns, alters budgets/bids, spends money, or blasts live email lists** without explicit human command. |
| **Deterministic Ad Math via [Fahm](https://fahm.scribenovo.com)** | Offloads CM3/CM4 contribution margin, Break-Even ROAS, COD RTO leakage, Hill-curve Peak Profit Spend Caps, 90-day Working Capital float, and Backward Budget sizing to Fahm's 481-formula engine via live browser (with a Tier 1A upgrade slot ready for the future Fahm MCP). |
| **Sovereign Physical SKU Packaging** | Never prompts pure text-to-image tools to hallucinate branded product bottles or labels; composites real packshots from `~/Downloads/Apex User/reference/<brand_slug>/products/` via `canva` / `photoshop` MCP. |
| **Pre-Save `apex-simulation` & Policy Gate** | Every deliverable passes adversarial persona red-teaming + deterministic email spam/deliverability and Meta/Google ad policy checks before saving. |

---

## Dual-Plane Repository Layout

Apex Marketing OS physically separates the **brand-agnostic execution engine** (Plane 1: this repo) from **private client files & deliverables** (Plane 2: `~/Downloads/Apex User/`):

```text
apex-marketing-os/
├── SKILL.md                         # Root orchestrator entry (single-skill loaders & Readme Studio)
├── AGENTS.md                        # Universal agent pointer (Antigravity, Cursor, Codex, Windsurf, Copilot)
├── CLAUDE.md                        # Claude Code entry pointer
├── GEMINI.md                        # Gemini CLI / Antigravity root pointer (@AGENTS.md)
├── ROUTING.md                       # Master intent-to-skill dispatch switchboard
├── plugin.json                      # Plugin metadata, keywords & suggested slash prompts (v1.0.0)
├── install.sh                       # Cross-agent 1-command installer (macOS / Linux / Git Bash)
├── install.ps1                      # Cross-agent 1-command installer (Windows PowerShell)
├── .claude-plugin/                  # Claude Code marketplace & plugin manifests (plugin.json + marketplace.json)
├── .cursor/rules/                   # On-demand Cursor rule pointer (apex-marketing-os.mdc)
├── .github/                         # GitHub Copilot repository pointer (copilot-instructions.md)
├── rules/                           # Scoped Antigravity Global Plugin adapter (rules/AGENTS.md)
├── skills/                          # Tier A — 9 brand-agnostic marketing domain skills
│   ├── apex-ads/                    # Paid ads (Meta, Google RSA/PMax, TikTok, LinkedIn) & Fahm CFO reporting
│   ├── apex-blog/                   # 2,500+ word SEO & AEO/GEO pillar production + JSON-LD schema
│   ├── apex-brand/                  # Brand DNA onboarding, voice mimicry & multi-SKU catalog
│   ├── apex-email/                  # Lifecycle flows, launches, newsletters, B2B cold outbound & deliverability
│   ├── apex-prompts/                # 6-pillar prompt architecture, model playbooks & guardrails
│   ├── apex-research/               # Live browser competitor teardowns, review mining & 10-Archetype Angles
│   ├── apex-simulation/             # 5-persona adversarial market council & pre-save gate
│   ├── apex-social/                 # Carousels, Reels scripts, LinkedIn/X/Threads & HTML Carousel Studio
│   └── apex-strategy/               # 9-step CSO continuum, dossiers & boardroom decks
├── .agents/                         # Tier B engine skills (apex-interact, apex-self-heal), rules, vault & cache
├── brands/                          # Isolated per-brand containers + brand/channel/claims templates
├── scripts/                         # 24 deterministic Python engines (validators, compilers, evals, self-heal, dev_mode)
├── evals/                           # 9 domain golden sets + 9 scoring rubrics (100% CI coverage)
├── governance/                      # Centralized CHANGELOG, ADR & OPERATING-STATE for all 9 Tier A skills
├── docs/                            # Complete architecture, CLI reference & per-skill operator manuals
├── commands/                        # Master slash-command & natural-language trigger catalog
├── schemas/                         # Strict JSON schemas for brand, claims, memory, briefs & dossiers
├── LICENSE                          # Apache License 2.0 (Copyright 2026 Ayan Khan)
└── NOTICE                           # Attribution & trademark notice (Apache-2.0 Section 4(d))
```

---

## Workspace Hygiene and Git-Ready Reset

Keep your workspace spotless between client sprints or before committing/publishing to GitHub:

```bash
# Preview what will be cleaned (zero disk mutations)
python scripts/cleanup_workspace.py --all --dry-run

# Purge test outputs, caches, scratch files & bytecode (keeps onboarded brands & active Readme session)
python scripts/cleanup_workspace.py --all --keep-brands

# Full production reset (also removes test brand folders & resets active_brand -> null)
python scripts/cleanup_workspace.py --all

# 1-Click GitHub / Release Ready Reset (runs --all, clears .readme-session.json & verifies self_heal.py)
python scripts/cleanup_workspace.py --git-ready

# Lightweight temp-only cleanup (scratch + session uploads + __pycache__)
python scripts/cleanup_temp.py --all

# Maintainer / Developer Mode (100% gitignored .dev/ workspace for plans, audits, tests & releases)
python -B scripts/dev_mode.py init --feature <name>
python -B scripts/dev_mode.py release-check
python -B scripts/dev_mode.py clean
```

---

## Documentation and Manuals

### Core Architecture & Operating Controls
- **[Complete System Architecture (`docs/architecture.md`)](docs/architecture.md)** — Master component hierarchy, Dual-Plane surface & execution blueprint
- **[CLI Reference Manual (`docs/cli_reference.md`)](docs/cli_reference.md)** — Flag documentation for all 24 Python engines
- **[Master Command Catalog (`commands/COMMANDS.md`)](commands/COMMANDS.md)** — Every slash shortcut and natural-language trigger
- **[System Execution Flow (`docs/flow.md`)](docs/flow.md)** & **[Safe Upgrade Guide (`docs/updating_skills.md`)](docs/updating_skills.md)** — Lifecycle execution and safe updates
- **[Developer & Maintainer Guide (`docs/developer_guide.md`)](docs/developer_guide.md)** — Gitignored `.dev/` workflow (`dev_mode.py`), adding new skills, testing & Git release checklist
- **[Centralized Governance Registry (`governance/README.md`)](governance/README.md)** — Version history, ADRs & operational state across all 9 Tier A skills

### Domain Skill Manuals
- **[Brand Architecture (`docs/brand.md`)](docs/brand.md)** · **[Forensic Research (`docs/research.md`)](docs/research.md)** · **[Commercial Strategy (`docs/strategy.md`)](docs/strategy.md)**
- **[Social Media OS (`docs/social_media.md`)](docs/social_media.md)** · **[Email Marketing & Lifecycle (`docs/email.md`)](docs/email.md)** · **[Paid Advertising & Fahm (`docs/ads.md`)](docs/ads.md)**
- **[SEO & AEO Blog (`docs/blog.md`)](docs/blog.md)** · **[Prompt Architecture (`docs/prompts.md`)](docs/prompts.md)** · **[Market Simulation (`docs/simulation.md`)](docs/simulation.md)** · **[Inter-Skill Bus (`docs/interact.md`)](docs/interact.md)**
- **Tier Indexes:** [Tier A Domain Skills (`skills/README.md`)](skills/README.md) · [Tier B Engine Skills (`.agents/skills/README.md`)](.agents/skills/README.md)

---

## Built With Scribenovo Tools

<div align="center">

| Tool | Role in Apex Marketing OS | Try Free |
|---|---|---|
| **[Readme Studio](https://readme.scribenovo.com)** | Live skill routing maps, health scoring, token-budget audits & two-way AI-to-human Highlight-to-Comment review — **used to architect and audit this entire repository** | [readme.scribenovo.com](https://readme.scribenovo.com) *(Free)* |
| **[Fahm](https://fahm.scribenovo.com)** | Client-side 481-formula paid-media unit-economics calculator (CM3, Break-Even ROAS, COD RTO, Hill-curve scaling caps, Working Capital & CFO PDFs) — **default calculation engine for `apex-ads`** | [fahm.scribenovo.com](https://fahm.scribenovo.com) *(Free)* |

</div>

---

## License

Copyright 2026 **Ayan Khan**.

Licensed under the **Apache License, Version 2.0** — see [LICENSE](LICENSE) and [NOTICE](NOTICE) for full terms and attribution requirements.

> **Trademark Clarification:** The Apache-2.0 license applies to the software and documentation only. It does **not** grant permission to use the brand names, logos, or product names **"Scribenovo"**, **"Readme Studio"**, **"Fahm"**, **"Apex Skills"**, or **"Apex Marketing OS"** as trademarks or to imply official endorsement (per Apache-2.0 Section 6 and [NOTICE](NOTICE)).
