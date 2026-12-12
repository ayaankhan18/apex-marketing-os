# OPERATING STATE

The skill's status screen — read this first when picking work back up after time away, or when you want a fast read on where things actually stand. Not a to-do list (that's `README-USER.md`) and not a change history (that's `CHANGELOG.md`) — this is "what's true right now."

**Update trigger:** review and update this file whenever a session produces a meaningful state change (a hypothesis gets confirmed, something breaks, a new open question surfaces) — not after every small edit. If in doubt whether something belongs here, it probably belongs in `CHANGELOG.md` instead; this file stays short on purpose.

*Last updated: 2026-08-27*

---

## What's Confirmed

- Brand identity, voice (Ayan Mode + 10 sub-modes), audience list, visual identity (`brand.md` Sections 1-5, 7-8) — founder-supplied or founder-confirmed.
- 4 Tier-1 competitors and 3 inspiration sources, with verified real website links (`brand.md` Section 9, `references/competitors/`, `references/inspiration/`).
- `strategy/goals.md` targets — approved as a working benchmark, not yet validated against real performance data (none exists yet).
- `settings.md` platform specs — spot-checked and corrected once (IG carousel cap, IG Reels length) against real current sources.

## What's Still Hypothesis

- Every 🔶/HYPOTHESIS-labeled field in `strategy/audience-strategy.md` (business problems, decision questions, objections, discovery behavior per segment) — reasonable working assumptions, not validated brand-specific data.
- LinkedIn and Threads voice decisions (`platforms/linkedin.md`, `platforms/thread.md`) — interim defaults suggested, not founder-confirmed.
- 3 platform-mechanic claims from an early audit (X Bookmarks weighting, LinkedIn dwell-time penalties, YouTube VVSA) — deliberately never added anywhere, still unverified.

## What Changed Recently

See `CHANGELOG.md`'s last 2 entries for the full detail (per `SKILL.md` rule 13). At a glance: the visual-prompt system (`tools/prompt-builders.md`) picked up art-direction depth (visual hierarchy, environment layering, optional photography detail, a pre-output QC check); an HTML/CSS Studio option was added for exact-text-precision visuals, scoped narrowly and never default; `templates/visual-components.md` was split out of `carousel.md` once it became cross-format.

## What Needs Testing

- Whether Design Briefs from `tools/prompt-builders.md` actually pick up `brand.md` Section 5's real values correctly now that it's filled in (was previously flagged as unfilled — never confirmed working end-to-end since).
- Whether the HTML/CSS Studio's broadened trigger condition (any format needing exact embedded text, not just carousels) actually gets offered at the right moments in practice, or under/over-fires.
- The LinkedIn/Threads voice interim defaults, once real posts go out under them.

## What's Currently Broken or Uncertain

- Nothing currently known-broken as of the full pre-production audit (2026-08-27). That audit found and fixed: a second circular reference (`brand.md` Section 8 and `strategy/cta-strategy.md` each pointed at the other for link-handling, mirroring the earlier voice-decision circularity); a contradiction between `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/status-tracker.md`'s own instructions and `SKILL.md` rule 7's exploratory-vs-tracked mode split; stale "Not yet defined" platform-status language in `brand.md` Section 10 for platforms that actually do have real content, plus a missing YouTube Shorts entry; an orphaned/duplicative `templates/creative-briefs.md` that overlapped with `tools/prompt-builders.md`'s more rigorous system without either file acknowledging the other; and `ideation/visual-metaphors.md` being reachable only through the ideation workflow, never through a routine visual request. All fixed same-session — see `CHANGELOG.md`'s latest entry for the full list.
- `references/<brand_slug>/` and `references/visual-references/` are still empty — not broken, but every workflow that checks them will find nothing until real posts/designs exist.

---

*Maintained per `SKILL.md`'s Always True rules — see rule on Evidence Hierarchy and rule on avoiding over-correction from single data points for the philosophy behind how items move between the sections above.*
