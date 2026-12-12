# ✍️ Apex Long-Form & SEO Blog Engine (`apex-blog`) — Technical Documentation
<!-- Complete Architecture, Build History, and Operational Reference -->

## Contents
- [1. Executive Summary & Capabilities](#1-executive-summary-capabilities)
  - [Core Capabilities](#core-capabilities)
- [2. Directory & Component Layout](#2-directory-component-layout)
- [3. How It Was Built](#3-how-it-was-built)
- [4. Operational Runtime Workflow](#4-operational-runtime-workflow)
- [5. Verification & Benchmark Results](#5-verification-benchmark-results)
- [6. Hard Brand-First Gate, First-Time Reference Harvest & Auto-Wired `apex-simulation`](#6-hard-brand-first-gate-first-time-reference-harvest-auto-wired-apex-simulation)

## 1. Executive Summary & Capabilities

**`apex-blog`** is an enterprise-grade long-form SEO, AEO (Answer Engine Optimization), and GEO (Generative Engine Optimization) publishing engine designed for Google Antigravity. It handles the complete lifecycle from trend/search gap discovery and topic scoring to multi-tone drafting, MCP image generation, and publication-ready schema markup.

### Core Capabilities
* **Two-Branch Writing Engine (`writing/engine.md`)**: Automatically adapts execution based on user input:
  * **Branch A (Report Provided)**: Skips straight to drafting using the supplied research, outline, or notes as the source pool.
  * **Branch B (Topic Only)**: Triggers trend discovery (`research/trends.md`) and seasonal trigger scanning (`research/seasonal-hooks.md`) to establish the content gap before drafting.
* **Ayan Mode Thinking & Voice System (`writing/tones/ayan-mode.md`)**: An 8-step cognitive thinking system that rejects obvious first-instinct drafts, blending sub-modes (Professional, Strategic, Contrarian, Educational, Direct) into an authoritative, practitioner-grounded voice.
* **Separated Technical Schema Markup**: Outputs a publication-ready markdown article alongside a **strictly separated `schema.json`** containing valid JSON-LD `Article` and `FAQPage` structured data (never merged into the markdown body).
* **Deterministic Claim Separation**: Enforces a strict binary rule: every factual claim is either explicitly sourced ("[fact] — Source: [Name, Year]") and verified against `claims_ledger.json`, or clearly framed as practitioner observation.
* **MCP Image Generation Pipeline**: Coordinates external image tools via a defined fallback chain (Nano Banana → Higgsfield → Canva) and writes prompt briefs formatted specifically for each engine.
* **Universal Brand Decoupling**: Contains zero hardcoded company facts. It dynamically binds to `brands/<brand_slug>/brand.md` or a user-attached `brand.md` at runtime.

---

## 2. Directory & Component Layout

```
skills/apex-blog/
├── SKILL.md                 # Universal Pipeline Router (~70 lines; step-by-step controller)
├── writing/                 # Drafting Engine & Tone Architecture
│   ├── engine.md                    # Core two-branch SEO/AI-citation writing engine
│   ├── settings.md                  # Word count tiers, readability targets, CTA rules
│   └── tones/                       # Voice & Thinking Systems
│       └── ayan-mode.md             # 8-step thinking system & multi-mode voice blend
│
├── research/                # Topic & Gap Discovery
│   ├── trends.md                    # Trend research & search gap identification SOP
│   └── seasonal-hooks.md            # Calendar-driven & trigger-based content hooks
│
├── topic-selection/         # Quantified Scoring Matrix
│   └── criteria.md                  # Search volume, intent, and authority scoring rubrics
│
├── image-prompts/           # Visual Directives & Styling
│   └── brand-style.md               # Prompt generation rules for hero & inline images
│
├── mcp-requirements/        # Tool Fallback Chains
│   └── README.md                    # Research tier (free vs paid) & Image tool fallback
│
├── output/                  # Publication Packaging
│   └── format.md                    # Rules for saving .md, separate schema.json, and assets
│
├── freshness/               # Lifecycle Monitoring
│   └── README.md                    # Content decay, sensitivity tiers & review flags
│
├── critique/                # Standardized Quality Reviews
│   └── README.md                    # Unified multi-stage critique and teardown format
│
├── repurposing/             # Downstream Multi-Channel Adaptation
│   └── README.md                    # SOP for adapting pillar posts to LinkedIn/Threads
│
├── .agents/training-references/blog/ # Creator Exemplars & Benchmarks
│   └── HOW_TO_USE.md                # Reference guide & benchmarks
│
├── dashboard.md             # One-glance status: pending reviews, freshness alerts
└── README-USER.md           # Founder checklist & immutable change log
```

---

## 3. How It Was Built

1. **Extraction from Proven Architecture**: Integrated the complete, battle-tested editorial blog pipeline.
2. **Decoupled from Fixed Brand**: Removed all hardcoded company references. Unified the skill as universal **`apex-blog`** in alignment with the OS naming standard.
3. **Dynamic Author & Context Binding**: Re-engineered `writing/engine.md` so author profiles (name, bio, role, social links) and brand positioning are dynamically pulled from the active `brands/<brand_slug>/brand.md` or user-attached file.
4. **Project Scaffolding & Validation Integration**:
   * Integrated with `scripts/scaffold_project.py` to provision isolated task containers upfront under `.agents/training-output/` and `~/Downloads/Apex User/outputs/<brand_slug>/<slug>/`.
   * Connected with `scripts/validate_draft.py` to audit banned openers (*"In today's world"*, *"It's no secret that"*), character limits, and claims verification.

---

## 4. Operational Runtime Workflow

When a user requests a blog post (e.g., *"Write a pillar post on Core Web Vitals"*):

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant Router as apex-blog/SKILL.md
    participant Brand as brands/<brand>/brand.md
    participant Research as research/trends.md
    participant Engine as writing/engine.md
    participant Images as image-prompts/brand-style.md
    participant Project as UserOutputs/<brand>/<slug>/

    User->>Router: "Write a blog post on Core Web Vitals for E-Commerce"
    Router->>Brand: Load brand truth, ICPs, and primary author profile
    alt Topic Only Provided (Branch B)
        Router->>Research: Execute trend & gap discovery
        Research-->>Engine: Supply research report & source pool
    else Outline / Report Provided (Branch A)
        User-->>Engine: Direct source pool handoff
    end
    Engine->>Engine: Apply Ayan Mode thinking & fixed SEO/AEO article structure
    Engine-->>Router: Draft complete (Article Body + Key Takeaways)
    Router->>Images: Generate feature & inline image prompts via MCP chain
    Router->>Project: Save article.md, schema.json, and image-prompts.md to drafts/ & assets/
    Router->>User: Present deliverable summary with direct clickable link to UserOutputs/<brand>/<slug>/
```

---

## 5. Verification & Benchmark Results
Evaluated against [`evals/golden_sets/blog_golden_set.json`](../evals/golden_sets/blog_golden_set.json):
* **Score:** **90.0 / 100 (PASS)**
* **Checks Passed:** Complete structural hierarchy (H1, Key Takeaways box, H2 definitions, tools, methodology, conclusion), zero banned openers, valid statistical citations registered in `claims_ledger.json`, Flesch readability in practitioner band.

---

## 6. Hard Brand-First Gate, First-Time Reference Harvest & Auto-Wired `apex-simulation`

1. **Hard Brand-First Gate:** If `brands/.active_brand.json` is `null`, `apex-blog` routes to `skills/apex-brand` first to establish `brand.md` and `claims_ledger.json`.
2. **First-Time Blog Reference & Demand Harvest (`top-blog-winners.md`):** On the first blog run for a brand, the live `browser` subagent + `search_web` inspects the brand's `/blog` and search demand, saving top articles to `~/Downloads/Apex User/reference/<brand_slug>/blogs/top-blog-winners.md` and populating `brands/<brand_slug>/channels/brand-blog.md`.
3. **Multi-Brand Product Catalog Integration:** Reads authentic SKU packshots and product specs from `~/Downloads/Apex User/reference/<brand_slug>/products/products.json` (`--add-product`).
4. **Auto-Wired `apex-simulation` Pre-Save Gate:** Automatically runs the opening H1/lead and key claims through `skills/apex-simulation/` (`skeptical-buyer` 3-Second Scroll Test + `psychologist` + `compliance`) and verifies 100% multi-brand isolation before saving.
5. **Winner Promotion:** Promote top-performing articles into `top-blog-winners.md` via `python scripts/manage_memory.py promote-winner --brand <slug> --channel blogs ...`.
