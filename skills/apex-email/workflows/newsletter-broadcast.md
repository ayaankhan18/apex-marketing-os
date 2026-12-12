# Workflow: Recurring Newsletters & Founder Broadcasts

Step-by-step SOP for high-retention weekly/bi-weekly newsletters, editorial teardowns, and founder dispatches that earn replies and steady pipeline without burning out list engagement.

## Step 1: Ground Voice & Topic Angle

1. Read `brands/<brand_slug>/brand.md`, `brands/<brand_slug>/channels/brand-email.md`, `~/Downloads/Apex User/reference/<brand_slug>/emails/top-email-winners.md`, and `brands/<brand_slug>/memory/feedback_log.jsonl`.
2. If repurposing a blog pillar or social winner, read the source file first so the newsletter delivers a standalone insight rather than a lazy "click here to read our blog" blurb.

## Step 2: Choose the Issue Format

Select the single best format for the topic (do not mix all four in one issue):
- **Deep Teardown (Practitioner Authority):** 1 specific industry mistake or case study -> 3 concrete steps -> soft P.S. CTA.
- **Story -> Lesson -> Offer (Founder Dispatch):** 1 real operational moment -> the universal principle -> bridge to relevant product/service.
- **Contrarian Point of View:** Challenge a widely accepted category myth -> back with verified data/logic -> invite reader reply.
- **Curated Operator Digest:** 1 main 200-word essay + 3 annotated links/tactics + 1 spotlight CTA.

## Step 3: Draft for Mobile Readability & Reply Signals

1. Structure using `../templates/email-spec.md` and `../frameworks/copy-frameworks.md`.
2. **Formatting Rules:**
   - Open with a sharp 1–2 line hook (never *"Hope you're having a great week!"* or *"Happy Tuesday!"*).
   - Keep body length tight (`350–750` words for editorial issues; `150–300` words for conversion broadcasts).
   - Use generous whitespace, bold scannable subheads, and **one primary CTA** (plus an optional low-friction reply prompt to boost inbox placement signals).
3. Check `../tools/mcp-requirements.md` for connected newsletter ESPs (Beehiiv, Kit, HubSpot, Gmail) or Canva header assets.

## Step 4: Simulation, Deliverability & Validation

1. Run `../compliance/deliverability-checklist.md` and the internal `apex-simulation` pass (`skeptical-buyer` + `psychologist` + `compliance`).
2. Save to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/emails/<newsletter-slug>.md`.
3. Validate with `python scripts/validate_draft.py --file <path> --platform email_body` (`Exit Code 0`).
