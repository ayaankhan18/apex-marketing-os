# DECISION LOG

Tracks *why* a significant judgment call was made, not just what changed — that's what `CHANGELOG.md` is for. Use this file when you need to know whether a past decision still holds, or what would actually justify reversing it. Newest first.

**When to add an entry:** a genuine judgment call — something with real alternatives that were considered and rejected, not a routine content edit. If it's just "added a new field to a template," that's `CHANGELOG.md`. If it's "chose X over Y for this reason, and here's what would make us switch," it belongs here.

---

## 2026-08-27 — `templates/creative-briefs.md` rescoped to copy/concept only, deferring visual execution to `tools/prompt-builders.md`

**Why:** a full pre-production audit found this file's original scope (a brief for handing visual concepts to either a human or a generation tool) directly duplicated what `tools/prompt-builders.md`'s Stage 2 fallback already does, more rigorously. `creative-briefs.md` was also orphaned in practice — nothing in the live `workflows/creative-ideation.md` → `content-creation.md` → `visual-creation.md` flow actually routed through it for visual execution; that flow already went straight to `prompt-builders.md`. Rather than delete the file, narrowed its job to the copy/concept fields (angle, hook, framework, core message) that `prompt-builders.md` doesn't cover, with a pointer to run `prompt-builders.md` separately for any visual component.
**Files affected:** `templates/creative-briefs.md`, `SKILL.md` file map description.
**What would reverse it:** if a real use case emerges where a single unified brief (copy + visual) genuinely works better than two separate outputs, worth reconsidering — but that's a workflow-friction observation to gather from actual use, not a reason to merge them back preemptively.

## 2026-08-27 — Full pre-production audit performed before go-live

**Why:** founder requested a full audit for duplications and wiring gaps before putting the skill into production use. Found and fixed 6 real issues: a second circular reference (`brand.md` Section 8 ↔ `strategy/cta-strategy.md` on link handling, same pattern as the earlier LinkedIn/Threads voice fix); `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/status-tracker.md`'s own instructions contradicting `SKILL.md` rule 7's exploratory-vs-tracked mode split; stale "Not yet defined" platform-status summaries in `brand.md` Section 10 (several platforms had real content already, and YouTube Shorts was missing from the list entirely); the `templates/creative-briefs.md` duplication above; `ideation/visual-metaphors.md` only reachable via the ideation workflow rather than routine visual requests; and a missing `outputs/carousels/assets/` placeholder folder.
**Files affected:** `brand.md`, `strategy/cta-strategy.md`, `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/status-tracker.md`, `templates/creative-briefs.md`, `templates/linkedin.md`, `workflows/visual-creation.md`, `references/inspiration/README.md`, `references/competitors/README.md`, new `outputs/carousels/assets/README.md`.
**What would reverse it:** N/A — these were bug fixes, not judgment calls with a live alternative. Logged here because the audit process itself (and the pattern of "circular references recur — check for this specifically next time") is worth remembering, per `OPERATING-STATE.md`.

## 2026-08-27 — HTML/CSS Studio kept as opt-in, not default/Tier-1

**Why:** AI image generators reliably garble embedded text/numbers in components (stat badges, comparison tables). An HTML+CSS rendering path solves this with guaranteed-correct text, but it's a fundamentally different medium (hand-composed layout) from AI generation (derive-then-generate) — treating it as a peer "tier" to Canva/Nano Banana would blur that distinction incoherently.
**Files affected:** `skills/apex-social/tools/mcp-requirements.md`, `tools/prompt-builders.md`, `templates/visual-components.md`, `templates/post-types.md`, `templates/promotional.md`.
**What would reverse it:** if AI image generators demonstrably stop garbling embedded text (a real capability shift, not a one-off good result), the entire rationale for a separate path disappears — worth revisiting the whole HTML Studio addition at that point, not just its default status.

## 2026-08-27 — Proactive visual generation rejected; ask before generating instead

**Why:** an external suggestion proposed auto-generating visuals in the same turn as copy, for any visual-format request. Rejected because it reverses the skill's existing default of not burning generation calls/tokens on unconfirmed drafts — the same principle behind the exploratory-vs-tracked output mode split.
**Files affected:** `workflows/content-creation.md` step 8.
**What would reverse it:** if the founder finds the extra confirmation step is friction rather than protection (e.g. always says yes anyway), worth switching to auto-generate — but that's a usage-pattern observation, not a one-off preference on a single post.

