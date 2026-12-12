# Apex Marketing OS — Master CLI Reference Manual

This manual documents all command-line automation tools available in the `scripts/` directory of **Apex Marketing OS (`apex-marketing-os`)**.

---

## Quick Navigation

| Tool | Purpose | Primary Command Example |
|---|---|---|
| [`manage_brand.py`](#1-manage_brandpy--multi-brand-manager) | Switch, list, scaffold, audit, logo/colors/SKU catalog | `python scripts/manage_brand.py --status` |
| [`ingest_reference.py`](#2-ingest_referencepy--semantic-caching-engine) | Ingest & cache heavy PDFs, URLs, and transcripts | `python scripts/ingest_reference.py --file ref.pdf --channel blog` |
| [`run_campaign.py`](#3-run_campaignpy--1-click-campaign-orchestrator) | Autonomous end-to-end multi-channel campaign runner | `python scripts/run_campaign.py --topic "Core Web Vitals"` |
| [`scaffold_project.py`](#4-scaffold_projectpy--project-container-generator) | Idempotently scaffolds isolated project containers | `python scripts/scaffold_project.py --project saas-launch` |
| [`validate_draft.py`](#5-validate_draftpy--draft-validation-linter) | Validates Social, Blog, Email & Paid Ads copy limits, policy & claims | `python scripts/validate_draft.py --file post.md --platform linkedin` |
| [`manage_memory.py`](#6-manage_memorypy--persistent-memory-manager) | Append-only feedback logger & multi-brand winner promotion | `python scripts/manage_memory.py add --rule "No emojis" --category voice` |
| [`run_evals.py`](#7-run_evalspy--benchmark-evaluation-harness) | Automated 9-suite golden set CI runner (`--all`) | `python scripts/run_evals.py --all` |
| [`manage_prompt_library.py`](#8-manage_prompt_librarypy--sovereign-prompt-vault-manager) | Audits, syncs, and locks proprietary master prompts | `python scripts/manage_prompt_library.py --check` |
| [`cleanup_temp.py`](#10-cleanup_temppy--1-click-temporary-artifacts--cache-purge) | 1-click scratch, temp uploads, and `__pycache__` purge | `python scripts/cleanup_temp.py --all` |
| [`run_strategy.py`](#11-run_strategypy--autonomous-digital-marketing-strategy-orchestrator) | 9-step boardroom strategy & `.pptx` orchestrator | `python scripts/run_strategy.py --topic "D2C Growth Sprint"` |
| [`validate_strategy.py`](#12-validate_strategypy--strategic-linter--evidence-trail-verifier) | Audits 9-step strategy depth, Evidence Trail & "So What?" | `python scripts/validate_strategy.py --file strategy-dossier.md` |
| [`generate_strategy_pptx.py`](#13-generate_strategy_pptxpy--executive-powerpoint-generator) | Compiles Markdown decks into 16:9 widescreen `.pptx` | `python scripts/generate_strategy_pptx.py deck.md --output deck.pptx` |
| [`run_research.py`](#14-run_researchpy--forensic-research-orchestrator) | Mines reviews, teardowns competitors, and generates angle banks | `python scripts/run_research.py --topic "Enterprise Observability"` |
| [`dev_mode.py`, `self_heal.py` & Utilities](#15-dev_modepy-self_healpy-cleanup_workspacepy--remaining-engine-utilities) | Gitignored `.dev/` dev hub, SemVer bump, release gate, AST check & `--git-ready` reset | `python -B scripts/dev_mode.py init` |
| [Cascading Brand, SKU & Winner CLI](#16-cascading-brand-updates-logo-product-catalog--winner-promotion) | Logo, hex tokens, SKU packshots & winner promotion | `python scripts/manage_brand.py --brand acme --list-products` |

---

## 1. `manage_brand.py` — Multi-Brand Manager

Manages brand resolution, multi-client workspace switching, and automatic scaffolding of new brands from templates.

### Syntax
```bash
python scripts/manage_brand.py [OPTIONS]
```

### Options & Flags
- `--current`: Displays the currently active brand.
- `--switch <brand_slug>`: Sets the active brand globally in `brands/.active_brand.json`.
- `--list`: Discovers and prints all registered brands in `brands/`.
- `--info [brand_slug]`: Displays detailed statistics (channels, verified claims count, memory records).
- `--create <brand_slug> --name "Brand Name"`: Scaffolds a complete brand container (`brand.md`, `strategy.md`, `channels/`, `claims_ledger.json`, `memory/`).

### Examples
```bash
# Check who is currently active
python scripts/manage_brand.py --current

# Switch active brand to Acme
python scripts/manage_brand.py --switch acme

# Onboard a new client brand
python scripts/manage_brand.py --create cyber-shield --name "CyberShield Security"
```

---

## 2. `ingest_reference.py` — Semantic Caching Engine

Solves the token-bloat problem. Ingests heavy PDFs, live URLs, customer reviews, and transcripts once, extracts verified metrics, key insights, and hooks, and caches a 300-token Semantic Card in `.agents/training-references/.cache/` and user references in `~/Downloads/Apex User/reference/`.

### Syntax
```bash
python scripts/ingest_reference.py [OPTIONS]
```

### Options & Flags
- `--file <path>`: Ingests a local file (`.pdf`, `.txt`, `.md`, `.json`, `.csv`).
- `--url <url>`: Fetches and strips HTML from a live web URL.
- `--channel <social|blog|email|ads|strategy|brand|prompts|voc|market|temp>`: Specifies target channel for the cache (default: `social`). Preserves `### Channel Usage Guides` in `.agents/training-references/INDEX.md`.
- `--sync-claims`: Automatically stages extracted statistics into the active brand's `claims_ledger.json`.
- `--list`: Prints all cached semantic cards, token sizes, and percentage token savings.
- `--clear-cache`: Clears cache cards from `.agents/training-references/.cache/`.
- `--rebuild`: Clears cache and re-extracts all reference files fresh.
- `--all`: Batch scans and ingests all un-cached files across references.

### Examples
```bash
# Ingest and cache a 30-page research PDF report with claims sync
python scripts/ingest_reference.py --file ~/Downloads/Apex\ User/reference/baymard_study.pdf --channel blog --sync-claims

# Fetch and cache a competitor's landing page
python scripts/ingest_reference.py --url https://competitor.com/checkout --channel ads

# View cache savings
python scripts/ingest_reference.py --list
```

---

## 3. `run_campaign.py` — 1-Click Campaign Orchestrator

The master coordinator. Executes an entire multi-channel marketing sprint from a single topic in seconds.

### Syntax
```bash
python scripts/run_campaign.py --topic "<TOPIC>" [OPTIONS]
```

### Options & Flags
- `--topic "<TOPIC>"`: Campaign topic or core headline *(Required)*.
- `--brand <slug>`: Target brand slug (defaults to active brand).
- `--dry-run`: Simulates the run without writing files.

### Workflow Executed Autonomously
1. Binds to the active brand and loads channel guidelines.
2. Scaffolds isolated project containers with all 8 channel subdirectories.
3. Checks `.agents/training-references/.cache/` and user references for relevant metrics and insights.
4. Generates the SEO Pillar Article (`blogs/<slug>.md`) and separate JSON-LD (`blogs/<slug>.schema.json`).
5. Invokes `apex-social` repurposing to generate:
   - LinkedIn Teardown Post (`social/<slug>-linkedin.md`)
   - X/Twitter 7-Tweet Thread (`social/<slug>-x-thread.md`)
   - Visual Carousel Slide Deck (`social/<slug>-carousel.md`)
   - Email Sequence (`emails/<slug>-sequence.md`) via `apex-email`
   - Paid Ad Copy Pack (`ads/<slug>-ad-pack.md`) via `apex-ads`
   - Visual Design Brief (`assets/<slug>-visual-brief.md`)
6. Updates `status-tracker.md` to `Ready for Review`.
7. Prints a direct 1-click link to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/`.

### Examples
```bash
# Run full campaign for Core Web Vitals
python scripts/run_campaign.py --topic "Core Web Vitals 2026"
```

---

## 4. `scaffold_project.py` — Project Container Generator

Generates an isolated, self-contained project container directly under `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/` (and `.agents/training-output/`) matching the Dual-Plane architecture in [docs/architecture.md](architecture.md).

### Syntax
```bash
python scripts/scaffold_project.py --project <SLUG> [OPTIONS]
```

### Options & Flags
- `--project <SLUG>`: Kebab-case project identifier *(Required)*.
- `--brand <SLUG>`: Target brand (defaults to active brand).
- `--domain <DOMAIN>`: Lead skill domain (e.g. `apex-social`, `apex-blog`).
- `--platform <PLATFORM>`: Target delivery platform (e.g. `instagram`, `linkedin`, `blog_wordpress`).
- `--topic "<TOPIC>"`: Topic or strategic offer.

### Examples
```bash
python scripts/scaffold_project.py --project 2026-q4-saas-sprint --domain apex-social --platform instagram
```

---

## 5. `validate_draft.py` — Draft Validation Linter

Automated Python gatekeeper. Audits copy drafts against platform character bounds, banned clichés, unverified claims, and reading grade level.

### Syntax
```bash
python scripts/validate_draft.py --file <PATH> [OPTIONS]
```

### Options & Flags
- `--file <PATH>`: Path to text/markdown draft *(Required if `--text` not provided)*.
- `--platform <PLATFORM>`:
  - **Social & Blog:** `x`, `x_thread`, `instagram`, `linkedin`, `carousel_slide`, `blog_wordpress`
  - **Email & Deliverability:** `email_subject`, `email_preview`, `email_body`, `email_sequence`, `cold_email`, `cold_sequence`
  - **Paid Ads & Policy Shield:** `meta_primary`, `meta_headline`, `meta_ad_pack`, `google_headline`, `google_description`, `google_rsa_pack`, `tiktok_ad_script`, `linkedin_ad_pack`
- `--ledger <PATH>`: Path to `claims_ledger.json` for verified proof checking.
- `--json`: Outputs validation report in parseable JSON format.

### Examples
```bash
# Validate LinkedIn post
python scripts/validate_draft.py --file ~/Downloads/Apex\ User/outputs/default/saas-launch/social/post.md --platform linkedin

# Validate X thread with per-tweet character limits
python scripts/validate_draft.py --file ~/Downloads/Apex\ User/outputs/default/saas-launch/social/thread.md --platform x_thread
```

---

## 6. `manage_memory.py` — Persistent Memory Manager

Manages append-only JSONL memory logs in `brands/<active_brand>/memory/` (`feedback_log.jsonl`, `learnings.jsonl`, `experiments.jsonl`).

### Syntax
```bash
python scripts/manage_memory.py [add|list] [OPTIONS]
```

### Options & Flags
- `add`: Logs a new standing rule or correction.
  - `--rule "<RULE>"`: Actionable rule text.
  - `--category`: `voice`, `formatting`, `hook`, `visual`, `compliance`, `targeting`.
  - `--evidence`: Rank 1 to 6 (1 = Compliance, 3 = Founder feedback, 6 = Hypothesis).
  - `--action`: `BANNED_PHRASE`, `MANDATORY_INCLUDE`, `STYLE_SHIFT`, `FORMAT_PREFERENCE`.
- `list`: Lists active rules and rank hierarchy.

### Examples
```bash
# Add a new founder voice constraint
python scripts/manage_memory.py add --rule "Never use the word 'unleash' in hooks." --category voice --action BANNED_PHRASE

# View memory rules for active brand
python scripts/manage_memory.py list
```

---

## 7. `run_evals.py` — Benchmark Evaluation Harness

Runs automated regression tests against golden sets using multi-dimensional rubrics (length, clichés, claims verification, reading ease).

### Syntax
```bash
# Run all 9 domain CI suites in one command
python scripts/run_evals.py --all

# Run a single domain golden set
python scripts/run_evals.py --golden-set <PATH>
```

### Examples
```bash
# Full CI verification across all 9 Tier A domain suites
python scripts/run_evals.py --all

# Test paid ads golden set
python scripts/run_evals.py --golden-set evals/golden_sets/ads_golden_set.json

# Test email golden set
python scripts/run_evals.py --golden-set evals/golden_sets/email_golden_set.json
```

---

## 8. `manage_prompt_library.py` — Sovereign Prompt Vault Manager

Manages the founder's proprietary master prompt vault in `.agents/prompt-library/`. Enforces strict immutability (`immutable: true`), zero silent AI mutations, two-pass hybrid detection, and builds the central `INDEX.md` catalog.

### Syntax
```bash
python scripts/manage_prompt_library.py [OPTIONS]
```

### Options & Flags
- `--check`: Audits vault health, validates YAML frontmatter and immutability flags, and checks `inbox/` for pending imports.
- `--sync`: Rebuilds `INDEX.md` and processes pending prompts.
- `--propose <file>`: Analyzes a raw prompt file and outputs proposed metadata JSON (ID, title, description, category, detected structure type, and component word/character counts).
- `--lock <file> [--id ID] [--name NAME] [--desc DESC] [--category CAT] [--type TYPE]`: Locks a verified prompt into the vault stamped `immutable: true`. Supports automatic boundary slicing or explicit `--type` override (`raw_prompt`, `prompt_and_usecase`, `multi_component`).
- `--type <raw_prompt|prompt_and_usecase|multi_component>`: Explicit override for structure type during `--lock`.
- `--reindex`: Forces a full regeneration of `.agents/prompt-library/INDEX.md` with structure classification badges.

### Multi-Structure Detection & Integrity Guarantee
`manage_prompt_library.py` automatically detects prompt layouts:
- **`multi_component`:** Slices into Setup Guide, Component 1 (Starter Prompt), Component 2 (Project Instructions), and Component 3 (Reference Documentation) with 100% verbatim text preservation.
- **`prompt_and_usecase`:** Slices into Use Case Context and Master Prompt Body.
- **`raw_prompt`:** Wraps single-block prompts directly without modification.
- **Integrity Fallback:** If boundary detection encounters ambiguous markers or character count discrepancies, it automatically and safely falls back to `raw_prompt` so zero content is ever dropped or lost.

### Examples
```bash
# Check library status, index table, and pending inbox items
python scripts/manage_prompt_library.py --check

# Analyze a raw prompt before importing (inspects structure & component word counts)
python scripts/manage_prompt_library.py --propose "inbox/sample-prompt.md"

# Lock prompt into the system vault with auto-detected multi-component structure
python scripts/manage_prompt_library.py --lock "inbox/my-prompt.md" --id "PRM-SYS-003" --category "system"

# Force raw prompt structure (disables slicing)
python scripts/manage_prompt_library.py --lock "inbox/single-block.md" --type raw_prompt
```


---

## 9. `ingest_reference.py` — Universal Reference Caching & Ingestion Engine

Extracts high-signal marketing intelligence from heavy reference files (PDFs, URLs, Transcripts, Reviews) into lean, structured Semantic Cards to achieve 90%+ token reduction. Supports the Universal 6-Archetype research taxonomy, TTL invalidation, deep web entity inspection (CSS colors, JSON-LD, founder schema, tech stack), and epistemic data scoring.

### Syntax
```bash
python scripts/ingest_reference.py [OPTIONS]
```

### Options & Flags
- `--url <URL>`: Live web URL to inspect, parse, and cache.
- `--file <PATH>`: Local reference file (PDF, TXT, MD, JSON, CSV).
- `--channel {social, blog, ads, brand, prompts, voc, market, temp}`: Destination cache channel (default: `social`).
  - Use `temp` for ephemeral session uploads (`.agents/training-references/temp/`). Files in `temp` are subject to disk pruning alongside their cache cards.
- `--mode {auto, competitor, market, voc, doc}`: Explicitly sets research archetype logic:
  - `competitor`: Generates `EntityCard` (CSS design tokens, theme colors, JSON-LD schema, founder, tech stack, internal routes, pricing). TTL: 14 days.
  - `market`: Generates `MarketCard` (Epistemic level 0-3 rating, verified metrics, TAM/CAGR, macro drivers). TTL: 30 days.
  - `voc`: Generates `SentimentCard` (Customer friction quotes, objection taxonomy, buyer slang from Reddit/G2/reviews). TTL: 14 days.
  - `doc`: Generates `DocCard` (Permanent hash-based cache for static PDFs/documents).
- `--ttl <DAYS>`: Overrides default TTL expiration in days.
- `--ephemeral`, `--no-cache`: Processes and displays intelligence in-memory without polluting disk cache.
- `--clear-cache`: Clears cache cards. Combine with `--url <URL>` for surgical single-target deletion or `--channel <CHANNEL>` for scoped cleanup.
- `--sync-claims`: Automatically stages extracted statistics into the active brand's `claims_ledger.json`.
- `--prune`, `--prune-idle`: Sweeps cache and evicts any cold entries untouched for >15 days (configurable via `--idle-days`). **For temporary files (`.agents/training-references/temp/`), pruning automatically deletes both the cache card and the raw physical file on disk to prevent disk bloat.**
- `--idle-days <DAYS>`: Threshold in days for inactivity pruning (default: 15).
- `--list`: Displays all cached cards, archetypes, access history (`Used: Today (2x)`), expiration dates, and token savings.

### Examples
```bash
# Deep competitor forensic audit of a live domain
python scripts/ingest_reference.py --url "https://competitor.com" --channel brand --mode competitor

# Fast in-memory market research without writing to disk
python scripts/ingest_reference.py --url "https://industry-report.org" --mode market --ephemeral

# Ingest Reddit thread or G2 reviews for Voice of Customer friction
python scripts/ingest_reference.py --url "https://reddit.com/r/SaaS/..." --mode voc --channel voc

# Evict cold cards untouched for >15 days (keeps active brand cards, purges abandoned ones)
python scripts/ingest_reference.py --prune

# Surgically clear a specific URL's cache
python scripts/ingest_reference.py --clear-cache --url "https://competitor.com"

# View active cache registry, access counts, and memory footprint
python scripts/ingest_reference.py --list
```

---

## 10. `cleanup_temp.py` — 1-Click Temporary Artifacts & Cache Purge

Safely removes temporary scratch scripts, session uploads, Python bytecode, and ephemeral cache cards without touching permanent brand DNA, skill engines, prompt vaults, or documentation.

### Syntax
```bash
python scripts/cleanup_temp.py [OPTIONS]
```

### Options & Flags
- `--dry-run`: Previews all files and folders that would be purged without deleting anything.
- `--all`: Purges all temporary locations (`temp/`, `.agents/training-references/temp/`, `__pycache__`).
- `--outputs`: Also purges completed or test deliverable workspaces in `.agents/training-output/`.

### Examples
```bash
# Preview what would be purged
python scripts/cleanup_temp.py --dry-run

# 1-Click purge of temp scripts, temporary uploads, and bytecode
python scripts/cleanup_temp.py

# Full purge including test output workspaces
python scripts/cleanup_temp.py --outputs
```

---

## 11. `run_strategy.py` — Autonomous Digital Marketing Strategy Orchestrator

Executes the comprehensive 9-step strategy formulation, generates the 5-part boardroom deliverable suite (Strategic Research Dossier, 18–22 Slide Presentation Deck, 90-Day Execution Roadmap, Downstream Handoff Briefs, and Strategic Reference & Trade-Off Matrix `reference.md`), runs automated strategic content-fidelity validation, and compiles adaptive 16:9 widescreen PowerPoint slides (`.pptx`).

Enforces the Human Verification Rule: *"It is better you recheck it once, it will take a small amount of time to do."*

### Syntax
```bash
python scripts/run_strategy.py [OPTIONS]
```

### Options & Flags
- `--topic <TOPIC>`: Strategic initiative, market focus, or client problem statement (Required).
- `--brand <SLUG>`: Brand container slug (defaults to active brand).
- `--brief <FILE>`: Path to raw client brief file or intake document.
- `--category {d2c, b2b_enterprise, marketplace, omnichannel_hybrid, services_agency}`: Explicit category model override (auto-inferred if omitted).
- `--mode {clarity, practice, action}`: Operating mode (default: `action`).
- `--no-approve`: Pauses execution at the Phase 2 Founder Gate without releasing downstream handoff briefs.
- `--no-pptx`: Skips automated `.pptx` PowerPoint slide generation.
- `--palette {default, d2c}`: PowerPoint corporate color palette styling.

### Examples
```bash
# Full autonomous strategy sprint for consumer tech / D2C
python scripts/run_strategy.py --topic "D2C Brand Growth Sprint" --brand acme --category d2c

# Enterprise B2B strategy formulation
python scripts/run_strategy.py --topic "Enterprise Positioning Sprint" --brand enterprise_client --category b2b_enterprise

# Omnichannel retail strategy sprint with brief file
python scripts/run_strategy.py --topic "Retail Channel Expansion" --brief "briefs/client_brief.md" --category omnichannel_hybrid
```

---

## 12. `validate_strategy.py` — Strategic Linter & Evidence Trail Verifier

Audits strategic dossiers and presentation decks for:
1. Presence and depth across all 9 foundational strategic steps.
2. The Golden Evidence Trail (Step 6/7 explicitly citing Steps 2/3/4/5).
3. The 3-Tier "So What?" Test compliance (Data $\rightarrow$ Tension $\rightarrow$ Strategic Implication).
4. Strategist Authority Linter (Flags tactical copywriting drift, social captions, and banned buzzwords).

### Syntax
```bash
python scripts/validate_strategy.py --file <PATH_TO_STRATEGY_FILE>
```

### Examples
```bash
# Validate strategic research dossier
python scripts/validate_strategy.py --file ~/Downloads/Apex\ User/outputs/<brand_slug>/strategy-project/strategy/strategy-dossier.md

# Validate presentation deck markdown
python scripts/validate_strategy.py --file ~/Downloads/Apex\ User/outputs/<brand_slug>/strategy-project/strategy/presentation-deck.md
```

---

## 13. `generate_strategy_pptx.py` — Executive PowerPoint Generator

Converts structured markdown presentation decks into fully editable, professionally styled 16:9 widescreen PowerPoint (`.pptx`) presentations using corporate card layouts.

### Syntax
```bash
python scripts/generate_strategy_pptx.py <INPUT_MD> [OPTIONS]
```

### Options & Flags
- `--output <PATH>`: Destination path for generated `.pptx` presentation.
- `--palette {default, d2c}`: Corporate color palette.
- `--template <PATH>`: Path to custom `.pptx` template presentation.

### Examples
```bash
# Compile presentation deck into editable PowerPoint
python scripts/generate_strategy_pptx.py ~/Downloads/Apex\ User/outputs/<brand_slug>/strategy-project/strategy/presentation-deck.md --output ~/Downloads/Apex\ User/outputs/<brand_slug>/strategy-project/strategy/boardroom-deck.pptx --palette default
```

---

## 14. `run_research.py` — Forensic Research Orchestrator

Executes an end-to-end empirical market research sprint: parses review datasets (CSV/JSON/TXT), reverse-engineers competitor offers, maps Schwartz awareness stages, and synthesizes 10-archetype high-velocity angle banks into dual planes.

### Syntax
```bash
python scripts/run_research.py --topic <TOPIC> [OPTIONS]
```

### Options & Flags
- `--topic <TOPIC>`: (Required) Target market topic or product category.
- `--brand <SLUG>`: Target brand slug (defaults to active brand in `brands/.active_brand.json`).
- `--reviews <PATH>`: Path to customer review dataset (.csv, .json, or .txt dump).
- `--competitor <NAME_OR_URL>`: Competitor name or landing page URL.
- `--engine {native, perplexity}`: Research engine mode (default: `native`).
- `--output <DIR>`: Custom destination directory (overrides default Dual-Plane path).

### Examples
```bash
# Research B2B SaaS competitor and synthesize angle bank
python scripts/run_research.py --topic "Enterprise Observability" --competitor "Datadog"

# Mine customer reviews for a D2C or SaaS brand
python scripts/run_research.py --topic "Customer Onboarding & Retention" --brand acme --reviews evals/fixtures/sample_reviews.csv
```

---

## 15. `dev_mode.py`, `self_heal.py`, `cleanup_workspace.py` & Remaining Engine Utilities

All 24 scripts in `scripts/` also include the maintainer, governance, rendering, hygiene, and ingestion utilities below:

| Script | Role | Key Commands |
|---|---|---|
| **`dev_mode.py`** | Scaffolds 100% gitignored `.dev/` developer workspace (`INDEX.md`, `plans/`, `audits/`, `releases/`, `sandbox/`), bumps SemVer across `plugin.json`/`SKILL.md`/`README.md`, runs full pre-push release gates, and cleans up in 1 click. | `python -B scripts/dev_mode.py init --feature <slug>`<br>`python -B scripts/dev_mode.py status`<br>`python -B scripts/dev_mode.py bump 1.1.0 --dry-run`<br>`python -B scripts/dev_mode.py release-check`<br>`python -B scripts/dev_mode.py clean` |
| **`self_heal.py`** | Verifies invariant directories, Two-Tier skill boundary (`9` Tier A + `2` Tier B), active brand binding, Dual-Plane bridge, and AST syntax of all 24 Python scripts. | `python scripts/self_heal.py` |
| **`cleanup_workspace.py`** | Cleans test outputs, semantic caches, temp uploads, and bytecode (`--all --keep-brands`) OR performs a full clean-repo Git reset (`--git-ready`, also clearing custom client brands and setting `active_brand: null`). | `python scripts/cleanup_workspace.py --dry-run`<br>`python scripts/cleanup_workspace.py --all --keep-brands`<br>`python scripts/cleanup_workspace.py --git-ready` |
| **`compile_carousel_html.py`** | Compiles brand-styled 4:5 / 1:1 interactive HTML carousels with logo, hex tokens, authentic SKU packshots, and 1-Click PNG/PDF export. | `python scripts/compile_carousel_html.py --input carousel.md --brand acme` |
| **`bridge_user_workspace.py`** | Idempotently provisions `~/Downloads/Apex User/` (`reference/`, `outputs/`, `shared-brands/`) and regenerates `index.md`. | `python scripts/bridge_user_workspace.py sync` |
| **`update_skills.py`** | Safely pulls upstream skill engine updates while protecting `brands/` and user outputs. | `python scripts/update_skills.py --dry-run` |
| **`switch_brand.py`** | Fast CLI shortcut to switch `brands/.active_brand.json`. | `python scripts/switch_brand.py acme` |
| **`download_assets.py`** | Downloads remote brand logos or SKU packshots into brand-isolated directories. | `python scripts/download_assets.py --url <URL> --dest <PATH>` |
| **`ingest_dump.py`** | Parses unstructured raw client notes or research dumps into structured reference cards. | `python scripts/ingest_dump.py --file dump.txt` |
| **`ingest_strategy_deck.py`** | Extracts slide decks (`.pptx`/`.pdf`/`.docx`) into `skills/apex-strategy/benchmarks/` and updates `INDEX.md`. | `python scripts/ingest_strategy_deck.py deck.pptx --brand Brand --category d2c` |
| **`manage_benchmarks.py`** | Indexes and validates creator reference exemplars across `.agents/training-references/`. | `python scripts/manage_benchmarks.py --index` |

---

## 16. Cascading Brand Updates, Logo, Product Catalog & Winner Promotion

### Cascading Brand Colors, Logo & Tagline (`scripts/manage_brand.py`)
```bash
# Cascade new primary/secondary/accent hex colors across brand.md, settings.json, and channels/brand-*.md
python scripts/manage_brand.py --brand acme --update-colors "#1E2421" "#D48256" "#2D5A46"

# Download or copy official brand logo to brands/<slug>/assets/logo.png & ~/Downloads/Apex User/reference/<slug>/brand/logo.png
python scripts/manage_brand.py --brand acme --update-logo "https://acme.io/logo.png"

# Cascade brand footer tagline for HTML carousels & strategy decks
python scripts/manage_brand.py --brand acme --update-tagline "Enterprise Pipeline Intelligence"
```

### Multi-Brand Isolated Product Catalog (`~/Downloads/Apex User/reference/<brand>/products/`)
```bash
# Register a product SKU and auto-download its authentic packshot into ~/Downloads/Apex User/reference/<brand>/products/
python scripts/manage_brand.py --brand acme --add-product "Titan Pro Case" --price "$49" --image "https://acme.io/titan.png" --features "IP67 Waterproof, Drop Tested"

# List all registered products for a brand
python scripts/manage_brand.py --brand acme --list-products
```

### Multi-Brand Safe Winner Promotion (`scripts/manage_memory.py promote-winner`)
```bash
# Promote a high-performing post, email, ad, blog, or strategy play into the brand's isolated reference library (`--channel social|blogs|strategy|email|ads`)
python scripts/manage_memory.py promote-winner --brand acme --channel social --title "7-Slide Checkout Carousel" --hook "You spend 15 minutes optimizing ads, then lose 60% at checkout." --notes "420 saves, 8.4% CTR"
```


