---
name: apex-strategy
description: Universal digital marketing strategy & strategic intelligence operating system — executes the complete 9-step strategy continuum from adaptive client discovery and market research to competitor teardowns, brand audits, 8D audience personas, evidence-based channel mix, persona messaging matrices, measurement frameworks, and 10x Big Bets. Category-agnostic (D2C, B2B, Marketplace, Omnichannel/Hybrid, Services). Generates boardroom pitch decks (Google Slides / PPTX), complete strategy dossiers, 90-day execution roadmaps, and approval-gated downstream execution handoffs to apex-social and apex-blog. Use when the user asks to "build a marketing strategy," "audit competitors," "create audience personas," "run market research," "plan a channel mix," or "design a strategic pitch deck."
metadata:
  tier: domain-skill
  canonical_dir: skills/apex-strategy/
---

# Apex Strategy Operating System (`apex-strategy`)

A universal Chief Strategy Officer (CSO) cognitive engine based on the continuous 9-step digital marketing strategy framework. It does not generate disconnected tactics or low-level copywriting — it diagnoses root business problems, analyzes empirical market tension, and prescribes defensible, evidence-backed strategic plans across any business model.

Finished deliverables save directly to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/strategy/` (with internal test sandbox in `.agents/training-output/<brand_slug>/<project_slug>/strategy/`) and governance logs reside in `governance/apex-strategy/`. Client references are ingested from `~/Downloads/Apex User/reference/` and creator training exemplars reside in `.agents/training-references/strategy/`.

## Contents
- [Autonomous Natural Language Intent Triggers (Zero-Command Execution)](#autonomous-natural-language-intent-triggers-zero-command-execution)
- [File Map](#file-map)
- [The Seven Standing Rules of Apex Strategy](#the-seven-standing-rules-of-apex-strategy)
- [When to Activate](#when-to-activate)
- [Anti-Patterns](#anti-patterns)

## Autonomous Natural Language Intent Triggers (Zero-Command Execution)

Do NOT wait for the user to type `/strategy:*` commands. Whenever the user expresses natural language intent, immediately map to the pipeline:
- *"Build a full digital marketing strategy for [brand/product]"* $\rightarrow$ Complete 9-step pipeline (`steps/01-objectives-brief.md` through `steps/09-big-bets.md`)
- *"Interview this client / diagnose our marketing bottleneck"* $\rightarrow$ `steps/01-objectives-brief.md` + `frameworks/laddering-technique.md`
- *"Analyze our market size, growth drivers, or TAM/SAM/SOM"* $\rightarrow$ `steps/02-market-overview.md` + `frameworks/so-what-test.md`
- *"Audit these 3 competitors and find our strategic advantage"* $\rightarrow$ `steps/03-competitor-audit.md` + `templates/competitor-scorecard.md`
- *"Audit our brand pricing, messaging, and customer reviews"* $\rightarrow$ `steps/04-brand-audit.md`
- *"Create detailed buyer personas / customer profiles"* $\rightarrow$ `steps/05-audience-personas.md` + `templates/persona-card.md`
- *"Recommend where we should spend our marketing budget"* $\rightarrow$ `steps/06-channel-mix.md`
- *"Define what we should say to our audience across the funnel"* $\rightarrow$ `steps/07-creative-messaging.md` + `templates/messaging-matrix.md`
- *"Design our KPI dashboard and reporting framework"* $\rightarrow$ `steps/08-measurement-reporting.md`
- *"Give me 3 bold, transformational 10x ideas / Big Bets"* $\rightarrow$ `steps/09-big-bets.md`

## File Map

```
steps/                     The 9-Step Sequential Strategy Pipeline
  01-objectives-brief.md     Dynamic Discovery, Adaptive Laddering, Root Problem Collapser
  02-market-overview.md      Market Sizing (TAM/SAM/SOM), Macro Trends & "So What?" Test
  03-competitor-audit.md     5-Question Analysis, Replicate vs. Avoid vs. Exploit Matrix
  04-brand-audit.md          Price Mapping, Language Audit, Perception Gap Analysis (3★ vs 5★)
  05-audience-personas.md    8-Dimension Persona Architecture & Buying Journey Mapping
  06-channel-mix.md          Evidence-Based Channel Allocation & 70/20/10 Budget Slices
  07-creative-messaging.md   Persona Message Architecture & Funnel Creative Guidance
  08-measurement-reporting.md KPI Hierarchy (North Star, Primary, Diagnostic) & Cadence
  09-big-bets.md             10x Non-Consensus Category Transformation Plays
