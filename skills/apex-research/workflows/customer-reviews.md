# Workflow: Customer Review Mining (`customer-reviews.md`)

This workflow extracts authentic Voice-of-Customer (VoC) feedback from real reviews (Amazon, Trustpilot, Reddit, App Store, G2).

---

## 1. The 3 Review Tiers

To uncover the raw truth about customer friction and desires, analyze reviews across 3 distinct tiers:

### Tier 1: 1-Star & 2-Star Reviews (The Friction Vector)
- **Look for:** Unmet expectations, hidden product flaws, confusing setup, customer anger, and broken promises.
- **Output:** *"The Friction Ledger"* — exact reasons customers return the product or demand refunds.

### Tier 2: 5-Star Reviews (The Dream Outcome Vector)
- **Look for:** Transformational "aha!" moments, specific benefits that surprised them, and words describing emotional relief or status elevation.
- **Output:** *"The Payoff Ledger"* — the primary transformation customers willingly pay for.

### Tier 3: 3-Star Reviews (The Opportunity Vector)
- **Look for:** Products that were "almost great" except for one specific flaw.
- **Output:** *"The Differentiator Ledger"* — the exact gap where our brand can win.

---

## 2. Extraction Standards (Zero Hallucination)

1. **Mandatory Verbatim Quotes:** Every customer pain point must include at least one verbatim quote enclosed in quotation marks with exact source citation:
   > *"We spent 3 weeks trying to configure the webhook pipeline and our team still had to export CSVs manually every Friday."* — [G2 2★ Verified Review, Competitor X]
2. **Lexical Mining:** Capture the specific vocabulary, slang, metaphors, and adjectives customers use. Copywriters must use customer words, not marketing jargon.
3. **Absence of Data:** If a review dump contains no data on a requested topic (e.g. shipping time), state: `"No data observed in reference set"`. Never invent or estimate percentages.
