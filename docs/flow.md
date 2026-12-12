# 🔄 Apex Marketing OS — Architecture & Operational Flows (`flow.md`)
<!-- Visual System Navigation, Dynamic Brand Binding & Verification Pipelines -->

This document illustrates the operational lifecycles and execution flows across Apex Marketing OS.

---

## Contents
- [Flow 1: Universal Brand Binding & Dynamic Resolution Pipeline](#flow-1-universal-brand-binding-dynamic-resolution-pipeline)
- [Flow 2: Progressive Disclosure & Anti-Bloat Navigation Protocol](#flow-2-progressive-disclosure-anti-bloat-navigation-protocol)
- [Flow 3: Task Execution & Deterministic Python Validation Loop](#flow-3-task-execution-deterministic-python-validation-loop)
- [Flow 4: Contradiction Arbitration & 6-Tier Evidence Hierarchy](#flow-4-contradiction-arbitration-6-tier-evidence-hierarchy)
- [Flow 5: Isolated Project Output Architecture (Upfront Deliverables)](#flow-5-isolated-project-output-architecture-upfront-deliverables)
- [Flow 6: Modular Brand Layer & Reference Ingestion](#flow-6-modular-brand-layer-reference-ingestion)
- [Flow 7: The Complete Intelligence & Deliberation Lifecycle](#flow-7-the-complete-intelligence-deliberation-lifecycle)
- [Flow 8: End-to-End Setup-First, Live Harvest & Pre-Save Simulation Flow](#flow-8-end-to-end-setup-first-live-harvest-pre-save-simulation-flow)

## Flow 1: Universal Brand Binding & Dynamic Resolution Pipeline

This flow details how any company or client plugs into Apex Marketing OS without altering a single skill file.

```mermaid
flowchart TD
    Start([User Initiates Marketing Task]) --> CheckBrandArg{Is brand specified e.g. --brand acme?}
    
    CheckBrandArg -- Yes --> LoadBrandDir[Check brands/brand_slug/brand.md]
    CheckBrandArg -- No --> CheckAttached{Is brand.md attached in conversation?}
    
    CheckAttached -- Yes --> ParseAttached[Load attached brand.md into memory context]
    CheckAttached -- No --> CheckActive[Check active brand via brands/.active_brand.json]
    
    LoadBrandDir --> ValidateBrandSchema[Validate brand.md against schemas/brand.schema.json]
    ParseAttached --> ValidateBrandSchema
    CheckActive --> ValidateBrandSchema
    
    ValidateBrandSchema -- Valid --> BindContext[Bind Active Brand Context: Voice, ICPs, Limits]
    ValidateBrandSchema -- Missing Fields --> InteractiveProbe[Ask 1-3 Diagnostic Questions to Fill Missing Variables]
    InteractiveProbe --> BindContext
    
    BindContext --> LoadClaims[Load brands/brand_slug/claims_ledger.json]
    LoadClaims --> ReadyForTask([Ready for Domain Skill Execution])
```

---

## Flow 2: Progressive Disclosure & Anti-Bloat Navigation Protocol

This flow ensures the LLM never context-floods the prompt with unneeded files, keeping input overhead under 3,000 tokens even in an enterprise repository of 1,000,000 words.

```mermaid
flowchart LR
    subgraph TriggerStage [Step 1: Frontmatter Trigger]
        F[Host reads only skill name & description ~50 tokens]
    end

    subgraph RouterStage [Step 2: Universal Router]
        F --> R[SKILL.md reads request intent]
        R --> Match{Request Type}
    end

    subgraph PreciseNavigation [Step 3: Single-Concern File Load]
        Match -- "Carousel" --> W1[skills/apex-social/workflows/content-creation.md]
        Match -- "Email Flow" --> W2[skills/apex-email/workflows/lifecycle-sequence.md]
        Match -- "Paid Ads / Fahm" --> W3[skills/apex-ads/workflows/meta-campaign.md]
        Match -- "Pillar Blog" --> W4[skills/apex-blog/writing/engine.md]
    end

    subgraph ExecutionTarget [Step 4: Targeted Drafting]
        W1 --> T1[templates/carousel.md + platforms/linkedin.md]
        W2 --> T2[templates/email-spec.md + platforms/esp-playbooks.md]
        W3 --> T3[templates/ad-copy-pack.md + fahm.scribenovo.com]
        W4 --> T4[writing/tones/ayan-mode.md + writing/settings.md]
    end

    subgraph OutputStage [Step 5: Upfront Project Output Architecture]
        T1 --> P[UserOutputs/brand/slug/social/]
        T2 --> E[UserOutputs/brand/slug/emails/]
        T3 --> A[UserOutputs/brand/slug/ads/]
        T4 --> B[UserOutputs/brand/slug/blogs/]
    end
```

---

## Flow 3: Task Execution & Deterministic Python Validation Loop

This flow demonstrates the automated quality gate ensuring zero hallucinations, strict character limits, and verified claims.

```mermaid
flowchart TD
    Brief[Project Brief: project-brief.md] --> AgentDraft[AI Specialist Generates Draft]
    AgentDraft --> RawDraft[Raw Markdown Draft]
    
    RawDraft --> PyVal[Run scripts/validate_draft.py]
    
    subgraph ValidationChecklist [Automated Deterministic Checks]
        PyVal --> C1{Platform Length <= Limit?}
        PyVal --> C2{Banned Clichés Detected?}
        PyVal --> C3{All Metrics in claims_ledger.json?}
        PyVal --> C4{Readability Grade in Target Band?}
    end
    
    C1 -- No --> FailVal[Exit Code 1: Generate Specific Violation Report]
    C2 -- Yes --> FailVal
    C3 -- No --> FailVal
    C4 -- No --> FailVal
    
    FailVal --> AutoRevise[Feed Violations back to AI for Precision Revision]
    AutoRevise --> AgentDraft
    
    C1 -- Yes --> AllPass{All Checks Passed?}
    C2 -- No --> AllPass
    C3 -- Yes --> AllPass
    C4 -- Yes --> AllPass
    
    AllPass -- Yes --> SaveProject[Save directly to UserOutputs/brand/project_slug/channel/]
    SaveProject --> UpdateStatus[Update status-tracker.md -> Approved/Scheduled]
    UpdateStatus --> DirectLink([Provide 1-Click Direct Link to UserOutputs/brand/project_slug/])
```

---

## Flow 4: Contradiction Arbitration & 6-Tier Evidence Hierarchy

When rules or instructions collide, the engine arbitrates deterministically without guessing.

```mermaid
flowchart TD
    InputRule[Incoming User Instruction / Feedback] --> CheckCollision{Does it contradict an existing rule or brand truth?}
    
    CheckCollision -- No --> AppendMemory[Append to brands/brand/memory/ via manage_memory.py]
    CheckCollision -- Yes --> EvalHierarchy[Evaluate Colliding Sources against Evidence Hierarchy]
    
    subgraph EvidenceHierarchy [Strict Hierarchy Rank 1 to 6]
        R1[Rank 1: Compliance / Legal / Platform Safety - Hard Stop]
        R2[Rank 2: Observed Performance Data - strategy.md / analytics]
        R3[Rank 3: Direct Founder / User Explicit Command]
        R4[Rank 4: Repeated Qualitative Feedback - feedback_log.jsonl]
        R5[Rank 5: Brand Core Positioning - brand.md]
        R6[Rank 6: Working Hypothesis / AI Inference]
    end
    
    CompareRanks -- Yes --> HigherRankWins[Higher Rank Wins Automatically -> Log in governance/DECISION-LOG.md]
    CompareRanks -- No (Same Rank) --> PromptFounder[Surface Collision to Founder with 2 Clear Options]
    
    PromptFounder --> Choice{Founder Choice}
    Choice -- Option A --> OneTime[One-Time Exception: Execute once; do not alter memory]
    Choice -- Option B --> PermanentShift[Permanent Shift: Update memory & log in governance/CHANGELOG.md]
```

---

## Flow 5: Isolated Project Output Architecture (Upfront Deliverables)

Every task or campaign creates a dedicated, isolated project directory inside `.agents/training-output/<brand>/<slug>/` and `~/Downloads/Apex User/outputs/<brand>/<slug>/`:

```mermaid
flowchart TD
    UserReq[User: 'Launch SaaS Marketing Sprint'] --> Scaffold[python scripts/scaffold_project.py --project saas-sprint]
    
    Scaffold --> Container[Create UserOutputs/brand/saas-sprint/]
    Container --> F1[project-brief.md: Strategic Intake Brief]
    Container --> F2[status-tracker.md: Scoped Tracking Table]
    Container --> F3[blogs/: Long-Form Articles & Pillar Posts]
    Container --> F4[social/: Carousels, Reels, Threads, Calendars]
    Container --> F5[ads/: Meta, Google RSA & PMax, TikTok UGC, LinkedIn B2B & Fahm Reports]
    Container --> F6[landing-pages/: Squeeze & Bridge Page Copy]
    Container --> F7[emails/: Welcome, Cold & Launch Sequences]
    Container --> F8[research/: Competitor Audits & ICP Sheets]
    Container --> F9[prompts/: Task Prompts Compiled]
    Container --> F10[assets/: Visual Briefs & Image Prompts]
```

---

## Flow 6: Modular Brand Layer & Reference Ingestion

```mermaid
flowchart LR
    subgraph BrandLayer [Modular Brand Layer]
        Core[brands/brand/brand.md<br>Global Core] --> Overlay[brands/brand/channels/brand-social.md<br>Channel Overlay]
    end

    subgraph RefLayer [Creator Training & User References]
        Ref[.agents/training-references/social/<br>Past Winners & Swipes]
    end

    subgraph SkillExecution [Stateless Skill Engine]
        Engine[skills/apex-social/<br>SOPs + Templates + Platforms]
    end

    subgraph OutputDestination [Direct Deliverable Shelf]
        Out[UserOutputs/brand/project_slug/<br>Scoped Deliverables]
    end

    Core --> Engine
    Overlay --> Engine
    Ref --> Engine
    Engine --> Out
```

---

## Flow 7: The Complete Intelligence & Deliberation Lifecycle

This flow illustrates how `apex-research`, `apex-interact`, and `apex-simulation` coordinate with production skills:

```mermaid
flowchart TD
    RawData[Raw Reviews / Competitor URLs] --> ResEngine[apex-research / run_research.py]
    ResEngine --> VoCDossier[VoC Friction Ledger & 10-Archetype Angle Bank]
    
    VoCDossier --> Dispatcher[apex-interact Switchboard]
    Dispatcher --> GuardrailCheck{Contradiction Check vs Evidence Hierarchy}
    
    GuardrailCheck -- Valid --> ProdSkills[Production Skills: apex-social / apex-email / apex-ads / apex-blog / apex-strategy]
    GuardrailCheck -- Discrepancy Found --> FlagWarning[Flag Opportunity Gap in Dossier] --> ProdSkills
    
    ProdSkills --> CandidateDrafts[Candidate Copy / Pitch Deck / Ad Hooks]
    CandidateDrafts --> SimEngine[apex-simulation Expert Council]
    
    subgraph ExpertCouncil [Multi-Perspective Stress-Test]
        SimEngine --> CMO[CMO: Category Defensibility]
        SimEngine --> MediaBuyer[Media Buyer: 3-Second Hook Velocity]
        SimEngine --> Psych[Psychologist: Subconscious Drivers]
        SimEngine --> Compliance[Compliance: Regulatory Claims]
        SimEngine --> SkepticalBuyer[Skeptical Buyer: Objections & Believability]
    end
    
    ExpertCouncil --> Verdict[Simulation Verdict: Approved / Redlines]
    Verdict -- Has Redlines --> RedlineRewrite[Apply Line-by-Line Rewrites] --> CandidateDrafts
    Verdict -- Approved --> FinalValidation[Deterministic Linter: validate_draft.py / validate_strategy.py]
    
    FinalValidation -- Pass Exit 0 --> DualPlaneDeliverables([Dual-Plane Final Deliverables])
```

---

## Flow 8: End-to-End Setup-First, Live Harvest & Pre-Save Simulation Flow

1. **Step 1 — Hard Brand-First Gate & 3-Source Live Browser Discovery (`Website <-> Social <-> Docs`):**
   - If `active_brand` is `null`, `apex-brand` runs first, auto-extracting `brand.md`, `claims_ledger.json`, `brands/<slug>/assets/logo.png` (`--update-logo`), and `~/Downloads/Apex User/reference/<slug>/products/products.json` (`--add-product`).
2. **Step 2 — First-Time Live Reference Harvest (`Setup Once, Use Forever`):**
   - Harvests top-performing posts/articles into `top-social-winners.md`, `top-blog-winners.md`, and `competitor-landscape-winners.md` (and supports future updates via `update-brand.md` or `manage_memory.py promote-winner`).
3. **Step 3 — Universal Auto-Wired `apex-simulation` Pre-Save Gate & 1-Click Exports:**
   - Every deliverable passes through `apex-simulation` (including the **3-Second Scroll-Stopper Check** and Multi-Brand Isolation check) + `validate_draft.py` / `validate_strategy.py` (`Exit Code 0`) before saving to `~/Downloads/Apex User/outputs/<brand>/<project>/`.
