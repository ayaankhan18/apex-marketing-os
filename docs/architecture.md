# 🏛️ Apex Marketing OS — Complete System Architecture (`docs/architecture.md`)
### *The Definitive Master Architecture, Component Hierarchy & Execution Blueprint*

---

## Contents
  - [*The Definitive Master Architecture, Component Hierarchy & Execution Blueprint*](#the-definitive-master-architecture-component-hierarchy-execution-blueprint)
- [1. System Overview & Core Architectural Tenets](#1-system-overview-core-architectural-tenets)
  - [The 5 Architectural Tenets](#the-5-architectural-tenets)
- [2. Complete Root-to-Leaf Directory Structure](#2-complete-root-to-leaf-directory-structure)
- [3. Plane 2: External User Surface (`~/Downloads/Apex User/`)](#3-plane-2-external-user-surface-downloadsapex-user)
- [4. Multi-Brand Workspace Isolation & Claims Ledger Contract](#4-multi-brand-workspace-isolation-claims-ledger-contract)
  - [Dynamic Brand Resolution](#dynamic-brand-resolution)
  - [The 4 Core Brand Container Files](#the-4-core-brand-container-files)
  - [The Claims Ledger Grounding Contract](#the-claims-ledger-grounding-contract)
- [5. Domain & Engine Skill Pipeline Specifications](#5-domain-engine-skill-pipeline-specifications)
  - [Tier A — 9 User-Facing Domain Skills (`skills/`)](#tier-a-9-user-facing-domain-skills-skills)
  - [Tier B — 2 Internal Agent Engine Skills (`.agents/skills/`)](#tier-b-2-internal-agent-engine-skills-agentsskills)
- [6. Deterministic Python Tooling Matrix (All 24 Scripts)](#6-deterministic-python-tooling-matrix-all-24-scripts)
- [7. Storage Tiering & Hygiene Governance (1-Click Purge Protocol)](#7-storage-tiering-hygiene-governance-1-click-purge-protocol)
  - [Instant Cleanup Command](#instant-cleanup-command)
- [8. Operational Documentation & Domain Manuals](#8-operational-documentation-domain-manuals)
- [9. Verification & Architectural Health Status](#9-verification-architectural-health-status)
- [10. Universal Core Capabilities (Logo, Multi-SKU Catalog, Winner Promotion & Auto-Wired Simulation)](#10-universal-core-capabilities-logo-multi-sku-catalog-winner-promotion-auto-wired-simulation)

## 1. System Overview & Core Architectural Tenets

**Apex Marketing OS (`apex-marketing-os`)** is a deterministic, multi-brand digital marketing operating system (part of the **Apex Skills** series) designed for Antigravity, Claude Code, Cursor, Codex, and Windsurf. It replaces prompt bloat, generic corporate copy, and ungrounded marketing advice with a **Dual-Plane Operating Surface**, **Progressive SOP Disclosure**, **Multi-Brand Physical Isolation**, and **Deterministic Python Verification**.

```mermaid
flowchart TD
    subgraph Plane1["PLANE 1: Skill Engine Repository (./)"]
        Router["Skill Routers (SKILL.md)<br/>~80 Lean Lines"]
        Workflows["Specialized Workflows (SOPs)<br/>(writing, auditing, ideation)"]
        Templates["Master Templates & Archetypes<br/>(carousels, decks, schemas)"]
        Scripts["Deterministic Python Engine (scripts/)<br/>(24 CLI Validators, Compilers & Bridges)"]
        Brands["Multi-Brand Containers (brands/)<br/>(100% Isolated Identity & Claims)"]
    end

    subgraph Plane2["PLANE 2: External User Surface (~/Downloads/Apex User/)"]
        Dashboard["index.md<br/>🚀 Unified Mission Control Dashboard"]
        RefDrop["reference/<brand_slug>/<br/>📥 User Dropzone (PDFs, PPTs, Briefs)"]
        OutShelf["outputs/<brand_slug>/<br/>🎯 Client Deliverables (MD, PPTX)"]
        SharedPacks["shared-brands/<brand_slug>/<br/>🤝 Team Export/Import Packages"]
    end

    UserPrompt["User Prompt / Intent / Slash Command"] --> Router
    Router --> Workflows
    Workflows --> Brands
    Workflows --> Templates
    Workflows --> Scripts
    Scripts <==> Plane2
```

### The 5 Architectural Tenets
1. **The Dual-Plane Separation**: The skill repository (`apex-marketing-os/`) is the pure functional engine; user interaction, raw client file drops, and deliverables live exclusively on the user surface (`~/Downloads/Apex User/`).
2. **Progressive SOP Disclosure**: No massive system prompts. Root `SKILL.md` files are lean routers (~80 lines). The agent loads only the specific workflow, template, and brand file required for the current task, keeping context consumption under 3,000 input tokens.
3. **100% Dynamic Brand Decoupling**: Zero hardcoded brand names in code or schemas. All brand identity, voice rules, claims, and memory are bound dynamically to `brands/<brand_slug>/`.
4. **Zero-Hallucination Claims Ledger**: Every metric, percentage lift, or dollar figure in generated copy must verify against `claims_ledger.json`. Unverified metrics fail automated validation with exit code 1.
5. **Anti-Interrogation Protocol**: The AI never conducts 20-question quizzes. It asks for URLs/decks first to extract 90% automatically, or prompts 3 core anchors and 6 expert voice presets.

---

## 2. Complete Root-to-Leaf Directory Structure

```
apex-marketing-os/
│
├── SKILL.md                                 # Root Orchestrator Entry Point (Single-Skill Loaders & Readme Studio)
├── AGENTS.md                                # Thin Cross-Agent Entry Pointer (Antigravity, Cursor, Codex, Windsurf)
├── CLAUDE.md                                # Thin Claude Code Entry Pointer
├── GEMINI.md                                # Thin Gemini CLI / Antigravity Entry Pointer (@AGENTS.md)
├── ROUTING.md                               # Master Intent-to-Skill Switchboard
├── plugin.json                              # Root / Antigravity Plugin Manifest (v1.0.0)
├── install.sh                               # Cross-Agent 1-Command Installer (macOS / Linux / Git Bash)
├── install.ps1                              # Cross-Agent 1-Command Installer (Windows PowerShell)
├── .claude-plugin/                          # Claude Code Marketplace & Plugin Manifests (plugin.json + marketplace.json)
├── .cursor/rules/                           # On-Demand Cursor Rule Pointer (apex-marketing-os.mdc)
├── .github/                                 # GitHub Copilot Repository Pointer (copilot-instructions.md)
├── rules/                                   # Scoped Antigravity Global Plugin Adapter (rules/AGENTS.md)
├── LICENSE                                  # Apache License 2.0 (Copyright 2026 Ayan Khan)
├── NOTICE                                   # Attribution & trademark notice (Apache-2.0 Section 4(d))
│
├── .agents/                                 # Cognitive Infrastructure & Operating System Engine
│   ├── rules/                               # Global Agent Guardrails (AGENTS.md)
│   ├── skills/                              # Operating System Switchboard & Self-Healing Engines
│   │   ├── apex-interact/                   # Central inter-skill communication bus & contradiction guard
│   │   └── apex-self-heal/                  # Directory invariant repair & runtime triage
│   ├── training-references/                 # Creator Exemplars & Benchmarks (Flattened)
│   │   ├── ads/                             # High-ROAS swipe files & HOW_TO_USE.md
│   │   ├── blog/                            # AEO/SEO article benchmarks & HOW_TO_USE.md
│   │   ├── intake/                          # Client intake references & README.md
│   │   ├── prompts/                         # System prompt blueprints & HOW_TO_USE.md
│   │   ├── social/                          # Social post/carousel benchmarks & HOW_TO_USE.md
│   │   ├── strategy/                        # Strategy dossiers & boardroom pitch decks
│   │   ├── .cache/                          # Two-tier hash-indexed semantic cards (100–300 tok)
│   │   └── INDEX.md                         # Reference ledger & token tracker
│   ├── training-output/                     # Headless test run sandbox (gitignored)
│   └── prompt-library/                      # Sovereign immutable prompt vault
│
├── skills/                                  # Sovereign Domain Engines (100% Brand-Agnostic)
│   │
│   ├── apex-email/                          # Lifecycle Email Flows, Newsletters, Cold Outbound & Deliverability
│   │   └── SKILL.md                         # Universal Email Router, ESP/Plugin Ladder & Deliverability Gate
│   │
│   ├── apex-ads/                            # Paid Advertising, Performance Creative & Fahm Unit-Economics Reporting
│   │   └── SKILL.md                         # Universal Ads Router, Zero-Spend Rule, Policy Shield & Fahm Engine
│   │
│   ├── apex-brand/                          # Brand Architecture, Onboarding & Identity Evolution
│   │   ├── SKILL.md                         # Universal Brand Router & Activation Guardrails
│   │   ├── frameworks/                      # Anti-Interrogation Model & Messaging Hierarchies
│   │   │   ├── anti-interrogation.md        # The 3-Tier Information Model
│   │   │   ├── messaging-hierarchy.md       # Transformation bridge & CTA anchors
│   │   │   └── claims-substantiation.md     # Statistical proof extraction rules
│   │   ├── workflows/                       # Step-by-Step SOP Workflows
│   │   │   ├── onboarding-flow.md           # 3-step intake protocol (Asset Inquiry -> Core 3 -> Draft)
│   │   │   ├── extract-from-source.md       # 1-click web scraping & PDF deck extraction
│   │   │   ├── voice-mimicry.md             # One-shot rhythm extraction from past writing
│   │   │   ├── brand-audit.md               # 7-point brand completeness & cliché linter
│   │   │   ├── share-brand.md               # Packaging, exporting & importing team brand packs
│   │   │   ├── update-brand.md              # Surgical in-place updates to ICPs & CTAs
│   │   │   └── voice-evolution.md           # Continuous learning updates from feedback_log.jsonl
│   │   └── templates/                       # Blueprints & Archetypes
│   │       ├── brand-template.md            # Universal starter brand.md
│   │       └── archetypes/                  # 6 Calibrated CMO Voice Presets
│   │           ├── practitioner-authority.md# Direct, engineering/growth-grounded (Stripe, Linear)
│   │           ├── bold-contrarian.md       # Challenges industry dogma, high-hook polarity (Basecamp)
│   │           ├── educational-specialist.md# Masterclass teardowns & split-cards (Reforge, Lenny)
│   │           ├── conversational-operator.md# Founder building in public, casual peer tone
│   │           ├── high-performance-growth.md# High-urgency, benefit-first, objection crushing
│   │           └── elevated-premium.md      # Understated confidence, quiet luxury (Apple, Aesop)
│   │
│   ├── apex-social/                         # Organic Social Media Operating System
│   │   ├── SKILL.md                         # Universal Social Router
│   │   ├── workflows/                       # 12 Step-by-Step Social SOPs
│   │   │   ├── content-creation.md          # Single post, caption, or batch drafting SOP
│   │   │   ├── content-calendar.md          # 30-day posting schedule & cadence engine
│   │   │   ├── video-scripting.md           # Reel/Short/TikTok script generation
│   │   │   ├── visual-creation.md           # Graphic & slide design briefs
│   │   │   ├── cross-posting.md             # Multi-platform adaptation without copy-pasting
│   │   │   ├── creative-ideation.md         # Cold-start angle & hook brainstorming
│   │   │   ├── creative-lab-experiment.md   # Frontier/Hybrid content risk & logging pass
│   │   │   ├── competitor-analysis.md       # Teardowns of competitor accounts
│   │   │   └── trend-research.md            # Real-time cultural & niche trend scraping
│   │   ├── templates/                       # 24 Post Skeletons, Carousels & Video Styles
│   │   │   ├── carousel.md                  # Split-cards, metric badges & slide progression
│   │   │   ├── post-types.md                # 24 structured social formats
│   │   │   ├── voice-tones.md               # 10 granular tone sub-modes
│   │   │   └── tone-autopicker.md           # Deterministic tone selection algorithm
│   │   ├── ideation/                        # 12 Narrative Angles & Psychological Hooks
│   │   ├── platforms/                       # 7 Platform Playbooks (IG, LinkedIn, X, Threads, YouTube)
│   │   ├── tools/                           # MCP fallbacks (Canva, Nano Banana) & prompt builders
│   │   └── compliance/                      # Pre-publish safety checklists & claims verification
│   │
│   ├── apex-blog/                           # Editorial & AEO/SEO Pillar Guide Production
│   │   ├── SKILL.md                         # Universal Blog Pipeline Router
│   │   ├── research/                        # Search intent gaps, keyword trends & seasonal hooks
│   │   ├── topic-selection/                 # Scoring rubrics for topic viability
│   │   ├── writing/                         # 6 Core Article Templates & Tone System
│   │   │   ├── engine.md                    # Drafting engine & structural requirements
│   │   │   ├── tones/                       # Ayan Mode authoritative writing system
│   │   │   └── templates/                   # How-To, Pillar Guide, Case Study, Tool Listicle
│   │   ├── technical/                       # Separated schema.json (JSON-LD Article + FAQPage)
│   │   ├── image-prompts/                   # Feature hero & inline diagram prompt briefs
│   │   ├── critique/                        # Structural depth & AI-opener detection linter
│   │   └── repurposing/                     # Conversion to 24 social formats, carousels & threads
│   │
│   ├── apex-strategy/                       # Strategic Dossiers & Boardroom Presentation Decks
│   │   ├── SKILL.md                         # Master Strategy Router
│   │   ├── steps/                           # The 9-Step Strategy Masterclass Pipeline
│   │   │   ├── 01-objectives-brief.md       # Problem definition & North Star goals
│   │   │   ├── 02-market-overview.md        # TAM/SAM/SOM & macro industry dynamics
│   │   │   ├── 03-competitor-audit.md       # Replicate, Avoid & Exploit matrix
│   │   │   ├── 04-brand-audit.md            # Price mapping & perception gaps
│   │   │   ├── 05-audience-personas.md      # Economic buyers, champions & journey stages
│   │   │   ├── 06-channel-mix.md            # 70/20/10 budget allocation & channel selection
│   │   │   ├── 07-creative-messaging.md     # TOFU/MOFU/BOFU matrix & creative angles
│   │   │   ├── 08-measurement-plan.md       # North Star KPIs, leading/lagging metrics
│   │   │   └── 09-big-bets.md               # 3 asymmetric 10x transformation bets
│   │   ├── frameworks/                      # Analytical Engines
│   │   │   ├── root-problem-collapser.md    # Collapses 15 symptoms into 1 root bottleneck
│   │   │   ├── so-what-test.md              # 3-Tier Test (Data -> Tension -> Implication)
│   │   │   └── channel-mix-calculator.md    # Budget distribution models
│   │   ├── categories/                      # 5 Business Model Playbooks (D2C, B2B, Marketplace)
│   │   ├── benchmarks/                      # Educational Consulting Case Studies (Harvard/McKinsey style)
│   │   └── templates/ppt-templates/         # Native 16:9 widescreen PowerPoint templates (.pptx)
│   │
│   ├── apex-prompts/                        # High-Performance Meta-Prompt Engineering
│   │   ├── SKILL.md                         # Prompt Engineer Router & Direct Delivery Default
│   │   ├── engine/                          # 5-Stage Chain of Thought & Meta-Prompting Engine
│   │   ├── templates/                       # Few-shot schema enforcement & negative guardrails
│   │   ├── guardrails/                      # Anti-pattern filters & token compression algorithms
│   │   └── platforms/                       # Platform-specific optimizers (Claude, Gemini, OpenAI)
│   │
│   ├── apex-research/                       # Forensic Review Mining & Competitor Intelligence
│   │   ├── SKILL.md                         # Master Research Router & Zero-Hallucination Gate
│   │   ├── workflows/                       # Review mining, competitor teardown, awareness stages
│   │   ├── templates/                       # Research dossier & 10-archetype angle bank templates
│   │   └── schemas/                         # research_dossier.schema.json
│   │
│   └── apex-simulation/                     # Real-Life Market Simulation & Expert Council
│       ├── SKILL.md                         # Master Simulation Router
│       ├── expert-personas/                 # CMO, Media Buyer, Psychologist, Compliance, Skeptical Buyer
│       ├── workflows/                       # Deliberation council & customer reaction SOPs
│       └── templates/                       # Production verdict artifact template (verdict.md)
│
├── brands/                                  # Multi-Brand Physical Workspace Isolation
│   ├── .active_brand.json                   # Globally bound active client slug {"active_brand": "<slug>"}
│   ├── brand.template.md                    # Universal starter template for any new brand
│   ├── channels.template/                   # Channel overlay starter templates
│   │   ├── brand-social.template.md         # Social handles, hashtags, visual components, emoji rules
│   │   ├── brand-blog.template.md           # SEO word counts, citation rules, heading styles
│   │   ├── brand-ads.template.md            # Paid ad compliance, prohibited claims, approved offers
│   │   └── brand-email.template.md          # Sender persona, signature rules, newsletter rhythm
│   └── <brand_slug>/                        # Dynamically Created Brand Container
│       ├── brand.md                         # Global Single Source of Truth (Identity & Constraints)
│       ├── strategy.md                      # Commercial Positioning, Target Personas & Goals
│       ├── claims_ledger.json               # Tamper-Proof Statistical Metrics ($X%, $Y)
│       ├── settings.json                    # Generation parameters, model choice, character limits
│       ├── channels/                        # Modular Channel Overlays (social, blog, ads, email)
│       └── memory/                          # Brand-Scoped Append-Only Learning (.jsonl)
│           ├── feedback_log.jsonl           # Standing rules & founder corrections
│           ├── learnings.jsonl              # Observed performance patterns
│           ├── experiments.jsonl            # Test outcomes & conversion lifts
│           └── published_posts.jsonl        # Verified published post topics & URLs
│
├── scripts/                                 # Deterministic Python Tooling & Automation Engine (24 Scripts)
│   ├── bridge_user_workspace.py             # Dual-Plane Bridge Engine & Mission Control Generator
│   ├── cleanup_temp.py                      # 1-Click instant purge for temporary scratch workspace & __pycache__
│   ├── cleanup_workspace.py                 # Repository hygiene & --git-ready release reset engine
│   ├── compile_carousel_html.py             # Interactive 1-Click PNG/PDF HTML Carousel Studio compiler
│   ├── dev_mode.py                          # Maintainer / Developer Mode bootstrapper (gitignored .dev/ hub)
│   ├── download_assets.py                   # Safe brand logo & product packshot downloader
│   ├── generate_strategy_pptx.py            # Markdown-to-PowerPoint 16:9 widescreen generator
│   ├── ingest_dump.py                       # Bulk unstructured note/brief dump parser
│   ├── ingest_reference.py                  # Two-tier semantic caching engine & token compression
│   ├── ingest_strategy_deck.py              # Strategy slide deck ingestion & benchmark compiler
│   ├── manage_benchmarks.py                 # Creator reference indexer & benchmark linter
│   ├── manage_brand.py                      # Brand Scaffolding, 7-Point Audit, Logo/SKU Catalog & Export/Import
│   ├── manage_memory.py                     # Append-only learning loop & multi-brand winner promotion
│   ├── manage_prompt_library.py             # Prompt vault indexer & immutability lock validator
│   ├── run_campaign.py                      # Multi-channel integrated campaign orchestrator
│   ├── run_evals.py                         # Automated 9-suite benchmark regression CI (--all)
│   ├── run_research.py                      # Forensic VoC & competitor intelligence orchestrator
│   ├── run_strategy.py                      # Autonomous 9-step strategy formulation orchestrator
│   ├── scaffold_project.py                  # Isolated per-project folder provisioning engine
│   ├── self_heal.py                         # Autonomous invariant, Two-Tier boundary & 23-script AST checker
│   ├── switch_brand.py                      # Fast CLI active-brand switcher
│   ├── update_skills.py                     # Skill file health checker & cross-agent sync updater
│   ├── validate_draft.py                    # Social, Blog, Email & Paid Ads limits, policy & claims verifier
│   └── validate_strategy.py                 # Content-fidelity, Evidence Trail & "So What?" linter
│
├── governance/                              # Centralized Governance Registry (9/9 Tier A Skills)
│   ├── README.md                            # Unified Skill Registry (all 9 Tier A skills at v1.0.0)
│   ├── apex-brand/                          # CHANGELOG.md, DECISION-LOG.md, OPERATING-STATE.md, README-USER.md
│   ├── apex-research/                       # CHANGELOG.md, DECISION-LOG.md, OPERATING-STATE.md, README-USER.md
│   ├── apex-strategy/                       # CHANGELOG.md, DECISION-LOG.md, OPERATING-STATE.md, README-USER.md
│   ├── apex-social/                         # CHANGELOG.md, DECISION-LOG.md, OPERATING-STATE.md, README-USER.md
│   ├── apex-email/                          # CHANGELOG.md, DECISION-LOG.md, OPERATING-STATE.md, README-USER.md
│   ├── apex-ads/                            # CHANGELOG.md, DECISION-LOG.md, OPERATING-STATE.md, README-USER.md
│   ├── apex-blog/                           # CHANGELOG.md, DECISION-LOG.md, OPERATING-STATE.md, README-USER.md
│   ├── apex-prompts/                        # CHANGELOG.md, DECISION-LOG.md, OPERATING-STATE.md, README-USER.md
│   └── apex-simulation/                     # CHANGELOG.md, DECISION-LOG.md, OPERATING-STATE.md, README-USER.md
│
├── schemas/                                 # Machine-Readable JSON Validation Schemas
├── evals/                                   # 9 Domain Golden Sets & Rubrics (100.0/100 CI)
├── commands/                                # Master Command Directory (COMMANDS.md)
├── docs/                                    # Complete Technical Manuals (15 Docs)
│   ├── architecture.md                      # Complete Master System Architecture (This File)
│   ├── cli_reference.md                     # Comprehensive CLI syntax & flag guide (all 24 scripts)
│   ├── developer_guide.md                   # Maintainer & contributor handbook (dev_mode.py, adding skills, releases)
│   ├── brand.md                             # Apex Brand pipeline manual
│   ├── research.md                          # Apex Research pipeline manual
│   ├── strategy.md                          # Apex Strategy masterclass manual
│   ├── social_media.md                      # Apex Social pipeline manual
│   ├── email.md                             # Apex Email lifecycle & deliverability manual
│   ├── ads.md                               # Apex Paid Ads & Fahm unit-economics manual
│   ├── blog.md                              # Apex Blog pipeline manual
│   ├── prompts.md                           # Apex Prompts engine manual
│   ├── simulation.md                        # Apex Simulation deliberation council manual
│   ├── interact.md                          # Apex Interact communication bus manual
│   ├── flow.md                              # System execution flowcharts
│   └── updating_skills.md                   # Safe upgrades, two-tier boundary & git-ready reset guide
│
└── temp/                                    # Ephemeral Scratch Workspace (1-Click Purgeable)
    └── scratch/                             # Temporary test scripts & intermediate files
```

---

## 3. Plane 2: External User Surface (`~/Downloads/Apex User/`)

The sovereign external user workspace is idempotently initialized in the local operating system:

```
~/Downloads/Apex User/
├── index.md                         # 🚀 Unified Human Mission Control Dashboard
│
├── reference/                       # 📥 User Dropzone for Raw Client Files
│   │   └── <brand_slug>/                # Brand-isolated PDFs, pitch decks & briefs
│
├── outputs/                         # 🎯 Brand Deliverable Shelves
│   └── <brand_slug>/                # Finished Client Deliverables
│       └── <project-slug>/          # Scoped project deliverables (Markdown, JSON, PPTX)
│
└── shared-brands/                   # 🤝 Team Collaboration & Brand Sharing
    ├── README.md                    # Instructions for team export/import
    ├── <brand_slug>/                # Complete portable brand pack + HOW_TO_USE guide
    └── <brand_slug>-brand.md        # Standalone 1-file markdown for quick sharing
```

---

## 4. Multi-Brand Workspace Isolation & Claims Ledger Contract

### Dynamic Brand Resolution
The engine never relies on hardcoded brand names. Brand resolution executes hierarchically via `manage_brand.get_active_brand()`:
1. **Explicit CLI Flag**: `--brand <slug>` takes top precedence.
2. **Active Brand Binding**: Read from `brands/.active_brand.json`.
3. **Dynamic Discovery**: Scans `brands/` for any existing brand container.
4. **Zero-State Fallback**: If no brand exists, cleanly returns `None` and displays:
   `Active Brand Context: (None — run /brand:new to create a brand)`.

### The 4 Core Brand Container Files
Every brand registered in `brands/<brand_slug>/` encapsulates 4 foundational files that govern identity, numerical truth, execution limits, and commercial strategy:

| File Name | Format | Role & Purpose | Key Contents | Primary Consumers |
|---|---|---|---|---|
| **`brand.md`** | Markdown | **Global Brand DNA & Voice Guide** | Mission, ICP personas, 6 CMO Archetypes, negative constraints (17 banned clichés), primary CTAs | `apex-social`, `apex-blog`, `apex-strategy`, `apex-prompts`, `validate_draft.py` |
| **`claims_ledger.json`** | JSON | **Anti-Hallucination Proof Ledger** | Verified stats, ROI percentages, customer metrics, source documents, verification dates, public approval flags | `validate_draft.py`, `run_evals.py`, `run_strategy.py`, `ingest_reference.py` |
| **`settings.json`** | JSON | **Execution & Platform Constraints** | Platform aspect ratios (4:5, 16:9, 1:1), character limits, platform priority ranking, default hashtags, model selection | Visual generators, social publishers, `validate_draft.py`, `bridge_user_workspace.py` |
| **`strategy.md`** | Markdown | **Commercial Strategy & Messaging Hierarchy** | Positioning statement, content pillar % mix (Systems, Insights, Trends, Proof), ICP pain/hook angles, quarterly conversion goals | `run_strategy.py`, `run_campaign.py`, `skills/apex-strategy` |

#### Modular Extensions Inside Each Brand Container:
* **`channels/`**: Houses modular channel overlays (`brand-social.md`, `brand-blog.md`, `brand-ads.md`, `brand-email.md`) that apply channel-specific rules without cluttering `brand.md`.
* **`memory/`**: Brand-scoped append-only telemetry logs (`feedback_log.jsonl`, `learnings.jsonl`, `experiments.jsonl`, `published_posts.jsonl`) enabling self-upgrading memory loops.

### The Claims Ledger Grounding Contract
Every brand container holds `claims_ledger.json`. When copy is generated:
1. `validate_draft.py` scans the text using regex for numeric claims, percentage lifts, and dollar figures:
   - Percentage lifts: `\b\d+(?:\.\d+)?%\b`
   - Currency: `\$\d+(?:,\d+)*(?:\.\d+)?\b`
   - Multipliers: `\b\d+(?:\.\d+)?x\b`
2. Every extracted metric must match an approved, unexpired claim entry in `claims_ledger.json`.
3. If an unverified metric is detected, the draft fails validation with **Exit Code 1**, preventing hallucinated claims from reaching the client.

```json
{
  "claims": [
    {
      "claim_id": "CLM-001",
      "claim_type": "customer_stat",
      "statement": "Over 50+ digital ecosystem projects delivered with zero critical downtime.",
      "exact_metric": "50+",
      "verification_source": "internal_delivery_records_2025.csv",
      "verified_date": "2026-01-15",
      "public_approved": true
    }
  ]
}
```

---

## 5. Domain & Engine Skill Pipeline Specifications

### Tier A — 9 User-Facing Domain Skills (`skills/`)

1. **`apex-brand` — Anti-Interrogation Brand Architecture:** Step 0 Website/Social/Docs live browser triangulation (`Website <-> Social <-> Docs`), 3-anchor Minimum Viable Intake, 6 CMO Voice Presets, One-Shot Voice Mimicry, 7-Point Diagnostic Linter, cascading logo/color tokens, and brand-scoped SKU catalogs.
2. **`apex-research` — Forensic Competitor & VoC Intelligence:** Live browser review mining (G2, Trustpilot, Reddit, Amazon), competitor offer/funnel teardowns, Eugene Schwartz 5-stage awareness mapping, and 10-Archetype VoC Angle Banks feeding downstream channels.
3. **`apex-strategy` — Boardroom Dossiers & PPTX Presentations:** 9-Step Consulting Pipeline, Golden Evidence Trail, 3-Tier "So What?" Test (`Data -> Tension -> Strategic Implication`), Google Slides (`gslides` MCP Tier 1) and native 16:9 PowerPoint (`.pptx`) compiler.
4. **`apex-social` — Organic Social Media Engine:** Dual-Engine Voice Model (10 sub-modes), 24 post skeletons, 7 platform playbooks (LinkedIn, Instagram, X, Threads, YouTube Shorts), Canva/Photoshop visual priority ladder, and 1-Click PNG/PDF HTML Carousel Studio (`compile_carousel_html.py`).
5. **`apex-email` — Lifecycle Email & Cold Outbound Engine:** Welcome, Abandoned Cart, Post-Purchase, Win-Back, 6-email Product Launches, Newsletters, 3–4 touch B2B Cold Outbound (`<120` words, plain-text), Subject Line A/B/C matrices, 4-pillar Deliverability Audits, ESP/Inbox MCP priority ladder, and Hard No-Auto-Send safety.
6. **`apex-ads` — Paid Advertising & Deterministic Unit Economics:** Meta 3-2-2/DCT copy & visual packs, Google Search RSA (`15x30ch` zero `!` / `4x90ch`) & PMax asset groups, TikTok/Reels UGC/Spark scripts (`0–3s` hooks), LinkedIn B2B ads, policy/fatigue audits, **Hard Zero-Spend & No-Auto-Publish Rule**, and deterministic paid-media math via **Fahm (`https://fahm.scribenovo.com`)** (481 formulas, CM3/CM4, Break-Even ROAS, COD RTO, Hill-curve spend caps, Working Capital float, Backward Budget Solver).
7. **`apex-blog` — Editorial & AEO/SEO Production:** 6-Stage Production Pipeline (`Trend Research -> Topic Scoring -> Outlining -> Ayan Mode Drafting -> Technical JSON-LD Schema -> Social Repurposing`), separated `schema.json` (`Article` + `FAQPage`), and AI-cliché scrubbing.
8. **`apex-prompts` — Meta-Prompt Engineering Vault:** 6-pillar production system prompts, Gated Prompt Delivery Protocol, multimodal/coding/agentic platform specs, and immutable founder prompt vault management (`immutable: true`).
9. **`apex-simulation` — Multi-Persona Deliberation Council:** Universal Pre-Save Quality & Multi-Brand Isolation Gate (`cmo`, `media-buyer`, `psychologist`, `skeptical-buyer`, `compliance`) enforcing the 3-Second Scroll-Stopper / 2-Second Inbox Scan before any deliverable is saved.

### Tier B — 2 Internal Agent Engine Skills (`.agents/skills/`)

1. **`apex-interact` — Inter-Skill Communication Bus:** Governs multi-skill handoff contracts, dynamic prompt dispatch, and 6-tier Evidence Hierarchy contradiction arbitration.
2. **`apex-self-heal` — Autonomous Triage & Invariant Repair:** Zero-deflection runtime diagnosis, directory/Two-Tier boundary restoration, and 23-script AST verification (`python scripts/self_heal.py`).

---

## 6. Deterministic Python Tooling Matrix (All 24 Scripts)

All 24 CLI scripts in `scripts/` operate statelessly and dynamically:

| Script | Purpose & Capabilities | Primary Flags |
|---|---|---|
| `bridge_user_workspace.py` | Idempotently scaffolds `~/Downloads/Apex User/` and compiles `index.md` dashboard. | `init`, `sync`, `status`, `get-path`, `export` |
| `cleanup_temp.py` | 1-Click instant purge for ephemeral scripts in `temp/`, temp cache, and `__pycache__`. | `--dry-run`, `--all`, `--outputs` |
| `cleanup_workspace.py` | Repository health cleaner & Git-ready publisher reset. | `--dry-run`, `--all`, `--keep-brands`, `--git-ready` |
| `compile_carousel_html.py` | Compiles brand-styled interactive 4:5 / 1:1 HTML carousels with 1-Click PNG/PDF export. | `--input`, `--brand`, `--output`, `--ratio` |
| `dev_mode.py` | Scaffolds 100% gitignored `.dev/` maintainer hub (`plans/`, `audits/`, `releases/`, `sandbox/`), bumps SemVer & runs pre-push release gates. | `init --feature`, `status`, `bump`, `release-check`, `clean` |
| `download_assets.py` | Safely downloads remote brand logos and product packshots into brand-isolated folders. | `--url`, `--dest` |
| `generate_strategy_pptx.py` | Converts markdown decks into 16:9 widescreen PowerPoint (`.pptx`) presentations. | `<deck.md>`, `--output`, `--palette`, `--template` |
| `ingest_dump.py` | Parses unstructured client notes/dumps into structured reference cards. | `--file`, `--brand` |
| `ingest_reference.py` | Ingests heavy PDFs, URLs, and decks into 300-token semantic cards (preserves `HOW_TO_USE.md` index). | `--url`, `--file`, `--channel`, `--mode`, `--prune`, `--sync-claims` |
| `ingest_strategy_deck.py` | Ingests 80+ slide agency pitch decks into structured benchmark case studies. | `--file`, `--brand`, `--category`, `--cleanup` |
| `manage_benchmarks.py` | Indexes and validates creator exemplars in `.agents/training-references/`. | `--index`, `--validate` |
| `manage_brand.py` | Brand scaffolding, status, 7-point audit, cascading logo/colors/tagline, SKU catalog, export/import. | `--status`, `--create`, `--switch`, `--audit`, `--update-logo`, `--update-colors`, `--add-product` |
| `manage_memory.py` | Appends standing rules/feedback and promotes winning assets per brand/channel. | `add`, `list`, `promote-winner --brand --channel` |
| `manage_prompt_library.py` | Audits, slices, indexes, and locks immutable founder prompts in `.agents/prompt-library/`. | `--check`, `--sync`, `--propose`, `--lock`, `--reindex` |
| `run_campaign.py` | Multi-channel integrated campaign orchestrator (blog, social, email, ads, visual brief). | `--topic`, `--brand`, `--dry-run` |
| `run_evals.py` | Automated regression CI testing across all 9 domain golden sets and rubrics. | `--all`, `--golden-set`, `--rubric`, `--ledger` |
| `run_research.py` | Forensic review mining, competitor teardowns, and 10-Archetype VoC Angle Bank orchestrator. | `--topic`, `--brand`, `--reviews`, `--competitor` |
| `run_strategy.py` | Autonomous orchestrator for 9-step strategy dossiers, slide decks, and roadmaps. | `--topic`, `--brand`, `--category`, `--mode` |
| `scaffold_project.py` | Idempotently provisions isolated Dual-Plane task containers across internal and external surfaces. | `--project`, `--brand`, `--domain`, `--platform`, `--force` |
| `self_heal.py` | Verifies invariant dirs, Two-Tier skill boundary, brand binding, user bridge, and 23-script AST. | *(no args)* |
| `switch_brand.py` | Fast CLI shortcut for switching `brands/.active_brand.json`. | `<brand_slug>` |
| `update_skills.py` | Safely pulls upstream engine improvements (`--dry-run` previews diffs across all core engine paths). | `--dry-run` |
| `validate_draft.py` | Lints Social, Blog, Email & Paid Ads copy for limits, policy/deliverability, clichés & claims. | `--file`, `--platform`, `--ledger`, `--json` |
| `validate_strategy.py` | Audits strategy documents for 9-step coverage, Evidence Trail, and "So What?" compliance. | `--file`, `--brand` |

---

## 7. Storage Tiering & Hygiene Governance (1-Click Purge Protocol)

To prevent file scattering, Apex Marketing OS enforces a strict 3-tier boundary:

| Storage Tier | Physical Paths | Contents | Deletion Policy |
|---|---|---|---|
| **Tier 1: Permanent Core** | `skills/`, `brands/`, `.agents/`, `governance/`, `docs/`, `scripts/` | Core SOPs, brand DNA, prompt vault, production tooling | ❌ **Protected Forever — Never Deleted** |
| **Tier 2: Ephemeral Scratch** | `temp/scratch/`, `.agents/training-references/temp/`, `__pycache__/` | Ad-hoc Python scripts, test outputs, bytecode | ✅ **1-Click Purgeable** via `python scripts/cleanup_temp.py` |
| **Tier 3: Client Deliverables** | `~/Downloads/Apex User/outputs/` | Completed articles, social decks, and PPTX files | ⚠️ Managed on external user surface |

### Instant Cleanup Command
```bash
# Preview what would be wiped
python scripts/cleanup_temp.py --dry-run

# Wipe all temporary scratch files instantly
python scripts/cleanup_temp.py

# Full purge including test output folders in .agents/training-output/
python scripts/cleanup_temp.py --outputs
```

---

## 8. Operational Documentation & Domain Manuals

Every sovereign engine in Apex Marketing OS is documented with its own standalone technical specification in `docs/`:

| Document | Skill / Domain | Scope & Key Capabilities |
|---|---|---|
| **[`docs/brand.md`](brand.md)** | `skills/apex-brand` | Anti-Interrogation Onboarding, 4 Core Brand Files, 6 CMO Archetypes, Voice Mimicry, 7-point audit linter, logo/SKU catalog, and team brand sharing. |
| **[`docs/research.md`](research.md)** | `skills/apex-research` | Live browser VoC review mining, competitor teardowns, Schwartz awareness mapping, and 10-Archetype Angle Banks. |
| **[`docs/strategy.md`](strategy.md)** | `skills/apex-strategy` | 9-step strategy consulting pipeline, Google Slides / 16:9 PowerPoint (`.pptx`) generator, and the Golden Evidence Trail. |
| **[`docs/social_media.md`](social_media.md)** | `skills/apex-social` | Multi-platform content engine, 24 post formats, 7 platform playbooks, HTML Carousel Studio, and vertical video scripting. |
| **[`docs/email.md`](email.md)** | `skills/apex-email` | Lifecycle flows, launches, newsletters, B2B cold outbound, ESP MCP ladder, deliverability audits, and hard no-auto-send safety. |
| **[`docs/ads.md`](ads.md)** | `skills/apex-ads` | Meta, Google RSA/PMax, TikTok UGC, LinkedIn B2B ads, Fahm (`fahm.scribenovo.com`) unit-economics reporting, and hard zero-spend guardrails. |
| **[`docs/blog.md`](blog.md)** | `skills/apex-blog` | Two-branch writing engine, Ayan Mode cognitive thinking, separated JSON-LD `schema.json`, and AEO/GEO optimization. |
| **[`docs/prompts.md`](prompts.md)** | `skills/apex-prompts` | 6-pillar production prompts (conditional `<examples>`), Direct Delivery default, platform specs, and immutable vault governance. |
| **[`docs/simulation.md`](simulation.md)** | `skills/apex-simulation` | 5-persona Expert Deliberation Council & universal Pre-Save Quality Gate. |
| **[`docs/interact.md`](interact.md)** | `.agents/skills/apex-interact` | Inter-skill handoff contracts, dynamic prompt dispatch, and 6-tier Evidence Hierarchy arbitration. |
| **[`docs/cli_reference.md`](cli_reference.md)** | `scripts/` | Comprehensive flag reference and argument specs for all 24 CLI automation engines. |
| **[`docs/flow.md`](flow.md)** | System Flows | End-to-end visual Mermaid flowcharts for brand binding, validation, arbitration, and deliberation. |
| **[`docs/updating_skills.md`](updating_skills.md)** | Maintenance | Safe upgrades, Two-Tier skill boundary enforcement, and `--git-ready` workspace reset guide. |
| **[`docs/developer_guide.md`](developer_guide.md)** | Maintainers | Gitignored `.dev/` dev hub (`dev_mode.py`), adding new Tier A skills, testing & Git release workflow. |

---

## 9. Verification & Architectural Health Status

- **Zero Hardcoded Brands:** All scripts and schemas dynamically discover active context (`brands/.active_brand.json` defaults to `null` on clean release).
- **Link & Anchor Health:** 100% of internal markdown references, TOC anchors, and skill links verified valid (`0` missing refs, `0` broken anchors, `0` orphans in Readme Studio).
- **Deterministic Compilation & CI:** All 24 Python scripts pass AST verification (`python scripts/self_heal.py` Exit 0) and all 9 domain CI eval suites pass at `100.0/100` (`python scripts/run_evals.py --all`).
- **GitHub Ready:** Running `python scripts/cleanup_workspace.py --git-ready` resets the engine to a pristine, zero-brand `v1.0.0` state ready for public Git publishing.

---

## 10. Universal Core Capabilities (Logo, Multi-SKU Catalog, Winner Promotion & Auto-Wired Simulation)

- **Official Brand Logo & Cascading Tokens:** `python scripts/manage_brand.py --update-logo / --update-colors / --update-tagline` cascades visual tokens across `brand.md`, `settings.json`, `channels/brand-*.md`, HTML Carousel Studio (`compile_carousel_html.py`), and PowerPoint decks (`generate_strategy_pptx.py`).
- **Multi-Brand Isolated Product Catalog:** `~/Downloads/Apex User/reference/<brand_slug>/products/products.json` (`--add-product`, `--list-products`) stores authentic SKU packshots per brand without bloating `apex-marketing-os`.
- **First-Time Reference Harvester & Winner Promotion:** Live browser harvests `top-social-winners.md`, `top-blog-winners.md`, and `competitor-landscape-winners.md` once during setup, and `python scripts/manage_memory.py promote-winner` appends new campaign winners with strict multi-brand validation.
- **Universal Auto-Wired `apex-simulation` Pre-Save Gate:** Every current and future skill runs the matching `apex-simulation` persona pass (including the **3-Second Scroll-Stopper Check**) before saving deliverables.
