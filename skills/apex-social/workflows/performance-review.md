# Workflow: Performance Review

Process for reviewing how content has performed and feeding learnings back into strategy. Primary data source is now `~/Downloads/Apex User/outputs/<brand_slug>/analytics/performance-log.md`, filled in by the user as metrics come in — supplement with fresh screenshots/exports for anything not yet logged there. Don't fabricate performance numbers under any circumstances.

## Steps

1. **Pull data from `~/Downloads/Apex User/outputs/<brand_slug>/analytics/performance-log.md`** first — check what's already logged before asking the user to re-supply numbers. Ask only for what's missing or more recent than the file.
2. **If the data provided is incomplete for the analysis being asked for**, say exactly what's missing rather than guessing or working around the gap silently — e.g. "I have engagement rates and top posts, but not timing data or format breakdown, so I can't say much about posting-time patterns yet." Never assume missing information; ask or note the limitation explicitly.
3. **Identify patterns**, not just single-post outcomes — which post types (per `templates/post-types.md`), pillars (per `strategy/content-strategy.md`), or platforms are over/under-performing relative to each other. Require multiple data points before calling something a pattern — 2-3 posts is an anecdote, not a trend. If individual posts have been classified via `workflows/post-mortem.md`, pull from those accumulated single-post observations first rather than re-deriving each post's cause from scratch.
4. **Compare against `strategy/goals.md`** — this is the primary yardstick. A post can "feel" successful (high likes/comments) without moving the actual goal metric; don't treat engagement as a proxy for success if the goal is CTR or a different metric. When a single post's result conflicts with the overall goal trajectory, the goal trajectory wins (`SKILL.md` rule 16) — don't overreact to one data point.
5. **Compare against the current strategy assumptions** — e.g. if `strategy/content-strategy.md` assumes tips outperform quote posts but the data says otherwise, flag the mismatch explicitly.
6. **Recommend specific adjustments** — to the content mix, posting cadence, platform priority, or the goal targets themselves if they're consistently over/undershot. Tie each recommendation to what the data actually showed.
7. **Update strategy files if the user agrees** — adjust `strategy/content-strategy.md`, `strategy/platform-strategy.md`, or `strategy/goals.md`. This is how the skill "learns" over time.
8. **Update `~/Downloads/Apex User/outputs/<brand_slug>/analytics/performance-log.md`'s "Patterns & Learnings" section** with anything confirmed this review, and log a note in `brands/<brand_slug>/memory/feedback_log.jsonl` if it's a durable insight worth carrying forward.
9. **Save the review** to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/research/` (or `strategy/`) and present it with a direct link to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/`.

## Reading Screenshot/Image Analytics

If the user shares a screenshot of platform insights rather than typed numbers, read what's visible in it directly rather than asking them to retype it — then apply the same "flag what's missing" step above for whatever context the screenshot doesn't show (e.g. it shows reach/likes but not what the post was about, or how it compares to their average).

## Good Practice

Be honest about what the data does and doesn't show — a small sample size or a single viral outlier shouldn't drive a full strategy pivot. Say so if the data is too thin to draw a confident conclusion.