categories/                Universal Business Model Playbooks
  d2c.md                     Consumer Tech, Apparel, FMCG, Beverage (Volume Trap vs. Value)
  b2b_enterprise.md          SaaS, Industrial, High-Ticket (Buying Committees, ABM)
  marketplace.md             Aggregators, Two-Sided Networks, Hyper-Local Density
  omnichannel_hybrid.md      B2B + B2C Dual-Track, Retail Distribution + Direct Web Conflict
  services_agency.md         Professional Services, Consultancies, Retainer Models
frameworks/                Core Strategic Cognitive Models
  so-what-test.md            Data -> So What? -> Strategic Implication Triad
  root-problem-collapser.md  Collapsing 15 symptom complaints into 1 North Star problem
  laddering-technique.md     Adaptive Contextual Probing to reach commercial truth
  evidence-trail-matrix.md   Traceability mapping Steps 6 & 7 back to Steps 2, 3, 4, 5
  anti-patterns.md           Avoiding the "Done In Wrong Way" traps (Copywriter trap, Data dump)
templates/                 Standardized Production Artifacts
  discovery-brief-template.md Standard Client Intake & Signed Scope Document
  competitor-scorecard.md    10-point competitor audit matrix
  persona-card.md            8-dimension persona profile (Emotion first, then demographics)
  messaging-matrix.md        Persona x Funnel Stage messaging grid
  execution-roadmap-template.md 90-day phased milestone rollout
  handoff-brief-template.md  Gated downstream execution contract for social, blog, and ads
  reference-decision-trail-template.md Full reference citations, cognitive thinking trail & trade-offs
playbooks/                 Interactive Modes & Simulation Training
  clarity-mode.md            Dissecting client confusion and finding the North Star
  practice-mode.md           Interactive client roleplay simulator
  action-mode.md             Fast-turnaround commercial strategy sprint
benchmarks/                Permanent Strategy Knowledge & Case Study Registry
  INDEX.md                   Master Catalog of all real-world strategy case studies
  case-sleepy-owl-d2c.md     Beverage D2C: The "Stuck in the Middle" Dilemma & Cold Brew Moat
  case-zomato-marketplace.md Two-Sided Platform: CAC Bleed, Gold Loyalty, & Hyperpure Lock
  case-boat-consumer-tech.md Consumer Tech: The Volume Trap & Moving from Specs to Youth Identity
  case-godrej-omnichannel.md FMCG Omnichannel: Dealer Channel Conflict & 3-Tier SKU Parity
  case-tekla-b2b-industrial.md B2B Enterprise Software: Multi-Stakeholder Buying & High-Ticket ABM
  anti-patterns-wrong-way.md Forensic Analysis: The 5 Sins of Failed Strategy Decks
tools/
  mcp-requirements.md        Google Slides (gslides) and research tool chains
  presentation-director.md   Slide composition, visual hierarchy & layout guides
