# Workflow: Google Search (RSA) & Performance Max Asset Groups

Step-by-step SOP for high-Quality-Score Google Search Responsive Search Ads (RSAs) and Performance Max (PMax) asset groups with strict character and editorial compliance.

## Step 1: Intent Tiering & Brand Grounding

1. Load `brands/<brand_slug>/brand.md`, `brands/<brand_slug>/channels/brand-ads.md`, and `brands/<brand_slug>/claims_ledger.json`.
2. Segment keywords/asset groups cleanly by buyer intent (never dump unrelated keywords into one generic ad group):
   - **High-Intent Commercial / Category:** Exact/Phrase match terms showing immediate purchase or vendor evaluation intent.
   - **Problem / Solution-Aware:** Queries describing the exact bottleneck the product solves.
   - **Competitor Alternative / Comparison:** Only when brand policy allows competitive bidding (never use competitor trademarks inside ad copy headlines/descriptions).
   - **Brand Defense:** Brand name + product/pricing/reviews queries.

## Step 2: Build Character-Bounded RSA & PMax Assets

Format strictly using `../templates/google-rsa-pmax-sheet.md` and `../platforms/search-and-pmax-specs.md`:
- **15 Unique RSA Headlines (`<= 30` characters EACH, ZERO `!` exclamation marks):**
  - 4 Keyword / Intent-Match Headlines
  - 4 Benefit / Transformation Headlines
  - 4 Proof / Trust / Differentiation Headlines (grounded in `claims_ledger.json`)
  - 3 Offer / Friction-Free CTA Headlines
- **4 Unique RSA Descriptions (`<= 90` characters EACH):** Complete sentences pairing mechanism + proof + CTA.
- **PMax Additions (if requested):** Up to 5 Long Headlines (`<= 90` chars), Business Name (`<= 25` chars), Visual Aspect Ratios (`1.91:1`, `1:1`, `4:5`, `9:16` video), and Audience Signals.
- **Extensions & Negatives:** 4 Sitelinks (`<= 25` ch title + 2x `<= 35` ch descriptions), 4 Callouts (`<= 25` ch), Structured Snippets, and Starter Negative Keyword Exclusions (e.g., `free`, `jobs`, `salary`, `pdf`, `login`, `diy` where irrelevant).

## Step 3: Policy Check, Simulation & Validation

1. Verify `../compliance/ad-policy-checklist.md` (zero `!` in headlines, zero ALL-CAPS hype, zero gimmicky spacing/symbols, zero unverified claims, zero URL shorteners).
2. Run internal `apex-simulation` (`media-buyer` + `skeptical-buyer` + `compliance`).
3. Save to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/ads/<campaign-slug>-google-rsa.md` (include optional CSV table if requested for Google Ads Editor import).
4. Validate via `python scripts/validate_draft.py --file <path> --platform google_rsa_pack` and confirm `Exit Code 0`.
