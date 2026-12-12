# 🔍 Apex Forensic Research Engine (`docs/research.md`)
### *Empirical Market Intelligence, Customer Review Mining & 10-Archetype Angle Banks*

---

## Contents
  - [*Empirical Market Intelligence, Customer Review Mining & 10-Archetype Angle Banks*](#empirical-market-intelligence-customer-review-mining-10-archetype-angle-banks)
- [1. Overview & Purpose](#1-overview-purpose)
- [2. Directory & Component Architecture](#2-directory-component-architecture)
- [3. Core Workflows (SOPs)](#3-core-workflows-sops)
  - [A. Customer Review Mining (`workflows/customer-reviews.md`)](#a-customer-review-mining-workflowscustomer-reviewsmd)
  - [B. Competitor Intelligence Teardown (`workflows/competitor-research.md`)](#b-competitor-intelligence-teardown-workflowscompetitor-researchmd)
  - [C. Schwartz 5 Stages of Awareness (`workflows/customer-awareness.md`)](#c-schwartz-5-stages-of-awareness-workflowscustomer-awarenessmd)
  - [D. 10-Archetype Creative Angle Bank (`workflows/ad-angles.md`)](#d-10-archetype-creative-angle-bank-workflowsad-anglesmd)
- [4. Live Visual Research Engine (Browser Subagent)](#4-live-visual-research-engine-browser-subagent)
  - [Live Browser Invariants:](#live-browser-invariants)
- [5. Automation CLI (`scripts/run_research.py`)](#5-automation-cli-scriptsrunresearchpy)
  - [Output Surfaces (Dual-Plane Persistence):](#output-surfaces-dual-plane-persistence)
- [6. Slash Commands & Shortcuts](#6-slash-commands-shortcuts)
- [5. Multi-Brand Product Catalog Grounding, Auto-Wired `apex-simulation` & Winner Promotion](#5-multi-brand-product-catalog-grounding-auto-wired-apex-simulation-winner-promotion)

## 1. Overview & Purpose

`skills/apex-research` is the empirical truth engine of Apex Marketing OS. In direct-response marketing, campaigns fail when they rely on generic assumptions or invented customer desires. `apex-research` enforces a **strict zero-hallucination invariant**:
- Every customer pain point must be backed by a **verbatim quote** and a cited source (Amazon, Trustpilot, Reddit, G2, TrustRadius).
- If data on a topic does not exist in the mined dataset, the agent explicitly records: `"No data observed in reference set"`. Fabricating numbers or percentages is strictly prohibited.
- Mined insights are mapped to **Eugene Schwartz's 5 Stages of Customer Awareness** and synthesized into a **10-Archetype Angle Bank** that directly feeds downstream copywriting skills (`apex-social`, `apex-blog`, `apex-strategy`).

---

## 2. Directory & Component Architecture

```
skills/apex-research/
├── SKILL.md                         # Master Research Router & Completion Protocol
├── workflows/                       # Modular Step-by-Step SOPs
│   ├── customer-reviews.md          # 1★-2★ pains vs 5★ payoff outcomes extraction
│   ├── competitor-research.md       # Pricing tiers, offer structure & vulnerability teardown
│   ├── customer-awareness.md        # Schwartz 5 stages mapping (Unaware -> Most Aware)
│   └── ad-angles.md                 # 10-archetype high-velocity hook bank generator
├── templates/                       # Production Deliverable Templates
│   ├── dossier.md                   # Full markdown research dossier format
│   └── angles.md                    # Visual angle bank & hook card format
└── schemas/
    └── research_dossier.schema.json # JSON Schema for machine-readable contracts
```

---

## 3. Core Workflows (SOPs)

### A. Customer Review Mining (`workflows/customer-reviews.md`)
Analyzes real customer reviews across 3 distinct tiers:
1. **Tier 1 (1★ & 2★ Reviews — The Friction Vector):** Uncovers unmet expectations, hidden defects, onboarding confusion, and refund drivers (*The Friction Ledger*).
2. **Tier 2 (5★ Reviews — The Dream Outcome Vector):** Identifies transformational "aha!" moments, emotional relief, and exact customer vocabulary (*The Payoff Ledger*).
3. **Tier 3 (3★ Reviews — The Opportunity Vector):** Pinpoints products that were "almost great" except for one specific flaw (*The Differentiator Ledger*).

### B. Competitor Intelligence Teardown (`workflows/competitor-research.md`)
Reverse-engineers competitor offerings:
- Pricing models, contract lock-ins, and cancellation friction.
- Feature gaps and negative customer sentiment patterns.
- Strategic vulnerabilities to exploit in creative copy.

### C. Schwartz 5 Stages of Awareness (`workflows/customer-awareness.md`)
Maps customer mindset and copywriting goals:
1. **Unaware:** Pattern-interrupt with surprising symptom or counter-intuitive narrative.
2. **Problem-Aware:** Agitate core pain and name the hidden root cause.
3. **Solution-Aware:** Compare category mechanisms (why legacy approaches fail vs modern solution).
4. **Product-Aware:** Overcome specific buyer objections with clinical or empirical proof.
5. **Most Aware:** Deliver high-urgency zero-risk offer (guarantee, trial, onboarding incentive).

### D. 10-Archetype Creative Angle Bank (`workflows/ad-angles.md`)
Generates 10 distinct creative hooks spanning:
1. *Contrarian / Myth-Buster*
2. *Us vs. The Legacy Incumbent*
3. *The Cost of Inaction*
4. *The Secret Hack / Industry Insider*
5. *The Cautionary Tale*
6. *Radical Transparency*
7. *The Relatable Transformation*
8. *The Mechanism Teardown*
9. *The Objection Crusher*
10. *The Direct Urgency / Offer*

---

## 4. Live Visual Research Engine (Browser Subagent)

For live web research, competitor site audits, and e-commerce review mining, Antigravity executes the **Native Browser Subagent**:

```python
# Dispatched autonomously by Antigravity runtime
invoke_subagent(
    TypeName="browser",
    Model="flash",
    Role="Live Competitor Web Inspector",
    Prompt="Navigate to {target_url}, inspect value propositions, capture above-the-fold screenshots, and extract verbatim customer pain points."
)
```

### Live Browser Invariants:
1. **Interactive Chromium Session:** Operates a real webview that renders JavaScript-heavy SPAs, evaluates DOM elements, scrolls, and captures visual evidence (`final_step.png`).
2. **Zero Hallucination:** Claims must be grounded in actual scraped text or verified DOM snapshots verified by `[BROWSER_HOST_FACTS]`.
3. **Graceful Fallback:** If a target URL requires authentication or is restricted, the engine falls back to `scripts/run_research.py` or prompts the user for a review export file.

---

## 5. Automation CLI (`scripts/run_research.py`)

The automated research orchestrator parses datasets, executes analysis, and persists deliverables matching the Dual-Plane Architecture:

```bash
# Basic run with topic and competitor
python scripts/run_research.py --topic "Enterprise Observability" --competitor "Datadog"

# Mine an authentic customer review CSV export
python scripts/run_research.py --topic "Customer Onboarding & Retention" --brand acme --reviews evals/fixtures/sample_reviews.csv
```

### Output Surfaces (Dual-Plane Persistence):
1. **Internal Sandbox:** `.agents/training-output/<brand>/<topic>/research/`
   - `research-dossier.md`: Full executive intelligence report.
   - `ad-angles.json` & `ad-angles.md`: 10-card hook library.
   - `research-contract.json`: Structured data contract.
2. **External User Surface:** `~/Downloads/Apex User/outputs/<brand>/research/<topic>/`
3. **Permanent Reference Shelf:** `~/Downloads/Apex User/reference/<brand>/research/<topic>-research.md`

---

## 6. Slash Commands & Shortcuts

| Command | Sub-Module | Description |
|---|---|---|
| `/research:run <topic>` | `scripts/run_research.py` | Runs end-to-end research sprint and outputs dual-plane deliverables. |
| `/research:reviews <path>` | `workflows/customer-reviews.md` | Mines 1★-2★ vs 5★ reviews from CSV, JSON, or text dumps. |
| `/research:competitor <target>` | `workflows/competitor-research.md` | Teardown of competitor pricing, claims, and vulnerabilities. |
| `/research:angles <topic>` | `workflows/ad-angles.md` | Generates 10-archetype high-converting creative hook bank. |

---

## 5. Multi-Brand Product Catalog Grounding, Auto-Wired `apex-simulation` & Winner Promotion

1. **Hard Brand-First & Product Catalog Gate:** Before running brand-specific research, `apex-research` checks `python scripts/manage_brand.py --status` and grounds product research in `~/Downloads/Apex User/reference/<brand_slug>/products/products.json` (`--add-product`, `--update-logo`).
2. **Auto-Wired `apex-simulation` Angle Bank Filter:** Before saving the 10-Archetype Angle Bank (`workflows/ad-angles.md`), candidate hooks are automatically stress-tested via `skills/apex-simulation/` (`skeptical-buyer` 3-Second Scroll Test + `psychologist` + `media-buyer`) to redline weak angles, rank the top 3 winners, and enforce strict multi-brand isolation.
3. **Reference Winner Promotion:** Validated research angles and competitor teardowns can be promoted directly into `~/Downloads/Apex User/reference/<brand_slug>/strategy/competitor-landscape-winners.md` or `~/Downloads/Apex User/reference/<brand_slug>/social/top-social-winners.md` via `python scripts/manage_memory.py promote-winner --brand <slug> ...`.
