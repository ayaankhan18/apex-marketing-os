# 🔄 Apex Inter-Skill Communication Bus (`docs/interact.md`)
### *The Central Dispatcher, Evidence Hierarchy & Contradiction Guard*

---

## Contents
  - [*The Central Dispatcher, Evidence Hierarchy & Contradiction Guard*](#the-central-dispatcher-evidence-hierarchy-contradiction-guard)
- [1. Overview & Purpose](#1-overview-purpose)
- [2. Component Architecture](#2-component-architecture)
- [3. The 6-Level Epistemic Evidence Hierarchy](#3-the-6-level-epistemic-evidence-hierarchy)
- [4. The Skill Dispatch Contract (`dispatch-contract.json`)](#4-the-skill-dispatch-contract-dispatch-contractjson)
- [5. Prompt Routing Matrix](#5-prompt-routing-matrix)
- [6. Slash Commands & Shortcuts](#6-slash-commands-shortcuts)
- [5. Universal Pre-Save `apex-simulation` Routing & Multi-Brand Isolation Enforcement](#5-universal-pre-save-apex-simulation-routing-multi-brand-isolation-enforcement)

## 1. Overview & Purpose

`.agents/skills/apex-interact` is the operating system switchboard for Apex Marketing OS. In complex multi-agent marketing architectures, skills must not operate as isolated silos or contradict each other. `apex-interact`:
- Standardizes data exchanges between calling and target skills via machine-readable contracts (`dispatch-contract.json`).
- Enforces the **6-Rank Epistemic Evidence Hierarchy** so downstream copywriters or research findings never violate active brand DNA or legal regulations.
- Routes dynamic, situational prompt requests to `apex-prompts` while preserving native skill prompt systems (e.g. SEO pillar templates, carousel skeletons).

---

## 2. Component Architecture

```
.agents/skills/apex-interact/
├── SKILL.md                         # Master Switchboard & Router Instructions
└── protocols/                       # Universal Operating Protocols
    ├── contracts.md                 # Universal JSON & Markdown dispatch contracts
    ├── guardrails.md                # 6-Level Epistemic Evidence Hierarchy & resolution rules
    └── prompt-routing.md            # Dynamic prompt routing decision matrix
```

---

## 3. The 6-Level Epistemic Evidence Hierarchy

When factual or strategic contradictions arise, `apex-interact` resolves them using strict priority ranking:

| Rank | Evidence Source | Authority | Conflict Resolution Rule |
|:---:|---|---|---|
| **1** | **Regulatory Compliance (ASCI, FTC, FDA, DPDP)** | Absolute Law | A review claims a product *"cured eczema in 2 days"*. Rank 1 overrules the review: health cure claims are blocked. |
| **2** | **Observed Empirical Data (Reviews, Analytics)** | Verified Reality | `brand.md` asserts seamless onboarding; review mining shows 65% of 1★ reviews complain about checkout. Rank 2 exposes this gap. |
| **3** | **Explicit Founder / User Critique** | User Mandate | Founder commands: *"Do not use emojis; focus on clinical results."* Overrides default AI preferences. |
| **4** | **Brand Core Guidelines (`brand.md`)** | Brand Identity | Defines brand voice, tone archetypes, registered product specs, and official CTAs. |
| **5** | **Strategic Formulation (`strategy.md`)** | Commercial Plan | 90-day roadmaps, target channels, and ICP definitions. |
| **6** | **AI Inference & Downstream Copy** | Working Hypothesis | Generated ad hooks, captions, or draft text. Must yield to all higher tiers. |

---

## 4. The Skill Dispatch Contract (`dispatch-contract.json`)

Whenever one skill calls another, it formulates a structured payload:

```json
{
  "dispatch_id": "disp-20261121-001",
  "caller_skill": "apex-blog",
  "target_skill": "apex-research",
  "brand_slug": "datacore-analytics",
  "topic": "Real-Time Pipeline Latency",
  "objective": "Mine customer reviews for enterprise data engineers complaining about silent ETL failures",
  "required_output_format": "structured_contract",
  "constraints": {
    "zero_hallucination": true,
    "quote_source_mandatory": true,
    "forbidden_words": ["game-changer", "revolutionary", "supercharge"]
  },
  "created_at": "2026-11-21T12:00:00Z"
}
```

---

## 5. Prompt Routing Matrix

Apex Marketing OS avoids both monolithic bottlenecks and uncoordinated prompt silos:

```
Does the target task have a dedicated, specialized prompt engine?
    ├── YES (e.g. apex-blog SEO pillar, apex-social carousel mechanics)
    │     └── USE SKILL-NATIVE PROMPT ENGINE
    │
    └── NO (Situational, Ad-Hoc, or Complex Multi-Step Task)
          ├── Is custom persona generation required?
          │     └── ROUTE TO apex-prompts
          ├── Is an emergency skill fallback needed?
          │     └── ROUTE TO apex-prompts
          └── Does user explicitly command "give me the prompt"?
                └── ROUTE TO apex-prompts (Turn-1 Fast-Path Bypass)
```

---

## 6. Slash Commands & Shortcuts

| Command | Sub-Module | Description |
|---|---|---|
| `/interact:dispatch <task>` | `protocols/contracts.md` | Dispatches task brief to target skill with validation schema. |
| `/interact:guardrails` | `protocols/guardrails.md` | Audits active deliverables against the 6-Level Evidence Hierarchy. |
| `/interact:routing` | `protocols/prompt-routing.md` | Checks prompt routing rules between native engines and `apex-prompts`. |

---

## 5. Universal Pre-Save `apex-simulation` Routing & Multi-Brand Isolation Enforcement

`apex-interact` acts as the central enforcement bus for:
1. **Dynamic Multi-Channel & Future-Skill Readiness (`manage_brand.py --status`):** Verifies `brand_core`, `brand_logo` (`--update-logo`), `product_catalog` (`products.json` via `--add-product`), `strategy`, and every `channels/brand-*.md` overlay (`top-social-winners.md`, `top-blog-winners.md` via `promote-winner`).
2. **Universal Auto-Wired `apex-simulation` Pre-Save Gate:** Routes every pre-save deliverable from `apex-social`, `apex-blog`, `apex-strategy`, `apex-research`, `apex-prompts`, `apex-brand`, and any future skill through the matching `apex-simulation` personas (including the **3-Second Scroll-Stopper Check**).
3. **Strict Multi-Brand Contradiction & Bleed Guard:** Guarantees zero cross-brand data leakage when switching across multiple client brands.
