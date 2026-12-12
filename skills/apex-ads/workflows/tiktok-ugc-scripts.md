# Workflow: TikTok UGC, Spark Ads & Reels Video Scripts

Step-by-step SOP for shoot-ready 15–45 second paid vertical video scripts engineered to beat `25%+` 3-second Hook Rate and `15%+` Hold Rate on TikTok, Instagram Reels, and YouTube Shorts.

## Step 1: Ground in Verbatim VoC & Authentic Product Proof

1. Load `brands/<brand_slug>/brand.md`, `brands/<brand_slug>/channels/brand-ads.md`, `brands/<brand_slug>/claims_ledger.json`, and `~/Downloads/Apex User/reference/<brand_slug>/products/products.json`.
2. Pull top friction/desire angles from `apex-research` (`skills/apex-research/workflows/ad-angles.md`) or `~/Downloads/Apex User/reference/<brand_slug>/ads/top-ads-winners.md`.

## Step 2: Engineer Modular Hook-Body-CTA Scripts

Every UGC video script MUST be structured using `../templates/ugc-video-brief.md` and `../platforms/social-ads-specs.md`:
1. **3 Modular `0–3s` Hook Variants (Shoot 3 Opens for 1 Body = 3x Creative Tests):**
   - *Hook A (Visual Pattern Interrupt + Bold Claim/Question)*
   - *Hook B (Relatable Frustration / Problem Callout — zero Personal Attributes violation)*
   - *Hook C (Contrarian / "Stop Doing X" Open)*
2. **Problem Agitation (`3–8s`):** Show the friction visually (never a sterile studio monologue).
3. **Mechanism & Live Product Demo (`8–20s`):** Show the real physical product or live UI workflow in action (`<= 2–3s` cuts, clear on-screen captions inside `9:16` safe zone).
4. **Verified Proof / Objection Flip (`20–30s`):** Cite 1 real customer outcome or verified metric from `claims_ledger.json`.
5. **Direct Native CTA (`30–35s`):** Clear next step matching the offer + risk reversal/guarantee.

## Step 3: Policy Check, Simulation & Validation

1. Check `../compliance/ad-policy-checklist.md` (FTC/ASCI disclosure for paid creator/Spark partnerships, zero deceptive before/after claims, zero unverified metrics).
2. Run internal `apex-simulation` (`skeptical-buyer` 3-Second Thumb-Stop + `media-buyer` + `compliance`).
3. Save to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/ads/<campaign-slug>-ugc.md`.
4. Validate via `python scripts/validate_draft.py --file <path> --platform tiktok_ad_script` and confirm `Exit Code 0`.
