# Apex Brand — Decision Log

Architectural decisions, design trade-offs, and deprecations for `apex-brand`.

## ADR-001: Anti-Interrogation 3-Tier Intake vs. 20-Question Questionnaires
- **Status:** Accepted (2026-11-19)
- **Context:** Traditional marketing AI tools subject users to exhausting 20-question questionnaires before producing a single piece of copy, causing severe drop-off and fatigue.
- **Decision:** Segment brand truth into 3 operational tiers: Tier 1 Core Anchors (asked upfront), Tier 2 Inferred Attributes (auto-derived by AI), and Tier 3 Channel Overlays (earned progressively when running specific channel workflows). If a URL or document is supplied, skip questions entirely.
- **Consequences:** Near-zero friction onboarding; recognition over recall.

## ADR-002: The 4-File Sovereign Brand Container
- **Status:** Accepted (2026-11-19)
- **Context:** Storing all brand context in a single monolithic markdown file causes prompt bloat, mixes technical aspect ratios with voice rules, and invites AI hallucination of fake statistics.
- **Decision:** Split each brand into 4 distinct physical files: `brand.md` (voice & identity), `claims_ledger.json` (numerical proof ledger), `settings.json` (technical constraints & ratios), and `strategy.md` (commercial pillars).
- **Consequences:** Modular ingestion, strict mathematical verification against claims ledger, and clean per-brand isolation.

## ADR-003: Decoupled Zero-Default Dynamic Brand Routing
- **Status:** Accepted (2026-11-19)
- **Context:** Hardcoding dummy brand names like `"dummy-brand"` or `"default"` into scripts creates catastrophic failures when deploying to new clients or pushing clean open-source code.
- **Decision:** Enforce hierarchical dynamic resolution: CLI `--brand` flag $\rightarrow$ `brands/.active_brand.json` $\rightarrow$ dynamic discovery of first folder in `brands/` $\rightarrow$ graceful null prompt.
- **Consequences:** Repository is 100% universal and safe to push to GitHub with zero client brand data.

## ADR-004: External Team Collaboration Dropzone (`shared-brands/`)
- **Status:** Accepted (2026-11-19)
- **Context:** Marketing teams need to share brand configurations with colleagues without forcing teammates to navigate internal git code directories.
- **Decision:** Provide `--export` and `--import` in `manage_brand.py` targeting `~/Downloads/Apex User/shared-brands/` with automated `HOW_TO_USE_THIS_BRAND.md` guide generation.
- **Consequences:** Seamless 1-step brand portability across team members.
