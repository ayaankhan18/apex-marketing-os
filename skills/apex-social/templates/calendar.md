# Content Calendar Template

Used by `workflows/content-calendar.md` when building a schedule. This file covers the fields and format; the workflow file covers the process.

## Calendar Fields

| Field | Notes |
|---|---|
| Date | Specific date, or "Week 1 – Mon" if not date-locked |
| Platform | One row per platform if the same idea is adapted differently — don't assume one post fits all platforms unchanged |
| Post type | From `templates/post-types.md` |
| Content pillar | Web Dev / Marketing / E-commerce / Design — per `strategy/content-strategy.md` |
| Topic/Hook | The specific angle, not just the pillar name |
| Caption status | Draft written / needs writing |
| Visual needed | What kind, and status (see `workflows/visual-creation.md`) |
| CTA | What action this post drives, per `strategy/cta-strategy.md` |
| Hashtags | Or "TBD closer to post date" if trend-sensitive |

## Balancing Rules

- Spread topics across all four content pillars over the period — don't let one pillar dominate a week/month
- Follow the purpose mix from `strategy/content-strategy.md` (mostly value content, promo kept to a minority share)
- If a blog post is publishing in this period, plan at least one repurposed social post around it
- Space promo posts out — avoid clustering them (see `templates/promotional.md`)

## Output Format

Default to a markdown table, saved to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/social/` (e.g. `calendar.md`), with one section per week if the calendar spans multiple weeks. If the user wants full ready-to-post captions (not just topics), write them out in full using the relevant template rather than leaving placeholders. Provide a direct link to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/`.
