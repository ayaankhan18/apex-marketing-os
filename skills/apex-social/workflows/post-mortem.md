# Workflow: Post-Mortem

Classifies how one published piece of content actually did, right after real numbers come in — the missing step between "a post went live" and `workflows/performance-review.md`'s pattern-level analysis, which needs multiple classified posts to find a pattern in. This workflow produces the input; performance-review.md is where the input becomes a decision.

**This is not a duplicate of `performance-review.md`.** Performance-review looks across many posts for patterns. Post-mortem looks at *one* post and asks a simpler question: did it work, and why.

## Steps

1. **Pull the post's actual numbers** from `~/Downloads/Apex User/outputs/<brand_slug>/analytics/performance-log.md` — don't classify from memory or a vague impression.
2. **Compare against the relevant target**, not just raw engagement — check `strategy/goals.md` for what this platform/format is actually supposed to achieve (e.g. a MOFU technical-breakdown post should be judged on saves/shares per `strategy/conversion-funnels.md`, not likes).
3. **Classify:**
   - **Worked** — met or exceeded the relevant target
   - **Partially worked** — some signals strong, others weak (e.g. high reach, low saves) — don't force this into Worked or Failed if it's genuinely mixed
   - **Failed** — missed the relevant target
4. **State why, tied to something specific and checkable** — not a vague impression. Point at an actual variable: the hook type (`ideation/hook-taxonomies.md`), the aesthetic direction (`tools/prompt-builders.md`), the tone mode used (`templates/tone-autopicker.md`), the timing, the funnel stage mismatch. If there's no confident answer for why, say that plainly rather than inventing a tidy explanation — an honest "unclear" is more useful than a guessed cause dressed as certainty.
5. **State what changes, if anything** — a specific, testable adjustment for next time, not a vague "do better." If the honest answer is "nothing, this looks like normal variance," say that instead of manufacturing a lesson from noise.
6. **Do not treat this single classification as a reason to change a global rule.** One post-mortem is one data point. Per the Evidence Hierarchy and the single-post caution in `SKILL.md`, log this and move on — it becomes input to `workflows/performance-review.md`'s pattern step once there are enough of these to compare, not a trigger for immediate structural change on its own.
7. **Log it** — a short entry works fine inline in `~/Downloads/Apex User/outputs/<brand_slug>/analytics/performance-log.md`'s Patterns & Learnings section (tagged as a single post-mortem, not yet a pattern) so `workflows/performance-review.md` can pull from accumulated post-mortems when it looks for patterns later.

## When Enough Post-Mortems Point the Same Way

Once several post-mortems for a similar post type/pillar/platform combination land on the same cause, that's exactly the kind of repeated evidence `workflows/performance-review.md` step 3 is looking for — hand it off there rather than acting on it here. This workflow deliberately stops at "log the single observation," not "change the strategy."
