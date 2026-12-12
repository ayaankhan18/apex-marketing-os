---
name: apex-research
description: Empirical market intelligence & competitor research engine for Apex Marketing OS. Mines authentic customer reviews (Amazon, Reddit, Trustpilot, G2) for real pain points and verbatim quotes. Reverse-engineers competitor offers, pricing, ad libraries, and vulnerabilities. Discovers URLs via search and launches the native live visual browser subagent (TypeName: browser). Maps Schwartz awareness stages and synthesizes creative Angle Banks with zero hallucination. Use when mining customer reviews, tearing down competitor sites or ad libraries, mapping awareness stages, or building empirical angle banks.
metadata:
  tier: domain-skill
  canonical_dir: skills/apex-research/
---

# Apex Forensic Research Operating System (`apex-research`)

`apex-research` is the empirical truth engine of Apex Marketing OS. It exists to ground all marketing strategy, copywriting, and ad creative in verified market reality before any campaign is drafted.

It operates with a **strict zero-hallucination standard**: every customer quote must be verbatim with a cited source, and every competitive claim must be documented. If data is missing, it explicitly states *"Not observed in reference set"* rather than fabricating numbers.

Finished deliverables are saved directly to:
- **Project Outputs:** `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/research/`
- **Permanent Reference Shelf:** `~/Downloads/Apex User/reference/<brand_slug>/research/`

---

## 1. Operating Workflows (Short & Clear)

1. **[customer-reviews.md](workflows/customer-reviews.md):**
   - Mines 1★ to 5★ reviews from CSV, JSON, or text dumps.
   - Extracts real customer pain points, verbatim emotional quotes, and buying dealbreakers.
2. **[competitor-research.md](workflows/competitor-research.md):**
   - Reverse-engineers competitor offers, pricing tiers, ad angles, and vulnerability vectors.
3. **[customer-awareness.md](workflows/customer-awareness.md):**
   - Maps quotes and insights into Eugene Schwartz's 5 Stages of Awareness (Unaware $\rightarrow$ Most Aware).
4. **[ad-angles.md](workflows/ad-angles.md):**
   - Synthesizes 10 creative marketing angle concepts directly feeding `apex-social`, `apex-email`, `apex-blog`, and `apex-ads`.
5. **Output Templates:** [dossier.md](templates/dossier.md) (full forensic research dossier) · [angles.md](templates/angles.md) (10-archetype VoC angle bank).

---

## 2. Live Web Discovery & Visual Browser Protocol

When researching live competitor websites or review pages:
1. **Direct URL Provided:** If the user supplies a URL, inspect it directly.
2. **No URL Provided (Search First):** Run native `search_web` to discover authentic competitor URLs or review threads.
3. **Live Webview Browser Subagent Launch:**
   - Call native tool: `invoke_subagent(TypeName="browser", Model="flash", Role="Live Competitor Web Inspector", Prompt=<formatted_brief>)`.
   - The Antigravity host opens a live Chromium webview, navigates the page, evaluates DOM elements, captures real-time screenshots (`browser_evidence/.../final_step_N.png`), and extracts verbatim text and pricing data.
4. **Graceful Fallback:** If the external origin is blocked or unreachable, fall back smoothly to the safe Python HTTP client (`run_research.py`) with zero crashes.

---

## 3. Integration with Apex Skills & Auto-Wired Pre-Save Gates

- **Hard Brand-First & Product Catalog Gate:** Before running brand-specific research, check `python scripts/manage_brand.py --status`. If `active_brand` is `null`, route to `skills/apex-brand` to set up the brand container first. Check `~/Downloads/Apex User/reference/<brand_slug>/products/products.json` to ground research in the brand's actual SKUs (strictly isolated per brand).
- **Auto-Wired `apex-simulation` Pre-Save Gate:** Before saving the 10-Archetype Angle Bank (`workflows/ad-angles.md`) or research dossier, automatically run candidate angles through `skills/apex-simulation/` (`skeptical-buyer` 3-Second Scroll Test + `psychologist` + `media-buyer`) to redline weak hooks, rank the top 3 highest-converting angles, and verify zero cross-brand data contamination.
- **Calls `apex-interact`:** Communicates input/output needs and respects the evidence hierarchy.
- **Calls `apex-prompts`:** Requests specialized, 6-pillar prompt synthesis when building complex extraction prompts.
- **Sinks to `claims_ledger.json` & Reference Winners:** Proposes verified numerical statistics into `brands/<brand_slug>/claims_ledger.json` and promotes winning research angles via `python scripts/manage_memory.py promote-winner --brand <brand_slug> --channel strategy ...`.

---

## When to Activate

- Mining 1-star to 5-star customer reviews, scraping live competitor websites via the `browser` subagent, mapping Schwartz awareness stages, or building a 10-archetype angle bank.

## Anti-Patterns

- Never fabricate customer quotes or competitor pricing; explicitly mark unobserved data.
- Never claim the `browser` subagent is disabled when live URL inspection is requested.
