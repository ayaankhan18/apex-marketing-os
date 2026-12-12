# Changelog

Every change made to this skill's own files, logged here. Newest first. See `README-USER.md` for what's still outstanding on your end. Per SKILL.md rules 13-14: only the last 2 entries are read by default during normal task execution (full history stays here regardless); ask to "see changelog history" for older entries, or ask to "prune the changelog" to trim it down.

---

## 2026-08-27 (part 12) — Full pre-production audit: 6 real issues found and fixed

Founder requested a full audit for duplications and wiring gaps before go-live. Checked: SKILL.md file map accuracy against actual files on disk, step-numbering sequence across every workflow, cross-reference staleness, orphaned files (referenced by nothing), and folder-README accuracy. Found 6 real issues, all fixed this session — full reasoning for the two most significant in `DECISION-LOG.md`.

**Fixed:**
1. **Second circular reference** — `brand.md` Section 8 and `strategy/cta-strategy.md` each pointed at the other to decide link-handling (bio-link tool vs. direct platform links), identical pattern to the earlier LinkedIn/Threads voice circularity. Gave `brand.md` a real interim default (single bio-link tool), flagged BRAND HYPOTHESIS, same treatment as the earlier fix.
2. **`~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/status-tracker.md` contradicted `SKILL.md` rule 7** — its own instructions said "add a row when it produces a draft," directly conflicting with the exploratory-vs-tracked mode split that says exploratory drafts skip the tracker entirely. Fixed to match rule 7.
3. **Stale platform-status summary in `brand.md` Section 10** — said "Not yet defined" for Instagram, X, and Facebook despite all three having real, filled-in `platforms/*.md` files; LinkedIn and Threads entries hadn't been updated after their voice-decision fix; YouTube Shorts was missing from the list entirely despite having a full playbook. Rewrote all 6 entries to reflect actual current state.
4. **`templates/creative-briefs.md` duplicated `tools/prompt-builders.md`** — both claimed to produce the brief for handing a visual concept to a human or generation tool, but prompt-builders.md is far more rigorous and was the one actually wired into the live workflow; creative-briefs.md was orphaned in practice. Rescoped to copy/concept fields only, deferring visual execution to prompt-builders.md — see `DECISION-LOG.md` for full reasoning.
5. **`ideation/visual-metaphors.md` unreachable outside the ideation workflow** — a routine visual request (not going through `workflows/creative-ideation.md`) never considered a conceptual visual metaphor before jumping into `tools/prompt-builders.md`'s execution-level reasoning. Added step 1b to `workflows/visual-creation.md` to close this gap.
6. **Folder READMEs didn't point to their own populated content** — `references/inspiration/README.md` and `references/competitors/README.md` gave generic "drop content here" instructions without mentioning `sources.md`/`tier-1.md` already sitting in the same folder. Both now point to the real files directly.

**Also fixed, smaller:**
- `templates/linkedin.md`'s Tone Notes still described the LinkedIn voice decision as unresolved after it had already been fixed with an interim default — updated to match current state.
- Added a missing `outputs/carousels/assets/README.md` placeholder, matching the pattern of every other `outputs/` subfolder.

**Checked, no issue found:** SKILL.md file map completeness (every real file accounted for, no phantom references), step-numbering sequence across all 12 workflow files and `tools/prompt-builders.md` (all clean and sequential), `strategy/platform-strategy.md` vs. `platforms/*.md` (cleanly scoped why/how split, no duplication), `settings.md`'s own verification notes (accurate and current), `memory/` folder wiring (referenced from 6+ files correctly).

**Updated:** `OPERATING-STATE.md`'s "What's Broken or Uncertain" section to reflect this audit's findings (previously only mentioned the earlier single circular-reference fix). New `DECISION-LOG.md` entries for this audit and the creative-briefs.md rescoping.

---
## 2026-08-27 (part 11) — OPERATING-STATE.md, DECISION-LOG.md, post-mortem workflow, Evidence Hierarchy + over-correction rules added; changelog pruned per founder request

Founder reviewed a harsh-edit pass and an external counter-proposal recommending structural additions over more features. Agreed the counter-proposal's 5 items were sharper than several of the harsh-edit's original 10 feature suggestions, and asked to build those instead — plus requested the changelog itself be pruned since it had grown large.

**Added:**
- `OPERATING-STATE.md` (new top-level file) — the skill's status screen: What's Confirmed / Still Hypothesis / Changed Recently / Needs Testing / Broken or Uncertain. Distinct from `README-USER.md` (to-do list) and `CHANGELOG.md` (change history) — this is "what's true right now," meant to be the fast-reorientation read after time away.
- `DECISION-LOG.md` (new top-level file) — tracks significant judgment calls (Decision → Why → Files affected → What would reverse it), distinct from `CHANGELOG.md`'s file-change record. Backfilled with the real major decisions from this project's history (HTML Studio scoping, proactive-generation rejection, campaign-bundle rejection, the circular voice-reference fix, the selective B2B-framework adoption, the full voice-system replacement, the scheduling-scope boundary, and the original Master Content System incorporation calls) rather than starting empty.
- `workflows/post-mortem.md` — classifies a single published post (Worked / Partially worked / Failed → why → what changes) immediately after real numbers come in. Explicitly not a duplicate of `workflows/performance-review.md`, which needs multiple classified posts to find a pattern in — post-mortem produces that input, performance-review turns accumulated input into a decision. Explicitly blocks itself from triggering structural change off one post, per the new over-correction rule.
- `SKILL.md` rules 15-16 — **Evidence Hierarchy** (observed performance data > direct feedback > repeated qualitative feedback > expert assumption > hypothesis) and **don't over-correct from a single data point** (no structural skill change from one post/one feedback instance without repeated evidence or strong direct feedback). Both made canonical here rather than left as separately-worded versions of the same idea scattered across files.

**Modified:**
- `strategy/goals.md`, `strategy/audience-strategy.md`, `workflows/performance-review.md` — each had already independently stated some version of "don't overreact to one data point" or an evidence-quality standard; all three now point at `SKILL.md` rules 15-16 as the canonical statement instead of restating it slightly differently each time.
- `workflows/performance-review.md` step 3 — now explicitly pulls from `workflows/post-mortem.md`'s accumulated single-post classifications when looking for patterns, rather than re-deriving each post's cause from scratch.
- `SKILL.md` — routing table and file map updated for `workflows/post-mortem.md`.
- `README-USER.md` — added `OPERATING-STATE.md` and `DECISION-LOG.md` to the Critical Files table.

**Deliberately not built, per founder's explicit preference for structure over features:** the harsh-edit's other 9 feature suggestions (session-briefing mode, visual-asset feedback loop, platform-deprecation procedure, first-90-days content-mix override, etc.) — the founder judged the skill already large enough and these four additions higher-leverage than more features. Available to revisit if a specific one becomes a real pain point in practice.

**Changelog pruned this session per explicit founder request** — see the confirmation and resulting state below.

---

**Prune record:** 14 earlier entries (2026-08-24 through 2026-08-27 part 10) were deleted from this file on 2026-08-27 per explicit founder request ("delete the changelog, it's getting huge"). Default prune depth applied (keep 1) since no specific count was given. If any of that history is needed again, it existed up through part 10 covering: initial format/ratio/tool-connection setup, the ideation engine build, `tools/prompt-builders.md`'s original build and v2-v4 iterations, `brand.md`'s full fill-in pass, the voice system replacement, competitor/inspiration research, the HTML/CSS Studio addition, and the visual-components file split. The full reasoning behind several of those is preserved in `DECISION-LOG.md`, which is not subject to this same pruning behavior.
