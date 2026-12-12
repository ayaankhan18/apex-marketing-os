---
name: apex-blog
description: Automates the full SEO & AEO/GEO long-form blog pipeline end-to-end for any company or brand — researching search gaps, scoring high-intent topics, writing authoritative posts matched to brand voice, generating image briefs and images via MCPs, and outputting production-ready markdown with JSON-LD schema markup. Universal and brand-agnostic: plugs into the active brand.md (in brands/<brand_slug>/brand.md or attached by the user). Use when the user asks to "write a blog post," "find a blog topic," "research SEO trends," "create long-form pillar content," or "draft an article".
metadata:
  tier: domain-skill
  canonical_dir: skills/apex-blog/
---

# Apex Blog Operating System

A modular pipeline. Each folder below is self-contained so any single part can be upgraded (new tone, new niche, new image tool, new setting) without touching the others. **Read only what the current request needs — don't load every file for a small task.**

This skill is 100% universal and brand-agnostic. It does not hardcode any company or brand facts. All brand-specific facts (name, website, services, ICP, author profiles, visual identity) live in the active brand container (`../../brands/<brand_slug>/brand.md` and `../../brands/<brand_slug>/channels/brand-blog.md` or user-attached `brand.md`). Client references are read from `~/Downloads/Apex User/reference/` and creator training exemplars from `../../.agents/training-references/blog/`. Finished deliverables save directly to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/blogs/` (with internal test sandbox in `../../.agents/training-output/<brand_slug>/<project_slug>/blogs/`). Governance logs live in `../../governance/apex-blog/`.

## Autonomous Natural Language Intent Triggers (Zero-Command Execution)

Do NOT wait for the user to type `/blog:*` commands. Whenever the user expresses natural language intent, immediately map to the pipeline:

- *"Write an in-depth article / blog post on [topic]"* $\rightarrow$ `writing/engine.md` (Full 2,500+ word post + JSON-LD schema)
- *"Find high-ranking blog topics / search gaps"* $\rightarrow$ `research/trends.md` + `topic-selection/criteria.md`
- *"Repurpose this blog post into social posts or emails"* $\rightarrow$ `repurposing/README.md` (routes to `skills/apex-social` & `skills/apex-email`)
- *"Critique or audit this article draft"* $\rightarrow$ `critique/README.md`

## Standing Rules

0. **Upstream Strategic Contract Inheritance:** Before selecting blog topics or drafting long-form content from scratch, check `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/strategy/handoff-briefs/handoff-blog.md` (or internal `.agents/training-output/<brand_slug>/<project_slug>/strategy/handoff-briefs/handoff-blog.md`). If an approved upstream strategic contract exists:
  - Inherit the primary commercial target query and search intent.
  - Enforce the mandatory editorial sections, technical teardowns, and buyer's checklist prescribed by the strategy dossier.
  - Ground all performance claims and comparison tables in verified benchmarks from the claims ledger.
1. **No Silent Self-Modification:** The AI must never change anything in this skill's own files without asking first.
2. **Centralized Governance:** Log every change, version bump, and architectural decision in `../../governance/apex-blog/` (`CHANGELOG.md`, `DECISION-LOG.md`, `dashboard.md`).

## Read This First, Always (Hard Brand & First-Time Reference Gate)

1. **Hard Brand-First Gate (**`No Brand = Setup First`**):**
  - Check `brands/.active_brand.json` (`python scripts/manage_brand.py --status`).
  - If `active_brand` is `null` or `../../brands/<brand_slug>/brand.md` is missing/unpopulated, **STOP immediately** and route to `skills/apex-brand/workflows/onboarding-flow.md` (and `extract-from-source.md`) to set up `brand.md`, `claims_ledger.json`, and `channels/` first.
  - If an active brand exists, bind silently to `../../brands/<brand_slug>/brand.md`.
2. **First-Time Blog Reference & Search-Demand Harvest Gate (**`Setup Once, Use Forever`**):**
  - Check `~/Downloads/Apex User/reference/<brand_slug>/blogs/` and `../../brands/<brand_slug>/channels/brand-blog.md`.
  - **If** `reference/<brand_slug>/blogs/` **is empty OR** `brands/<brand_slug>/channels/brand-blog.md` **still has unfilled** `[placeholders]` **(First-Time Run):**
    1. Tell the user upfront: *"Before writing your first blog post for* `<Brand Name>`*, I will inspect your live website* `/blog` *and search demand to save your best-performing articles into* `~/Downloads/Apex User/reference/<brand_slug>/blogs/top-blog-winners.md` *and configure* `brands/<brand_slug>/channels/brand-blog.md` *so we only do this once."*
    2. Launch the live `browser` subagent (`invoke_subagent(TypeName="browser", Model="flash")`) on the brand's website `/blog` (and check Google Trends / search demand via `search_web` or open analytics tabs) to identify their **top 3–5 highest-authority / best-performing articles** (or top competitor blog benchmarks if the site has no blog yet).
    3. Save the harvested breakdown into `~/Downloads/Apex User/reference/<brand_slug>/blogs/top-blog-winners.md` and populate `../../brands/<brand_slug>/channels/brand-blog.md`.
  - **If Already Populated (**`READY`**):** Skip setup completely and read `brand.md`, `brands/<brand_slug>/channels/brand-blog.md`, and `~/Downloads/Apex User/reference/<brand_slug>/blogs/top-blog-winners.md` directly.
  - **On-Demand Future Refresh:** If the user ever asks to refresh blog references or update editorial style, route to `skills/apex-brand/workflows/update-brand.md` (Mode C).
3. `dashboard.md` — Located in `../../governance/apex-blog/dashboard.md` for one-glance operational status.

## Core Pipeline (In Order)

1. `research/trends.md` + `research/seasonal-hooks.md` — Find topic candidates and search gaps, plus proactively surface seasonal/trigger hooks (Branch B only).
2. `topic-selection/criteria.md` — Score and prioritize topics.
3. `writing/engine.md` + `writing/tones/` + `writing/settings.md` — Draft the post. Full SEO/AEO structure, voice rules, hyperlink logic, competitor diff checks, AI-detection self-checks, and separate JSON-LD schema markup.
4. `image-prompts/brand-style.md` + `mcp-requirements/README.md` — Runs only after drafting is complete. Writes tool-specific image prompts, generates test images, and validates accessibility.
5. Save outputs directly upfront to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/blogs/<slug>.md`, schemas to `<slug>.schema.json`, and image assets to `assets/`. Update `status-tracker.md`.
6. Provide a single direct link to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/` for one-click user access.

## Supporting Systems

- **References:** Check `~/Downloads/Apex User/reference/` for client documents, and `../../.agents/training-references/blog/` for creator training exemplars before writing style-dependent pieces.
- **Brand Memory (**`../../brands/<brand_slug>/memory/`**):** Check `published_posts.jsonl` to avoid duplicate topics, and `feedback_log.jsonl` to respect standing founder corrections.
- **Critique (**`critique/README.md`**):** Shared critique format when editorial review is triggered.
- **MCP Requirements (**`mcp-requirements/README.md`**):** Research tool chains (web search fallback to Semrush/Perplexity) and image generation chains.
- **Repurposing (**`repurposing/README.md`**):** Deep integration with `skills/apex-social/` to turn published blog posts into LinkedIn posts, X threads, Instagram carousels, and video scripts using 24 proven social skeletons.

## Full Pipeline Flow

1. Read the active brand's `brand.md` and `brands/<brand_slug>/channels/brand-blog.md`.
2. **Determine Writing Branch:**
  - Research report supplied → **Branch A** (skip directly to drafting).
  - Only a topic given → **Branch B** (run research first).
3. **Research:** Read `research/trends.md`, check `research/seasonal-hooks.md`, verify against `../../brands/<brand_slug>/memory/published_posts.jsonl` to avoid repeats.
4. **Topic Scoring:** Apply `topic-selection/criteria.md`.
5. **Drafting & Auto-Wired** `apex-simulation` **Gate:**
  - Check client references in `~/Downloads/Apex User/reference/<brand_slug>/blogs/top-blog-winners.md` and product catalog in `~/Downloads/Apex User/reference/<brand_slug>/products/products.json`, then run `writing/engine.md` with active tone and `writing/settings.md`.
  - **Pre-Save** `apex-simulation` **Check:** Run the opening H1/lead and key claims through the `skeptical-buyer` and `compliance` lens (`skills/apex-simulation/`) to redline weak introductions and confirm 100% multi-brand isolation for `<brand_slug>` (zero cross-brand bleed).
6. **Images:** Run `image-prompts/brand-style.md` and check `mcp-requirements/README.md` (using authentic product packshots from `~/Downloads/Apex User/reference/<brand_slug>/products/`).
7. **Deliverable Persistence:** Save post to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/blogs/` and sync `~/Downloads/Apex User/index.md`.
8. **Brand Learning & Winner Promotion (**`Multi-Brand Isolated`**):**
  - Log published post to `../../brands/<brand_slug>/memory/published_posts.jsonl` and record founder feedback via `python scripts/manage_memory.py add --brand <brand_slug> ...`.
  - When the user promotes an article as a benchmark winner, run `python scripts/manage_memory.py promote-winner --brand <brand_slug> --channel blogs --title "<Title>" --hook "<H1/Angle>" --file "<DraftPath>"`.
9. **Repurposing (Optional):** If requested, run `repurposing/README.md` to trigger `skills/apex-social`.

---

## When to Activate

- User asks to write, outline, research, or audit an SEO/AEO blog post, long-form article, or JSON-LD schema.
- Repurposing long-form articles into social posts via `apex-social`.

## Anti-Patterns

- Never invent statistics, case study metrics, or citations not present in `claims_ledger.json`.
- Never use banned AI clichés (*"In today's fast-paced world"*, *"delve"*, *"game-changer"*, *"supercharge"*).