# Apex Strategy — Changelog

All notable changes to the `apex-strategy` skill are documented here.

## [1.0.0] - 2026-11-17
### Added
- **Full 9-Step Strategy Framework Release:** Built `skills/apex-strategy` operationalizing Ayan Khan's end-to-end Digital Marketing Strategy framework.
- **9 Core Step SOPs:**
  - `01-objectives-brief.md`: Dynamic discovery interview, adaptive laddering, 5-step root problem collapser.
  - `02-market-overview.md`: TAM/SAM/SOM sizing, macro forces, mandatory 3-tier "So What?" test.
  - `03-competitor-audit.md`: 5-question audit, Replicate vs. Avoid vs. Exploit matrix, positioning coordinates.
  - `04-brand-audit.md`: Price mapping vs. market, language frequency audit, 3-star review perception gap, diplomatic executive reframing.
  - `05-audience-personas.md`: 8-dimension persona architecture (emotional truth, buying journey, sizing).
  - `06-channel-mix.md`: Golden Evidence Trail, Intent vs. Discovery channels, 70/20/10 capital allocation.
  - `07-creative-messaging.md`: Message architecture, full-funnel TOFU/MOFU/BOFU matrix, creative direction guardrails.
  - `08-measurement-reporting.md`: 3-tier metrics hierarchy (North Star, Primary Channel, Diagnostic), executive dashboard wireframes, governance cadence.
  - `09-big-bets.md`: 3 archetypes of 10x transformation (category non-consumption, category-defining education, business model asymmetry).
- **5 Universal Category Playbooks:** Added `d2c.md`, `b2b_enterprise.md`, `marketplace.md`, `omnichannel_hybrid.md`, and `services_agency.md`.
- **5 Core Strategic Frameworks:** Added `so-what-test.md`, `root-problem-collapser.md`, `laddering-technique.md`, `evidence-trail-matrix.md`, and `anti-patterns.md`.
- **4-Part Deliverable Suite & Autonomous Orchestrator:**
  - `scripts/run_strategy.py`: Autonomous orchestrator generating Strategic Research Dossier, 18-22 Slide Presentation Deck, 90-Day Execution Roadmap, and Downstream Handoff Briefs (`handoff-social.md`, `handoff-blog.md`, `handoff-media.md`).
- **PowerPoint & Validation Engines:**
  - `scripts/validate_strategy.py`: Automated strategic linter checking 9 steps, evidence trail, "So What?" test, and copywriter drift.
  - `scripts/generate_strategy_pptx.py`: Compiles native 16:9 widescreen `.pptx` decks with corporate card layouts.
- **Brand-Scoped Strategy Caching:** Extended `scripts/ingest_reference.py` with `.docx` support and brand-isolated strategy caching under `references/.cache/strategy/<brand_slug>/`.
- **Automated Evaluations:** Added `evals/rubrics/strategy_rubric.json` and `evals/golden_sets/strategy_golden_set.json` (100% pass rate).
