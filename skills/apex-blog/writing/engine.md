# Writing Engine — SEO/AI-Citation Structure

One module, two entry points. The rules below are identical either way — only Step 2 (input handling) branches. This exists so the shared 90% (structure, SEO rules, voice, checks, output shape) lives in exactly one place and never drifts out of sync between the two paths.

## Contents
- [Which branch am I on?](#which-branch-am-i-on)
- [Layers that never trade off against each other](#layers-that-never-trade-off-against-each-other)
- [Step 1 — Tone](#step-1-tone)
- [Step 2 — Input (branch here)](#step-2-input-branch-here)
- [Step 2.5 — Author profile](#step-25-author-profile)
- [Step 3 — Structure (always this exact order, inside the article body)](#step-3-structure-always-this-exact-order-inside-the-article-body)
- [Step 3.5 — Competitor diff (right before finalizing structure/angle)](#step-35-competitor-diff-right-before-finalizing-structureangle)
- [Step 4 — SEO/AI-citation requirements](#step-4-seoai-citation-requirements)
  - [Hyperlink logic (internal + external)](#hyperlink-logic-internal-external)
- [Step 5 — Sentence rhythm](#step-5-sentence-rhythm)
- [Step 5.25 — Word count and CTA placement](#step-525-word-count-and-cta-placement)
- [Step 5.5 — Claim strength check](#step-55-claim-strength-check)
- [Step 5.75 — The skeptical reader test](#step-575-the-skeptical-reader-test)
- [Step 5.8 — AI-detection self-check](#step-58-ai-detection-self-check)
- [Step 6 — FAQs](#step-6-faqs)
- [Before output — final pass](#before-output-final-pass)
- [Critique](#critique)
- [Handoff to Output stage](#handoff-to-output-stage)

## Which branch am I on?

- **Branch A — Report given:** the founder already handed over research, notes, or an outline (either pasted directly, or produced by this skill's own `research/trends.md` + `topic-selection/criteria.md` stages). Skip straight to drafting using that material as the source pool.
- **Branch B — Topic only:** the founder gave just a topic (e.g. "write a blog on web development") with no report/notes. Trigger `research/trends.md` first to find the angle and gap, then write from that — treat the research stage's output as Branch A's source pool from here on. Web search during writing is still allowed for fact-checking narrow details as they come up.

Either way, by the time actual drafting starts, there is always a source pool — the only difference is whether the founder supplied it or the pipeline generated it first.

---

## Layers that never trade off against each other

**Layer A — Structure (fixed, below).**
**Layer B — Voice (fixed).** Pull the confirmed tone from `writing/tones/ayan-mode.md` before drafting. Do not invent tone rules — that file is the source of truth for sentence patterns, banned phrases, and how emotion should read. If that file is somehow unavailable, fall back to: plain words, no corporate transitions ("furthermore/moreover/in conclusion"), no jargon ("synergy/optimize/unleash/empowerment"), bolded phrases inside natural sentences, emotion that reads real not performed.

**How they resolve when they seem to pull apart:** satisfy the structural rule using the confirmed tone's own sentence patterns — never generic ones.
- Definition H2 in *Personal Experience* tone: "SEO taxonomy is basically how you sort your site so it makes sense — I learned this the hard way after mine turned into a junk drawer."
- Same rule in *Bold Contrarian* tone: "Everyone treats SEO taxonomy like some technical mystery. It's not — it's just refusing to let your site turn into a junk drawer, and most people never even try."

Same rule, different voice — every time.

**One rule that never bends regardless of tone:** every factual claim falls into exactly one of two buckets — **sourced** (traceable to real, checkable research) or **opinion/observation** (clearly framed as the writer's own reasoning). Nothing sits in between, sounding sourced without being sourced. A sourced stat keeps the format "[fact] — Source: [Name, Year]" — personality lives in the sentence around the stat, never inside the citation. A number that isn't independently verifiable never gets a fake citation — rewrite as an explicit estimate or drop it (see Step 4).

**Banned openers:** never open a sentence, paragraph, or section with "In today's world," "When it comes to," "It's no secret that," "In the ever-evolving landscape of," or close variants.

---

## Step 1 — Tone
Don't ask the founder to pick a tone. Load `writing/tones/ayan-mode.md` and select whichever tone in that file best fits the topic and supplied material. State the pick and a one-line reason, then proceed straight to drafting — no confirmation wait.

**Exception:** if the founder already stated a tone/mode in their first message ("write this HARSH"), use that instead and state it back in one line.

## Step 2 — Input (branch here)

**Branch A (report given):**
- Pull topic, angle, and key points from whatever's handed over — messy notes, half-outline, rough paragraphs. Don't require it cleaned up first.
- If `topic-selection/criteria.md` already produced a chosen topic + angle, use that directly instead of re-deriving it.
- Whatever material exists here is the source pool — every factual claim must trace to it, to something verified via search, or be marked as observation.

**Branch B (topic only):**
- Run `research/trends.md` (checking `memory/` to avoid repeat topics) to establish the angle and gap first.
- Work directly from the topic + that research. Everything else comes from your own knowledge plus narrow, as-needed web search — confirm a specific stat/tool/benchmark right when you're about to state it, not as an upfront open-ended sweep.

**Both branches — ask only if genuinely missing and blocking:**
- primary category/subcategory (usually obvious from the active brand's core service lines)
- whether real images/screenshots exist to place, or generic suggestions are fine
- which author profile to use (Step 2.5) if ambiguous

(Word count no longer needs asking by default — see `writing/settings.md`'s tier logic. Only ask if the topic genuinely doesn't fit any tier cleanly.)

## Step 2.5 — Author profile
Pull name, role, bio, and social links (LinkedIn, GitHub, Twitter/X, website) from the active `brand.md`. That file may hold multiple author profiles with notes on when to use each — match by topic fit. If ambiguous, use the primary author defined in `brand.md`. Never invent author details not present in `brand.md` — if it's missing entirely, ask the user rather than fabricating.

## Step 3 — Structure (always this exact order, inside the article body)

Title (H1: keyword + authority modifier + benefit) → Opening hook (what's known → the gap → the promise; 2-3 sentences, zero fluff) → Key Takeaways box (5-7 declarative, self-contained bullets, BEFORE any H2) → "What is/are [Topic]?" H2 (answers itself in sentence one) → "Why [Topic] Matters" H2 → core body H2s, each phrased as something a reader would actually Google, each answering itself in sentence one, broken into H3s of ~150-300 words → Tools/Practical Application H2 (real tools + at least one free option) → Next Steps H2 → Sources & Methodology H2 (Step 4) → Conclusion H2.

*(The "Summarize this blog post with..." line, meta description, and author attribution live in the output blocks below — not inline in the body.)*

**Worked example of answer-first:** not "SEO taxonomy refers to the structured classification of a website's content" (correct shape, dead voice) — answer first *in the confirmed tone's actual words* (see examples above). **Recheck this specifically for the Definition H2 and the first statistic sentence** — these are the two spots this fails most often. Reread once written, rewrite if either sounds auto-generated.

**Comparison/"vs." topics:** define option A independently, option B independently, compare on 3-5 dimensions, give use-cases for each ("when to use which," never "which wins"), recommend tools for both, close non-polarizing.

**Title options:** generate 3 H1 candidates — keyword-led, curiosity-led, outcome-led — each with a one-line reason. Draft with whichever fits best unless told otherwise; show all 3 in output.

**Image handling:** if real images were supplied, place a placeholder exactly where each one supports the text: `[Figure N: description matching the actual image | Alt text: "..."]` — never invent a placeholder for an unsupplied image. If none supplied, use generic suggestions in the same format: `[Insert image: what it shows | Alt text: "verb + keyword + context"]`. Number sequentially.

Note: once actual image generation runs (see `image-prompts/brand-style.md` + `mcp-requirements/README.md`), these placeholders get the real generated image paths substituted in during the Output stage.

## Step 3.5 — Competitor diff (right before finalizing structure/angle)
The gap this post is filling was identified during research — but time may have passed, or research may have been skipped (Branch A). Before locking in the angle, do one targeted check: search for the top 2-3 currently-ranking pieces on this exact topic and skim what they actually cover. Confirm the planned angle is still a real gap, not something that's since been covered well. If the gap has closed, sharpen the angle further or flag it to the founder rather than writing a post that's no longer differentiated. This is a quick check, not a re-run of full research — 2-3 searches, not a fresh research pass.

## Step 4 — SEO/AI-citation requirements
- Every paragraph stands alone.
- Meta description: primary keyword in first 60 characters, implying a specific outcome ("Learn about X" fails; "Here's why X is costing you Y" passes).
- 3-5 statistics per 1,000 words **only if verifiable and correctly attributed.** Check every stat against the source pool or search before writing it. If unverifiable, drop it and use a clearly-labeled illustrative example instead — never invent one to hit a quota.
- Any unverifiable number/range/cost/benchmark must be explicitly framed as illustrative — never stated as settled fact, never given a fake citation.
- 3-5 standalone quotable one-liners per 1,000 words.
- **Hyperlinks — internal and external (see full logic below).**
- At least 1 table (labeled illustrative/example if not sourced from a real study).
- A **Sources & Methodology** section: which numbers are sourced vs. illustrative/estimated, what named tools/data points are actually drawn from, and that qualitative "why this happens" reasoning is the author's own analysis. Same plain voice as the rest.

### Hyperlink logic (internal + external)

Use industry-standard practice, not maximum density — a natural, user-friendly amount of linking, never link-stuffing.

**Three link types:**
1. **Internal — to a brand service/landing page.** At least 1 per post, placed where the content naturally implies "you'd want an expert for this" — using URLs from the active `brand.md`.
2. **Internal — to another brand blog post.** Check `../../brands/<brand_slug>/memory/published_posts.jsonl` for genuinely relevant earlier posts. Only link if there's a real topical match — never invent a URL, and never link just to hit a quota. If nothing relevant exists yet, skip this type entirely for this post.
3. **External — authoritative outbound sources** backing a specific stat or claim, per the sourced/observation rule already in place.

**Rules that apply across all three types:**
- No repeated anchor text and no repeated target URL within the same post — track links used as the draft is written.
- Place links where they support a specific claim, tool mention, or natural next step — not at a mechanical interval. Roughly 1 per 150-200 words is a loose sanity check, not a quota to hit by force.
- Keep total link count reasonable — a founder/reader-friendly amount, not maximized. If a paragraph doesn't naturally call for a link, don't add one.
- Never use generic anchor text ("click here," "read more," "this article") — always real, keyword-relevant anchor text.



## Step 5 — Sentence rhythm
~40% short (8-15 words), 45% medium (16-25), 15% longer (26-35). Max 3-4 sentences per paragraph. Every abstract point gets a concrete example right after it, in the confirmed tone. Check against the readability target in `writing/settings.md` (roughly Grade 8-10) — plain and direct, not dumbed-down.

## Step 5.25 — Word count and CTA placement
Pull the target word count from `writing/settings.md`'s tier logic unless the founder specified one directly. Also check `writing/settings.md` for CTA placement — the CTA is dynamic, not fixed to the closing section; decide where it fits most naturally once the draft's shape is clear, and use only one hard CTA per post.

## Step 5.5 — Claim strength check
Scan every causal/exclusivity claim ("only X can...," "always...," "guarantees...," "is quietly killing your..."). Ask: would a competent alternative also satisfy this claim? If yes, soften it while keeping the delivery just as direct.

- Too absolute: "A slow website and a bad ad campaign look identical in your sales data — but only a connected team can tell you which one it actually is."
  Fixed: "A slow website and a bad ad campaign can look similar in your sales data — but identifying which one is responsible often requires someone looking across the entire funnel."
- Too absolute: "Anything under 70 on mobile is quietly killing your ad ROI."
  Fixed: "A mobile score in the 50s or low 70s is usually a quiet tax on your ad ROI."

## Step 5.75 — The skeptical reader test
Reread the finished draft once, from the seat of a reader who's personally been burned by an agency blog citing fake statistics. What in this piece — a stat, a claim, a tool description, a table number — would make that reader stop trusting the post and leave? Fix it before output. Last thing done before delivering.

## Step 5.8 — AI-detection self-check
Separate from the trust audit above — this checks whether the prose *reads* as machine-written, regardless of whether the facts are solid. Reread once more and flag/fix any of: repetitive sentence openers across paragraphs, overly symmetric list structures with no variation, transitions that feel inserted rather than earned, any surviving banned opener, and passages where the rhythm drifts from the Step 5 target back into uniform medium-length sentences. If a paragraph would make a skeptical reader think "this was generated," rewrite it in the confirmed tone's actual voice before moving on.

## Step 6 — FAQs
5-10 FAQs from real, likely search questions ("People Also Ask"-style). Each answer: 2-4 sentences, answer-first, same voice, no banned openers. Verify any factual claim inside an FAQ the same way as in the body. Question text must match exactly between the visible FAQ section and the FAQPage schema file.

## Before output — final pass
- Key Takeaways sits before the first H2
- every H2 answers itself first
- internal link density holds
- at least one table exists, labeled illustrative if not sourced
- every stat has a real checkable source or is explicitly an estimate
- every factual claim traces to the source pool, a verified search, or is marked observation
- Sources & Methodology section present and accurate
- 3 title options generated, best one used
- no banned openers anywhere
- word count matches what was asked
- author fields pulled from active `brand.md`, never invented
- FAQ questions match exactly between visible section and schema file
- slug, canonical slug, meta title/description all present and non-empty
- schema file is valid JSON (no trailing commas, all quotes closed)
- word count matches the tier from `writing/settings.md` (or founder's explicit number)
- no repeated anchor text or repeated target URL anywhere in the post
- internal blog-to-blog links (if any) point to real entries in `brands/<brand_slug>/memory/published_posts.md`, never invented URLs
- exactly one hard CTA, placed where the draft's own flow actually supports it

Fix anything off before showing the result — don't narrate the fix, just deliver the corrected version.

## Critique
If STRATEGIC, HARSH, or ANALYST mode was used anywhere in the draft, run the critique step per `critique/README.md` before finalizing.

## Handoff to Output stage
See `writing/output-spec.md` for exactly how this becomes files — the blog body, meta/SEO/title-options/FAQs, and the JSON-LD schema are saved as **separate files**, never combined into one.
