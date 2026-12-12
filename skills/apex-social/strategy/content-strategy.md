# Content Strategy

The high-level logic for what the brand posts about and why. Platform-specific execution lives in `platforms/`; this file is about the content mix itself.

## Content Pillars

The brand's social content should map back to the core topics defined in brand.md — this keeps social and blog reinforcing each other instead of drifting into a separate identity. Angles below are drawn directly from `brand.md` Section 1's priority list and content-opportunity ideas, organized per pillar rather than invented fresh:

1. **Web Development** — practical, business-impact-first, not pure tutorial content. Angles: common technical mistakes and how to fix them, before/after site rebuilds, myth-busting (e.g. "you don't need X to launch"), tool/stack comparisons, explaining the business impact of a technical decision (why a slow site costs money, not just "it's slow"), lessons from real projects (successful and unsuccessful).
2. **Digital Marketing** — practical strategy over theory, with AI/prompt-workflow content as an explicit sub-focus per brand.md's priority #4. Angles: campaign/ad breakdowns ("here's why this worked/didn't"), prompt libraries and AI workflow examples, industry trend breakdowns, tool comparisons, reactions to platform/algorithm changes.
3. **E-commerce** — checkout/UX-focused, tied to real business outcomes. Angles: landing-page and checkout teardowns, before/after conversion examples, common e-commerce mistakes, case studies with real results, tool/platform comparisons (Shopify apps, etc.).
4. **Design** — systems and principles over pure aesthetics. Angles: design-principle explainers (why something works, not just "looks nice"), Figma/layout system breakdowns, before/after redesigns, myth-busting around trends vs. fundamentals.

Cutting across all four pillars per brand.md: predictions/future-of-work discussions, interactive polls/quizzes/challenges, curated resources/templates/checklists, and behind-the-scenes process content — these aren't pillar-specific, they're formats that can carry any of the four topics.

## Content Angle Types

Independent of pillar and purpose — the *kind* of angle a piece of content takes. Any of these can apply to any pillar (a "case study" angle works for a Web Development post just as much as a Digital Marketing one):

- **Tips & strategies** — the bread-and-butter, direct advice
- **Case studies** — real examples with real outcomes (see `templates/post-types.md`'s Case Study structure)
- **Bite-sized insights** — quick wins, single-idea posts
- **How-to tutorials** — step-by-step, no fluff
- **Breakdowns** — "here's why this worked/didn't" (an ad, a site, a campaign)
- **Quotes & snippets** — a sharp one-liner with a take attached
- **Trending topics** — riding a current conversation (the 30% trending share — see Content Mix below)
- **Evergreen educational** — content that stays relevant regardless of when it's read
- **Niche/technical deep-dives** — showing real expertise, not surface-level
- **Emerging trends** — being early on something before it's oversaturated

Mix angle types across a calendar the same way pillars and purposes get mixed — repeating the same angle type post after post reads as repetitive even if the pillar/purpose varies.

## Content Mix (by purpose)

A healthy mix avoids over-indexing on promotion. Suggested default split — adjust once real performance data exists:

| Purpose | Share | Post types (see `templates/`) |
|---|---|---|
| Value / education | ~50% | Tip, listicle, how-to |
| Engagement / community | ~20% | Question, quote/insight |
| Authority / thought leadership | ~15% | Thread, LinkedIn long-form |
| Promotional | ~15% | Promo, product-service |

## Content Mix (by timeliness)

A second, independent axis — how much content should be evergreen (stays relevant indefinitely) vs. trending (tied to a current moment). Default split: **70% evergreen, 30% trending.** A post can be any purpose from the table above and still be either evergreen or trending — these aren't mutually exclusive categories.

## Blog Repurposing

Since the brand's social content shares topics with the blog, every published blog post is a candidate for at least one repurposed social post (carousel breakdown, thread summary, key-stat quote card, etc.). When a blog post exists on a topic the user's asking about, check whether repurposing it makes more sense than writing something from scratch.

## Topic Selection Process

1. Check `~/Downloads/Apex User/reference/` for relevant client research and documents
2. Check `../../brands/<brand_slug>/memory/published_posts.jsonl` and `../../.agents/training-references/social/` for past coverage and exemplars — avoid repeating the same angle too soon
3. Balance across the four pillars over any given week/month (see `templates/calendar.md`)
4. Match content type to the purpose it needs to serve (see mix table above)

## Reviewing what's working

When performance data is available (see `workflows/performance-review.md`), feed learnings back into this file — e.g. if listicles consistently outperform quote posts, shift the mix accordingly rather than keeping the split fixed forever.
