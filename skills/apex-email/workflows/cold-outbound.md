# Workflow: B2B Cold Outbound Email Sequences

Step-by-step SOP for high-reply, deliverability-safe B2B cold outbound sequences engineered for real decision-makers (zero spam words, zero hype, plain-text only).

## Step 1: Verify ICP, Trigger & Proof

1. Load `brands/<brand_slug>/brand.md`, `brands/<brand_slug>/channels/brand-email.md`, and `brands/<brand_slug>/claims_ledger.json`.
2. Confirm the **Outbound Variables** before writing:
   - Exact Target Persona & Trigger Signal (hiring, tech stack, funding, site/funnel gap, product launch)
   - Specific Problem Solved & 1 Verified Proof Metric (strictly from `claims_ledger.json`)
   - Low-Friction CTA (interest check, 2-minute teardown, or Loom video — **never** a calendar link in Email 1)

## Step 2: Enforced Cold Outbound Rules

1. **Length Cap:** `50–110` words max per email (`<= 900` chars). Cold prospects scan on phones in under 5 seconds.
2. **Plain Text Only:** Zero images, zero HTML buttons, zero heavy formatting, zero link tracking on Touch 1, zero attachments.
3. **Subject Lines:** `2–4` words, lowercase/sentence-case, internal-memo feel (e.g., `checkout speed`, `quick question on {{company}}`). **Strictly ban fake `"Re:"` / `"Fwd:"` prefixes.**
4. **4-Line Anatomy (Touch 1):**
   - **Line 1 (Relevance Trigger):** Concrete observation about `{{company}}` or `{{role}}` (no fake flattery).
   - **Line 2 (Problem Cost):** Specific bottleneck tied to that trigger.
   - **Line 3 (Micro-Proof):** 1 verified outcome for a peer company (strictly grounded in `claims_ledger.json`).
   - **Line 4 (Soft Interest CTA):** Easy yes/no reply question (e.g., *"Worth sending a 2-minute teardown?"*).

## Step 3: Build the 3–4 Touch Sequence

Map with `../templates/sequence-map.md` (stop sequence immediately on any reply):
- **Touch 1 (Day 1 — Observation + Micro-Proof + Soft CTA):** Main value hypothesis.
- **Touch 2 (Day 4 — Same Thread / Value Drop):** 1 concrete insight, benchmark, or short case angle (no *"just bumping this to the top of your inbox"*).
- **Touch 3 (Day 9 — Alternative Angle / Risk Reversal):** Reframe around a secondary pain point or cost of inaction.
- **Touch 4 (Day 15 — Clean Breakup):** 2–3 lines, polite permission to close the loop, zero guilt-tripping.

## Step 4: Connected Plugins, Compliance & Validation

1. Check `../tools/mcp-requirements.md` for connected cold-outbound/inbox plugins (Gmail drafts, Smartlead, Instantly, HubSpot). **Never send automatically** — stage as reviewable drafts or CSV/Markdown import specs.
2. Run `../compliance/deliverability-checklist.md` (opt-out line, zero spam words, real sender identity, B2B legitimate-interest/CAN-SPAM rules) and internal `apex-simulation` (`skeptical-buyer` + `compliance`).
3. Save to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/emails/<outbound-slug>.md` and validate via `python scripts/validate_draft.py --file <path> --platform cold_sequence` (or `cold_email` for a single touch) (`Exit Code 0`).
