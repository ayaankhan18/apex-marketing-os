# Post Types — Index

This file is the quick index of recurring content types and when to use each. For formats with enough platform-specific detail to warrant it, a dedicated template file exists — follow that one instead of relying on the summary here.

| Post type | Best for | Dedicated template |
|---|---|---|
| Reel / short video | IG Reels, TikTok, FB video, YouTube Shorts | `templates/reels.md` + `templates/video-styles.md` |
| Carousel | Instagram, LinkedIn | `templates/carousel.md` |
| LinkedIn long-form | LinkedIn native post | `templates/linkedin.md` |
| Thread | X, LinkedIn | `templates/threads.md` |
| Promo / product-service | All platforms | `templates/promotional.md` |
| Quote / insight | Instagram, X, LinkedIn | See below |
| Engagement / question | All platforms | See below |

## Quote / Insight Post
**Goal:** Engagement, shareability, brand personality

1. **The quote/insight** — short, punchy, one clear idea (avoid generic "hustle" quotes — should sound like something authentic to the active brand's expertise)
2. **Caption expansion** — 2-4 sentences unpacking why this is true or how to apply it
3. **CTA** — per `strategy/cta-strategy.md`, usually a question to drive comments

If this is a single-image quote post (the typography itself is the visual), see `templates/visual-components.md` for the quote-block component and the note on when the HTML/CSS Studio (`tools/mcp-requirements.md`) is worth offering instead of AI image generation for exact-text precision.

## Engagement / Question Post
**Goal:** Comments, community signal

1. **Setup** — one or two lines of context or a relatable scenario
2. **The question** — specific and easy to answer (avoid vague "what do you think?")
3. **Optional: a seed take** — one line offering a perspective to prompt replies

## Structure Library

Beyond the dedicated-template formats above, these are proven shapes for a post's internal structure — pick one based on what the content actually needs, not habit. Each pairs naturally with a `templates/voice-tones.md` tone (noted where it matters).

**Educational & Tutorial:**
- **How-To Guide:** Hook → Context → 3-5 Steps → Example → CTA
- **Listicle:** Hook → Intro → Bullet List → Key Takeaway → CTA
- **Concept Explainer:** Hook → Simple Definition → Breakdown → Examples → CTA
- **Framework Breakdown:** Hook → Framework → Each Part → Application → CTA
- **Myth-Busting:** Hook → Misconception → Reality → Proof → CTA
- **Quick Tip:** Hook → Problem → Simple Fix → CTA

Pairs well with: MENTOR mode — see `templates/tone-autopicker.md`.

**Analytical & Strategic:**
- **Case Study:** Hook → Background → Challenge → Solution → Results → Lesson → CTA — strong for building credibility, use real numbers or flag as illustrative
- **Breakdown:** Hook → Example (a site, an ad, a product) → Strategy → Insight → CTA
- **Industry Commentary:** Hook → Summary → Analysis → Meaning → CTA
- **Trend Analysis:** Hook → What's Happening → Why It Matters → Opportunities → CTA
- **Tool Recommendation:** Hook → What It Does → Pros/Cons → How to Use → CTA

Pairs well with: ANALYST or STRATEGIC mode — see `templates/tone-autopicker.md`.

**Personal & Storytelling:**
- **Personal Story:** Moment → Internal world → Insight → Gentle close (no forced lesson)
- **Vulnerability Post:** Honest Admission → Context → Impact → Learning → CTA
- **Behind the Scenes:** Hook → Setup → What Really Happened → Lessons → CTA
- **Lessons Learned:** Hook → Story → 3-5 Lessons → Key Insight → CTA

Pairs well with: PERSONAL mode — see `templates/tone-autopicker.md`.

**Opinion & Commentary:**
- **Contrarian Opinion:** Hot Take → Why People Are Wrong → Your View → Proof → CTA — run through `compliance/checklist.md` before publishing
- **Quote + Take:** Quote → Why It Resonates → Personal Take → CTA
- **Light Rant:** Hook → What's Bugging You → Why It Matters → Fix → CTA — keep it critiquing a problem, never a specific competitor (see `compliance/checklist.md` Section 5)

Pairs well with: CONTRARIAN mode — see `templates/tone-autopicker.md`.

**Interactive & Engagement:**
- **Question Post:** Hook → Context → Honest Question → CTA
- **Poll Setup:** Hook → Why You're Asking → Poll Options → Follow-up CTA
- **Interactive Prompt:** Hook → Thought-Provoking Question → Context → CTA
- **Challenge Announcement:** Hook → Challenge Rules → How to Join → CTA

**Resource & Community:**
- **Live Session Promo:** Hook → Topic → What They'll Learn → When → CTA
- **Repurposed Insight:** Hook → Old Post Context → Fresh Angle → CTA — check `../../brands/<brand_slug>/memory/published_posts.jsonl` and `../../.agents/training-references/social/` before reusing an angle too soon
- **Curated Resources:** Hook → Why Share These → Resources → Takeaway → CTA

## Choosing a Post Type

If the user doesn't specify, infer from what they're asking for (e.g. "something about our new feature" → Promo; "common mistakes people make" → listicle/carousel). If genuinely ambiguous, ask — don't default silently to the same type every time.
