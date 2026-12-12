---
name: apex-social
description: Universal social media operating system for Apex Marketing OS brands — captions, full posts, carousels, reels/video scripts, threads, LinkedIn long-form, promo posts, image/design briefs, content strategy, and content calendars across Instagram, X/Twitter, LinkedIn, Facebook, Threads, and TikTok. Use for any request to plan, draft, strategize, or repurpose social content across channels, review performance, or match brand voice on a piece of content.
metadata:
  tier: domain-skill
  canonical_dir: skills/apex-social/
---

# Apex Social Media Operating System

This is the operating system for all organic social media work. It does not contain hardcoded copy itself — it routes deterministically to the right workflow, template, ideation framework, or platform playbook depending on what is being asked. Everything brand-specific lives in the active brand container (`brands/<brand_slug>/brand.md` and `brands/<brand_slug>/channels/brand-social.md`); client references live in `~/Downloads/Apex User/reference/` and creator training exemplars in `.agents/training-references/social/`; all client deliverables save directly to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/social/` (with internal test sandbox in `.agents/training-output/<brand_slug>/<project_slug>/social/`); and governance logs reside in `governance/apex-social/`.

## Contents
- [Standing Rule 0: Upstream Strategic Contract Inheritance](#standing-rule-0-upstream-strategic-contract-inheritance)
- [Autonomous Natural Language Intent Triggers (Zero-Command Execution)](#autonomous-natural-language-intent-triggers-zero-command-execution)
- [File Map](#file-map)
- [Routing: Which Workflow Applies](#routing-which-workflow-applies)
- [Always True, Regardless of Workflow](#always-true-regardless-of-workflow)
- [When to Activate](#when-to-activate)
- [Anti-Patterns](#anti-patterns)

## Standing Rule 0: Upstream Strategic Contract Inheritance
Before formulating creative angles or post copy from scratch, check `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/strategy/handoff-briefs/handoff-social.md` (or internal `.agents/training-output/<brand_slug>/<project_slug>/strategy/handoff-briefs/handoff-social.md`). If an approved upstream strategic contract exists:
1. **Inherit Strategic Directives:** Adopt the strategic North Star message, target ICP emotional truth, and approved narrative angles.
2. **Mandatory Proof Points:** Weave in the verified lab/customer proof mechanisms mandated by the strategy dossier.
3. **Funnel Alignment:** Preserve the specific funnel objective (TOFU discovery, MOFU authority teardown, or BOFU friction removal).
Never formulate disconnected, ad-hoc social hooks that contradict an approved strategic blueprint.

## Autonomous Natural Language Intent Triggers (Zero-Command Execution)

Do NOT wait for the user to type `/social:*` commands. Whenever the user expresses natural language intent, immediately map to the workflow:
- *"Draft a carousel for Instagram/LinkedIn"* $\rightarrow$ `workflows/content-creation.md` + `templates/carousel.md`
- *"Write a LinkedIn post about [topic]"* $\rightarrow$ `workflows/content-creation.md` + `templates/linkedin.md`
- *"Give me a video or Reel script"* $\rightarrow$ `workflows/video-scripting.md` + `templates/reels.md`
- *"Help me brainstorm angles or hooks"* $\rightarrow$ `workflows/creative-ideation.md`
- *"Create a weekly social calendar"* $\rightarrow$ `workflows/content-calendar.md`
- *"Adapt this message for Twitter/Threads/LinkedIn"* $\rightarrow$ `workflows/cross-posting.md`
- *"Audit what competitors are posting"* $\rightarrow$ `workflows/competitor-analysis.md`


## File Map

```
ideation/                  Zero-reference creative engine — angles, hooks, frameworks, visual concepts
  angle-matrix.md            12 narrative angles, when each fits, what they pair with
  hook-taxonomies.md         Psychological hook mechanisms with real example lines
  storytelling-frameworks.md PAS, Before-After-Bridge, Epiphany Bridge, Problem-Promise-Proof-Proposal, compressed Hero's Journey
  visual-metaphors.md        Creative concept brainstorming for visuals/video
  visual-hooks.md            0-3 second visual pattern-interrupt catalog for video/carousel opens
strategy/                  The "why" — content mix, platform priority reasoning, hashtag/CTA logic, audience segments
  content-strategy.md, platform-strategy.md, hashtag-strategy.md,
  cta-strategy.md, audience-strategy.md
  conversion-funnels.md      TOFU/MOFU/BOFU mapping — which funnel stage a piece of content serves and what happens after engagement
  goals.md                  Numeric KPI targets per platform + review cadence — the "what does good look like"
