# Settings

The single quick-reference file for numeric/operational settings that get checked often: content format ratio, platform priority ranking, and content-length limits per platform. This is the file to edit when a limit changes or a ratio needs adjusting — other files reference this one instead of repeating the numbers.

**Relationship to other strategy files:** `strategy/content-strategy.md` explains the *reasoning* behind the purpose mix (value/engagement/authority/promo). `strategy/platform-strategy.md` explains the *reasoning* behind platform priority. This file holds the actual current numbers both reference — update here first, then the reasoning files if the "why" also changed.

---

## 1. Aspect Ratios & Dimensions (by platform & format)

The actual shape/size spec for each format — not a decision about how much to use each format, just the technical dimensions to build to. This is the canonical table; other files (`workflows/visual-creation.md`, `templates/*.md`) point here instead of repeating it.

**These drift when platforms update specs** — worth a quick verification if it's been a while since last checked, especially anything newer (Threads, YouTube Shorts).

| Platform | Format | Aspect Ratio | Pixel Dimensions | Notes |
|---|---|---|---|---|
| Instagram | Feed (square) | 1:1 | 1080x1080 | Safe default for carousels — consistent across slides |
| Instagram | Feed (portrait) | 4:5 | 1080x1350 | Takes up more feed real estate than square — generally preferred for reach |
| Instagram | Reels / Stories | 9:16 | 1080x1920 | Full-screen vertical |
| Instagram | Carousel | 1:1 or 4:5 | 1080x1080 / 1080x1350 | Pick one ratio and keep every slide consistent. A newer 1080x1440 (3:4) option has appeared in some sources for 2026 — not yet confirmed widely enough to treat as settled, worth rechecking before relying on it |
| Facebook | Feed image | 1.91:1 | 1200x630 | Link-post preview images use this ratio automatically |
| Facebook | Video/Reels | 9:16 | 1080x1920 | Same as IG Reels |
| X (Twitter) | Image post | 16:9 | 1600x900 | Landscape crops best in-feed |
| X (Twitter) | Video | 16:9 or 1:1 | 1600x900 / 1080x1080 | Square holds more feed space on mobile |
| LinkedIn | Feed image | 1.91:1 | 1200x627 | Same ratio as Facebook's link-preview |
| LinkedIn | Carousel/document | 1:1 | 1080x1080 | Square reads cleanest in the document viewer |
| Threads (Meta) | Feed image | 1:1 or 4:5 | 1080x1080 / 1080x1350 | Mirrors Instagram's approach |
| Threads (Meta) | Video | 9:16 | 1080x1920 | |
| YouTube Shorts | Video | 9:16 | 1080x1920 | Vertical only — see Section 3 for length cap |
| TikTok | Video | 9:16 | 1080x1920 | |

**Cover images / thumbnails:** match the format's native ratio above unless the platform specifically calls for a different thumbnail crop (e.g. YouTube Shorts thumbnails are typically cropped from the video itself, not a separate asset).

## 2. Platform Priority

**Status: Confirmed 2026-08-27.** See `strategy/platform-strategy.md` for the reasoning behind this order; this is just the current ranking.

1. LinkedIn
2. Instagram
3. YouTube Shorts
4. X (Twitter)
5. Threads
6. Facebook

## 3. Content Length / Limits by Platform

Hard platform limits plus the active brand's own working defaults (which can run shorter than the max). **These numbers drift as platforms change policy — worth a quick verification if it's been a while since last checked**, especially for anything newer (Threads, YouTube Shorts).

| Platform | Format | Platform max | Brand default | Notes |
|---|---|---|---|---|
| X (Twitter) | Single post | 280 characters | Under 280, punchy | Can chain multiple posts into a Thread (see `templates/threads.md`) for anything longer — don't cram long-form into one post |
| X (Twitter) | Thread | No hard cap on # of posts | 4–8 posts | Each post in the chain still respects the 280-char limit individually |
| Threads (Meta) | Single post | 500 characters | Under 350 | Slightly more room than X but treat similarly — brevity still wins |
| Instagram | Caption | 2,200 characters | 125–250 for feed, longer OK for carousels/education posts | First 1–2 lines are what shows before "more" — see `platforms/instagram.md` |
| Instagram | Carousel | 20 slides max (raised from 10 in 2024) | 5–10 slides (8–10 is the current engagement sweet spot per 2026 data) | Third-party scheduling tools may still cap at 10 (Meta API limit, not Instagram's) — verify the actual tool being used if scheduling |
| Instagram | Reel | 3 minutes max (raised from 90 seconds in Jan 2025; a longer ~20-minute upload option is rolling out to some accounts but isn't the standard case) | 15–60 seconds (45–60s is the current reach/engagement sweet spot per 2026 data — up from the old 15–45s default) | Reels over ~3 minutes stop being pushed to non-followers regardless of the higher ceiling — treat 3 min as the real reach cutoff |
| LinkedIn | Post | ~3,000 characters | 1,300–1,900 for long-form (2026 data shows this range outperforming both shorter and longer posts), under 300 for short updates | Opening line must work standalone before "see more" (~210 characters on desktop, ~140 on mobile) |
| LinkedIn | Carousel/document | 300 pages max (practically: don't) | 6–10 slides | Same swipe-earning logic as Instagram carousels |
| Facebook | Post | ~63,000 characters (practically: don't) | 100–250 for most posts | More text tolerance than IG, still shouldn't be used as an excuse to ramble |
| Facebook | Video | 240 minutes max | Match Reels length (15–60s) unless it's a distinct long-form piece | |
| YouTube Shorts | Video | 3 minutes max | 15–60 seconds | Vertical, 9:16. Longer Shorts (up to 3 min) are newer — verify current cap before assuming |
| YouTube Shorts | Title | 100 characters | Under 60, front-load the hook | |

## 4. Future Additions

Space for new settings as they come up — add a new numbered section here rather than scattering new numeric rules across other files.

- [ ] TikTok limits, if/when the active brand posts there directly rather than repurposing Reels
- [ ] Story-specific settings (IG/FB Stories currently only mentioned in passing in `platforms/instagram.md`)
- [ ] Posting cadence per platform — currently marked `[Fill in]` in each `platforms/*.md` file; could consolidate here once decided

---

*Last updated: 2026-08-27. Spot-checked Sections 1 & 3 against current platform specs this pass — Instagram carousel cap (10→20 slides) and Instagram Reel max length (90s→3min) had genuinely changed and were updated; LinkedIn's optimal long-form range was refreshed against newer engagement data. X (280), Threads (500), Facebook (~63,000), and YouTube Shorts (3 min) were checked and confirmed unchanged. Update this file directly for any ratio/priority/limit change — no need to touch `SKILL.md`.*
