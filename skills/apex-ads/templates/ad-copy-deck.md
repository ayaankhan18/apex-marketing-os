# Template: Multi-Variant Ad Copy Deck (`ad-copy-deck.md`)

Use this exact structure for Meta and LinkedIn multi-variant ad copy packs so `scripts/validate_draft.py` can audit every embedded headline and description line deterministically.

```markdown
# [Brand Name] — [Platform] Paid Ad Copy Deck

- **Campaign Objective:** [Purchases / Leads / Demo Booked]
- **Funnel Stage:** [Prospecting TOF / Retargeting MOF-BOF]
- **Approved Offer & CTA:** [Exact offer from brand.md]
- **Claims Ledger Scope:** `brands/<brand_slug>/claims_ledger.json`

## Ad Variant 1: [Angle Archetype — e.g. Contrarian Myth-Buster]
- **Placement:** [Meta Feed 4:5 / Reels 9:16 / LinkedIn Sponsored Content]
- **Primary Text:** [Fold hook <= 125 chars; total <= 250 chars for tight direct-response]
- **Headline:** [<= 40 chars Meta / <= 70 chars LinkedIn]
- **Description:** [<= 30 chars Meta]
- **CTA Button:** [Shop Now / Learn More / Book Now / Get Quote]
- **Visual / SKU Asset:** [Authentic packshot path from ~/Downloads/Apex User/reference/<brand_slug>/products/ or Visual Brief]
- **Claims Cited:** [Claim ID(s) from claims_ledger.json, or "None"]

## Ad Variant 2: [Angle Archetype — e.g. Mechanism Teardown]
- **Placement:** [...]
- **Primary Text:** [...]
- **Headline:** [...]
- **Description:** [...]
- **CTA Button:** [...]
- **Visual / SKU Asset:** [...]
- **Claims Cited:** [...]
```