templates/                 The "how" — structural templates per content format
  post-types.md             Index + structure library (24 post skeletons) + quote/insight + engagement templates
  voice-tones.md             Base voice + sub-modes, no default — what brand profile points to
  tone-autopicker.md         Reasoning system for which mode(s) to use on a given piece of content, and why
  reels.md                   Shoot-ready script format (all video styles use this base format)
  video-styles.md            Video sub-type index: UGC, cinematic, screen-record/tutorial, talking-head, meme/trend-jack, animated
  creative-briefs.md         Brief format for the copy/concept side of novel Frontier/Hybrid ideas
  technical-breakdowns.md    Practitioner-proof formats per pillar (code/checkout/design/ad teardowns)
  carousel.md, linkedin.md, threads.md, promotional.md
  visual-components.md       Shared visual-anchor component vocabulary (split-card, metric badge, quote block, etc.)
  calendar.md                Calendar fields/format
platforms/                 Per-platform playbooks (norms, cadence, do's/don'ts)
  instagram.md, linkedin.md, facebook.md, x.md, thread.md, youtube-shorts.md
workflows/                  Step-by-step processes for each type of request
  content-creation.md, content-calendar.md, competitor-analysis.md,
  trend-research.md, visual-creation.md, video-scripting.md,
  cross-posting.md, performance-review.md, post-mortem.md, team-collaboration.md,
  creative-ideation.md       Mode selector (Frontier/Anchor/Hybrid) — the ideation engine's entry point
  creative-lab-experiment.md Compliance + logging pass for Frontier/Hybrid content specifically
tools/                     External tool connections
  mcp-requirements.md        MCP/generation-tool fallback chains for image, video, and research
  prompt-builders.md         Two-stage Creative Director + Prompt Builder system
compliance/                Pre-publish guardrails
  checklist.md               Claims, disclosure, licensing, competitor content, brand safety
