# README — For You (Not Claude's Reference)

This file tracks two things: what this skill still needs from you, and where to look for a history of changes. It's meant to be the one file you check periodically, not something Claude reads to do its job.

For a log of every change made to the skill itself (what/where/why), see `CHANGELOG.md`.

---

## Still Needed From You

### High priority — blocks real output quality
- [ ] **`brand.md` Section 6 — Sample Captions.** Still needs 2-4 real, published captions once some exist. This is the strongest possible voice reference once filled — worth prioritizing after the first few real posts go out.
- [ ] **Connect the tools you want to use.** See the **Connectors** section below for the full checklist of every connector this skill knows about, what each is for, and whether it's currently connected.
- [ ] **LinkedIn and Threads voice decision.** `platforms/linkedin.md` and `platforms/thread.md` each carry a suggested interim default (founder-led voice for LinkedIn long-form, X-mirrored for Threads) — flagged as BRAND HYPOTHESIS, not confirmed. Confirm or correct these; `brand.md` Section 3 was pointing back to these files without either actually holding a real decision, which has now been fixed so at least one place holds a real (if provisional) answer.
- [ ] **Platform-mechanic claims (X's Bookmarks weighting, LinkedIn dwell-time penalties, YouTube's VVSA metric)** — still deliberately not added to `settings.md`/`platforms/*.md`. An earlier audit stated these as fact without sourcing, and some platform-algorithm folklore is wrong or stale. Say "verify the platform claims" when you want a real search pass on these before they go into files this skill treats as ground truth.

### Connectors — what's listed in `tools/mcp-requirements.md`, and whether it's connected

This is every tool this skill currently knows how to use, pulled straight from `tools/mcp-requirements.md`, so you can see the full list in one place and decide what to actually connect. Check the ones you want, tell me if you want any removed/swapped, and I'll update `tools/mcp-requirements.md` accordingly.

**Image Generation / Design** (used by `workflows/visual-creation.md`)
- [ ] Canva — best for finished, templated, on-brand graphics (carousels, quote cards, promo graphics)
- [ ] Nano Banana — current default for original AI-generated visuals (illustrations, abstract concepts, stat visuals)
- [ ] GPT Image 2 — secondary AI image-generation option
- Fallback if none connected: design brief only, no image produced

**Video Generation / Editing** (used by `workflows/video-scripting.md`, for Cinematic and Animated/Motion-Graphics styles only — other styles are filmed by a person)
- [ ] Higgsfield — current default, strong for stylized/effects-driven, social-native video
- [ ] Veo — fallback if Higgsfield isn't connected, strong general video-generation quality
- Nano Banana (already listed above) also covers individual frames/storyboard stills for previsualization
- Fallback if none connected: script + shot-list/brief only

**Research / Trends** (used by `workflows/trend-research.md`, `strategy/content-strategy.md`)
- [ ] Any research/social-listening MCP tool — optional, web search (built-in, no connection needed) is the default and generally sufficient

**Scheduling / Publishing**
- Not connected by design — this skill produces content and calendars but doesn't publish/schedule directly (deliberate scope decision, see `CHANGELOG.md` 2026-08-24). Say the word if you want this reconsidered.

*Note: I can't see your actual connector settings — check the boxes above yourself based on what's really connected in your Claude environment, and let me know if the list itself needs a tool added, removed, or reprioritized.*

### Critical Files — the ones that actually run this skill

Not every file in the skill matters equally. These are the ones where a stale or wrong entry has the widest ripple effect — worth knowing which files to think about first when something feels off, and worth a periodic look even when nothing seems wrong. Cadence is a suggestion, not a rule — a real business change (new positioning, a rebrand, a platform overhauling its algorithm) is always a reason to revisit early, regardless of schedule.

