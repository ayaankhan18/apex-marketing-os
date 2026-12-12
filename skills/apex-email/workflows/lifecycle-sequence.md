# Workflow: Automated Lifecycle Email Sequences

Step-by-step SOP for high-converting automated lifecycle flows (Welcome/Onboarding, Abandoned Cart & Browse Recovery, Post-Purchase/Upsell, and Win-Back/Sunset).

## Step 1: Context & Contract Check

1. Check `python scripts/manage_brand.py --status` and read `brands/<brand_slug>/brand.md`, `brands/<brand_slug>/channels/brand-email.md`, `brands/<brand_slug>/claims_ledger.json`, and `brands/<brand_slug>/memory/feedback_log.jsonl`.
2. Check for an approved `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/strategy/handoff-briefs/handoff-email.md` and `~/Downloads/Apex User/reference/<brand_slug>/emails/top-email-winners.md`.
3. Confirm missing variables with 1–2 crisp questions if not specified: Flow Type, Core Offer/Lead Magnet, Primary ESP (see `../platforms/esp-playbooks.md`), and Target Action.

## Step 2: Map the Flow Architecture First

Before writing email body copy, build a `../templates/sequence-map.md` table defining Trigger, Entry Filter, Exit Condition (e.g., *Placed Order*, *Booked Demo*), Delay, and Single Goal for each touch:

### Standard Flow Blueprints

| Flow Type | Default Touches | Recommended Cadence | Arc & Core Jobs |
|---|---:|---|---|
| **Welcome / Onboarding** | 4–5 | Immediate, +2d, +4d, +7d, +10d | 1) Deliver promised asset + set expectations; 2) Founder story / core enemy; 3) Quick win / product mechanism; 4) Verified social proof / case study; 5) Direct offer + FAQ objection removal |
| **Abandoned Cart / Checkout** | 3 | +1h, +24h, +72h | 1) Helpful reminder + direct checkout link (no discount yet); 2) Top objection teardown + verified proof/guarantee; 3) Final urgency or approved incentive (only if brand policy allows discounts) |
| **Post-Purchase / Activation** | 3 | Immediate, +3d, +14d | 1) Reinforce buyer decision + onboarding quick-start; 2) Value/usage tip to eliminate buyer's remorse; 3) Review/referral request or logical cross-sell |
| **Win-Back / Sunset** | 3 | 60d inactive, +4d, +7d | 1) Low-friction check-in ("What changed?"); 2) Best new value/update + proof; 3) Clean opt-down or sunset confirmation to protect domain reputation |

## Step 3: Draft Each Email to Spec

1. Select the matching persuasion structure from `../frameworks/copy-frameworks.md` and cadence rules from `../frameworks/segmentation-and-timing.md`.
2. Format every email using `../templates/email-spec.md` (3 Subject Line variants A/B/C `<= 60` chars, Preview Text `<= 90` chars, mobile-scannable 1–2 sentence paragraphs, 1 clear CTA, optional P.S. re-hook).
3. Include `../templates/html-minimal.md` only if the user explicitly requests HTML code.
4. Check `../tools/mcp-requirements.md` to see if an ESP/CRM plugin (Klaviyo, HubSpot, Mailchimp, Notion, Gmail) is connected for staging drafts.

## Step 4: Pre-Save Simulation, Compliance & Validation

1. Run `../compliance/deliverability-checklist.md` (CAN-SPAM/GDPR footer, unsubscribe clarity, zero spam words, verified claims).
2. Run the internal `apex-simulation` pre-save pass (`skeptical-buyer` 2-second inbox test + `psychologist` + `compliance`). Silently rewrite any weak subject line or generic opener.
3. Save to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/emails/<flow-slug>.md` (and mirror to `.agents/training-output/<brand_slug>/<project_slug>/emails/`).
4. Validate via `python scripts/validate_draft.py --file <path> --platform email_sequence` (or `email_body` for a single email) and confirm `Exit Code 0`.
