# 🏷️ Apex Brand Architecture & Onboarding Manual (`apex-brand`) — Technical Documentation
<!-- Complete Architecture, Anti-Interrogation Protocols, 4-File Container Engine & Team Sharing -->

## Contents
- [1. Executive Summary & Philosophy](#1-executive-summary-philosophy)
- [2. Directory & Component Layout](#2-directory-component-layout)
- [3. The 4 Sovereign Brand Container Files](#3-the-4-sovereign-brand-container-files)
  - [File 1: `brand.md` — The Global Brand DNA & Reference](#file-1-brandmd-the-global-brand-dna-reference)
  - [File 2: `claims_ledger.json` — The Anti-Hallucination Proof Ledger](#file-2-claimsledgerjson-the-anti-hallucination-proof-ledger)
  - [File 3: `settings.json` — Platform Execution & Channel Configuration](#file-3-settingsjson-platform-execution-channel-configuration)
  - [File 4: `strategy.md` — Commercial Positioning & Messaging Hierarchy](#file-4-strategymd-commercial-positioning-messaging-hierarchy)
- [4. The 3-Tier Information Model](#4-the-3-tier-information-model)
  - [Tier 1: Core Anchors (Required Upfront)](#tier-1-core-anchors-required-upfront)
  - [Tier 2: Inferred Attributes (Auto-Derived by AI)](#tier-2-inferred-attributes-auto-derived-by-ai)
  - [Tier 3: Channel Overlays (Earned Progressively In-Flight)](#tier-3-channel-overlays-earned-progressively-in-flight)
- [5. The 6 Calibrated CMO Voice Presets](#5-the-6-calibrated-cmo-voice-presets)
- [6. One-Shot Voice Mimicry Engine](#6-one-shot-voice-mimicry-engine)
  - [What Voice Mimicry Extracts:](#what-voice-mimicry-extracts)
- [7. The 7-Point Diagnostic Brand Linter (`--audit`)](#7-the-7-point-diagnostic-brand-linter-audit)
  - [The 7 Health Checkpoints:](#the-7-health-checkpoints)
  - [Health Scoring Matrix:](#health-scoring-matrix)
- [8. Dynamic Brand Resolution & Zero-Default Architecture](#8-dynamic-brand-resolution-zero-default-architecture)
  - [Brand Switching Commands:](#brand-switching-commands)
- [9. Team Brand Sharing & Colleague Collaboration](#9-team-brand-sharing-colleague-collaboration)
  - [Exporting a Brand for Colleagues:](#exporting-a-brand-for-colleagues)
  - [Importing a Brand from a Colleague:](#importing-a-brand-from-a-colleague)
- [10. Master Command Reference](#10-master-command-reference)
- [10. Auto-Wired `apex-simulation` Positioning Check & Cascading Brand Updates](#10-auto-wired-apex-simulation-positioning-check-cascading-brand-updates)

## 1. Executive Summary & Philosophy

**`apex-brand`** is the identity foundation and brand governance operating system for **Apex Marketing OS (`apex-marketing-os`)**. It solves the single largest friction point in AI marketing workflows: **onboarding fatigue and brand identity drift**.

Traditional marketing agents subject users to exhausting 20-question questionnaires before writing a single line of copy. `apex-brand` replaces this interrogation with the **Anti-Interrogation Onboarding Protocol**, grounded in cognitive psychology and recognition-over-recall principles:

1. **Step 0 Asset Off-Ramp**: If the user provides a website URL, pitch deck PDF, or rough notes, the system automatically scrapes and synthesizes 90% of the brand facts without asking a single question.
2. **Minimum Viable Intake (MVI)**: If starting from a blank slate, the AI asks at most **3 Core Anchors** (Offering, Audience/Pain, Primary CTA). It never asks for abstract tone essays.
3. **6 Calibrated CMO Voice Presets**: Instead of forcing users to describe their voice from scratch, `apex-brand` provides 6 distinct, production-tested voice archetypes.
4. **One-Shot Voice Mimicry**: Users can simply paste 2–3 past LinkedIn posts or emails, and the AI reverse-engineers their exact sentence rhythm, cadence, whitespace habits, and vocabulary patterns.
5. **The 4-File Sovereign Brand Container**: Every brand is isolated in its own physical folder containing `brand.md`, `claims_ledger.json`, `settings.json`, and `strategy.md`.
6. **7-Point Diagnostic Linter**: Scored from 0 to 100 via `manage_brand.py --audit`, verifying ICP specificity, CTA clarity, anti-hallucination metrics, and flagging 17 banned AI clichés.
7. **Team Brand Sharing Dropzone**: Portable export and import via `~/Downloads/Apex User/shared-brands/` enabling distributed marketing teams and colleagues to instantly share brand packages.

---

## 2. Directory & Component Layout

```
skills/apex-brand/
├── SKILL.md                         # Universal Brand Router (~60 lines; execution controller)
│
├── frameworks/                      # Cognitive Engines & Governance Rules
│   ├── anti-interrogation.md        # The 3-Tier Information Model & MVI rules
│   ├── messaging-hierarchy.md       # Value bridge, transformation arcs & CTA anchors
│   └── claims-substantiation.md     # Mathematical proof extraction & anti-hallucination rules
│
├── workflows/                       # Step-by-Step SOP Workflows
│   ├── onboarding-flow.md           # 3-step intake protocol (Asset Inquiry -> Core 3 -> Draft)
│   ├── extract-from-source.md       # 1-click web scraping & PDF deck extraction
│   ├── voice-mimicry.md             # One-shot rhythm extraction from past writing
│   ├── brand-audit.md               # 7-point brand completeness & cliché linter
│   ├── share-brand.md               # Packaging, exporting & importing team brand packs
│   ├── update-brand.md              # Surgical in-place updates to ICPs & CTAs
│   └── voice-evolution.md           # Continuous learning updates from feedback_log.jsonl
│
└── templates/                       # Blueprints & Archetypes
    ├── brand-template.md            # Universal starter brand.md
    └── archetypes/                  # 6 Calibrated CMO Voice Presets
        ├── practitioner-authority.md# Direct, engineering/growth-grounded (Stripe, Linear)
        ├── bold-contrarian.md       # Challenges industry dogma, high-hook polarity (Basecamp)
        ├── educational-specialist.md# Masterclass teardowns & split-cards (Reforge, Lenny)
        ├── conversational-operator.md# Founder building in public, casual peer tone
        ├── high-performance-growth.md# High-urgency, benefit-first, objection crushing
        └── elevated-premium.md      # Understated confidence, quiet luxury (Apple, Aesop)
```

---

## 3. The 4 Sovereign Brand Container Files

Every registered brand in `brands/<brand_slug>/` contains 4 core files that work in concert across all generation engines:

```
brands/<brand_slug>/
├── brand.md              <- Core Brand Identity & Voice Rules
├── claims_ledger.json    <- Verified Proof & Mathematical Metrics
├── settings.json         <- Channel Aspect Ratios, Design Tokens & Model Config
├── strategy.md           <- Commercial Strategy & Messaging Hierarchy
├── assets/               <- Official Brand Logo (logo.png)
├── channels/             <- Modular Channel Overlays (Social, Blog, Ads, Email + any future skill)
└── memory/               <- Telemetry & Winner Logs (.jsonl)

~/Downloads/Apex User/reference/<brand_slug>/
├── brand/                <- Mirrored Brand Logo (logo.png) & Brand Guidelines
├── products/             <- Brand-Isolated Product Catalog (products.json + <sku>.png packshots)
├── social/               <- Harvested & Promoted Social Winners (top-social-winners.md)
├── blogs/                <- Harvested & Promoted Blog Winners (top-blog-winners.md)
└── strategy/             <- Harvested Competitor & Market Benchmarks (competitor-landscape-winners.md)
```

### File 1: `brand.md` — The Global Brand DNA & Reference
* **Purpose**: The master single source of truth for the brand's identity, voice boundaries, and negative constraints.
* **Key Sections**:
  * **Brand Identity & Value Proposition**: Mission, core offering, and 1-sentence transformation bridge.
  * **Target Audience (ICP)**: Primary buyer personas, acute psychological pain points, and current alternatives.
  * **Voice & Tone Guardrails**: Core archetype, rhythm, sentence length rules, and formatting norms.
  * **Banned Words & Anti-Patterns**: Strict negative constraints (e.g. *“fast-paced world”*, *“delve”*, *“game-changer”*, *“supercharge”*).
  * **Primary CTAs**: Explicitly approved calls-to-action (e.g. *"Comment 'SCALE' to get the SOP"*, *"Book a 15-min workflow audit"*).
* **Consumers**: Ingested by every skill (`apex-social`, `apex-blog`, `apex-strategy`, `apex-prompts`, `validate_draft.py`).

### File 2: `claims_ledger.json` — The Anti-Hallucination Proof Ledger
* **Purpose**: Prevents AI models from inventing fake statistics, customer metrics, ROI figures, or revenue claims in marketing copy.
* **Schema Contract**:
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
      },
      {
        "claim_id": "CLM-002",
        "claim_type": "metric_roi",
        "statement": "Client e-commerce checkout redesign produced a 34% average conversion lift.",
        "exact_metric": "34%",
        "verification_source": "case_study_ecommerce_q4.pdf",
        "verified_date": "2026-02-10",
        "public_approved": true
      }
    ]
  }
  ```
* **Enforcement**: `scripts/validate_draft.py` extracts every numeric claim (`\b\d+(?:\.\d+)?%\b`, `\$\d+`, `\b\d+x\b`) from generated copy. If a metric is not present in `claims_ledger.json`, the draft **fails validation with Exit Code 1**.
* **Syncing**: Extracted automatically from client PDFs and pitch decks via `python scripts/ingest_reference.py --file deck.pdf --sync-claims`.

### File 3: `settings.json` — Platform Execution & Channel Configuration
* **Purpose**: Stores brand-scoped execution variables, aspect ratios, character limits, platform priorities, and hashtag sets.
* **Schema Contract**:
  ```json
  {
    "brand_slug": "acme",
    "brand_name": "Acme Systems",
    "default_model": "gemini-2.5-pro",
    "aspect_ratios": {
      "instagram_feed": "4:5",
      "instagram_story_reel": "9:16",
      "linkedin_post": "1:1",
      "x_landscape": "16:9",
      "carousel_slide": "4:5"
    },
    "content_limits": {
      "instagram_caption_max": 2200,
      "linkedin_post_optimal": 1300,
      "x_post_max": 280,
      "reel_duration_target_seconds": 45,
      "carousel_max_slides": 10
    },
    "platform_priority": [
      "linkedin",
      "x",
      "instagram"
    ],
    "default_hashtags": ["#marketingtech", "#systems"],
    "enforce_claims_verification": true
  }
  ```
* **Consumers**: Read by `validate_draft.py`, `bridge_user_workspace.py`, and social media generators.

### File 4: `strategy.md` — Commercial Positioning & Messaging Hierarchy
* **Purpose**: Defines the commercial go-to-market direction, content pillar percentage splits, buyer persona pain points, and quarterly campaign goals.
* **Key Sections**:
  * **Positioning Statement**: Who the brand serves, what alternative it replaces, and why it wins.
  * **Content Mix & Pillars**: The exact percentage allocation across themes (e.g. 35% Systems, 30% Frameworks, 20% Trends, 15% Proof).
  * **ICP Target Segments & Hook Angles**: Detailed breakdowns of distinct buyer roles (e.g. Technical Founder, E-Commerce Operator, Agency Lead) with specific hook angles.
  * **Quarterly Objectives**: Primary conversion pathways and revenue milestones.
* **Consumers**: Read by `scripts/run_strategy.py`, `scripts/run_campaign.py`, and `skills/apex-strategy`.

---

## 4. The 3-Tier Information Model

`apex-brand` categorizes brand data into 3 distinct operational tiers to prevent upfront cognitive overload:

```mermaid
flowchart TD
    A["User Triggers /brand:new"] --> B{"Assets Provided? (URL, Pitch Deck, Notes)"}
    B -- "YES" --> C["Phase 0 Extraction: Auto-derive 90% of facts"]
    B -- "NO" --> D["Tier 1: Core Anchors (3 conversational questions)"]
    C --> E["Tier 2: Inferred Attributes (Auto-populated by AI)"]
    D --> E
    E --> F["Immediate brand.md Draft Produced"]
    F --> G["Tier 3: Channel Overlays (Earned progressively in-flight)"]
```

### Tier 1: Core Anchors (Required Upfront)
Asked only if no URL or document is supplied:
1. **Offering**: What do you sell or build?
2. **Audience & Pain**: Who is this for, and what painful problem do you solve?
3. **Primary CTA**: What is the single call-to-action you want prospects to take?

### Tier 2: Inferred Attributes (Auto-Derived by AI)
Never asked of the user. Automatically derived by the AI during draft synthesis:
* Primary voice archetype and secondary tone blend.
* Banned corporate jargon and cliché guardrails.
* Positioning tension against legacy alternatives.
* Value proposition transformation bridge.

### Tier 3: Channel Overlays (Earned Progressively In-Flight)
Channel-specific rules are **never** forced during initial brand setup. They are unlocked modularly inside `brands/<brand_slug>/channels/` when the user actually runs a specific channel workflow:
* `brand-social.md`: Handles, hashtags, visual styling, emoji rules (unlocked during `/social:post`).
* `brand-blog.md`: Word counts, heading structures, citation rules (unlocked during `/blog:write`).
* `brand-ads.md`: Legal compliance, character constraints, offer limits (unlocked during ad campaigns).
* `brand-email.md`: Sender persona, email signature, cadence (unlocked during email flows).

---

## 5. The 6 Calibrated CMO Voice Presets

Users can select a proven voice archetype by number or name instead of writing tone guidelines:

| # | Archetype | Defining Trait | Tone Feel | Exemplars |
|---|---|---|---|---|
| **1** | **Practitioner Authority** | Direct, engineering-grounded, zero fluff | "Here is the exact architecture that works." | Stripe, Linear, Substack |
| **2** | **Bold Contrarian** | Challenges industry dogma, high-hook polarity | "95% of marketing playbooks are obsolete." | Basecamp, 37signals, DHH |
| **3** | **Educational Specialist** | Step-by-step masterclass teardowns & split-cards | "Let's break down the anatomy of this funnel." | Reforge, Lenny Rachitsky |
| **4** | **Conversational Operator** | Founder building in public, casual peer tone | "Here is what broke this week and how we fixed it." | Bootstrapped founders, IndieHackers |
| **5** | **High-Performance Growth** | High-urgency, benefit-first, objection crushing | "Stop wasting CAC. Here are 3 conversion levers." | Direct-response SaaS, Performance marketers |
| **6** | **Elevated Premium** | Understated confidence, quiet luxury | "Crafted for high-fidelity execution." | Apple, Aesop, Teenage Engineering |

---

## 6. One-Shot Voice Mimicry Engine

Users with existing content can bypass voice selection entirely using `/brand:mimic`:

```bash
# Workflow:
User: "Here are 3 LinkedIn posts I wrote last month: [paste]"
AI: Runs workflows/voice-mimicry.md
```

### What Voice Mimicry Extracts:
1. **Sentence Cadence & Rhythm**: Average sentence length, rhythm shifts, and one-line punchlines.
2. **Whitespace Density**: Frequency of double line-breaks, single-sentence paragraphs, and bullet formatting.
3. **Vocabulary Patterns**: Distinct power verbs, technical phrases, and avoided words.
4. **Hook Anatomy**: Opening line structure (e.g. bold question, startling metric, contrarian premise).
5. **CTA Style**: How the author transitions into their call-to-action (subtle vs. direct).

The extracted rules are directly committed into the brand's `brand.md` under `## 3. Voice & Tone Rules`.

---

## 7. The 7-Point Diagnostic Brand Linter (`--audit`)

Apex Marketing OS includes a deterministic health auditor to evaluate any brand container:

```bash
python scripts/manage_brand.py --audit [brand_slug]
```

### The 7 Health Checkpoints:
1. **File Integrity Check**: Verifies `brand.md`, `claims_ledger.json`, `strategy.md`, and `settings.json` exist.
2. **ICP Specificity Check**: Confirms target audience defines specific roles, company stages, and acute pain points.
3. **Primary CTA Check**: Verifies actionable conversion steps are explicitly declared.
4. **Banned Cliché Scan**: Regex search for 17 forbidden corporate buzzwords (*"fast-paced world"*, *"delve"*, *"game-changer"*, *"supercharge"*, *"paradigm shift"*, etc.).
5. **Verified Claims Check**: Confirms `claims_ledger.json` contains valid, unexpired proof points.
6. **Channel Overlays Health**: Verifies `channels/` contains required channel-specific guidance.
7. **Memory Health**: Checks telemetry logs in `memory/` are active.

### Health Scoring Matrix:
* **Score 90–100 (Grade A)**: Production-Ready. Perfect isolation, zero clichés, verified claims.
* **Score 70–89 (Grade B)**: Usable with minor warnings (e.g. missing verified claims or vague CTA).
* **Score < 70 (Grade C/F)**: Needs remediation before production copy generation.

---

## 8. Dynamic Brand Resolution & Zero-Default Architecture

Apex Marketing OS enforces **100% brand decoupling**. No brand name or client identifier is ever hardcoded into engine scripts:

```mermaid
flowchart LR
    A["CLI Flag --brand <slug>"] -->|"Highest Priority"| RES["Resolved Active Brand"]
    B["brands/.active_brand.json"] -->|"Second Priority"| RES
    C["First Discovered in brands/"] -->|"Third Priority"| RES
    D["Zero Brands on Disk"] -->|"Graceful Null"| ZERO["None (Prompt /brand:new)"]
```

### Brand Switching Commands:
```bash
# List all registered brands on disk
python scripts/manage_brand.py --list

# Switch globally active brand
python scripts/manage_brand.py --switch acme

# View currently active brand profile
python scripts/manage_brand.py --info

# Scaffold brand from scratch via CLI
python scripts/manage_brand.py --create acme --name "Acme Corporation"
```

---

## 9. Team Brand Sharing & Colleague Collaboration

Apex Marketing OS bridges internal code repositories with the user's filesystem, providing an automated dropzone for team collaboration at **`~/Downloads/Apex User/shared-brands/`**.

```
~/Downloads/Apex User/shared-brands/
├── README.md                    # Instructions for exporting and importing
├── <brand_slug>/                # Portable brand folder
│   ├── brand.md                 # Brand DNA & Voice
│   ├── strategy.md              # Positioning & ICPs
│   ├── claims_ledger.json       # Verified Proof Points
│   ├── settings.json            # Technical Parameters
│   ├── channels/                # Channel Overlays
│   └── HOW_TO_USE_THIS_BRAND.md # Instant onboarding guide for colleagues
└── <brand_slug>-brand.md        # Standalone 1-file markdown for quick sharing
```

### Exporting a Brand for Colleagues:
```bash
# Export the currently active brand
python scripts/manage_brand.py --export

# Export a specific brand
python scripts/manage_brand.py --export acme

# Export all registered brands at once
python scripts/manage_brand.py --export-all
```

### Importing a Brand from a Colleague:
When a teammate drops their brand package or `brand.md` file into `~/Downloads/Apex User/shared-brands/`:
```bash
# Import by brand slug
python scripts/manage_brand.py --import acme

# Import from a custom path
python scripts/manage_brand.py --import "~/Downloads/acme-brand.md"
```

The import engine:
1. Validates that the package contains valid brand content.
2. Installs the container into `brands/<brand_slug>/`.
3. Auto-scaffolds external shelves in `~/Downloads/Apex User/reference/<brand_slug>` and `~/Downloads/Apex User/outputs/<brand_slug>`.
4. Updates the unified dashboard at `~/Downloads/Apex User/index.md`.

---

## 10. Master Command Reference

| Command / Shortcut | Underlying Script / Module | What It Does |
|---|---|---|
| `/brand:new` or `/brand:onboard` | `skills/apex-brand` | Launches Anti-Interrogation intake (Asset Inquiry $\rightarrow$ Core 3 $\rightarrow$ Draft). |
| `/brand:audit [slug]` | `scripts/manage_brand.py --audit` | Runs the 7-point health and cliché diagnostic linter (0–100 score). |
| `/brand:mimic` | `workflows/voice-mimicry.md` | Extracts voice cadence, rhythm, and vocabulary from 2–3 paste-in samples. |
| `/brand:switch <slug>` | `scripts/manage_brand.py --switch` | Switches the active brand binding across all skills and scripts. |
| `/brand:current` or `/brand:show` | `scripts/manage_brand.py --info` | Displays active brand DNA summary, claims count, and channel overlays. |
| `/brand:list` | `scripts/manage_brand.py --list` | Lists all registered brands in `brands/`. |
| `/brand:create <slug>` | `scripts/manage_brand.py --create` | Scaffolds a new brand container and external shelves. |
| `/brand:export [slug]` | `scripts/manage_brand.py --export` | Packages complete brand container into `shared-brands/` for colleagues. |
| `/brand:import <slug>` | `scripts/manage_brand.py --import` | Imports a brand package from `shared-brands/` into active engine. |
| `/memory:learn <rule>` | `scripts/manage_memory.py --add-rule` | Commits a new permanent rule or preference to the active brand's memory. |
| `/memory:list` | `scripts/manage_memory.py --list-rules` | Lists all active memory rules and corrections for the active brand. |

---

## 10. Auto-Wired `apex-simulation` Positioning Check & Cascading Brand Updates

- **Pre-Save `apex-simulation` Check:** New or repositioned `brand.md` and `strategy.md` files run through the `cmo` and `skeptical-buyer` (3-Second Scroll Test) lens in `skills/apex-simulation/` to ensure clear differentiation.
- **Cascading CLI Commands:** Use `--update-colors`, `--update-logo`, `--update-tagline`, `--add-product`, `--list-products`, and `manage_memory.py promote-winner` to evolve any brand cleanly with 100% multi-brand isolation.
