# Tone Autopicker

`templates/voice-tones.md` defines *what* the ten modes are. This file decides *which one(s) to use, and why* — for every piece of content, every time. There is no default mode (per `voice-tones.md` Section 3, rule 3) — this file exists so "no default" doesn't mean "guess," it means "reason it through, explicitly, using the steps below."

**When to run this:** before writing any piece of content that has a voice — a caption, a script, a LinkedIn post, a thread. Not needed for purely structural/numeric work (a calendar's field values, a settings table).

---

## Contents
- [Step 1 — Identify the Objective](#step-1-identify-the-objective)
- [Step 2 — Identify the Audience Signal + Funnel Stage](#step-2-identify-the-audience-signal-funnel-stage)
- [Step 3 — Check the Angle and Post Type Already Chosen](#step-3-check-the-angle-and-post-type-already-chosen)
- [Step 4 — Platform Nudge](#step-4-platform-nudge)
- [Step 5 — Blend, Don't Pick Just One](#step-5-blend-dont-pick-just-one)
- [Step 6 — When It's Genuinely Ambiguous](#step-6-when-its-genuinely-ambiguous)
- [Step 7 — HARSH Is Never the Output](#step-7-harsh-is-never-the-output)
- [Quick Reference — Full Decision Order](#quick-reference-full-decision-order)

## Step 1 — Identify the Objective

What is this specific piece of content actually trying to do? Pick the closest match — if it's genuinely two things, name both:

| Objective | Leans toward |
|---|---|
| Educate / explain something complex | MENTOR, ANALYST |
| Persuade / argue a position | STRATEGIC, CONTRARIAN, PROFESSIONAL |
| Build trust / show real expertise | ANALYST, PROFESSIONAL, PERFORMANCE |
| Build emotional connection / relatability | PERSONAL |
| Entertain while still teaching something | PLAYFUL |
| Drive a specific action (click, comment, book a call) | PERFORMANCE, PROFESSIONAL |
| Critique or teardown something (a site, an ad, a design) | STRATEGIC, ANALYST — with a HARSH internal pass before publishing, never HARSH itself in the output |
| Present a visual concept | CREATIVE DIRECTOR |

## Step 2 — Identify the Audience Signal + Funnel Stage

Pull from `strategy/audience-strategy.md` (which segment is this for) and `strategy/conversion-funnels.md` (TOFU/MOFU/BOFU). This isn't just about who's reading — it changes how much stylistic flourish is safe:

- **TOFU (reach/awareness):** wider envelope — CONTRARIAN, PLAYFUL, and CREATIVE DIRECTOR get more room to run loose here, since the job is to stop the scroll, not be believed yet.
- **MOFU (trust/authority):** narrowing — ANALYST, PROFESSIONAL, MENTOR do the heavy lifting; PERSONAL works well here too if there's a real story behind the expertise being shown.
- **BOFU (conversion):** narrowest envelope — PROFESSIONAL, ANALYST, PERFORMANCE. Flashy or loud modes read as marketing spin at exactly the moment trust is being finalized — this mirrors the same funnel-vs-tone principle `tools/prompt-builders.md` already applies to visuals; use it here too rather than re-deriving it.

**A loud objective doesn't override a narrow funnel envelope.** If Step 1 says CONTRARIAN but this is BOFU content, CONTRARIAN still expresses itself through confidence and directness — just without the flourish the BOFU envelope disallows. Say explicitly when this principle is doing work (i.e. when the objective-based pick and the funnel-stage envelope would have pulled in different directions if either were considered alone).

## Step 3 — Check the Angle and Post Type Already Chosen

If `workflows/creative-ideation.md` already picked a narrative angle (`ideation/angle-matrix.md`), or `templates/post-types.md` already picked a structure, don't re-derive from scratch — those files carry their own mode pairing. Use the table below as the canonical mapping (this replaces the old tone names those files used to reference):

**Angle → Mode** (`ideation/angle-matrix.md`)

| Angle | Primary mode | Notes |
|---|---|---|
| Contrarian | CONTRARIAN | Guardrail: `compliance/checklist.md` Section 5, always |
| Myth-Busting | ANALYST | Evidence-first framing is the whole point |
| Personal Story / Hero's Journey | PERSONAL | |
| Data Tear-Down | ANALYST | |
| Common Enemy | PLAYFUL or CONTRARIAN | Depends on whether the "enemy" is being poked at lightly (PLAYFUL) or argued against directly (CONTRARIAN) |
| Unfiltered Behind-the-Scenes | PERSONAL | Sometimes blended with MINIMAL if the format is visual-led (a Reel) rather than caption-led |
| Paradox Hook | Whichever mode the rest of the post uses — this is a hook mechanic, not a full-post mode |
| Before-After-Bridge | PROFESSIONAL | |
| Us-vs-Them (Category) | PROFESSIONAL or CONTRARIAN | |
| Prediction / Future-Casting | STRATEGIC or CONTRARIAN | |
| Confession / Vulnerability | PERSONAL | |
| Question-Provocation | Whichever mode fits the underlying topic — the question format works with most modes |

**Post-type structure → Mode** (`templates/post-types.md`)

| Structure category | Primary mode |
|---|---|
| Educational & Tutorial | MENTOR |
| Analytical & Strategic | ANALYST or STRATEGIC |
| Personal & Storytelling | PERSONAL |
| Opinion & Commentary | CONTRARIAN |
| Interactive & Engagement | PLAYFUL or PROFESSIONAL, depending on subject |
| Resource & Community | MENTOR |

**Technical breakdowns** (`templates/technical-breakdowns.md`): ANALYST as the base, STRATEGIC for the "here's the actual cause, not the symptom" framing that these formats need.

**Visual/design briefs** (`tools/prompt-builders.md`): CREATIVE DIRECTOR — Stage 1 of that system *is* this mode's reasoning applied to a visual asset, not a separate thing to re-derive.

## Step 4 — Platform Nudge

Not a hard rule, but a real signal — check `platforms/*.md` for the platform's actual norms before assuming:

- **LinkedIn** — skews PROFESSIONAL, STRATEGIC, ANALYST. PERSONAL works well too (founder-voice storytelling performs on LinkedIn specifically), but PLAYFUL rarely lands here.
- **Instagram** — widest range; PERSONAL, PLAYFUL, MENTOR, CREATIVE DIRECTOR (for carousels/visuals) all have a natural home.
- **X / Threads** — MINIMAL does the most work here (character limits reward it), with CONTRARIAN and PERFORMANCE common for takes/threads.
- **YouTube Shorts** — MENTOR for tutorial/search-driven content (this is the platform's actual strength per `platforms/youtube-shorts.md`), PERSONAL for talking-head.
- **Facebook** — PROFESSIONAL or MENTOR, generally more conversational/community-toned per `platforms/facebook.md`'s own guidance (question-prompting over hard CTA).

## Step 5 — Blend, Don't Pick Just One

Most real content needs more than one mode. Use `templates/voice-tones.md` Section 3's blending rules directly — this file tells you *which* modes are in play, that file tells you *how* to combine them (switch per section not per sentence, conflict resolution, manual override). Common real combinations:

- A technical breakdown: ANALYST (the evidence) + MENTOR (the explanation) + STRATEGIC (the "here's the real cause" framing)
- A founder story with a lesson: PERSONAL (the story) + MENTOR (landing the takeaway)
- A hot take with a laugh in it: CONTRARIAN (the stance) + PLAYFUL (the delivery)
- A promo post: PROFESSIONAL (the offer) + PERFORMANCE (the specific ask)

## Step 6 — When It's Genuinely Ambiguous

This system has no default mode to fall back on — that was a deliberate choice (see `CHANGELOG.md`, 2026-08-27). If Steps 1–4 don't converge on a clear answer:

1. **Re-run Step 1 more carefully first.** Ambiguity is usually a sign the objective wasn't actually pinned down, not a sign the system has no answer. Get more specific about what this piece of content needs to *do*.
2. **If it's still genuinely unclear after that, ask the user** rather than picking arbitrarily — this is the same standing rule the rest of this skill follows for ambiguous requests (`SKILL.md`'s routing guidance). A silently-guessed mode is worse than a clarifying question.
3. **Never resolve ambiguity by picking the "safest" mode as a quiet default.** That's exactly the failure mode this system was built to remove — see `voice-tones.md` Section 0's closing note.

## Step 7 — HARSH Is Never the Output

Worth repeating because it's the one mode this system should never auto-select for a published piece of content: HARSH is a critique-step tool (`voice-tones.md` Section 4), used internally before something ships, never the delivery voice a reader sees. If Step 1 seems to be pointing at HARSH, what's actually being asked for is a critique pass — run that, then pick a real delivery mode (usually STRATEGIC or ANALYST) for the version that actually gets published.

---

## Quick Reference — Full Decision Order

1. What's the objective? (Step 1)
2. What's the funnel stage, and does it narrow or widen the envelope? (Step 2)
3. Has an angle or post-type already been chosen — does it carry its own mode pairing? (Step 3)
4. Does the platform nudge toward or away from anything? (Step 4)
5. Blend — name every mode in play, not just the loudest one. (Step 5)
6. Still unclear? Re-check Step 1, then ask — don't default. (Step 6)
7. Is HARSH anywhere in the output? It shouldn't be. (Step 7)
