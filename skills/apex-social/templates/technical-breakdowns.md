# Technical Breakdowns

Practitioner-proof formats — content that demonstrates the brand actually does the work, not just talks about it. This is the highest-authority content type across all four pillars and the main lever for `strategy/conversion-funnels.md`'s middle-of-funnel stage. Pairs with the Red-Pen Teardown and UI Zoom visual hooks (`ideation/visual-hooks.md`) and the Data Tear-Down / Myth-Busting angles (`ideation/angle-matrix.md`).

**Non-negotiable:** every technical claim, code snippet, or metric in this format must be real and checkable — run `compliance/checklist.md`'s technical-accuracy check (see that file) before marking anything using this template `Approved`. A broken code snippet or a fabricated Lighthouse score does more damage to authority than posting nothing.

---

## Web Development: Code Refactor / Fix Breakdown

**Structure:**
1. Show the "before" — a real (or realistic, clearly labeled as illustrative if not from an actual client) code snippet or Lighthouse/performance score with the specific problem visible.
2. Name the specific issue in plain language — not "the code was bad," but "this component re-rendered on every scroll event."
3. Show the fix — the actual diff or corrected snippet.
4. State the measurable result (load time, score change, specific metric) — only if it's a real, sourced number.
**Caption framing:** lead with the symptom a reader would recognize, not the fix — "Your Lighthouse score dropping every time you add an image? Here's why."

## E-commerce: Checkout / UX Teardown

**Structure:**
1. Screenshot of a real checkout/product-page flow step with the friction point visible (extra field, unclear shipping cost, broken CTA hierarchy).
2. Annotate what's actually causing drop-off — tie it to a known UX principle, not just opinion.
3. Show the fixed version.
4. If available, cite the directional impact (cart completion, CTR) — only with a real source; if no number exists, describe the expected mechanism instead of inventing a percentage.
**Caption framing:** frame around the customer's abandoned-cart moment, not the technical fix — the reader should recognize their own store's likely mistake.

## Design: Figma System / Layout Teardown

**Structure:**
1. Show a layout or typography pairing with the friction point (inconsistent spacing, competing hierarchy, poor contrast).
2. Explain the underlying principle being violated (visual hierarchy, whitespace rhythm, type scale).
3. Show the corrected version side by side.
**Caption framing:** works well with the Red-Pen Teardown visual hook — annotate directly on the screenshot rather than describing the issue purely in text.

## Digital Marketing: Ad Creative / Landing Page Tear-Down

**Structure:**
1. Show a real ad or landing page section (own past work, or a category-level generic example — never a named competitor, per `compliance/checklist.md` Section 5).
2. Break down what's working and what isn't against a specific principle (hook clarity, offer visibility, CTA placement) — not vague taste commentary.
3. Show the improved version or describe the specific change that would fix it.
**Caption framing:** pairs well with Data Tear-Down angle if a real, sourced performance number is available (CTR, CVR) — otherwise keep the breakdown qualitative rather than inventing a stat.

---

## Cross-Pillar Rules

- **One breakdown, one lesson.** Don't stack five unrelated critiques in one post — pick the single principle that makes the clearest point.
- **Show, then explain — never explain without showing.** A technical breakdown without a visible screenshot/snippet is just an opinion post; route those to `templates/post-types.md` instead.
- **Never fabricate a metric to make the before/after feel more dramatic.** If no real number exists, describe the mechanism ("this typically increases load time because...") instead of inventing a percentage — `compliance/checklist.md` flags unsourced stats and this template is not exempt.
- **Illustrative vs. real work must be labeled.** If a breakdown uses a hypothetical/generic example rather than actual client work, say so in the caption or don't imply otherwise.
