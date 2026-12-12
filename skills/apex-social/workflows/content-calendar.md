# Workflow: Content Calendar

Process for building a posting schedule. Field/format details live in `templates/calendar.md` — this file is the step-by-step process.

## Steps

1. **Confirm scope first** — time span (week/month/campaign), which platforms, posts-per-week per platform. Don't guess cadence; ask if it isn't specified anywhere in the conversation or in `platforms/*.md` posting cadence sections.
2. **Check `strategy/content-strategy.md`** for the current content pillar balance and purpose mix (value/engagement/authority/promo).
3. **Check references** in `~/Downloads/Apex User/reference/` for any relevant trend or seasonal timing that should influence topic selection.
4. **Check for upcoming blog posts** — if the user mentions one, or if it's evident from context, plan at least one repurposed social post around it per `strategy/content-strategy.md`.
5. **Draft the calendar** using the fields and balancing rules in `templates/calendar.md`. Spread pillars and post types across the period; don't cluster promo posts. If no format distribution is specified for a weekly calendar, default to: **2 carousels, 2 single posts, 1 reel/video, 1 long-form piece, 1 interactive post (poll/question/challenge)** — adjust proportionally for other timeframes. Apply the 70/30 evergreen/trending split from `strategy/content-strategy.md`.
5a. **Check the funnel-stage mix against `strategy/conversion-funnels.md`** — not just the pillar/format mix above. If the draft skews heavily TOFU (reach-only) or heavily BOFU (constant selling), flag it to the user rather than silently continuing; there's no fixed correct ratio, but an unbalanced mix should be a visible choice, not an accident.
6. **Account for lead time per format** so the schedule is actually achievable, not just aspirational: carousels need ~2-3 days (design time), reels/video ~1-2 days (filming/editing), single posts can be same-day, long-form pieces need ~3-5 days (research/writing). Flag if the requested timeline doesn't leave enough lead time for what's being asked.
7. **Decide caption depth** — confirm with the user (if not already clear) whether they want full ready-to-post captions in this pass, or just topics/hooks with captions to follow later.
8. **Save to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/social/`** with a clear filename (e.g. `content-calendar-week-of-2026-09-01.md`) and present it with a direct link to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/`.

## Iterating on a Calendar

If the user asks to revise a calendar already produced, edit the existing file rather than starting over, and note what changed.
