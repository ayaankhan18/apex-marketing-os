# 🏛️ Apex Digital Marketing Strategy OS (`apex-strategy`) — Technical Reference

<!-- Living Technical Specification & Architecture Manual for skills/apex-strategy -->

## Contents
- [1. Capabilities & Scope](#1-capabilities-scope)
  - [Core Capabilities:](#core-capabilities)
- [2. Internal File Map & Responsibilities](#2-internal-file-map-responsibilities)
- [3. The 9-Step Strategic Sequence](#3-the-9-step-strategic-sequence)
- [4. Universal Category Matrix](#4-universal-category-matrix)
- [5. Automated Automation Tooling & CLI Integration](#5-automated-automation-tooling-cli-integration)
  - [1. `scripts/run_strategy.py`](#1-scriptsrunstrategypy)
  - [2. `scripts/validate_strategy.py`](#2-scriptsvalidatestrategypy)
  - [3. `scripts/generate_strategy_pptx.py`](#3-scriptsgeneratestrategypptxpy)
  - [4. `scripts/ingest_strategy_deck.py`](#4-scriptsingeststrategydeckpy)
- [6. Strategic Validation & Evaluation Suite](#6-strategic-validation-evaluation-suite)
- [7. The Human Verification & Reference Trail Protocol](#7-the-human-verification-reference-trail-protocol)
- [8. Hard Brand-First Gate, Custom Brand PPTX Styling & Auto-Wired `apex-simulation` Council](#8-hard-brand-first-gate-custom-brand-pptx-styling-auto-wired-apex-simulation-council)

## 1. Capabilities & Scope

`apex-strategy` is an autonomous Chief Marketing Officer and Digital Marketing Strategy Director. It operationalizes Ayan Khan's end-to-end 9-Step Strategy Masterclass Framework, transforming raw client briefs, competitor chaos, and market data into boardroom-ready strategic assets.

### Core Capabilities:
1. **Adaptive Discovery & Problem Collapsing:** Uses dynamic laddering techniques to collapse 15 operational symptoms into 1 single, non-obvious Root Problem Sentence.
2. **Category-Agnostic Strategy Formulation:** Houses dedicated category operational playbooks for D2C/Consumer Tech, B2B Enterprise, Hyperlocal Marketplaces, Omnichannel/Hybrid Retail, and Services/Agency.
3. **The 3-Tier "So What?" Test:** Mandates that no data point is dumped into deliverables without identifying the commercial tension and the concrete strategic implication.
4. **The Golden Evidence Trail:** Mathematically and logically links downstream Channel Mix (Step 6) and Messaging (Step 7) back to empirical diagnostic research (Steps 2, 3, 4, 5).
5. **The Strategist Authority Principle:** Strictly enforces the separation between strategic diagnosis/prescription and tactical execution. The strategist defines angles, proof points, and channels, but **never writes raw social captions or ad copy** inside strategy decks (the "copywriter trap").
6. **The 5-Part Enterprise Deliverable Standard:**
   - Strategic Research Dossier (`strategy-dossier.md`)
   - 18–22 Slide Boardroom Presentation Deck (`presentation-deck.md` & `.pptx`)
   - 90-Day Phased Execution Roadmap (`execution-roadmap.md`)
   - Gated Downstream Handoff Briefs (`handoff-briefs/`)
   - Strategic Reference Trail & Trade-Off Matrix (`reference.md`)

---

## 2. Internal File Map & Responsibilities

```
skills/apex-strategy/
├── SKILL.md                         # Universal Strategy Router (~100 lines)
│
├── steps/                           # 📐 The 9 Foundational Strategic SOPs
│   ├── 01-objectives-brief.md       # Discovery interview, adaptive laddering, 5-step problem collapser
│   ├── 02-market-overview.md        # TAM/SAM/SOM sizing, macro forces, mandatory 3-tier "So What?" test
│   ├── 03-competitor-audit.md       # 5-question audit, Replicate vs. Avoid vs. Exploit matrix, positioning coordinates
│   ├── 04-brand-audit.md            # Price mapping vs. market, language frequency, 3-star review perception gap
│   ├── 05-audience-personas.md      # 8-dimension persona architecture (emotional truth first, buying journey, sizing)
│   ├── 06-channel-mix.md            # Golden Evidence Trail, Intent vs. Discovery channels, 70/20/10 capital allocation
│   ├── 07-creative-messaging.md     # Message architecture, full-funnel TOFU/MOFU/BOFU matrix, creative direction
│   ├── 08-measurement-reporting.md  # 3-tier metrics hierarchy (North Star, Channel KPIs, Diagnostics), dashboard wireframes
│   └── 09-big-bets.md               # 3 archetypes of 10x transformation (non-consumption, education, asymmetry)
│
├── categories/                      # 🏢 Universal Category Playbooks (100% Brand-Agnostic)
│   ├── d2c.md                       # Volume trap vs. value creation, margin pressure, retention
│   ├── b2b_enterprise.md            # Buying committees, 9-month sales cycles, ABM, pipeline velocity
│   ├── marketplace.md               # Two-sided network liquidity, hyperlocal density, discount addiction
│   ├── omnichannel_hybrid.md        # Retail distribution vs D2C web, trade margin parity
│   └── services_agency.md           # Time-for-money trap, authority positioning, productized advisory
│
├── benchmarks/                      # 🏛️ Sovereign Strategy Knowledge & Case Study Library
│   ├── INDEX.md                     # Master catalog table (Brand, category, problem, winning levers, links)
│   ├── case-sleepy-owl-d2c.md       # D2C Coffee: "Stuck in the Middle" trap, trial sachets, 30-day ritual refills
│   ├── case-zomato-marketplace.md   # Platform: CAC bleed, Zomato Gold loyalty moat, Hyperpure B2B supply lock
│   ├── case-boat-consumer-tech.md   # Consumer Tech: Volume trap, moving from specs to youth identity & wearables
│   ├── case-godrej-omnichannel.md   # FMCG Omnichannel: Retail dealer conflict, 3-tier SKU pricing, QR CRM capture
│   ├── case-tekla-b2b-industrial.md # B2B Enterprise Software: Multi-stakeholder buying committee consensus, ABM
│   └── anti-patterns-wrong-way.md   # Forensic Audit: The 5 sins of failed strategy decks (boAt, Duolingo, Starbucks)
│
├── frameworks/                      # 🧠 Strategic Mental Models & Linters
│   ├── so-what-test.md              # Data -> So What? Tension -> Strategic Implication
│   ├── root-problem-collapser.md    # 5-step heuristic collapsing 15 symptoms into 1 root problem sentence
│   ├── laddering-technique.md       # Dynamic contextual probing to reach commercial truth
│   ├── evidence-trail-matrix.md     # Full traceability mapping Steps 6/7 back to Steps 2/3/4/5
│   └── anti-patterns.md             # The 5 fatal strategy traps (copywriter trap, data dump, generic tactics)
│
├── templates/                       # 📋 Structured Production Artifact Templates
│   ├── ppt-templates/               # 🎨 Dedicated PowerPoint Master Slide Design Templates
│   │   └── DM Strategy PPT Template.pptx # 16:9 widescreen master visual layout cloned by python-pptx
│   ├── discovery-brief-template.md  # Client intake & problem framing contract
│   ├── competitor-scorecard.md      # 5-question competitor audit scorecard
│   ├── persona-card.md              # 8-dimension audience persona profile
│   ├── messaging-matrix.md          # Full-funnel TOFU/MOFU/BOFU strategic messaging matrix
│   ├── execution-roadmap-template.md# 90-day phased milestone and workstream template
│   ├── handoff-brief-template.md    # Directive handoff contract for downstream execution teams
│   └── reference-decision-trail-template.md # Complete citations, cognitive thinking process & trade-offs
│
├── playbooks/                       # 🎭 The 3 Operational Playbooks
│   ├── clarity-mode.md              # Interactive Strategic Discovery & Problem Collapsing
│   ├── practice-mode.md             # Simulation & Challenge Mode
│   └── action-mode.md               # Full Autonomous 9-Step Strategy Sprint
│
└── tools/                           # 🛠️ Tooling & Integration Specifications
    ├── presentation-director.md     # 18-22 slide narrative arc & card design principles
    └── mcp-requirements.md          # Google Slides (gslides) default & native PPTX fallback chain
```

---

## 3. The 9-Step Strategic Sequence

```mermaid
flowchart TD
    S1["Step 1: Objectives & Brief<br/>(Root Problem Collapser)"] --> S2["Step 2: Market Overview<br/>(TAM/SAM/SOM + 'So What?' Test)"]
    S2 --> S3["Step 3: Competitor Audit<br/>(Replicate vs Avoid vs Exploit)"]
    S3 --> S4["Step 4: Brand Audit<br/>(Price Mapping & Perception Gap)"]
    S4 --> S5["Step 5: Audience Personas<br/>(8-Dimension Persona Architecture)"]
    S5 --> S6["Step 6: Channel Mix Architecture<br/>(70/20/10 Budget + Golden Evidence Trail)"]
    S6 --> S7["Step 7: Creative Messaging Matrix<br/>(Full-Funnel TOFU/MOFU/BOFU Matrix)"]
    S7 --> S8["Step 8: Measurement Hierarchy<br/>(North Star, Channel KPIs, Diagnostics)"]
    S8 --> S9["Step 9: 3 Transformational Big Bets<br/>(10x Category Disruption)"]
    
    subgraph Governance ["3-Phase Governance Loop"]
        P1["Phase 1: Big Strategy Formulation"] --> P2["Phase 2: Hard Human / Founder Approval Gate"]
        P2 --> P3["Phase 3: Gated Downstream Handoff<br/>(apex-social, apex-blog, paid media)"]
    end
    
    S9 -.-> P1
```

---

## 4. Universal Category Matrix

| Category Model | Core Business Tension | Primary Strategic Trap | Winning Strategic Lever | Reference Benchmark |
|---|---|---|---|---|
| **D2C / Consumer Tech** | Margin erosion from competitor price matching. | **The Volume Trap:** Chasing low-margin unit volume on marketplaces. | Software ecosystem lock-in, proprietary warranty onboarding, trade-up circularity. | boAt, Sleepy Owl |
| **B2B Enterprise** | 6–12 month sales cycles and committee vetoes. | **The Feature Dump Trap:** Selling technical features instead of risk mitigation. | Account-Based Marketing (ABM), quantified liability reduction studies, C-suite whitepapers. | Tekla Industrial Software |
| **Marketplaces** | Two-sided chicken-and-egg liquidity and discount addiction. | **The Subsidy Trap:** Burning capital on driver/merchant subsidies. | Hyperlocal geographic density clusters, organic demand-side habit formation. | Zomato, Swiggy |
| **Omnichannel / Hybrid** | Channel conflict between dealer margins and direct e-commerce. | **The Price War Trap:** Undercutting offline dealers online. | Strict price parity, exclusive online SKU segmentation, dealer-fulfilled local delivery. | Godrej Consumer Products |
| **Services / Agency** | Billable hour ceiling and partner dependency. | **The Bespoke Trap:** Customizing every engagement from scratch. | Productized advisory audits, proprietary diagnostic IP, retainer continuity. | Enterprise Consultancies |

---

## 5. Automated Automation Tooling & CLI Integration

### 1. `scripts/run_strategy.py`
The master autonomous orchestrator.
```bash
python scripts/run_strategy.py --topic "D2C Audio Strategy Sprint" --brand <brand_slug> --category d2c
```
- Scaffolds isolated container in `.agents/training-output/<brand>/<project_slug>/strategy/` & `~/Downloads/Apex User/outputs/<brand>/<project_slug>/`
- Loads cached intelligence from `.agents/training-references/.cache/strategy/<brand>/` or `~/Downloads/Apex User/reference/`
- Generates `strategy-dossier.md` (9 steps, evidence trail, "So What?" test)
- Generates `presentation-deck.md` (18–22 slide boardroom deck)
- Generates `execution-roadmap.md` (90-day phased rollout)
- Generates `handoff-briefs/` (`handoff-social.md`, `handoff-blog.md`)
- Generates `reference.md` (Strategic reference citations, step-by-step thinking process, rejected trade-offs, and verification checklist)
- Runs automated content-fidelity validation via `validate_strategy.py`
- Compiles adaptive 16:9 widescreen PowerPoint presentation (`presentation-deck.pptx`)
- Enforces Human Verification Notice: *"It is better you recheck it once, it will take a small amount of time to do."*

### 2. `scripts/validate_strategy.py`
Automated strategic linter and auditor.
```bash
python scripts/validate_strategy.py --file ~/Downloads/Apex\ User/outputs/<brand_slug>/strategy-project/strategy/strategy-dossier.md
```
- Validates presence of all 9 steps
- Audits Golden Evidence Trail (Step 6/7 citing Steps 2/3/4/5)
- Audits 3-tier "So What?" test compliance
- Flags tactical copywriter drift (captions, hashtags, subject lines)

### 3. `scripts/generate_strategy_pptx.py`
Converts markdown decks into 16:9 widescreen editable presentations.
```bash
python scripts/generate_strategy_pptx.py ~/Downloads/Apex\ User/outputs/<brand_slug>/strategy-project/strategy/presentation-deck.md --output ~/Downloads/Apex\ User/outputs/<brand_slug>/strategy-project/strategy/deck.pptx --palette default
```
- Automatically resolves master slide geometry and themes from `scripts/generate_strategy_pptx.py`
- Dynamically detects any new `.pptx` design template dropped into `ppt-templates/`

### 4. `scripts/ingest_strategy_deck.py`
Automated strategy deck ingestion and benchmark compiler.
```bash
python scripts/ingest_strategy_deck.py "~/Downloads/Apex User/reference/Competitor_Deck.pptx" --brand "BrandName" --category "d2c" --cleanup
```
- Ingests raw `.pptx`, `.docx`, or `.pdf` files dropped into `~/Downloads/Apex User/reference/`
- Extracts slide structure, data tables, and speaker notes
- Synthesizes 9-step strategic learnings into `skills/apex-strategy/benchmarks/<brand>-<category>.md`
- Automatically updates `skills/apex-strategy/benchmarks/INDEX.md`
- Safely purges raw source binaries (`--cleanup`) to prevent repository bloat

---

## 6. Strategic Validation & Evaluation Suite

Apex Strategy is continuously audited against golden benchmarks using `scripts/run_evals.py`:
```bash
python scripts/run_evals.py --golden-set strategy_golden_set.json
```
- **Rubric:** `evals/rubrics/strategy_rubric.json` (4 dimensions: 9-step coverage, evidence trail integrity, "So What?" compliance, strategist authority/anti-cliché).
- **Benchmark Pass Rate:** 100.0 / 100.0 on boAt D2C Audio Benchmark (`TC-STRAT-001`) and Tekla B2B Enterprise Benchmark (`TC-STRAT-002`).

---

## 7. The Human Verification & Reference Trail Protocol

> *"Use AI for formatting. Never for thinking."*

Apex Strategy rejects the black-box AI anti-pattern. Because real commercial strategies commit real financial capital, the system treats human founders and strategists as the ultimate arbiters:

1. **Mandatory Human Verification Notice:**  
   Every completed strategy formulation displays the notice:  
   *"It is better you recheck it once, it will take a small amount of time to do."*
2. **Transparent Decision & Thinking Trail (`reference.md`):**  
   Every strategy project automatically includes a dedicated `reference.md` document containing:
   - Full citations for all research documents, benchmark reports, and data points used.
   - The cognitive reasoning ("Why") behind every decision across Steps 1 through 9.
   - **Trade-Off Matrix (What Was Chosen Against & Why):** Explicitly documents alternative strategies considered and rejected (e.g. why price matching was rejected in favor of software lock-in).
   - **Vulnerable Assumptions Checklist:** Flags specific numbers, adoption velocities, or technical timelines for the founder to inspect.
3. **The Active Learning Loop:**  
   When a user points out a flaw or corrects an assumption (*"Don't assume 18% ASP drop; our recent drop was 12%"*), the system appends the rule to `brands/<brand_slug>/memory/feedback_log.jsonl` and updates `claims_ledger.json`, permanently upgrading future strategy sprints.

---

## 8. Hard Brand-First Gate, Custom Brand PPTX Styling & Auto-Wired `apex-simulation` Council

1. **Hard Brand-First & First-Time Strategy Reference Gate:** If no brand is active, `apex-strategy` routes to `skills/apex-brand` first. On the first strategy run for a brand, it harvests live competitor and market benchmarks into `~/Downloads/Apex User/reference/<brand_slug>/strategy/competitor-landscape-winners.md` and populates `brands/<brand_slug>/strategy.md`.
2. **Auto-Wired `apex-simulation` Pre-Save Gate:** Before finalizing `strategy-dossier.md` and `presentation-deck.md`, `apex-strategy` automatically runs an internal **CMO + Media Buyer + Skeptical Buyer (`apex-simulation`) pass** to redline weak positioning, unrealistic channel budgets, or unconvincing persona messaging, and verifies 100% multi-brand isolation.
3. **Custom Brand Hex Colors, Logo & Product Catalog in `.pptx`:** `scripts/generate_strategy_pptx.py` automatically loads the active brand's custom hex palette (`--update-colors`), places `brands/<brand_slug>/assets/logo.png` (`--update-logo`) on the cover slide, and references SKUs from `~/Downloads/Apex User/reference/<brand_slug>/products/products.json` (`--add-product`).
4. **Winner Promotion:** Promote winning strategic plays into `competitor-landscape-winners.md` via `python scripts/manage_memory.py promote-winner --brand <slug> --channel strategy ...`.
