# Workflow: Product Launch & Promotional Sequences

Step-by-step SOP for time-bound product launches, waitlist drops, cohort openings, and seasonal promotions without resorting to spammy fake urgency.

## Step 1: Anchor the Offer & Guardrails

1. Load `brands/<brand_slug>/brand.md`, `brands/<brand_slug>/channels/brand-email.md`, and `brands/<brand_slug>/claims_ledger.json`.
2. Confirm 4 launch inputs (if not already provided): Launch Offer & Real Deadline, Waitlist/Early-Access Perk, Top 3 Buyer Objections, and Approved Proof/Case Studies.
3. Verify any discount, bonus, or guarantee explicitly matches `brand.md` — never invent fake countdowns or unapproved coupons.

## Step 2: Build the 6-Email Launch Arc

Map the sequence with `../templates/sequence-map.md` (exiting subscribers automatically as soon as they purchase):

1. **Email 1 — Tease & Problem Tension (T-3 days):** Name the exact frustration the market accepts as normal; hint at what is coming; invite replies or waitlist clicks.
2. **Email 2 — Official Reveal & Mechanism (Launch Day AM):** Introduce the product/offer clearly, explain *how* it solves the root problem, link directly to the primary offer page.
3. **Email 3 — Proof & Transformation Story (Day +1):** Spotlight a verified customer outcome or concrete walkthrough grounded in `claims_ledger.json`.
4. **Email 4 — Objection Teardown & FAQ (Day +2):** Directly address the #1–#3 reasons skeptical buyers hesitate (price, switching effort, timing, fit).
5. **Email 5 — Logic & Comparison / Future Pacing (Day +3):** Contrast "staying with the old way" vs. adopting the new solution; reiterate guarantee/risk reversal.
6. **Email 6 — Final Call / Cart Close (Final Day, 6–12h left):** Short, direct, zero fluff. Restate what expires at the real deadline, single link, clean P.S. summary.

## Step 3: Draft, Stress-Test & Validate

1. Apply `../frameworks/copy-frameworks.md` and `../templates/email-spec.md` (with 3 Subject A/B/C variants + Preview Text per email).
2. Check `../tools/mcp-requirements.md` for connected ESP/Gmail/Canva plugins (e.g., staging drafts or generating branded launch header visuals using authentic product packshots from `~/Downloads/Apex User/reference/<brand_slug>/products/`).
3. Run `../compliance/deliverability-checklist.md` + internal `apex-simulation` (`skeptical-buyer` + `psychologist` + `compliance`).
4. Save to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/emails/<launch-slug>.md` and validate via `python scripts/validate_draft.py --file <path> --platform email_sequence`.
