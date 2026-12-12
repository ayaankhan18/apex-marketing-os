# Workflow: LinkedIn B2B Paid Advertising

Step-by-step SOP for high-intent B2B LinkedIn Sponsored Content, Thought Leader Ads, Document/Carousel Ads, and Lead Gen Form campaigns targeting real buying committees.

## Step 1: Align Buying Committee & Offer Friction

1. Load `brands/<brand_slug>/brand.md`, `brands/<brand_slug>/channels/brand-ads.md`, and `brands/<brand_slug>/claims_ledger.json`.
2. Match ad format to buyer intent (never push a cold "Book a 30-Minute Demo" pitch to an unaware CFO):
   - **Cold / Problem-Aware (TOF):** Thought Leader Ads (founder/operator POV), native Document Ads (ungated benchmark teardown), or 30–45s product demo video.
   - **Solution-Aware (MOF):** Benchmark report, ROI calculator walkthrough, or architecture comparison guide via Lead Gen Form or crisp landing page.
   - **Retargeting / High-Intent (BOF):** Customer case study grounded in `claims_ledger.json`, objection crusher, and direct demo/audit CTA.

## Step 2: Draft Character-Bounded LinkedIn Copy Deck

Format using `../templates/ad-copy-deck.md` and `../platforms/social-ads-specs.md`:
- **Introductory Text:** Critical hook inside the first `150` characters (before "...see more" truncation); `<= 600` characters total.
- **Headline:** `<= 70` characters (clear outcome + specific persona signal, zero corporate buzzwords).
- **Lead Gen Form (if used):** `<= 4` fields max (auto-filled Work Email, First Name, Company, Job Title), crisp privacy policy note, and instant thank-you asset delivery.
- **Targeting Guardrail:** Specify exact Job Titles / Seniority / Company Size / Industry exclusions (exclude competitors, students, current customers where appropriate).

## Step 3: Policy Check, Simulation & Validation

1. Verify `../compliance/ad-policy-checklist.md` (zero discriminatory targeting, zero unverified ROI claims, zero AI clichés).
2. Run internal `apex-simulation` (`media-buyer` + `skeptical-buyer` + `compliance`).
3. Save to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/ads/<campaign-slug>-linkedin.md`.
4. Validate via `python scripts/validate_draft.py --file <path> --platform linkedin_ad_pack` and confirm `Exit Code 0`.