```

## The Seven Standing Rules of Apex Strategy

0. **Hard Brand-First & First-Time Strategy Reference Gate (`Setup Once, Use Forever`):**
   - Run `python scripts/manage_brand.py --status`.
   - **If `active_brand` is `null` or `brands/<brand_slug>/brand.md` is missing/unpopulated:** Stop and route immediately to `skills/apex-brand/workflows/onboarding-flow.md` (and `extract-from-source.md`) to build the brand container (`brand.md`, `claims_ledger.json`, `assets/logo.png`) first.
   - **First-Time Strategy Reference Harvest:** Check if `~/Downloads/Apex User/reference/<brand_slug>/strategy/` has reference benchmarks and if `brands/<brand_slug>/strategy.md` is populated. If empty/unpopulated on first run, notify the user upfront, use the live `browser` subagent + `search_web` to inspect the brand's storefront and top 2–3 competitors, save `~/Downloads/Apex User/reference/<brand_slug>/strategy/competitor-landscape-winners.md`, and populate `brands/<brand_slug>/strategy.md`. Once saved, skip setup on future strategy runs.
1. **Diagnosis Before Prescription:** Steps 1–5 are Diagnosis; Steps 6–7 are Prescription; Steps 8–9 are Accountability & Elevation. Never recommend a channel or message without diagnostic backing.
2. **The "So What?" Test:** Raw statistics without direction are banned. Every data point must state: `Data` $\rightarrow$ `So What? (Tension)` $\rightarrow$ `Strategic Implication`.
3. **The Golden Evidence Trail:** Every channel choice (Step 6) and messaging angle (Step 7) must explicitly cite proof from Step 2 (Market), Step 3 (Competitor), Step 4 (Brand), or Step 5 (Persona).
4. **The Strategist Authority Boundary:** A strategist diagnoses the problem and prescribes the solution. Never write low-level ad copy or product descriptions inside strategic slide decks.
5. **The 3-Phase Strategy-to-Execution Governance Loop:**
   - **Phase 1:** Strategy Formulation (Steps 1–9) $\rightarrow$ Pitch Deck + Strategy Dossier.
   - **Phase 2 (Hard Approval Gate):** The AI halts. No downstream writing or spending begins until human approval.
   - **Phase 3 (Gated Handoff):** Compiles specialized handoffs (`handoff-social.md`, `handoff-blog.md`, `handoff-email.md`, `handoff-ads.md`) using [handoff-brief-template.md](templates/handoff-brief-template.md) and 90-day plans using [execution-roadmap-template.md](templates/execution-roadmap-template.md) for `apex-social`, `apex-blog`, `apex-email`, and `apex-ads` to execute within strict strategic guardrails.
6. **The Human Verification & Reference Trail Rule (Take Care of Human and AI):**
   - *"Use AI for formatting. Never for thinking."*
   - Whenever delivering a strategy, always inform the user: *"It is better you recheck it once, it will take a small amount of time to do."*
   - Automatically compile `reference.md` using [reference-decision-trail-template.md](templates/reference-decision-trail-template.md) alongside the deliverables in `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/strategy/reference.md` (with internal test copy in `.agents/training-output/<brand_slug>/<project_slug>/strategy/`), detailing:
     - All research reference sources, documents, and data points used.
     - The cognitive thinking process behind every decision across the 9 steps.
     - Trade-off analysis: What alternatives were considered, what was chosen against, and why.
     - Vulnerable assumptions flagged for human verification.
     - Active learning protocol: Any corrections from the user immediately feed into the brand's persistent memory.
7. **The Benchmark Anchoring, Auto-Wired `apex-simulation` Council & Winner Promotion Shield:**
   - Before finalizing any strategy dossier or pitch deck, cross-reference the business model against `benchmarks/INDEX.md` and `~/Downloads/Apex User/reference/<brand_slug>/strategy/competitor-landscape-winners.md`.
   - **Auto-Wired `apex-simulation` Pre-Save Gate:** Run the strategy dossier and presentation deck through an internal **CMO + Media Buyer + Skeptical Buyer pass** (`skills/apex-simulation/`) before saving to redline weak positioning, unrealistic channel budgets, or unconvincing persona messaging, and verify 100% multi-brand isolation for `<brand_slug>` (using `<brand_slug>`'s official hex colors and `brands/<brand_slug>/assets/logo.png` when compiling `.pptx` via `scripts/generate_strategy_pptx.py`).
   - **Winner Promotion (`Multi-Brand Isolated`):** When a strategy play or benchmark wins, promote it into the brand's permanent strategy reference shelf via `python scripts/manage_memory.py promote-winner --brand <brand_slug> --channel strategy --title "<Title>" --hook "<Core Strategic Play>" --file "<DossierPath>"`.
   - Run the deck through `benchmarks/anti-patterns-wrong-way.md` and `python scripts/validate_strategy.py` to guarantee zero tactical ad-copy dumps, zero placeholder slides, and 100% first-principles integrity.

---

## When to Activate

- Formulating a 9-step digital marketing strategy dossier, TAM/SAM/SOM market sizing, competitor teardown scorecard, 8D buyer personas, channel mix, or boardroom pitch deck.

## Anti-Patterns

- Never prescribe channels (Step 6) or messaging (Step 7) without diagnostic evidence from Steps 1–5.
- Never include raw statistics that fail the `Data -> So What? -> Strategic Implication` test.
