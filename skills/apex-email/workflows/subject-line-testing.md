# Workflow: Subject Line & Preview Text A/B/C Testing

Step-by-step SOP for generating, scoring, and structuring statistically clean subject line and preview text experiments.

## Step 1: Define the Baseline & Hypothesis

1. Identify the email's core topic, target segment, and single desired action.
2. Check `~/Downloads/Apex User/reference/<brand_slug>/emails/top-email-winners.md` and `brands/<brand_slug>/channels/brand-email.md` to see which subject styles (short lowercase, specific numbers, questions, founder-voice) already win for this brand.

## Step 2: Generate 5 Distinct Psychological Angles (Not Synonyms)

Never test two variants that say the same thing with one swapped word. Produce clearly separated hypotheses:

| Variant | Mechanism | Best For | Length Target |
|---|---|---|---|
| **A — Direct Benefit / Specificity** | Concrete outcome or exact number | High-intent launches, B2B teardowns | `30–50` chars |
| **B — Curiosity Gap / Open Loop** | Specific incomplete tension (never clickbait) | Founder newsletters, story emails | `25–45` chars |
| **C — Problem / Loss Aversion** | Names the exact costly mistake | Cart recovery, win-back, CRO offers | `30–55` chars |
| **D — Contrarian / Pattern Interrupt** | Challenges category conventional wisdom | Authority broadcasts, cold outbound | `20–45` chars |
| **E — Ultra-Short Conversational** | 2–4 lowercase words like a peer note | Cold B2B, founder check-ins | `12–30` chars |

## Step 3: Pair Preview Text Intentionally

- **Never repeat the subject line** in the preview text.
- Treat Subject + Preview as a **1–2 punch** (`Subject <= 60` chars, `Preview <= 90` chars; critical words in the first `35` chars for iOS/Android mobile truncation).
- Add a clean test rule: split `20%` of the list (`10%` Variant A / `10%` Variant B), wait `2–4` hours, send winner to remaining `80%`, and judge by **click-through / reply rate** (not just Apple MPP-inflated open rates).

## Step 4: Validate & Save

1. Scrub every subject/preview against `../compliance/deliverability-checklist.md` (zero ALL-CAPS words, zero `!!!`, zero spam triggers).
2. Validate top subjects via `python scripts/validate_draft.py --file <path> --platform email_subject` (`Exit Code 0`).
3. Save test matrix to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/emails/<topic>-subject-tests.md`.
