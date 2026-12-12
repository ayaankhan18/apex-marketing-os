---
name: apex-ads
description: >-
  Universal paid advertising, performance creative, and unit-economics operating system for Apex Marketing OS —
  architects, drafts, audits, and models Meta (Facebook/Instagram) campaigns, Google Search RSAs & Performance Max
  asset groups, TikTok UGC/Spark ad scripts, LinkedIn B2B Sponsored Content & Thought Leader ads, static/motion
  creative briefs anchored to authentic product packshots, policy compliance audits, and deterministic ROAS/CAC/CM3
  unit-economics reports via Fahm (fahm.scribenovo.com). Use when the user asks to "write Meta ads," "create Google
  RSA or PMax assets," "script a TikTok UGC ad," "write LinkedIn B2B ads," "audit ad compliance or fatigue," or
  "calculate ROAS, break-even CPA, or scaling caps."
metadata:
  tier: domain-skill
  canonical_dir: skills/apex-ads/
---

# Apex Paid Advertising & Performance Creative Operating System (`apex-ads`)

A universal, brand-agnostic paid acquisition engine engineered for real profit (Contribution Margin, Break-Even ROAS, and verified claims — never vanity impressions or hallucinated packaging).

Brand compliance and unit-economics inputs live in `brands/<brand_slug>/brand.md` and `brands/<brand_slug>/channels/brand-ads.md`; harvested ad winners and Ad Library teardowns live in `~/Downloads/Apex User/reference/<brand_slug>/ads/top-ads-winners.md`; creator swipe exemplars live in `.agents/training-references/ads/`; finished deliverables save to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/ads/` (mirrored to `.agents/training-output/<brand_slug>/<project_slug>/ads/`); and governance logs live in `governance/apex-ads/`.

## Contents

- [Standing Rule 0: Upstream Strategy & Angle Bank Inheritance](#standing-rule-0-upstream-strategy--angle-bank-inheritance)
- [Autonomous Natural Language Intent Triggers](#autonomous-natural-language-intent-triggers)
- [Module Routing & Direct Links](#module-routing--direct-links)
- [Always True, Regardless of Workflow](#always-true-regardless-of-workflow)
- [When to Activate](#when-to-activate)
- [Anti-Patterns](#anti-patterns)

## Standing Rule 0: Upstream Strategy & Angle Bank Inheritance

Before writing ad copy or creative briefs from scratch, check:
1. `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/strategy/handoff-briefs/handoff-ads.md` (or `.agents/training-output/<brand_slug>/<project_slug>/strategy/handoff-briefs/handoff-ads.md`) for approved channel mix, 70/20/10 budget split, and offer positioning.
2. `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/research/` (or `skills/apex-research/workflows/ad-angles.md`) for verbatim customer review quotes and the 10-Archetype Angle Bank.

## Autonomous Natural Language Intent Triggers

Do not wait for `/ads:*` commands — route natural language intents immediately:
- *"Write Meta / Facebook / Instagram ads or testing variants"* -> [workflows/meta-campaign.md](workflows/meta-campaign.md)
- *"Build Google Search RSA headlines/descriptions or Performance Max assets"* -> [workflows/google-search-pmax.md](workflows/google-search-pmax.md)
- *"Script TikTok UGC or Spark ads / Reels paid hooks"* -> [workflows/tiktok-ugc-scripts.md](workflows/tiktok-ugc-scripts.md)
- *"Write LinkedIn B2B Sponsored Content or Thought Leader ads"* -> [workflows/linkedin-b2b-ads.md](workflows/linkedin-b2b-ads.md)
- *"Create static ad banners or visual creative briefs"* -> [workflows/creative-brief-pack.md](workflows/creative-brief-pack.md)
- *"Audit ad copy for Meta/Google policy or diagnose creative fatigue"* -> [workflows/ad-compliance-audit.md](workflows/ad-compliance-audit.md)
- *"Calculate ROAS, break-even CPA, CM3 profit, scaling cap, or build an executive ad report"* -> [workflows/unit-economics-reporting.md](workflows/unit-economics-reporting.md)

## Module Routing & Direct Links

| User Goal / Request | Primary Module |
|---|---|
| Meta (FB/IG) Feed, Stories & Reels copy decks + 3-2-2 testing | [workflows/meta-campaign.md](workflows/meta-campaign.md) |
| Google Search RSAs (15x30ch / 4x90ch) & PMax asset groups | [workflows/google-search-pmax.md](workflows/google-search-pmax.md) |
| TikTok / Reels UGC & Spark Ad video scripts (0–3s hook variants) | [workflows/tiktok-ugc-scripts.md](workflows/tiktok-ugc-scripts.md) |
| LinkedIn B2B Sponsored Content, Thought Leader & Lead Gen ads | [workflows/linkedin-b2b-ads.md](workflows/linkedin-b2b-ads.md) |
| Static & motion ad visual briefs anchored to real SKU packshots | [workflows/creative-brief-pack.md](workflows/creative-brief-pack.md) |
| Ad policy compliance audit & creative fatigue triage | [workflows/ad-compliance-audit.md](workflows/ad-compliance-audit.md) |
| Fahm (`fahm.scribenovo.com`) unit economics, simulations & CFO audit reports | [workflows/unit-economics-reporting.md](workflows/unit-economics-reporting.md) |

### Frameworks, Templates, Platform Specs, Policy & Connected Plugins

- **Frameworks:** [hook-and-angle-matrix.md](frameworks/hook-and-angle-matrix.md) · [testing-and-unit-economics.md](frameworks/testing-and-unit-economics.md)
- **Templates:** [ad-copy-deck.md](templates/ad-copy-deck.md) · [google-rsa-pmax-sheet.md](templates/google-rsa-pmax-sheet.md) · [ugc-video-brief.md](templates/ugc-video-brief.md) · [fahm-metrics-strategy-matrix.md](templates/fahm-metrics-strategy-matrix.md)
- **Platform Specs:** [social-ads-specs.md](platforms/social-ads-specs.md) · [search-and-pmax-specs.md](platforms/search-and-pmax-specs.md)
- **Policy Shield:** [ad-policy-checklist.md](compliance/ad-policy-checklist.md) (Meta Personal Attributes, Special Ad Categories, Google Editorial, FTC/ASCI/FDA)
- **MCP, Browser & Plugin Ladder:** [mcp-requirements.md](tools/mcp-requirements.md) (Fahm live browser engine, Ad Library inspector, connected Ad/Analytics plugins, Canva/Photoshop, Readme Studio)

## Always True, Regardless of Workflow

1. **Hard Brand-First Gate:** Run `python scripts/manage_brand.py --status`. If `active_brand` is `null` or `brands/<brand_slug>/brand.md` is unpopulated, **STOP** and route to `skills/apex-brand/workflows/onboarding-flow.md` first.
2. **First-Time Ad Library & Overlay Harvest Gate (`Setup Once, Use Forever`):**
   - Check `~/Downloads/Apex User/reference/<brand_slug>/ads/` and `brands/<brand_slug>/channels/brand-ads.md`.
   - If empty or filled with `[placeholders]`, notify the user upfront, inspect live competitor/brand ads in Meta Ad Library / Google Ads Transparency Center via `invoke_subagent(TypeName="browser", Model="flash")`, save winning patterns into `~/Downloads/Apex User/reference/<brand_slug>/ads/top-ads-winners.md`, and populate `brands/<brand_slug>/channels/brand-ads.md`.
   - Once populated (`READY`), skip setup on all future runs.
3. **Non-Negotiable Zero-Spend & No-Auto-Publish Rule:** Even when a Meta Ads, Google Ads, TikTok Ads, or LinkedIn Ads MCP/plugin is connected, **NEVER publish live campaigns, activate paused ads, modify bids/budgets, or spend money unless the user explicitly commands you to publish**. Default to read-only audits, paused draft staging, or local Markdown/CSV specs.
4. **Deterministic Math via Fahm (`fahm.scribenovo.com`):** Never guess or hand-wave multi-layer ad math (CM3/CM4, Break-Even ROAS, COD RTO leakage, Hill-curve Peak Profit Spend Cap, 90-day Working Capital float, Backward Budget Solver). Route quantitative modeling and executive reporting through [workflows/unit-economics-reporting.md](workflows/unit-economics-reporting.md) using the live `browser` subagent (or Fahm MCP once connected).
5. **Sovereign Physical SKU Packaging Rule:** Never prompt pure text-to-image tools to hallucinate branded physical product bottles or packaging. Stage real packshots from `~/Downloads/Apex User/reference/<brand_slug>/products/` and composite via `canva` / `photoshop` MCP (or output a visual brief).
6. **Auto-Wired `apex-simulation` Pre-Save Gate:** Run every ad pack or script through `skills/apex-simulation/` (`media-buyer` + `skeptical-buyer` 3-Second Thumb-Stop + `compliance`) and confirm 100% multi-brand isolation before saving.
7. **Mandatory Deterministic QA Gate:** Validate every ad deliverable via `python scripts/validate_draft.py --file <path> --platform <meta_ad_pack|google_rsa_pack|tiktok_ad_script|linkedin_ad_pack|meta_primary|meta_headline|google_headline|google_description>` and confirm `Exit Code 0`.
8. **Dual-Plane Persistence & Winner Promotion:**
   - Save deliverables to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/ads/` (mirror to `.agents/training-output/<brand_slug>/<project_slug>/ads/`).
   - Promote winning ads via `python scripts/manage_memory.py promote-winner --brand <brand_slug> --channel ads --title "<Title>" --hook "<Winning Hook>" --file "<DraftPath>"`.
9. **Skill Governance:** All changes and policy updates are logged in `governance/apex-ads/`.

## When to Activate

- Drafting Meta/IG ads, Google Search RSAs or PMax asset groups, TikTok UGC/Spark scripts, LinkedIn B2B ads, static/motion ad briefs, ad policy/fatigue audits, or deterministic paid-media unit-economics and executive CFO reports.

## Anti-Patterns

- Never publish live paid campaigns, alter budgets/bids, or spend ad dollars without explicit user command.
- Never violate Meta Personal Attributes (*"Are you overweight?"*, *"Struggling with debt?"*), insert `!` into Google RSA headlines, use URL shorteners (`bit.ly`), or invent unverified ROI claims outside `brands/<brand_slug>/claims_ledger.json`.
- Never hallucinate branded physical product packaging in AI image prompts.
