# Workflow: Meta (Facebook & Instagram) Paid Campaigns

Step-by-step SOP for high-ROAS Meta Feed, Stories, and Reels copy decks engineered for 3-2-2 / Dynamic Creative Testing (DCT) and Advantage+ Shopping / Leads.

## Step 1: Context, Offer & Claims Check

1. Run `python scripts/manage_brand.py --status` and load `brands/<brand_slug>/brand.md`, `brands/<brand_slug>/channels/brand-ads.md`, `brands/<brand_slug>/claims_ledger.json`, and `~/Downloads/Apex User/reference/<brand_slug>/ads/top-ads-winners.md`.
2. Check for `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/strategy/handoff-briefs/handoff-ads.md` and `apex-research` Angle Banks.
3. Confirm missing variables concisely if absent: Objective (Purchases / Leads / App), Funnel Stage (Prospecting TOF vs. Retargeting MOF/BOF), Core Offer & Guarantee, and Special Ad Category status (Credit, Employment, Housing, Social Issues).

## Step 2: Select Distinct Angles & Testing Matrix

Use `../frameworks/hook-and-angle-matrix.md` and `../frameworks/testing-and-unit-economics.md` to build a clean **3-2-2 Testing Matrix** (never test 3 near-identical copy variations):
- **3 Creative Concepts / Angles:** e.g., Contrarian Myth-Buster, Mechanism Teardown, Verbatim Customer Proof.
- **2 Primary Text Variants per Angle:**
  - *Short Direct:* `<= 125` chars above the "...See more" fold (`<= 250` chars total).
  - *Story / Objection Teardown:* Strong 1-line hook (`<= 125` chars) + scannable proof + single CTA.
- **2 Headlines (`<= 40` chars each)** + **1 Link Description (`<= 30` chars)** + **Exact Meta CTA Button** (`Shop Now`, `Learn More`, `Get Quote`, `Sign Up`, `Book Now`).

## Step 3: Draft to Spec & Visual Pairing

1. Format every ad inside `../templates/ad-copy-deck.md` obeying `../platforms/social-ads-specs.md` safe zones (`4:5` Feed, `9:16` Reels/Stories).
2. Pair every copy variant with a concrete visual concept or route to `creative-brief-pack.md` using authentic SKU packshots (`~/Downloads/Apex User/reference/<brand_slug>/products/`).
3. Check `../tools/mcp-requirements.md` for connected design/review plugins (`canva`, `photoshop`, `readme` live review). Never publish live campaigns without explicit user command.

## Step 4: Policy Check, Simulation & Deterministic Validation

1. Run `../compliance/ad-policy-checklist.md` (zero Personal Attributes violations, zero guaranteed-outcome hype, zero URL shorteners, all numbers in `claims_ledger.json`).
2. Run internal `apex-simulation` (`media-buyer` + `skeptical-buyer` 3-Second Thumb-Stop + `compliance`).
3. Save to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/ads/<campaign-slug>-meta.md`.
4. Validate via `python scripts/validate_draft.py --file <path> --platform meta_ad_pack` and confirm `Exit Code 0`.
