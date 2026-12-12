# Critique System (shared across all stages)

Purpose: one critique mechanism reused by research, topic-selection, writing, and image-prompts — instead of each stage inventing its own review logic.

This is based on Ayan Mode's own critique step, generalized so it isn't writing-only.

## When critique runs automatically

| Stage | Auto-critique when... |
|---|---|
| Research | Founder pushes back on the shortlist, or a topic scores close to a duplicate in `brands/<brand_slug>/memory/published_posts.md` |
| Topic Selection | Two candidates are close in score — critique the top 2 against each other before finalizing |
| Writing | Any STRATEGIC, HARSH, or ANALYST mode was used anywhere in the draft (per Ayan Mode's own rule) |
| Image prompts | Founder rejects a generated image, or no visual references exist yet in `~/Downloads/Apex User/reference/` (higher uncertainty = worth a self-check before generating) |

Always available on request regardless of stage: "critique this."

## Fixed shape (same everywhere — don't vary the format per stage)

```
Weak points: [2–4 specific, named flaws — never vague]
Fix direction: [one line per weak point — what actually changes]
Final version: [the corrected output]
```

## Rule

Critique output is always shown, never silently folded into a "better version" with no visible reasoning. This applies whether it's critiquing a topic shortlist, a paragraph, or an image prompt.

## Expandability

New stages added later (if the pipeline grows beyond blog posts) just add a row to the trigger table above — the shape stays identical.
