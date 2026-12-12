---
name: apex-brand
description: Autonomous Brand Architecture, Onboarding & Dynamic Identity Evolution Operating System for Apex Marketing OS. Designs, extracts, audits, and evolves brand identities (brand.md, strategy.md, claims_ledger.json, settings.json, channel overlays, and live social/blog winner references) with zero user irritation. Features the Hard Brand-First Gate, Bidirectional Live Browser Cross-Navigation (Website <-> Social <-> Docs), First-Time Live Reference Harvester, 3-Question Frictionless Intake, 6 Calibrated CMO Voice Archetypes, and On-Demand Brand/Reference Refresh. Use whenever no brand is active, or when the user asks to "onboard a new brand," "create a brand file," "extract brand from website/social/deck," "update our brand," "refresh our social/blog references," or "audit our brand voice."
metadata:
  tier: domain-skill
  canonical_dir: skills/apex-brand/
---

# Apex Brand Architecture & Onboarding Operating System (`apex-brand`)

A universal brand engineering operating system that transforms websites, live social media feeds, pitch decks, and founder notes into complete, high-potency brand truth containers and reference libraries.

It enforces **The Setup-First, Harvest-Once Philosophy**:
1. **Hard Brand-First Gate (`No Brand = Setup First`):** If `brands/.active_brand.json` is `null` or `brand.md` is unpopulated, building the brand foundation is always Priority #1 before generating any marketing asset.
2. **Bidirectional Cross-Channel Discovery (`Website <-> Social <-> Docs`):**
   - If the user provides only a **website URL**: the agent inspects the site via the live `browser` subagent, discovers their linked social profiles (Instagram, LinkedIn, X, YouTube) and `/blog`, and navigates across all of them.
   - If the user provides only a **social media link/handle**: the agent inspects the social profile via the live `browser`, finds the bio link to their website, and navigates to the website to extract product offerings, pricing, and proof points.
   - If the user provides **documents/PDFs**: the agent ingests the documents and visits any embedded website/social links via the live browser.
3. **First-Time Live Reference Harvesting (`Do It Once, Use Forever`):**
   - Automatically harvests the brand's **most-liked, highest-engagement social posts** into `~/Downloads/Apex User/reference/<brand_slug>/social/top-social-winners.md` (and populates `brands/<brand_slug>/channels/brand-social.md`) and **best-performing blog posts + search demand** into `~/Downloads/Apex User/reference/<brand_slug>/blogs/top-blog-winners.md` (and populates `brands/<brand_slug>/channels/brand-blog.md`).
   - If a brand is pre-launch (0 posts/blogs), it harvests top category competitor benchmarks instead.
4. **On-Demand Future Updates (`workflows/update-brand.md`):** Whenever the user wants to update brand positioning, add offerings/CTAs, or re-harvest fresh social/blog references in the future, `update-brand.md` updates them cleanly in place.

---