| File | Why it's critical | Review cadence | Last updated |
|---|---|---|---|
| `OPERATING-STATE.md` | The status screen — what's confirmed, what's hypothesis, what changed, what needs testing, what's broken. Read this first when picking work back up. | After any session with a meaningful state change | 2026-08-27 |
| `DECISION-LOG.md` | Records *why* significant judgment calls were made and what would justify reversing them — distinct from `CHANGELOG.md`'s file-change record. | Whenever a genuine judgment call is made (not routine edits) | 2026-08-27 |
| `SKILL.md` | The router — every workflow and file map lives here; a stale path or step number here breaks navigation for everything else. | As-needed, whenever a file is added/removed/restructured | 2026-08-27 |
| `brand.md` | Single source of truth for identity, audience, voice, visual identity — nearly everything else in the skill defers to this file rather than duplicating it. | 6–12 months (identity should be stable; revisit sooner only for a real positioning change) | 2026-08-27 |
| `settings.md` | Platform specs (aspect ratios, length caps, priority order) — these genuinely go stale as platforms update features. | 3–6 months | 2026-08-27 |
| `tools/mcp-requirements.md` | Which tools are actually connected and in what priority — wrong info here means content generation silently falls back to a worse option (or nothing) without anyone noticing why. | Whenever a connector is added/removed; spot-check quarterly | 2026-08-27 |
| `templates/voice-tones.md` | Defines the 10 voice modes — this is the brand's actual voice mechanics, not a cosmetic setting. | 6–12 months, alongside `brand.md` | 2026-08-27 |
| `templates/tone-autopicker.md` | Decides *which* voice mode applies to a given piece of content — if this drifts out of sync with `voice-tones.md`, content starts picking the wrong voice silently. | Alongside `voice-tones.md` | 2026-08-27 |
| `strategy/goals.md` | Defines what "good performance" actually means — has its own internal review cadence (weekly/monthly/quarterly), see that file directly. | See file's own Review Cadence section | 2026-08-27 |
| `strategy/content-strategy.md` | The core pillar angles content actually pulls from. | Quarterly | 2026-08-27 |
| `strategy/audience-strategy.md` | Who content is actually written for — most fields are HYPOTHESIS-labeled and expected to firm up over time as real data comes in. | Quarterly for problems/objections/proof; 6–12 months for the core segments themselves | 2026-08-27 |
| `compliance/checklist.md` | The pre-publish safety net — claims substantiation, disclosure, technical accuracy. Getting this wrong risks real credibility/legal exposure, not just an off-brand post. | 6–12 months, or immediately if a platform disclosure rule or a claims-related issue comes up | 2026-08-26 |
| `tools/prompt-builders.md` | The image/video prompt-generation system — depends on `brand.md` Section 5 and `tools/mcp-requirements.md` staying accurate; drifts out of date if either changes without this being checked. | Whenever brand visual identity or connected generation tools change | 2026-08-27 |
| `platforms/*.md` (6 files) | Per-platform playbooks — formats, caption norms, do's/don'ts. Platforms change faster than most other parts of this skill. | 3–6 months | 2026-08-27 |

### Medium priority — improves output over time, not blocking
- [ ] **`strategy/audience-strategy.md` — HYPOTHESIS-labeled fields.** Most fields per segment (business problems, decision questions, objections, discovery behavior) are labeled HYPOTHESIS rather than CONFIRMED — reasonable working assumptions, not verified brand-specific data. Worth a read-through whenever you have a clearer picture of actual client conversations/leads, so real evidence can replace the hypothesis rather than the file just staying a best-guess forever.
- [ ] **Real reference material** — drop creator exemplar posts into `.agents/training-references/social/` or client material into `~/Downloads/Apex User/reference/`. The system defaults to generic guesses without these.
- [ ] **Visual references** — example designs/screenshots into `~/Downloads/Apex User/reference/` if you want Claude's design briefs to match a specific look.
- [ ] **Posting cadence per platform** — every file in `platforms/` (Instagram, LinkedIn, X, Facebook, Threads, YouTube Shorts) has a blank Posting Cadence section, left blank deliberately per your call — Claude will reason a sensible cadence from context/memory as real posting history builds up rather than needing this pre-filled. Also tracked in `settings.md` Section 4.

### Ongoing — not a one-time task
- [ ] **Fill `~/Downloads/Apex User/outputs/<brand_slug>/analytics/performance-log.md`** after posts go live — comments, views, likes, saves, CTR, whatever you're tracking. Claude can't spot patterns without this data. No fixed schedule; update whenever you have numbers.
- [ ] **Use `brands/<brand_slug>/memory/feedback_log.jsonl`** — when you reject or heavily edit something Claude produces, a quick "why" (even one line) prevents the same mistake next time.

---

## How the memory/learning system works (quick reference)

- Claude may ask "should I save this?" when something in a conversation seems worth remembering.
- You can also just say **"save this to memory"** at any point and it gets logged immediately, no back-and-forth.
- Claude also reviews and updates `brands/<brand_slug>/memory/feedback_log.jsonl` on its own after sessions where something relevant came up — you don't have to trigger every update yourself.

---

## Standing rule

Claude will never silently create or change files inside this skill. Any structural change gets proposed first (what, why, where) and waits for your go-ahead. This file and `CHANGELOG.md` are how you audit that over time.

*Last updated: 2026-08-27*