## 2026-08-27 — Full "campaign bundle" output-folder restructure rejected

**Why:** an external suggestion proposed reorganizing all of `outputs/` into per-topic folders to fix scattered multi-asset files. Rejected as disproportionate — the actual problem (mildly annoying to browse) didn't warrant restructuring a working system tied to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/status-tracker.md`. Used a lighter fix instead: shared filename prefixes across folders.
**Files affected:** `workflows/content-creation.md` step 10.
**What would reverse it:** if the filename-prefix approach turns out not to actually solve the findability problem in practice after real use, the fuller restructure is worth reconsidering — but only after the cheap fix has been given a real trial.

## 2026-08-27 — Circular voice-decision reference fixed with flagged interim defaults, not left unresolved

**Why:** `brand.md` Section 3 and `platforms/linkedin.md`/`platforms/thread.md` each pointed at the other to decide LinkedIn/Threads voice, so neither actually held an answer. Rather than leave it circular pending founder input, gave each platform file a labeled BRAND HYPOTHESIS default so content generation isn't blocked while confirmation is pending.
**Files affected:** `brand.md` Section 3, `platforms/linkedin.md`, `platforms/thread.md`.
**What would reverse it:** founder confirmation either way — either the suggested default becomes CONFIRMED, or the founder specifies something else entirely. Tracked in `README-USER.md` and `OPERATING-STATE.md`.

## 2026-08-27 — External B2B audience-strategy framework adopted selectively, not wholesale

**Why:** a detailed external framework (buying roles, buying jobs, evidence classification, objection libraries, etc.) was reviewed against the existing `strategy/audience-strategy.md`. Adopted: evidence classification, decision questions, objections, proof required, lightweight buying role. Rejected: full 7-role glossary, separate 7-stage buying-jobs framework (duplicates the extended awareness stages), content-objective/success-metric taxonomies (already owned by `strategy/goals.md`/`~/Downloads/Apex User/outputs/<brand_slug>/analytics/performance-log.md`), hardcoded external statistics (would go stale, aren't brand-specific).
**Files affected:** `strategy/audience-strategy.md`.
**What would reverse it:** if real client/lead data starts contradicting the adopted structure (e.g. buying roles turn out irrelevant to how the brand's actual deals happen), revisit — but per the Evidence Hierarchy (`SKILL.md`), that needs observed reality, not just a better-sounding framework.

## 2026-08-27 — Full 6-tone voice system replaced with Ayan Mode (base voice + 10 sub-modes)

**Why:** founder-directed replacement of the original tone-lookup-table system with a richer mode system, including dropping the earlier "write generically, no named-person attribution" call made when incorporating the original Master Content System doc. Two new modes (PERSONAL, PLAYFUL) added beyond the source material to cover storytelling/humor territory the original didn't include. HARSH mode scoped as internal-critique-only, never a published voice, since it would otherwise conflict with `brand.md`'s own no-attack rule.
**Files affected:** `templates/voice-tones.md`, new `templates/tone-autopicker.md`, plus every file that referenced the old tone names (`ideation/angle-matrix.md`, `strategy/cta-strategy.md`, `templates/post-types.md`, `tools/prompt-builders.md`, `brand.md`).
**What would reverse it:** this was a founder-directed replacement of a founder-directed system, not a hypothesis under test — would only change again on explicit founder direction, not from performance data alone (voice is brand identity, governed by `SKILL.md` rule 3a: never changes as a side effect of routine work).

## 2026-08-24 (approx.) — Scheduling/publishing kept out of scope

**Why:** this skill produces content and calendars but doesn't connect to actually publish/schedule it — a deliberate scope boundary, not an oversight.
**Files affected:** `skills/apex-social/tools/mcp-requirements.md` (no scheduling connector category), `README-USER.md`.
**What would reverse it:** an explicit founder request to add this scope — noted as available to reconsider in `README-USER.md`'s Connectors section, not something to drift into incrementally.

## (Earlier, from the original Master Content System incorporation)

**Decisions:** dropped the source doc's slash-command system (folded into natural-language routing), didn't build the source doc's SEO Optimization Engine (out of scope, social-only), reframed "CEO / Founder" as a decision framework rather than a persona (`workflows/team-collaboration.md`).
**Why:** consistency with how the rest of the skill already routes requests, and keeping Claude's role as recommending rather than claiming account authority.
**What would reverse it:** an explicit founder request to bring back any of these — none currently under consideration.
