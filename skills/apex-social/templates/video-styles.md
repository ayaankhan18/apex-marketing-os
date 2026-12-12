# Video Styles — Index

Different video styles need different hooks, pacing, and shot notes — treating "video" as one generic format (as the old `templates/reels.md` did alone) loses that. This file is the index of styles; `templates/reels.md` still holds the base shoot-ready script format all of them share.

| Style | Best for | Pacing | Key trait |
|---|---|---|---|
| UGC-style | Testimonials, product feel, relatability | Slower, natural | Looks unpolished/handheld on purpose — the "authenticity" is the point |
| Cinematic/produced | Brand films, big announcements, campaign anchors | Slower, deliberate | Music-driven, high production value, used sparingly (expensive to make well) |
| Screen-record/tutorial | Web dev walkthroughs, software tips, how-tos | Steady, instructional | Cursor/action is the visual, voiceover explains what's happening |
| Talking-head/educational | Direct advice, quick tips, thought leadership | Medium, hook-driven | Person on camera, minimal editing beyond cuts |
| Meme/trend-jack | Reach plays, timely/trending moments | Fast, punchy | Built around a trending audio/format — verify the trend is still current before using |
| Animated/motion-graphics | Concepts with no live footage, data/stats | Varies | Brief-only unless a motion designer/tool is involved — see `tools/mcp-requirements.md` |

## UGC-Style

**Structure:**
1. **Hook (0–2s)** — spoken directly to camera, casual, not scripted-sounding even though it is
2. **Body** — first-person framing ("I tried this," "here's what happened when...") — feels like a real person sharing, not a brand pitching
3. **Payoff** — the honest take/result, imperfections OK (over-polish undercuts the format)
4. **CTA** — soft, conversational — "let me know if you've tried this" reads more natural than a hard sell here

**Notes:** Works well for product reactions, before/after, "day in the life" framing. Avoid over-scripting the language — write beats, not word-for-word dialogue, unless the user specifically wants a tight script.

## Cinematic/Produced

**Structure:**
1. **Establishing shot/mood** — sets tone before any message lands, often music-led
2. **Message beats** — fewer, slower cuts than other styles; let each idea breathe
3. **Brand moment** — logo/product/message lands with visual weight, not rushed
4. **CTA** — understated, often just a closing card rather than a spoken ask

**Notes:** Reserve for high-stakes moments (launches, milestones, campaign anchors) — using this style for routine content wastes its impact and the production effort it requires. Needs `tools/mcp-requirements.md` if any AI video/image generation is involved in producing shots.

## Screen-Record/Tutorial

**Structure:**
1. **Hook (0–2s)** — state the exact outcome ("here's how to fix X in 30 seconds")
2. **Setup** — brief context, skip anything not needed to follow along
3. **Steps** — one action per beat, on-screen cursor/action matched to voiceover exactly
4. **Result** — show the finished/working state
5. **CTA** — "save this," "follow for more [topic]" fits naturally here

**Notes:** High-value format for the brand specifically given technical proof requirements — this is where technical credibility shows most directly. Script needs explicit `[SCREEN: ...]` cues alongside voiceover so whoever records knows exactly what to capture at each beat.

## Talking-Head/Educational

**Structure:**
1. **Hook (0–2s)** — a claim, stat, or question that creates a knowledge gap
2. **Point 1, 2, 3** — numbered/listed delivery works well here, easy to follow without visuals doing extra work
3. **Summary** — quick recap if points ran long
4. **CTA** — question to drive comments, or "follow for more" for reach

**Notes:** Lowest production overhead — good default when there's no time/budget for a more produced style and the content is advice-driven rather than visual-driven.

## Meme/Trend-Jack

**Structure:**
1. **Format setup** — matches whatever the trending template/audio requires exactly; deviating from the expected format hurts discoverability
2. **The brand's angle** — the actual point, delivered inside the trend's constraints
3. **CTA** — usually minimal or none; the format itself is the hook

**Notes:** Time-sensitive by nature — verify the trend is still current (per `templates/reels.md`'s Sound & Trend Usage note) before writing. Don't force-fit a trend that doesn't naturally carry a web dev/marketing/e-commerce/design angle — a bad fit reads as try-hard.

## Animated/Motion-Graphics

**Structure:**
1. **Concept** — what's being visualized (a stat, a process, a comparison) — write this before worrying about visuals
2. **Beat-by-beat visual description** — what appears/changes at each moment, timed to a voiceover or on-screen text track
3. **CTA** — text-card or voiceover, per `strategy/cta-strategy.md`

**Notes:** This is a brief until it's actually produced — see `tools/mcp-requirements.md` for how sourcing works (AI motion tools vs. handing to a designer). Best for data/stat-heavy content where live footage wouldn't add anything.

---

## Choosing a Style

If the user doesn't specify a style, infer from the request: "walk through how to..." → screen-record/tutorial; "quick reaction to..." → UGC or talking-head; "launch announcement" → cinematic (if budget/time allows) or talking-head (if not); a stat-heavy post → animated. If genuinely unclear, ask rather than defaulting to the same style every time — see `workflows/video-scripting.md` for the full process.
