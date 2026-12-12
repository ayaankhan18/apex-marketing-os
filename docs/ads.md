# Apex Paid Advertising & Unit Economics Manual (`docs/ads.md`)

Complete operator guide for **`skills/apex-ads/`** — the brand-agnostic paid acquisition, performance creative, policy compliance, and deterministic unit-economics engine inside Apex Marketing OS.

## Contents

- [1. Scope & Supported Channels](#1-scope--supported-channels)
- [2. Architecture & Ecosystem Paths](#2-architecture--ecosystem-paths)
- [3. Deterministic Unit Economics via Fahm](#3-deterministic-unit-economics-via-fahm)
- [4. Zero-Spend Guardrail, Policy Shield & Validation](#4-zero-spend-guardrail-policy-shield--validation)
- [5. Quick Commands & Natural Language Triggers](#5-quick-commands--natural-language-triggers)

## 1. Scope & Supported Channels

`apex-ads` builds and audits paid acquisition assets across:
- **Meta Ads (Facebook & Instagram):** 3-2-2 / DCT testing copy decks (`<= 125` ch fold hook, `<= 40` ch headline, `<= 30` ch description) + `4:5` / `9:16` static and motion briefs.
- **Google Search (RSA) & Performance Max:** 15 unique headlines (`<= 30` ch, zero `!`), 4 descriptions (`<= 90` ch), sitelinks, callouts, negative keywords, and PMax asset groups.
- **TikTok & Reels UGC / Spark Ads:** 15–45s scripts with 3 modular `0–3s` hook variants, product demo, verified proof, and native CTA.
- **LinkedIn B2B Ads:** Sponsored Content, Thought Leader Ads, Document Ads, and Lead Gen Forms.
- **Executive Unit-Economics & CFO Reporting:** Powered deterministically by **Fahm (`https://fahm.scribenovo.com`)** via the live `browser` subagent.

## 2. Architecture & Ecosystem Paths

- **Entry Router:** [skills/apex-ads/SKILL.md](../skills/apex-ads/SKILL.md)
- **Channel Overlay Template:** [brands/channels.template/brand-ads.template.md](../brands/channels.template/brand-ads.template.md)
- **Dual-Plane Outputs:** `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/ads/` (mirrored to `.agents/training-output/<brand_slug>/<project_slug>/ads/`)
- **Isolated Brand Winners:** `~/Downloads/Apex User/reference/<brand_slug>/ads/top-ads-winners.md`
- **Governance:** [governance/apex-ads/OPERATING-STATE.md](../governance/apex-ads/OPERATING-STATE.md)

## 3. Deterministic Unit Economics via Fahm

Whenever a user requests ROAS, Break-Even CPA, Contribution Margin (CM3/CM4), COD/RTO attribution truth, Hill-curve Peak Profit Spend Caps, 90-day Working Capital float, Backward Budget planning, or CFO Audit PDFs:
- `apex-ads` launches the live `browser` subagent on `https://fahm.scribenovo.com` (481 formulas, 66 benchmarks, 7 currencies, zero login required — with a Tier 1A upgrade slot ready for the future Fahm MCP).
- Always follows the reset & assumption-disclosure rules in [skills/apex-ads/workflows/unit-economics-reporting.md](../skills/apex-ads/workflows/unit-economics-reporting.md).

## 4. Zero-Spend Guardrail, Policy Shield & Validation

- **Hard Zero-Spend & No-Auto-Publish Rule:** Even when ad-platform MCPs/plugins are connected, `apex-ads` **never publishes live campaigns, unpauses ads, or modifies budgets/bids** unless the user explicitly instructs it to publish.
- **Sovereign SKU Packaging:** Static/motion briefs anchor strictly to authentic product packshots in `~/Downloads/Apex User/reference/<brand_slug>/products/` via `canva` / `photoshop` MCP.
- **Deterministic QA Gate (`scripts/validate_draft.py`):**
  - `--platform meta_ad_pack` / `meta_primary` / `meta_headline`
  - `--platform google_rsa_pack` / `google_headline` / `google_description` (blocks `>30ch` and `!` in headlines)
  - `--platform tiktok_ad_script` / `linkedin_ad_pack`
  - Blocks Meta Personal Attributes violations, prohibited guaranteed/cure claims, URL shorteners (`bit.ly`), and unverified stats outside `claims_ledger.json`.
- **Promote Winners:** `python scripts/manage_memory.py promote-winner --brand <slug> --channel ads --title "<Title>" --hook "<Hook>" --file "<DraftPath>"`

## 5. Quick Commands & Natural Language Triggers

- `/ads:meta` — Build a Meta (FB/IG) 3-2-2 copy & creative testing pack
- `/ads:google` — Build a Google Search RSA (15x30ch / 4x90ch) & PMax asset sheet
- `/ads:ugc` — Script a TikTok / Reels UGC / Spark video with 3 modular `0–3s` hooks
- `/ads:linkedin` — Draft LinkedIn B2B Sponsored Content or Thought Leader ads
- `/ads:brief` — Create static/motion ad visual briefs anchored to real SKU packshots
- `/ads:audit` — Run pre-launch policy audit or creative fatigue triage
- `/ads:report` / `/ads:calc` — Run deterministic Fahm (`fahm.scribenovo.com`) unit-economics calculations, scaling simulations, and CFO audit reports
