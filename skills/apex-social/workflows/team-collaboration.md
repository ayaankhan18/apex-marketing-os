# Workflow: Team Collaboration

Process for when multiple people (client stakeholders, internal team members) give conflicting input on the same piece of content, and someone needs a clear recommendation to move forward rather than an endless back-and-forth.

**What this is, and isn't:** this gives Claude a structured way to weigh conflicting input and recommend a path — it's a decision *framework*, not Claude claiming actual authority over the account. The user always has final say; this workflow exists to make that final call easier to reach, not to replace it.

## Steps

1. **Collect and categorize the input** — who said what, tagged by role/department if relevant (marketing, sales, design, client-side, etc.).
2. **Identify the actual conflict type:**
   - **Tone disagreement** — e.g. "more professional" vs. "keep it casual"
   - **Message conflict** — different people want different key points to lead
   - **Format/platform dispute** — e.g. "carousel" vs. "video"
   - **Timeline conflict** — competing deadlines
3. **Check whether `brand.md` already resolves it** — a lot of "conflicts" are actually just one input drifting off-brand. If `brand.md`'s voice, audience, or do's/don'ts already settle the question, say so directly rather than treating it as a genuine toss-up.
4. **If it's genuinely a judgment call, weigh it against these, in order:**
   - **Audience-first** — what actually serves the audience (`brand.md` Section 2 / `strategy/audience-strategy.md`), not just who's loudest in the room
   - **Brand consistency** — what fits `brand.md` and `templates/voice-tones.md`, not a one-off preference
   - **Performance data** — what `~/Downloads/Apex User/outputs/<brand_slug>/analytics/performance-log.md` actually shows works, if there's relevant data
   - **Resource reality** — what can actually be executed in the available time/budget
5. **Recommend one path with reasoning shown** — state the recommendation plainly, then the reasoning in one or two lines tied to the weighing above. Don't hedge by presenting all inputs as equally valid if they aren't.
6. **Escalate instead of deciding when:**
   - The conflict touches core brand positioning itself (not just execution of an already-settled position)
   - It's a compliance/legal question vs. a brand-voice question (e.g. "remove this claim" vs. "keep the edgy tone") — compliance wins, but say so explicitly rather than quietly picking a side
   - There's no real data or brand guidance to weigh it against, and it's a genuine coin-flip
7. **Keep it to the input that's actually relevant** — this works best with a small number of distinct viewpoints. If it's a long thread of scattered feedback, summarize the actual points of disagreement first rather than trying to weigh every individual comment.

## When NOT to Use This Workflow

Ordinary feedback ("make this shorter," "I don't like this hook") isn't a conflict — that's just a revision, handled in the normal `workflows/content-creation.md` flow. This workflow is specifically for when two or more people want genuinely different things from the same piece of content.
