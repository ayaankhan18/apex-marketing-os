# Platform Strategy

How effort and content type is prioritized across platforms. Execution detail (formats, posting norms, do's/don'ts) for each platform lives in `platforms/`; this file is about resource allocation and cross-platform logic.

## Platform Priority

Not all platforms need equal investment. The current ranked list lives in `settings.md` (Section 2) — this section is the reasoning behind it, not the list itself.

Rank based on where the audience (per `strategy/audience-strategy.md`) actually is and what the primary social goal is (per `brand.md` Section 1). Update `settings.md` first when priority changes, then revisit this reasoning if the "why" shifted too.

## Cross-Posting vs. Platform-Native Content

Default assumption: **don't** post the exact same content unchanged across every platform. Each platform playbook in `platforms/` should specify:
- Whether this platform gets fully custom content, or an adapted version of a "lead" platform's content
- What has to change at minimum (length, tone, hashtag count, format) even when the core idea is reused

## Content Flow Between Platforms

Some content naturally originates on one platform and gets adapted to others. Typical flow (adjust as real patterns emerge):

- Long-form idea → written first for LinkedIn or as an X thread → condensed into an Instagram carousel or quote card
- Visual/carousel idea → built first for Instagram → adapted caption for Facebook, condensed for X
- Video → shot once for Reels/TikTok → same file to Facebook video, thumbnail/quote pulled for static platforms

## New Platform Checklist

If the brand expands to a platform not yet covered in `platforms/`, create a new file there following the same structure as the existing ones (audience norms, content formats, posting cadence, do's/don'ts) before publishing anything — don't wing a new platform off `brand.md` alone.
