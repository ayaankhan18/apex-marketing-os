# Workflow: Expert Deliberation Council (`deliberation.md`)

This workflow simulates a multi-persona round-table review where senior marketing and compliance minds evaluate a campaign concept, strategy, or copy deck.

---

## 1. Execution Steps

1. **Intake & Scope:**
   - Ingest the target deliverable (ad copy, strategy deck, blog post, or landing page).
   - Identify the active brand context from `brand.md` and `claims_ledger.json`.

2. **Persona Round-Robin Evaluation:**
   - Run in-character assessments across the 4 core council seats:
     - **Seat 1:** Chief Marketing Officer (`cmo.md`) $\rightarrow$ Brand positioning & differentiation.
     - **Seat 2:** Media Buyer (`media-buyer.md`) $\rightarrow$ Hook retention, CTR velocity & offer friction.
     - **Seat 3:** Consumer Psychologist (`psychologist.md`) $\rightarrow$ Subconscious emotional triggers & cognitive friction.
     - **Seat 4:** Compliance Officer (`compliance.md`) $\rightarrow$ Regulatory claims, disclaimers & risk exposure.

3. **Adversarial Cross-Examination:**
   - Highlight where the experts disagree (e.g. Media Buyer wants aggressive urgency; CMO wants brand prestige; Compliance demands disclaimers).
   - Reconcile the conflict toward maximum conversion with zero legal risk.

4. **Verdict Synthesis:**
   - Compile findings into `templates/verdict.md`.
   - Calculate weighted commercial score (1-100).
   - Output concrete redlines and actionable rewrites.
