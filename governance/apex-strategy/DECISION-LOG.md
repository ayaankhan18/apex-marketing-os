# Apex Strategy — Decision Log

Architectural decisions, design trade-offs, and governance policies for `apex-strategy`.

## ADR-001: The Strategist Authority Principle (Anti-Copywriting Drift)
- **Status:** Accepted (2026-11-17)
- **Context:** AI strategy models frequently fall into the "copywriter trap" — dumping tactical Instagram captions, hashtag lists, or subject lines into executive strategy decks. This destroys credibility in front of C-suite stakeholders and founders.
- **Decision:** The strategist diagnoses and prescribes (defining narrative angles, proof points, and channels), but **never writes raw execution copy** inside strategy deliverables. Downstream execution is delegated cleanly to specialized skills (`apex-social`, `apex-blog`) via formal handoff briefs.
- **Consequences:** Strategy remains authoritative, high-level, and boardroom-ready. Downstream skills receive clear direction without micromanagement.

## ADR-002: The Mandatory Golden Evidence Trail
- **Status:** Accepted (2026-11-17)
- **Context:** Strategies often suffer from disconnected tactics where channel selection and creative angles appear out of nowhere without justification.
- **Decision:** Enforce the Golden Evidence Trail: Every channel chosen in Step 6 and message angle chosen in Step 7 must cite diagnostic research from Step 2 (Market Overview), Step 3 (Competitor Audit), Step 4 (Brand Audit), or Step 5 (Audience Personas).
- **Consequences:** Eliminates baseless recommendations; audited automatically by `validate_strategy.py`.

## ADR-003: The Mandatory 3-Tier "So What?" Test
- **Status:** Accepted (2026-11-17)
- **Context:** Junior strategists often dump raw metrics (e.g. "TAM is $3B", "CAC rose 15%") without analyzing commercial implications.
- **Decision:** Every data point must be presented in the 3-tier structure:
  1. Observation / Data Point
  2. The "So What?" Tension
  3. The Concrete Strategic Implication
- **Consequences:** Translates passive data into aggressive commercial action.

## ADR-004: 3-Phase Strategy-to-Execution Governance Loop
- **Status:** Accepted (2026-11-17)
- **Context:** Executing campaigns before a founder or leadership team approves the overarching strategy wastes budget and creates misalignment.
- **Decision:** Implement a strict 3-Phase Loop:
  - Phase 1: Big Strategy Formulation (Steps 1–9)
  - Phase 2: Hard Human / Founder Approval Gate
  - Phase 3: Gated Downstream Handoff to `apex-social` and `apex-blog`
- **Consequences:** Guaranteed alignment before production spend or copy generation begins.

## ADR-005: Dual Presentation Engine (Google Slides & Native PPTX)
- **Status:** Accepted (2026-11-17)
- **Context:** Clients and founders require editable presentation decks, but tooling availability varies between cloud plugins (`gslides`) and offline environments.
- **Decision:** Default to Google Slides (`gslides`) when available; compile native 16:9 `.pptx` slides using `python-pptx` on demand and as an offline fallback.
- **Consequences:** Universal boardroom accessibility across cloud and desktop workflows.
