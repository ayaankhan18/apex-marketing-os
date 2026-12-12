# Workflow: Content Creation

The step-by-step process for producing a single post, a small batch, or ad hoc content (not a full calendar — see `workflows/content-calendar.md` for that).

## Steps

1. **Hard Brand-First Gate (`No Brand = Setup First`):**
   - Run `python scripts/manage_brand.py --status`.
   - If `active_brand` is `null` or `brands/<brand_slug>/brand.md` is missing/unpopulated, **do not write copy yet**. Route immediately to `skills/apex-brand/workflows/onboarding-flow.md` (and `extract-from-source.md`) to build the brand container and cross-navigate their website and social profiles first.
   - If an active brand exists, read `brands/<brand_slug>/brand.md` and `brands/<brand_slug>/channels/brand-social.md`.
2. **First-Time Social Reference & Overlay Harvest Gate (`Setup Once, Use Forever`):**
   - Check if pending files exist in the dropzone (`~/Downloads/Apex User/dumping reference all/` or `dump/`). If files exist, run `python scripts/ingest_dump.py` first.
   - Inspect `~/Downloads/Apex User/reference/<brand_slug>/social/` and `brands/<brand_slug>/channels/brand-social.md`.
   - **If `reference/<brand_slug>/social/` is empty OR `brands/<brand_slug>/channels/brand-social.md` contains unpopulated `[placeholders]`:**
     - Notify the user upfront that you are performing the one-time live social reference harvest.
     - Launch `invoke_subagent(TypeName="browser", Model="flash")` on the brand's social profiles (or discover them from their website URL in `brand.md`).
     - Scroll their feed live, identify their **top 3–5 most liked, highest-engagement, most visually attractive posts/carousels/reels**, save the full breakdown into `~/Downloads/Apex User/reference/<brand_slug>/social/top-social-winners.md`, and populate `brands/<brand_slug>/channels/brand-social.md`. (If the brand is brand-new with 0 posts, harvest top posts from their #1 category competitor benchmark).
   - **If already populated:** Use `top-social-winners.md` and `brands/<brand_slug>/channels/brand-social.md` directly without repeating the browser harvest.
3. **Clarify the request** if ambiguous — what platform(s), what post type, is this original or repurposed from a blog post/existing asset. Don't default to the most complex interpretation; ask if genuinely unclear.
4. **Pick post type and template (Cross-Skill Consultation):**
   - Pick from `templates/post-types.md` (or `templates/technical-breakdowns.md` for authority teardowns).
   - **Consult `apex-strategy`:** Check `skills/apex-strategy/` for the core value proposition, positioning moats, and verified clinical claims from `claims_ledger.json`.
   - **Consult `apex-prompts`:** Whenever invoking a subagent (browser, image generator) or structuring a multi-engine creative prompt, format using Antigravity guidelines from `skills/apex-prompts/platforms/coding-agents/antigravity.md`.
5. **Write for the specific platform(s)** using the relevant file in `platforms/` — don't copy one caption unchanged across platforms; adapt length, tone, and format.
6. **Apply hashtags** per `strategy/hashtag-strategy.md` — Branded hashtag applied per `brands/<brand_slug>/channels/brand-social.md`, lowercase, rest chosen per topic.
7. **Apply CTA** per `strategy/cta-strategy.md` — matched to the post's actual purpose.
8. **Visual Sourcing & Memory Lookup (Zero-Stall Rule):**
   - **Check Stored Preferences First:** Inspect `brands/<brand_slug>/settings.json` under `"tool_preferences"`. If `deliverable_default: "visual_and_copy"` or a tool engine preference (`carousel_engine`) is set, proceed immediately into `workflows/visual-creation.md` without asking questions.
   - **Interactive Clarification via `ask_question`:** If the user's deliverable scope or preferred design tool is genuinely ambiguous and no brand default exists, trigger Antigravity's native `ask_question` popup (never print a long text questionnaire):
     - *Deliverable Scope:* Visual Assets (Carousel / Post Graphic) + Ready-to-Post Captions vs. Visual Graphics Only vs. Copy Only.
     - *Design Tool:* Canva vs. HTML/CSS Studio vs. Nano Banana vs. Photoshop.
     - *Tool Memory:* "Always remember as the default design tool for this brand" vs. "Use just for this request".
   - **Persist Selection:** If "Always" is selected, save immediately to `brands/<brand_slug>/settings.json` via `python scripts/manage_brand.py --set-tool-preference carousel_engine <tool>`. Future requests will execute directly without asking.
   - Proceed into `workflows/visual-creation.md` using the selected or defaulted engine.
9. **Run `compliance/checklist.md`** if the post makes a claim, involves a partnership/comparison, uses a sourced image, or is a technical-breakdown format (run Section 6 in that case) — flag any failure to the user rather than editing around it quietly.
10. **Save output** to the user workspace `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/social/` (with internal test copy in `.agents/training-output/<brand_slug>/<project_slug>/social/`) with a clear filename, then present the file(s) to the user. **When a single post has multiple asset files** (e.g. copy and visual/HTML export), give them the same filename prefix (e.g. `2026-08-ai-content-paradox-copy.md`, `2026-08-ai-content-paradox-slides.html`) so they're easily linked as a set.
11. **Log it, per Section 9 Architecture.** A single draft or a set of options being explored doesn't need `status-tracker.md` yet — just save and present. Only add a status-tracker row once something is actually picked, approved, or scheduled. Provide a direct link to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/`.

## Optional: A/B Hook Variants

Only when the user explicitly asks for this (e.g. "give me a few hook options," "A/B test the opener") — not by default. Generate 2-3 different opening hooks/angles for the same post, each taking a genuinely different angle (not just reworded phrasing of the same idea), and let the user pick or combine.

## Building On a Past Winner

If the user references a specific high-performing past post ("make something like the one that did really well," "give me a variant of X"), don't just copy its topic — extract what actually made it work (tone, structure, hook style — cross-check `~/Downloads/Apex User/outputs/<brand_slug>/analytics/performance-log.md`'s Patterns & Learnings if it's been logged there) and keep that DNA while varying the topic/example. Offer 2-3 variants if the user wants options to test, same as the A/B hook variant process above.

## Before Saving: Auto-Wired `apex-simulation` 3-Second Scroll Test & Multi-Brand Guard

Before Step 10 (saving to disk), run an automatic internal simulation pass using `skills/apex-simulation/personas/skeptical-buyer.md` and `media-buyer.md`:
- **3-Second Scroll-Stopper Check:** Read Line 1 / Slide 1 as a busy, cynical buyer in `<brand_slug>`'s ICP. Would they stop scrolling in 3 seconds? If the hook is abstract or generic, rewrite it using a concrete mechanism from `~/Downloads/Apex User/reference/<brand_slug>/social/top-social-winners.md` before saving.
- **Multi-Brand Isolation Check:** Confirm that every SKU name, packshot (`~/Downloads/Apex User/reference/<brand_slug>/products/`), claim (`brands/<brand_slug>/claims_ledger.json`), and CTA strictly belongs to `<brand_slug>` with zero cross-brand hallucination.
- **Human Voice & Platform Fit:** Does this sound like a human practitioner wrote it, match the requested tone (`templates/voice-tones.md`), and respect platform length limits?

## When the request is a batch (e.g. "5 ideas about X")

Run steps 1–9 for each (skip separate save/log until there's a clear favorite direction — see below), but it's fine to present multiple options in one file/response rather than one file per idea.

Once the user picks a favorite (or approves multiple), save and log those per steps 10–11 — don't log every unpicked option in the status tracker.

## Before Finalizing Any Draft

Check `brands/<brand_slug>/memory/feedback_log.jsonl` for standing corrections that apply to this content type/platform — treat active entries there as non-negotiable rules.
