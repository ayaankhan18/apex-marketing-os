# Workflow: Cross-Posting (Multi-Channel)

Process for when one core piece of content needs to go out across multiple platforms as a coordinated release — not the same as posting one thing to one platform, and not the same as an ad hoc batch of unrelated ideas (see `workflows/content-creation.md` for that).

**The rule this workflow exists to protect:** never copy-paste one piece of content unchanged across platforms (per `SKILL.md`'s "Always True" rules). Cross-posting means adapting the same core message per platform, not duplicating it.

## Steps

1. **Read `brand.md`** if not already read this session.
2. **Define the core message once** — the single idea/value/announcement this release is built around. Everything below branches from this, so get this right first; ask the user to confirm if it's ambiguous.
3. **Decide which platforms are in scope** — either the user specifies, or default to the platforms ranked in `settings.md` Section 2 (Platform Priority), top-down, unless the content genuinely doesn't fit a given platform (e.g. a screen-record tutorial doesn't need a LinkedIn carousel version if a native long-form post covers it better).
4. **Pick the right format per platform**, not the same format everywhere — check the relevant `platforms/*.md` file for what actually works there. Typical pattern (adjust per the actual content):
   - Video-first platforms (IG Reels, YouTube Shorts, TikTok, FB video) → one video, adapted title/caption per platform's norms (see `workflows/video-scripting.md`)
   - X / Threads → thread or single post, per `templates/threads.md`
   - LinkedIn → long-form post or carousel/document, per `templates/linkedin.md` or `templates/carousel.md`
   - Instagram (if not the video lead) → carousel or quote/insight post
5. **Adapt each version individually** — length, tone, hashtag count, CTA style per `settings.md` Section 3 and the relevant `platforms/*.md` file. Run each through the normal steps in `workflows/content-creation.md` or `workflows/video-scripting.md` as appropriate — this workflow coordinates them, it doesn't replace their process.
6. **Run `compliance/checklist.md` once per version** if claims/partnerships/sourced assets are involved — a claim that's fine on one platform's phrasing might read differently adapted to another.
7. **Assign a shared batch ID** (e.g. `2026-09-launch`) and log every variant in `status-tracker.md` under that same ID, so the release is traceable as one coordinated push rather than looking like unrelated posts — see the Batch ID column there.
8. **Save each variant** to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/social/`, present all of them together with a direct link to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/`, and note which platform each is for.

## When NOT to Use This Workflow

If the user just wants one post for one platform, or a batch of unrelated content ideas, use `workflows/content-creation.md` directly — this workflow is specifically for one message, multiple coordinated platform-native adaptations.
