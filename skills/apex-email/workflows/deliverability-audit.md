# Workflow: Email Deliverability, Copy & Performance Audit

Step-by-step SOP for diagnosing low open/click/reply rates, fixing spam-folder placement, and auditing an existing email draft or live flow before send.

## Step 1: Gather Evidence (Zero Guesswork)

1. Inspect the provided email draft(s), ESP metrics export, or Gmail/ESP data (check `../tools/mcp-requirements.md` for connected plugins).
2. Read `brands/<brand_slug>/channels/brand-email.md` and `brands/<brand_slug>/claims_ledger.json`.
3. Never invent benchmark lifts or assume DNS records are configured — explicitly flag unverified items as *"Requires ESP/DNS verification"*.

## Step 2: Run the 4-Pillar Diagnostic Scorecard

Score each pillar (`PASS` / `WARNING` / `FAIL`) and cite exact evidence:

1. **Technical Authentication & Sender Hygiene:**
   - SPF, DKIM, and DMARC (`p=none` minimum, `p=quarantine`/`reject` preferred) on custom sending domain
   - RFC 8058 one-click unsubscribe header + visible unsubscribe link (mandatory for Gmail/Yahoo bulk senders)
   - Spam complaint rate target `< 0.1%` (hard ceiling `< 0.3%`), bounce rate `< 2%`
   - Unengaged sunset policy (`90–120` days zero clicks/replies suppressed)
2. **Copy & Spam-Filter Hygiene:**
   - Subject length `<= 60` chars, preview `<= 90` chars, zero ALL-CAPS hype, zero `!!!` / `$$$`, zero deceptive `Re:`/`Fwd:`
   - Image-to-text balance (never image-only emails), clean link count (`1–3` links max for conversion emails), zero URL shorteners (`bit.ly` triggers spam filters)
3. **Conversion & Psychological Friction:**
   - Opening line passes 2-second inbox scan (no throat-clearing)
   - Mobile readability (1–2 sentence paragraphs, scannable bold anchors)
   - Single unmistakable CTA aligned with the email's promise
4. **Claims & Legal Compliance:**
   - Every stat verified in `brands/<brand_slug>/claims_ledger.json`
   - CAN-SPAM physical address + clear opt-out; GDPR lawful basis for EU recipients

## Step 3: Deliver Actionable Redline & Re-Validate

1. Output a prioritized fix table (**P0 Deliverability Blockers -> P1 Conversion Leaks -> P2 Polish**) plus a clean rewritten version of the weakest email.
2. Run `python scripts/validate_draft.py --file <path> --platform email_body` (`Exit Code 0`) on any rewritten copy.
3. Save the audit report to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/emails/<audit-slug>.md`.
