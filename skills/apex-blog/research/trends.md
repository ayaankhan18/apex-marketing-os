# Research & Gap-Finding

Goal: find blog topics that are (a) currently relevant, (b) under-served by existing content, and (c) relevant to a the brand service line, backed by real evidence rather than assumption.

This borrows its **rigor** (evidence hierarchy, confidence labeling, no-forced-conclusions) from a stricter market-research framework the founder uses elsewhere — but skips that framework's business-opportunity machinery (no Problem Bank/monetization/skill-stack mapping here). This is topic-finding, not opportunity-scoring.

## Service lines to research against
Pull the current list from `../../brands/<brand_slug>/brand.md`. As of now: Web Development, Digital Marketing, E-commerce, Design. (Add a line there if the brand expands — nothing here needs to change.)

## Tool chain
Use whichever tier is marked active in `mcp-requirements/README.md` under "Research chain." Don't hardcode a specific tool here — check that file first.

## Method

0. **First-Time Live Blog & Demand Reference Check (`Setup Once`):**
   - Check if `~/Downloads/Apex User/reference/<brand_slug>/blogs/top-blog-winners.md` and `../../brands/<brand_slug>/channels/brand-blog.md` are populated.
   - If empty or unpopulated, launch the live `browser` subagent (`invoke_subagent(TypeName="browser", Model="flash")`) on the brand's website `/blog` (and check Google Trends / search demand via `search_web` or open analytics) to harvest their top 3–5 highest-performing articles into `~/Downloads/Apex User/reference/<brand_slug>/blogs/top-blog-winners.md` and populate `brands/<brand_slug>/channels/brand-blog.md` before topic scoring.
1. **Trend pass** — search what's currently being discussed in each relevant service line:
   - "[service line] trends 2026"
   - "[service line] biggest challenges businesses face"
   - "[niche topic] latest update" (version/tool-specific changes)
2. **Competitor/saturation pass** — search the exact candidate topics from step 1 to see how much content already exists and how good it is. 20 generic "top 10" listicles with nothing specific/practical = a gap, not saturation.
3. **Gap identification** — for each candidate, answer explicitly:
   - What's the obvious angle everyone already wrote?
   - What's missing (practical steps, agency-side insight, contrarian take, specific tool/workflow)?
   - Would this topic plausibly bring in a client asking about a the brand service?

## Research quality rules (non-negotiable, borrowed from the founder's research standards)

- **Don't treat a single mention as a trend.** Prefer patterns repeated across multiple independent sources over one-off posts.
- **Label evidence confidence explicitly** in your notes (not required in the final shortlist table, but keep track): **High** (recurring across 3+ independent source types), **Moderate** (recurring in 2 source types or many mentions in 1), **Weak** (a small number of mentions, single source type).
- **Never manufacture a "trend" when the actual signal is thin.** If searches come back thin, contradictory, or a source is inaccessible, say so plainly to the founder rather than quietly filling the gap with a generic assumption.
- **No forced top pick.** If nothing in a service line is showing a real gap right now, it's a valid, useful outcome to say so — a manufactured "gap" is worse than reporting none found this pass.

## Source priority (roughly, when weighing what counts as real signal)
1. Actual practitioner/customer complaints or questions (Reddit, forums, comment sections)
2. Reviews/recurring complaints about tools or services in the space
3. Search/buying intent signals (what people are actively searching to solve)
4. Existing paid solutions/competitor content on the topic
5. Community discussion volume
6. Expert/educational content — useful for context, not as primary evidence of a gap
7. Generic marketing listicles — lowest priority, mainly useful to confirm saturation, not to find gaps

Stop searching once 5–8 solid candidates are found with real backing — don't over-search generic evergreen topics just to hit a number.

## Output of this stage

A shortlist table:

| # | Topic | Service line | The gap/angle | Why now | Evidence confidence |
|---|-------|--------------|----------------|---------|----------------------|
| 1 | ... | ... | ... | ... | High/Moderate/Weak |

If evidence across the board is Weak, say so explicitly before presenting the table — don't bury that in the notes.

Hand this table to Topic Selection (or straight to the founder if they want to pick manually).