## Contents
- [🛑 Activation Guardrail: When to Setup vs. When to Bind Silently vs. When to Update](#-activation-guardrail-when-to-setup-vs-when-to-bind-silently-vs-when-to-update)
- [Autonomous Natural Language Intent Triggers (Zero-Command Execution)](#autonomous-natural-language-intent-triggers-zero-command-execution)
- [File Map](#file-map)
- [Workspace Directory Contracts](#workspace-directory-contracts)
- [When to Activate](#when-to-activate)
- [Anti-Patterns](#anti-patterns)

## 🛑 Activation Guardrail: When to Setup vs. When to Bind Silently vs. When to Update

> [!CAUTION]
> **Deterministic 3-State Brand Gate (`python scripts/manage_brand.py --status`):**
> 1. **State A — No Active Brand (`active_brand: null` or missing `brand.md`):**
>    - **MUST initiate Brand Setup first** (`workflows/onboarding-flow.md` / `workflows/extract-from-source.md`). Never write generic content without setting up the brand container first.
> 2. **State B — Active Brand Exists, First-Time Channel Run (`NEEDS_FIRST_TIME_HARVEST`):**
>    - Do NOT re-ask core `brand.md` questions. Notify the user upfront that you are running the one-time live browser reference harvest for that channel (`social` or `blog`), save `top-social-winners.md` / `top-blog-winners.md` into `~/Downloads/Apex User/reference/<brand_slug>/`, and populate `brands/<brand_slug>/channels/brand-social.md` or `brand-blog.md`.
> 3. **State C — Active Brand & Channel References Already Populated (`READY`):**
>    - **Zero Interruption:** Silently bind to `brands/<active_brand>/` and `~/Downloads/Apex User/reference/<active_brand>/` and execute the user's request immediately!
> 4. **State D — Explicit Brand or Reference Update Requested:**
>    - If the user says *"update our brand"*, *"change our CTA/ICP"*, *"refresh our social/blog references"*, or *"re-scan our website/Instagram"*, route immediately to `workflows/update-brand.md`.

---

## Autonomous Natural Language Intent Triggers (Zero-Command Execution)

Do NOT wait for the user to type `/brand:*` commands. Whenever the user expresses natural language intent (or when `active_brand` is `null`), immediately map to the workflow:
- *"I have a new client / brand to set up"* (or any task when `active_brand` is `null`) $\rightarrow$ `workflows/onboarding-flow.md`
- *"Create a brand file from this website / social link / PDF deck"* $\rightarrow$ `workflows/extract-from-source.md`
- *"Update our ICP / CTA / positioning / refresh our social or blog references"* $\rightarrow$ `workflows/update-brand.md`
- *"Learn my writing style / sound like me"* $\rightarrow$ `workflows/voice-mimicry.md`
- *"Audit our brand.md / is our brand file complete?"* $\rightarrow$ `workflows/brand-audit.md`
- *"Refine our brand voice based on my recent feedback"* $\rightarrow$ `workflows/voice-evolution.md`
- *"Export / import / share my brand file with my colleague"* $\rightarrow$ `workflows/share-brand.md`

---

## File Map

```
workflows/                   Step-by-Step SOP Workflows
  onboarding-flow.md           The friction-free setup protocol (Asset Inquiry -> Live Cross-Navigation -> Core Anchors -> Draft)
  extract-from-source.md       3-Source Live Browser Triangulation (Website <-> Social <-> Docs) & First-Time Reference Harvester
  update-brand.md              In-place Brand DNA updates + On-Demand Live Reference & Channel Re-Harvesting
  voice-mimicry.md             Cadence, sentence rhythm, and vocabulary extraction from writing samples
  brand-audit.md               7-point diagnostic linter for brand.md completeness and proof coverage
  voice-evolution.md           Dynamic voice updates from memory/feedback_log.jsonl learnings
  share-brand.md               Packaging, exporting & importing brand packages for team collaboration

frameworks/                  Brand Engineering Foundations
  anti-interrogation.md        The 3-tier information model (Core Anchors vs. Inferred vs. Earned)
  messaging-hierarchy.md       Transformation bridge, value proposition, and official CTA anchors
  claims-substantiation.md     Extracting and staging verified proof metrics ($X%, $Y)

templates/                   Master Blueprints & Archetypes
  brand-template.md            The comprehensive master brand.md blueprint
  archetypes/                  6 Expert-Calibrated CMO Voice Archetypes
    practitioner-authority.md    Direct, engineering/growth-grounded, zero fluff (Stripe, Linear, Vercel)
    bold-contrarian.md           Challenges industry sacred cows, high hook rate (Basecamp, DHH)
    educational-specialist.md    Masterclass teardowns, visual split-cards, frameworks (Reforge, Lenny)
    conversational-operator.md   Transparent building in public, founder peer (Indie founders)
    high-performance-growth.md   High-urgency, benefit-centric, objection handling ($100M Offers)
    elevated-premium.md          Understated confidence, quiet luxury, refined restraint (Apple, Aesop)
```

### Direct Template & Voice Archetype Links

- **Core Container Templates:** [brand-template.md](templates/brand-template.md) · [brands/brand.template.md](../../brands/brand.template.md) · [brands/strategy.template.md](../../brands/strategy.template.md)
- **CMO Voice Archetypes:** [practitioner-authority.md](templates/archetypes/practitioner-authority.md) · [bold-contrarian.md](templates/archetypes/bold-contrarian.md) · [educational-specialist.md](templates/archetypes/educational-specialist.md) · [conversational-operator.md](templates/archetypes/conversational-operator.md) · [high-performance-growth.md](templates/archetypes/high-performance-growth.md) · [elevated-premium.md](templates/archetypes/elevated-premium.md)

---

## Workspace Directory Contracts

When `apex-brand` finalizes or updates a brand container, it provisions across the **Dual-Plane Architecture**:

1. **Skill Repository (`brands/<brand_slug>/`):**
   - `brand.md`: Master Brand DNA (Identity, ICPs, Voice, CTA Anchors, Logo & Hex Colors)
   - `strategy.md`: Commercial Positioning & Content Pillars (stress-tested via `apex-simulation` `cmo.md` & `skeptical-buyer.md`)
   - `claims_ledger.json`: Verified Proof & Statistical Metrics ($X%, $Y)
   - `settings.json`: Platform limits, aspect ratios, tool preferences, cascaded `design_tokens` (`--update-colors`, `--update-logo`, `--update-tagline`)
   - `assets/logo.png`: Official Brand Logo (auto-extracted via `--update-logo` and embedded in HTML carousels & `.pptx` strategy decks)
   - `channels/brand-*.md`: Dynamic Modular Channel Overlays (`brand-social.md`, `brand-blog.md`, `brand-ads.md`, `brand-email.md` + any future skill channel)
   - `memory/`: Brand-scoped append-only feedback & winner logs (`feedback_log.jsonl`, `learnings.jsonl`)

2. **External User Downloads Surface (`~/Downloads/Apex User/`):**
   - `reference/<brand_slug>/brand/logo.png`: Mirrored official Brand Logo
   - `reference/<brand_slug>/products/`: Multi-SKU Product Catalog (`products.json` + authentic `<sku>.png` packshots managed via `--add-product` / `--list-products`, strictly isolated per brand)
   - `reference/<brand_slug>/social/top-social-winners.md`: Harvested & promoted top-performing social posts (`manage_memory.py promote-winner`)
   - `reference/<brand_slug>/blogs/top-blog-winners.md`: Harvested & promoted top-performing blog articles
   - `reference/<brand_slug>/strategy/competitor-landscape-winners.md`: Harvested & promoted strategic benchmarks
   - `outputs/<brand_slug>/`: Scoped project deliverable shelves
   - `index.md`: Mission Control Dashboard synchronized to active brand

---

## When to Activate

- Automatically before any marketing task when `brands/.active_brand.json` is `null` or `brand.md` is unpopulated.
- When onboarding a new brand, extracting brand DNA and references from a website/social profile/deck, auditing brand completeness, switching brands, or updating brand DNA and channel references.

## Anti-Patterns

- Never generate generic social copy, blog posts, or strategies when no active brand exists—always set up the brand container first.
- Never stop at a single URL when cross-channel links exist; always cross-navigate `Website <-> Social <-> Blog` via the live `browser` subagent.
- Never re-run first-time setup or re-interrogate the user once `brand.md`, `channels/brand-*.md`, and `reference/<brand>/*` are already populated (unless the user explicitly asks to update or refresh).
