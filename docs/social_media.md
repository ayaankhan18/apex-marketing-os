# 📱 Apex Social Media Engine (`apex-social`) — Technical Documentation
<!-- Complete Architecture, Build History, and Operational Reference -->

## Contents
- [1. Executive Summary & Capabilities](#1-executive-summary-capabilities)
  - [Core Capabilities](#core-capabilities)
- [2. Directory & Component Layout](#2-directory-component-layout)
- [3. How It Was Built](#3-how-it-was-built)
- [4. Operational Runtime Workflow](#4-operational-runtime-workflow)
- [5. Verification & Benchmark Results](#5-verification-benchmark-results)
- [6. Multi-Brand Product Packshots, Cascading Logo/Colors & 1-Click PNG/PDF Studio](#6-multi-brand-product-packshots-cascading-logocolors-1-click-pngpdf-studio)

## 1. Executive Summary & Capabilities

**`apex-social`** is an organic social media operating system designed for Google Antigravity. It handles cross-platform content creation, strategic positioning, and visual direction across 7 platforms: **Instagram, LinkedIn, X (Twitter), Threads, YouTube Shorts, Facebook, and TikTok**.

### Core Capabilities
* **Multi-Format Content Generation**: Slide-by-slide PDF carousels, 30–60s video/Reel scripts, viral X threads, long-form LinkedIn thought-leadership posts, and 30-day cross-platform content calendars.
* **Deterministic Tone Reasoning**: Uses a dual-engine voice model (`voice-tones.md` + `tone-autopicker.md`) that deterministically selects the optimal emotional and stylistic blend based on funnel stage, platform norms, and topic sensitivity rather than defaulting to generic corporate copy.
* **Zero-Reference Creative Engine**: Features structured ideation modules with 12 narrative angles, psychological hook taxonomies, storytelling frameworks (PAS, BAB, Epiphany Bridge), and visual pattern interrupts.
* **Universal Brand Decoupling**: Contains zero hardcoded client facts. It dynamically binds to the active brand's `brands/<brand_slug>/brand.md` or a user-attached `brand.md` at runtime.

---

## 2. Directory & Component Layout

```
skills/apex-social/
├── SKILL.md                 # Universal Router (~80 lines; frontmatter trigger & routing table)
├── workflows/               # Step-by-Step SOPs (The "Process")
│   ├── content-creation.md          # Single post, caption, or batch drafting SOP
│   ├── content-calendar.md          # 30-day posting schedule & cadence engine
│   ├── video-scripting.md           # Reel/Short/TikTok script generation
│   ├── visual-creation.md           # Graphic & slide design briefs
│   ├── cross-posting.md             # Multi-platform adaptation without copy-pasting
│   ├── creative-ideation.md         # Cold-start angle & hook brainstorming
│   ├── creative-lab-experiment.md   # Frontier/Hybrid content risk & logging pass
│   ├── competitor-analysis.md       # Teardowns of competitor accounts
│   ├── trend-research.md            # Real-time cultural & niche trend scraping
│   ├── performance-review.md        # Analytics pattern analysis vs. KPI targets
│   ├── post-mortem.md               # Post classification (Worked / Partial / Failed)
│   └── team-collaboration.md        # Resolving conflicting multi-stakeholder inputs
│
├── templates/               # Structural Skeletons (The "Shape")
│   ├── post-types.md                # 24 distinct post skeletons + engagement templates
│   ├── carousel.md                  # Slide-by-slide card architecture & visual anchors
│   ├── reels.md                     # Shoot-ready video script layout (Hook, Body, CTA)
│   ├── linkedin.md                  # Long-form authority post formats
│   ├── threads.md                   # Multi-tweet / thread pacing structures
│   ├── promotional.md               # High-converting launch & promo post formats
│   ├── video-styles.md              # UGC, cinematic, tutorial, talking-head, animated
│   ├── creative-briefs.md           # Visual design handoff briefs
│   ├── technical-breakdowns.md      # Practitioner teardown formats (code, design, checkout)
│   ├── visual-components.md         # Split-cards, metric badges, quote callouts
│   ├── calendar.md                  # Calendar metadata schema
│   ├── voice-tones.md               # Foundation voice + 10 specialized sub-modes
│   └── tone-autopicker.md           # Deterministic mode selector heuristic
│
├── ideation/                # Zero-Reference Creative Taxonomies (The "Angles")
│   ├── angle-matrix.md              # 12 narrative angles (Contrarian, Teardown, Systems, etc.)
│   ├── hook-taxonomies.md           # Psychological hook triggers with verified examples
│   ├── storytelling-frameworks.md   # PAS, BAB, Epiphany Bridge, Hero's Journey
│   ├── visual-hooks.md              # 0-3 second pattern-interrupt catalog for video & slides
│   └── visual-metaphors.md          # Creative concept brainstorming for visuals
│
├── platforms/               # Channel-Specific Playbooks (The "Where")
│   ├── instagram.md                 # Feed, Reels, Stories, Carousels, algorithm norms
│   ├── linkedin.md                  # Professional feed, dwell time, formatting limits
│   ├── x.md                         # 280-char pacing, quote-tweet strategy, threads
│   ├── thread.md                    # Conversational text-first community norms
│   ├── facebook.md                  # Long-form community & group sharing dynamics
│   └── youtube-shorts.md            # High-retention vertical video loops
│
├── tools/                   # External Tool Bridges & Prompts
│   ├── mcp-requirements.md          # Tool fallback priority (Canva, Photoshop, Browser)
│   └── prompt-builders.md           # 2-stage Creative Director + Generation Prompts
│
└── compliance/              # Guardrails & Policy
    └── checklist.md                 # Claims checking, FTC disclosures, copyright
```

---

## 3. How It Was Built

1. **Extraction & Modernization**: Built by taking the battle-tested, production-grade social architecture created by the user and modernizing it into Antigravity's modular skill format.
2. **Decoupling Brand Identity**: Extracted all proprietary brand references, hardcoded URLs, and fixed client identities out of the skill files into `brands/<brand_slug>/`, leaving `skills/apex-social/` 100% agnostic.
3. **Dynamic Resolution Router**: Re-engineered `SKILL.md` to serve as a pure routing engine (~80 lines). It reads only the user's intent and loads *only* the specific 1–2 SOP files needed for the task, keeping context consumption under 3,000 input tokens.
4. **Integration with Python Engine & Visual Carousel Studio**:
   * Output files are automatically scaffolded upfront into isolated project folders under `~/Downloads/Apex User/outputs/<brand>/<project_slug>/` via `scripts/scaffold_project.py`.
   * Before saving any draft, `apex-social` runs an automatic **`apex-simulation` 3-Second Scroll-Stopper & Multi-Brand Isolation Check** (`skeptical-buyer.md` + `media-buyer.md`) to redline weak hooks and prevent cross-brand contamination.
   * `scripts/compile_carousel_html.py` embeds the active brand's `logo.png` in slide headers, renders brand-scoped product packshots (`Image: <product_slug>`) from `~/Downloads/Apex User/reference/<brand>/products/`, and includes toolbar buttons for **1-Click Export All Slides (1080×1350 PNG)** and **1-Click Export LinkedIn PDF (4:5)**.
   * High-performing posts can be promoted directly into `~/Downloads/Apex User/reference/<brand>/social/top-social-winners.md` via `python scripts/manage_memory.py promote-winner --brand <slug> --channel social ...`.
   * All drafts are deterministically audited via `scripts/validate_draft.py` for character limits, banned clichés, and verified numbers against `claims_ledger.json`.

---

## 4. Operational Runtime Workflow

When a user requests social content (e.g., *"Draft a 10-slide carousel on checkout UX"*):

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant Router as apex-social/SKILL.md
    participant Brand as brands/<brand>/brand.md
    participant Workflow as workflows/content-creation.md
    participant Template as templates/carousel.md
    participant Validator as scripts/validate_draft.py
    participant Project as UserOutputs/<brand>/<slug>/

    User->>Router: "Write a 10-slide Instagram carousel on mobile checkout mistakes"
    Router->>Brand: Read voice, ICPs, and platform settings
    Router->>Workflow: Load Step-by-Step SOP
    Workflow->>Template: Load Carousel structure & visual components
    Workflow-->>Router: Generate Draft Deliverable
    Router->>Validator: Run deterministic compliance & claim audit
    alt Validation Violations Found
        Validator-->>Router: Error report (banned buzzword or unverified stat)
        Router->>Workflow: Auto-revise draft to fix violations
    end
    Validator-->>Project: Save validated markdown to drafts/
    Router->>User: Deliver executive summary in chat with direct link to UserOutputs/<brand>/<slug>/
```

---

## 5. Verification & Benchmark Results
Evaluated against [`evals/golden_sets/social_golden_set.json`](../evals/golden_sets/social_golden_set.json) across X, LinkedIn, and Instagram test cases:
* **Score:** **100.0 / 100**
* **Checks Passed:** Character boundaries (X ≤ 280, IG ≤ 2200), zero banned clichés detected, verified claims matched in ledger, Flesch grade between 6.0 and 8.0.

---

## 6. Multi-Brand Product Packshots, Cascading Logo/Colors & 1-Click PNG/PDF Studio

- **Brand Logo & Cascading Palette:** Uses `brands/<brand_slug>/assets/logo.png` (`--update-logo`) and cascaded hex colors (`--update-colors`).
- **Multi-SKU Product Packshot Embedding:** Resolves `Image: <product_slug>` strictly from `~/Downloads/Apex User/reference/<brand_slug>/products/products.json` (`--add-product`).
