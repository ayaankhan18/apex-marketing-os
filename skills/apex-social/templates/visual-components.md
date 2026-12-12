# Visual Components

A shared vocabulary of visual-anchor components for any post format where content benefits from more than plain text-on-image — carousels, quote/insight posts, promo posts with an embedded stat, or any single-image post where specific text/numbers are part of the visual itself, not just the caption. Originally part of `templates/carousel.md`; split out once `templates/post-types.md` and `templates/promotional.md` started referencing it too, so it isn't oddly buried inside a carousel-specific file.

**When briefing a visual** (via `workflows/visual-creation.md` / `tools/prompt-builders.md`), consider whether one of these fits better than plain text-on-image:

- **Split-card** — two-sided comparison (before/after, us-vs-them, right way/wrong way) as a divided layout, not just two sentences.
- **Progress bar / meter** — a single stat or completion state shown visually, not just stated as a number.
- **Metric badge** — a number treated as its own visual object (large, isolated, labeled) rather than embedded in a sentence.
- **Comparison table** — for multi-point comparisons (tool A vs. B, option 1 vs. 2 vs. 3) where a grid reads faster than prose.
- **Flow/process diagram** — for step-by-step or cause-effect content, shown as connected steps rather than a numbered list.
- **Quote block** — when the content is a single sharp line, let the typography itself be the visual (see `ideation/visual-hooks.md`'s note on this for quote/insight content).
- **Icon slot** — a simple supporting icon next to a short label, for scannable listicle-style content.

## Why This Matters

AI image generators are unreliable at rendering precise embedded text/numbers alongside clean vector-style components — text often comes out misspelled or garbled. If a visual needs one of the above with exact text/numbers, flag that in the Design Brief (`tools/prompt-builders.md`) — this is exactly the case where the HTML/CSS Studio path (`tools/mcp-requirements.md`) may be worth offering as an alternative to AI-generated imagery, since it composes these components with guaranteed-correct text rather than generating them. See `tools/mcp-requirements.md`'s HTML/CSS Studio section for the exact trigger conditions — it applies to any format with this need, not just carousels.

## Where This Gets Used

- `templates/carousel.md` — most carousel slides benefit from at least one of these rather than plain text-on-background.
- `templates/post-types.md`'s Quote/Insight post type — for a single-image quote post where typography is the entire visual.
- `templates/promotional.md`'s social-proof step — when a stat/testimonial is meant to appear embedded in the image itself, not just the caption.