settings.md                Quick-reference numbers: aspect ratios/dimensions, platform priority, content-length limits
```

## Routing: Which Workflow Applies

Read the request and route to the matching workflow file for the step-by-step process. Don't try to hold the whole process in working memory from this file — go read the workflow file, it has the actual steps.

| The user is asking for... | Go to |
|---|---|
| Brainstorming angles/hooks, "something new," a cold-start topic with no reference | `workflows/creative-ideation.md` |
| A single post, caption, or small batch of content ideas (direction already known) | `workflows/content-creation.md` |
| A video/Reel/Short script | `workflows/video-scripting.md` (routes to the right style in `templates/video-styles.md`) |
| One message adapted across multiple platforms at once | `workflows/cross-posting.md` |
| A posting schedule / content calendar | `workflows/content-calendar.md` |
| A comparison against competitor accounts | `workflows/competitor-analysis.md` |
| What's trending / current trend research | `workflows/trend-research.md` |
| A visual, graphic, or design brief | `workflows/visual-creation.md` |
| Classifying how one specific published post did (worked/partially/failed) | `workflows/post-mortem.md` |
| Reviewing how content performed / adjusting strategy from data | `workflows/performance-review.md` |
| Conflicting input from multiple people on the same content | `workflows/team-collaboration.md` |

If the request is ambiguous (e.g. "help with our Instagram"), ask what specifically is needed rather than guessing which workflow to run.

## Always True, Regardless of Workflow

1. **Hard Brand-First Gate (`No Brand = Setup First`):** Check `brands/.active_brand.json` (`python scripts/manage_brand.py --status`). If `active_brand` is `null` or `brands/<brand_slug>/brand.md` is missing or contains unpopulated template placeholders, **STOP immediately** and route to `skills/apex-brand/workflows/onboarding-flow.md` (and `extract-from-source.md`) to construct the brand container first. Never write generic social content with guessed brand facts.
2. **First-Time Social Reference & Overlay Harvest Gate (`Setup Once, Use Forever`):**
   - Check `~/Downloads/Apex User/reference/<brand_slug>/social/` and `brands/<brand_slug>/channels/brand-social.md`.
   - **If `reference/<brand_slug>/social/` has no reference exemplars OR `brands/<brand_slug>/channels/brand-social.md` still has unfilled `[placeholders]` (First-Time Run):**
     1. Tell the user upfront: *"Before drafting your first social post for `<Brand Name>`, I will inspect your live social media profiles to capture how you post, save your highest-engagement winners into `~/Downloads/Apex User/reference/<brand_slug>/social/top-social-winners.md`, and configure `brands/<brand_slug>/channels/brand-social.md` so we only do this once."*
     2. Launch the live `browser` subagent (`invoke_subagent(TypeName="browser", Model="flash")`) on the brand's Instagram / LinkedIn / X profiles (or discover them from the brand's website). If the brand is pre-launch with 0 posts, harvest top posts from their #1 category competitor benchmark.
     3. Save the top 3–5 most-liked, highest-engagement posts (hook structure, visual layout, color tokens, caption rhythm, CTA mechanic) into `~/Downloads/Apex User/reference/<brand_slug>/social/top-social-winners.md` and populate `brands/<brand_slug>/channels/brand-social.md`.
   - **If Already Populated (`READY`):** Skip setup completely and read `brand.md`, `brands/<brand_slug>/channels/brand-social.md`, and `~/Downloads/Apex User/reference/<brand_slug>/social/top-social-winners.md` directly.
   - **On-Demand Future Refresh:** If the user ever asks to update or refresh their social references, route to `skills/apex-brand/workflows/update-brand.md` (Mode B).
3. **Adapt Per Platform — Never Copy-Paste:** Check the relevant file in `platforms/`. For coordinated multi-platform releases, use `workflows/cross-posting.md`.
5. **Check Brand Memory for Standing Feedback:** Check `../../brands/<brand_slug>/memory/feedback_log.jsonl` for standing corrections before finalizing any content — treat active entries as hard constraints.
6. **Run Compliance Checklist:** Run `compliance/checklist.md` before marking anything `Approved` if it involves a claim, partnership, comparison, or sourced asset. Verify claims against `../../brands/<brand_slug>/claims_ledger.json`.
7. **Auto-Wired `apex-simulation` 3-Second Scroll-Stopper & Multi-Brand Guard (Pre-Save Gate):**
   - Before saving any social post, carousel, or video script, run an internal **Skeptical Buyer 3-Second Scroll Test** (`skills/apex-simulation/personas/skeptical-buyer.md` & `media-buyer.md`):
     1. *Scroll-Stopper Check:* Would a skeptical buyer in `<brand_slug>`'s ICP stop scrolling in 3 seconds on Line 1 / Slide 1? If the hook feels generic or abstract, silently redline and rewrite it using a tension-driven pattern from `~/Downloads/Apex User/reference/<brand_slug>/social/top-social-winners.md`.
     2. *Multi-Brand Isolation Check:* Verify that 100% of product names, claims, colors, logo, and references belong strictly to the active `<brand_slug>` (zero bleed from any other brand in `brands/`).
8. **Save Deliverables Upfront:** Save deliverables as files directly in `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/social/` (and visual briefs in `assets/`), update `status-tracker.md`, then provide a single direct link to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/` so the user can open their deliverable with one click.
9. **Brand Learning & Winner Promotion Loop (`Multi-Brand Isolated`):**
   - When the user gives corrections, record them via `python scripts/manage_memory.py add --brand <brand_slug> ...`.
   - When the user says a post performed well or asks to save it as a reference winner (*"promote this to our winners"*), run:
     `python scripts/manage_memory.py promote-winner --brand <brand_slug> --channel social --title "<Title>" --hook "<Hook>" --file "<DraftPath>"`
     which appends it strictly to `~/Downloads/Apex User/reference/<brand_slug>/social/top-social-winners.md`.
9. **Check Settings:** Check `settings.md` for aspect ratios, platform priority, and length limits.
10. **Check Tools:** Check `tools/mcp-requirements.md` before assuming external tools (e.g. image generation) are available.
11. **Evidence Hierarchy:** When sources of information conflict, resolve in this order: **observed performance data** (`strategy.md`) > **direct founder feedback** (`feedback_log.jsonl`) > **repeated qualitative feedback** > **industry assumptions** > **AI inference**.
12. **Skill Governance:** All versioning, platform algorithm changes, and structural decisions are logged in `../../governance/apex-social/` (`CHANGELOG.md`, `DECISION-LOG.md`, `OPERATING-STATE.md`).

---

## When to Activate

- Planning or drafting Instagram/LinkedIn carousels, short-form video/Reel storyboards, X threads, LinkedIn posts, or multi-platform content calendars.

## Anti-Patterns

- Never cross-post identical copy across platforms without adapting to platform format and character limits.
- Never use pure text-to-image prompts to hallucinate branded physical product bottles or packaging.
