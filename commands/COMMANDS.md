# Apex Marketing OS — Master Command Catalog & Slash Shortcuts

Welcome to the command directory for **Apex Marketing OS (`apex-marketing-os`)**. Every command can be triggered as a direct chat slash command (e.g. `/social:carousel`) or through natural language intent.

---

## Contents
- [🛠️ Pillar 0: CLI Discovery & Interactive In-Chat Tutor](#-pillar-0-cli-discovery-interactive-in-chat-tutor)
- [🏢 Pillar 1: Multi-Brand Architecture & Zero-Friction Onboarding (`skills/apex-brand`)](#-pillar-1-multi-brand-architecture-zero-friction-onboarding-skillsapex-brand)
- [⚡ Pillar 2: Semantic Reference Caching & Ingestion](#-pillar-2-semantic-reference-caching-ingestion)
- [📱 Pillar 3: Organic Social Media Engine (`skills/apex-social`)](#-pillar-3-organic-social-media-engine-skillsapex-social)
- [✍️ Pillar 4: Long-Form SEO & Authority Blog (`skills/apex-blog`)](#-pillar-4-long-form-seo-authority-blog-skillsapex-blog)
- [Pillar 4B: Email Marketing & Lifecycle Engine (`skills/apex-email`)](#pillar-4b-email-marketing-lifecycle-engine-skillsapex-email)
- [Pillar 4C: Paid Advertising & Unit Economics Engine (`skills/apex-ads`)](#pillar-4c-paid-advertising-unit-economics-engine-skillsapex-ads)
- [🚀 Pillar 5: Autonomous Campaign Orchestration](#-pillar-5-autonomous-campaign-orchestration)
- [🧠 Pillar 6: Prompt Architecture & Meta-Prompting (`skills/apex-prompts`)](#-pillar-6-prompt-architecture-meta-prompting-skillsapex-prompts)
- [🗄️ Pillar 7: Semantic Reference & Cache Management (`scripts/ingest_reference.py`)](#-pillar-7-semantic-reference-cache-management-scriptsingestreferencepy)
- [🏛️ Pillar 8: Strategic Formulation & Executive Direction (`skills/apex-strategy`)](#-pillar-8-strategic-formulation-executive-direction-skillsapex-strategy)
- [🔍 Pillar 9: Forensic Research & Competitor Intelligence (`skills/apex-research`)](#-pillar-9-forensic-research-competitor-intelligence-skillsapex-research)
- [🎭 Pillar 10: Real-Life Simulation & Expert Council (`skills/apex-simulation`)](#-pillar-10-real-life-simulation-expert-council-skillsapex-simulation)
- [🔄 Pillar 11: Inter-Skill Communication Bus & Dispatcher (`.agents/skills/apex-interact`)](#-pillar-11-inter-skill-communication-bus-dispatcher-agentsskillsapex-interact)
- [10. Cascading Brand Profile, Product Catalog, Winner Promotion & Production Reset Commands](#10-cascading-brand-profile-product-catalog-winner-promotion-production-reset-commands)

## 🛠️ Pillar 0: CLI Discovery & Interactive In-Chat Tutor

| Command / Shortcut | Description & Usage | What It Does |
|---|---|---|
| `/cli:all` or `/cli-commands-all` | **Directory of All CLI Tools** | Prints an interactive cheatsheet of every script in `scripts/` with descriptions and usage syntax. |
| `/cli:help <command>` | **Interactive Command Tutor** | Explains the specified CLI tool (e.g. `/cli:help ingest_reference` or `/cli:help manage_brand`), showing arguments, flags, and ready-to-run terminal snippets. |

---

## 🏢 Pillar 1: Multi-Brand Architecture & Zero-Friction Onboarding (`skills/apex-brand`)

| Command / Shortcut | Sub-Skill Module | Description & Usage |
|---|---|---|
| `/brand:new` or `/brand:onboard` | `skills/apex-brand` | **Anti-Interrogation Onboarding Protocol**. Asks for website URL/pitch deck first to extract 90% automatically, or prompts 3 core anchors and 6 expert voice presets. |
| `/brand:audit [slug]` | `scripts/manage_brand.py` | **7-Point Brand Diagnostic Linter**. Scores brand container health (0–100), scans for AI buzzwords/clichés, verifies ICP, CTA, and claims ledger. |
| `/brand:mimic` | `workflows/voice-mimicry.md` | **One-Shot Voice Mimicry Engine**. Extracts exact rhythm, cadence, whitespace, and vocabulary from 2–3 paste-in sample posts or emails. |
| `/brand:switch <slug>` | `scripts/manage_brand.py` | Sets the globally active client brand (e.g. `/brand:switch acme`). All skills bind to this brand. |
| `/brand:current` or `/brand:show` | `scripts/manage_brand.py` | Displays the active brand profile, verified claims count, and available channel overlays. |
| `/brand:list` | `scripts/manage_brand.py` | Lists all registered client brands in `brands/`. |
| `/brand:create <slug>` | `scripts/manage_brand.py` | Scaffolds a complete new brand container in `brands/` and external shelf in `~/Downloads/Apex User/`. |
| `/brand:share [slug]` or `/brand:export` | `scripts/manage_brand.py` | **Export Brand Package for Colleagues**. Packages `brand.md`, `strategy.md`, `claims_ledger.json`, and `channels/` into `~/Downloads/Apex User/shared-brands/` with 1-step installation guide. |
| `/brand:import <slug_or_path>` | `scripts/manage_brand.py` | **Import Colleague's Brand Package**. Validates and installs a shared brand folder or `brand.md` into `brands/` and auto-scaffolds external shelves. |
| `/memory:learn <rule>` | `scripts/manage_memory.py` | Records a new brand preference, banned phrase, or guideline into the active brand's memory. |
| `/memory:list` | `scripts/manage_memory.py` | Lists all active memory rules and corrections for the current brand. |

---

## ⚡ Pillar 2: Semantic Reference Caching & Ingestion

| Command / Shortcut | Sub-Skill Module | Description & Usage |
|---|---|---|
| `/ref:ingest <file_or_url>` | `scripts/ingest_reference.py` | Ingests a heavy PDF, article, or URL, extracts core insights, and caches a 300-token semantic card. |
| `/ref:list` or `/cache:list` | `scripts/ingest_reference.py` | Lists all cached semantic cards, token counts, access history (e.g. `Used: Today (2x)`), and TTL status. |
| `/cache:prune` or `/clear-cache --prune` | `scripts/ingest_reference.py` | Automatically evicts cold, abandoned cache entries untouched for >15 days while keeping frequently used entries alive. |
| `/clear-cache` or `/cache:clear` | `scripts/ingest_reference.py` | Wipes the semantic reference cache in `.agents/training-references/.cache/` (supports optional `--url <URL>` or `--channel <CHANNEL>`). |
| `/cache:rebuild` | `scripts/ingest_reference.py` | Clears and re-ingests reference documents. |

---

## 📱 Pillar 3: Organic Social Media Engine (`skills/apex-social`)

| Command / Shortcut | Sub-Skill Module | Description & Usage |
|---|---|---|
| `/social:post <prompt>` | `workflows/content-creation.md` | Generates a single platform-native post or caption using active brand voice. |
| `/social:carousel <prompt>` | `templates/carousel.md` | Builds a 7–10 slide Instagram/LinkedIn carousel with split-cards, metric badges, and progress bars. |
| `/social:thread <prompt>` | `platforms/x.md` | Writes a 5–8 tweet high-engagement X/Twitter breakdown or playbook. |
| `/social:video <prompt>` | `workflows/video-scripting.md` | Scripts a 45–60s vertical video/Reel/TikTok with spoken dialogue and B-roll visual cues. |
| `/social:calendar <prompt>` | `workflows/content-calendar.md` | Generates a structured multi-week social content calendar mapped to funnel stages. |
| `/social:ideate <topic>` | `workflows/creative-ideation.md` | Brainstorms 12 distinct angles and pattern-interrupt hooks for a new topic. |

---

## ✍️ Pillar 4: Long-Form SEO & Authority Blog (`skills/apex-blog`)

| Command / Shortcut | Sub-Skill Module | Description & Usage |
|---|---|---|
| `/blog:write <topic>` | `writing/engine.md` | Researches and writes a comprehensive 2,500+ word pillar guide with separate JSON-LD `schema.json`. |
| `/blog:research <niche>` | `research/trends.md` | Analyzes search gaps, seasonal hooks, and high-intent keyword opportunities. |
| `/blog:score <topic>` | `topic-selection/criteria.md` | Evaluates and scores topic candidates based on intent, competition, and business alignment. |
| `/blog:repurpose <slug>` | `repurposing/README.md` | Cascades an approved blog post directly into LinkedIn posts, X threads, and IG carousels via `apex-social`. |

---

## Pillar 4B: Email Marketing & Lifecycle Engine (`skills/apex-email`)

| Command / Shortcut | Sub-Skill Module | Description & Usage |
|---|---|---|
| `/email:welcome <offer>` | `skills/apex-email/workflows/lifecycle-sequence.md` | Builds a 4–5 email welcome & onboarding sequence with triggers and exit rules. |
| `/email:cart <product>` | `skills/apex-email/workflows/lifecycle-sequence.md` | Builds a 3-touch abandoned cart / checkout recovery flow. |
| `/email:launch <offer>` | `skills/apex-email/workflows/product-launch.md` | Builds a 6-email time-bound product launch sequence grounded in `claims_ledger.json`. |
| `/email:newsletter <topic>` | `skills/apex-email/workflows/newsletter-broadcast.md` | Drafts a mobile-scannable founder dispatch or editorial newsletter issue. |
| `/email:cold <icp>` | `skills/apex-email/workflows/cold-outbound.md` | Writes a 3–4 touch plain-text B2B cold outbound sequence (`<120` words, soft CTA). |
| `/email:subjects <topic>` | `skills/apex-email/workflows/subject-line-testing.md` | Generates a 5-angle Subject Line & Preview Text A/B/C testing matrix. |
| `/email:audit <file>` | `skills/apex-email/workflows/deliverability-audit.md` | Runs a 4-pillar deliverability, spam-trigger, and conversion audit. |

---

## Pillar 4C: Paid Advertising & Unit Economics Engine (`skills/apex-ads`)

| Command / Shortcut | Sub-Skill Module | Description & Usage |
|---|---|---|
| `/ads:meta <offer>` | `skills/apex-ads/workflows/meta-campaign.md` | Builds a Meta (FB/IG) 3-2-2 copy & creative testing pack with policy validation. |
| `/ads:google <topic>` | `skills/apex-ads/workflows/google-search-pmax.md` | Builds a character-bounded Google Search RSA (`15x30ch` / `4x90ch`) & PMax sheet. |
| `/ads:ugc <product>` | `skills/apex-ads/workflows/tiktok-ugc-scripts.md` | Scripts a TikTok / Reels UGC or Spark ad with 3 modular `0–3s` hook variants. |
| `/ads:linkedin <icp>` | `skills/apex-ads/workflows/linkedin-b2b-ads.md` | Drafts LinkedIn B2B Sponsored Content, Thought Leader, or Lead Gen ads. |
| `/ads:brief <sku>` | `skills/apex-ads/workflows/creative-brief-pack.md` | Produces static/motion ad visual briefs anchored to real SKU packshots via Canva/Photoshop. |
| `/ads:audit <file>` | `skills/apex-ads/workflows/ad-compliance-audit.md` | Runs Meta/Google/FTC/ASCI policy scrubbing and creative fatigue diagnosis. |
| `/ads:report` / `/ads:calc` | `skills/apex-ads/workflows/unit-economics-reporting.md` | Launches Fahm (`fahm.scribenovo.com`) in live browser for deterministic ROAS/CM3/scaling math & CFO reports. |

---

## 🚀 Pillar 5: Autonomous Campaign Orchestration

| Command / Shortcut | Sub-Skill Module | Description & Usage |
|---|---|---|
| `/campaign:run <topic>` | `scripts/run_campaign.py` | **1-Click Autonomous Campaign:** Scaffolds project folder, drafts SEO pillar post, validates claims/limits, repurposes into social assets, and delivers a 1-click clickable link. |

---

## 🧠 Pillar 6: Prompt Architecture & Meta-Prompting (`skills/apex-prompts`)

| Command / Shortcut | Sub-Skill Module | Description & Usage |
|---|---|---|
| `/prompt:build <intent>` | `workflows/build-prompt.md` | **Meta-Architect:** Diagnoses missing context via 1–3 focused questions and crafts a 6-pillar production system prompt (Gated delivery). |
| `/prompt:image <scene>` | `techniques/image-prompting.md` | **Visual Parameter Engine:** Generates 6-layer photorealistic image prompts (Midjourney, Flux, DALL-E, Photoshop). |
| `/prompt:video <concept>` | `techniques/video-prompting.md` | **Motion Director:** Generates 3-stage temporal cinematic video prompts (Runway Gen-3, Sora, Kling, Luma, Veo). |
| `/prompt:rules <project>` | `techniques/project-instructions.md` | **Project Instructions Architect:** Builds persistent `.cursorrules`, ChatGPT Custom Instructions, or Claude Projects. |
| `/prompt:examples <task>` | `workflows/examples.md` | **Few-Shot Generator:** Generates 3–5 diverse input/output demonstration pairs spanning standard, edge-case, and negative examples. |
| `/prompt:compress <prompt>` | `workflows/compress.md` | **Token Pruner:** Compresses prompts by 30–50% using semantic distillation without degrading output steering. |
| `/prompt:stresstest <prompt>` | `workflows/stress-test.md` | **Adversarial Red-Teaming:** Probes prompts against injection, ambiguities, boundary violations, and formatting drift. |
| `/prompt:fix <bad_output>` | `workflows/fix-prompt.md` | **Failure Diagnostic:** Analyzes flawed LLM output and generates surgical reprompts and negative constraints. |
| `/prompt:schema <json_spec>` | `workflows/structured-json.md` | **JSON Mode Enforcer:** Generates strict JSON Schemas, Pydantic signatures, and JSON-only guardrails. |
| `/prompt:agent <mission>` | `templates/agent-prompt.md` | **Agentic Prompting Pipeline:** Crafts specialized system prompts for subagents, taskforces, or automation webhooks. |
| `/prompt:check` | `scripts/manage_prompt_library.py` | **Vault Health Audit:** Audits `.agents/prompt-library/vault/` health, verifies immutability & INDEX.md, scans inbox for pending imports, and audits structure types. |
| `/prompt:sync` | `scripts/manage_prompt_library.py` | **Vault Intake & Ingest:** Evaluates pending prompts in `.agents/prompt-library/inbox/`, auto-detects structure (`multi_component`, `prompt_and_usecase`, `raw_prompt`), slices components with 100% verbatim fidelity, and prompts for human confirmation to lock into vault. |

---

## 🗄️ Pillar 7: Semantic Reference & Cache Management (`scripts/ingest_reference.py`)

| Command / Shortcut | Sub-Skill Module | Description & Usage |
|---|---|---|
| `/ref:list` | `scripts/ingest_reference.py --list` | Displays active semantic cards, token compression rates, access history, and expiration dates. |
| `/ref:ingest <path_or_url>` | `scripts/ingest_reference.py --file/--url` | Ingests a raw file (PDF, TXT, MD, JSON) or live web URL into a lean semantic card (85–95% token savings). |
| `/cache:prune` | `scripts/ingest_reference.py --prune` | Evicts cold cache cards untouched for >15 days. For temporary files, deletes both the card and the raw file on disk. |
| `/clear-cache` | `scripts/ingest_reference.py --clear-cache` | Flushes cache cards globally or surgically by `--channel` or `--url`. |
| `/temp:clean` | `scripts/cleanup_temp.py` | **1-Click Temp Purge:** Wipes all temporary scratch scripts in `temp/` and bytecode in `__pycache__` with zero risk to permanent skill files. |

---

## 🏛️ Pillar 8: Strategic Formulation & Executive Direction (`skills/apex-strategy`)

| Command / Shortcut | Sub-Skill Module | Description & Usage |
|---|---|---|
| `/strategy:run <topic>` | `playbooks/action-mode.md` | **Autonomous Strategy Sprint:** Runs the complete 9-step framework, generates the 4-part boardroom deliverable suite (dossier, presentation deck, 90-day roadmap, handoff briefs), runs validation, and compiles native `.pptx` slides. |
| `/strategy:brief <topic>` | `playbooks/clarity-mode.md` | **Strategic Discovery & Root Problem Collapser:** Dynamic probing using adaptive laddering to collapse 15 operational symptoms into 1 root problem sentence. |
| `/strategy:deck <topic>` | `tools/presentation-director.md` | **Boardroom Deck Generator:** Synthesizes an 18–22 slide executive narrative deck with card layouts and compiles native PowerPoint (`.pptx`). |
| `/strategy:practice <topic>` | `playbooks/practice-mode.md` | **Simulation & Stress-Test:** Roleplays a skeptical C-suite executive or venture partner to challenge assumptions and stress-test Big Bets. |
| `/strategy:validate <file>` | `scripts/validate_strategy.py` | **Strategic Linter:** Audits strategy documents for 9-step coverage, Golden Evidence Trail, "So What?" compliance, and copywriter drift. |

---

## 🔍 Pillar 9: Forensic Research & Competitor Intelligence (`skills/apex-research`)

| Command / Shortcut | Sub-Skill Module | Description & Usage |
|---|---|---|
| `/research:run <topic>` | `scripts/run_research.py` | **Autonomous Forensic Research Pipeline:** Ingests reviews, reverse-engineers competitor offers, maps Schwartz awareness stages, and outputs structured dossiers & angle banks to dual planes. |
| `/research:reviews <file_or_url>` | `workflows/customer-reviews.md` | **Review Mining & Voice-of-Customer:** Analyzes 1★-2★ pains vs 5★ transformations with zero-hallucination verbatim quote extraction. |
| `/research:competitor <target>` | `workflows/competitor-research.md` | **Competitor Offer & Vulnerability Teardown:** Forensic inspection of pricing tiers, claims, ad angles, and exploitable weakness vectors. |
| `/research:angles <topic>` | `workflows/ad-angles.md` | **10-Archetype Angle Bank:** Synthesizes direct-response creative angles directly feeding `apex-social`, `apex-blog`, and `apex-ads`. |

---

## 🎭 Pillar 10: Real-Life Simulation & Expert Council (`skills/apex-simulation`)

| Command / Shortcut | Sub-Skill Module | Description & Usage |
|---|---|---|
| `/simulation:deliberate <asset>` | `workflows/deliberation.md` | **Executive Council Deliberation:** Convenes CMO, Media Buyer, Consumer Psychologist, and Compliance Officer to stress-test copy or decks. |
| `/simulation:reaction <copy>` | `workflows/customer-reaction.md` | **Skeptical Buyer Simulation:** Simulates raw customer resistance, 3-second scroll verdict, pricing objections, and believability friction. |
| `/simulation:compliance <copy>` | `expert-personas/compliance.md` | **Regulatory Risk Audit:** Screens copy for unsubstantiated claims and platform ban risks (FTC, ASCI, FDA, DPDP). |

---

## 🔄 Pillar 11: Inter-Skill Communication Bus & Dispatcher (`.agents/skills/apex-interact`)

| Command / Shortcut | Sub-Skill Module | Description & Usage |
|---|---|---|
| `/interact:dispatch <task>` | `protocols/contracts.md` | **Inter-Skill Router:** Manages structured `dispatch-contract.json` handoffs between calling and target skills with zero data loss. |
| `/interact:guardrails` | `protocols/guardrails.md` | **Contradiction Guard:** Enforces 6-level Epistemic Evidence Hierarchy so research and copy never violate brand DNA or regulatory law. |
| `/interact:routing` | `protocols/prompt-routing.md` | **Dynamic Prompt Switchboard:** Routes situational and persona prompt requests to `apex-prompts` while preserving native skill engines. |

---

## 10. Cascading Brand Profile, Product Catalog, Winner Promotion & Production Reset Commands

| Command / CLI Invocation | Target Engine | Description |
|---|---|---|
| `python scripts/manage_brand.py --brand <slug> --update-colors "#HEX1" "#HEX2"` | `apex-brand` | Cascades new brand hex colors across `brand.md`, `settings.json`, and `channels/brand-*.md` |
| `python scripts/manage_brand.py --brand <slug> --update-logo "<URL_or_Path>"` | `apex-brand` | Downloads/saves official logo to `brands/<slug>/assets/logo.png` & `~/Downloads/Apex User/reference/<slug>/brand/` |
| `python scripts/manage_brand.py --brand <slug> --update-tagline "<Tagline>"` | `apex-brand` | Cascades brand footer tagline to `brand.md`, `settings.json`, HTML carousels, and `.pptx` decks |
| `python scripts/manage_brand.py --brand <slug> --add-product "<Name>" --price "<P>" --image "<Img>"` | `apex-brand` | Registers a brand-isolated SKU & packshot in `~/Downloads/Apex User/reference/<slug>/products/products.json` |
| `python scripts/manage_brand.py --brand <slug> --list-products` | `apex-brand` | Lists all registered product SKUs and packshots for `<slug>` |
| `python scripts/manage_memory.py promote-winner --brand <slug> --channel <social\|blogs\|strategy> --title "<T>" --hook "<H>"` | `apex-brand` / Memory | Promotes a high-performing post, blog, or strategy into `~/Downloads/Apex User/reference/<slug>/<channel>/top-*-winners.md` |
| `python scripts/cleanup_workspace.py --all [--keep-brands]` | `apex-self-heal` | 1-command production reset: purges test outputs, test brands, `.cache/`, scratch files, and `__pycache__/` |
