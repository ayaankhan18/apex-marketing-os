# Workflow: Video Scripting

Process for any video content — Reels, TikTok, YouTube Shorts, Facebook video. Handles picking the right style before writing, since the wrong style choice undermines everything downstream (hook, pacing, CTA all depend on it).

## Steps

1. **Read `brand.md` first** if not already read this session.
2. **Determine the video style** — check `templates/video-styles.md`'s index. If the user specified a style, use it. If not, infer from the request (see "Choosing a Style" at the bottom of that file) — if genuinely ambiguous, ask rather than defaulting to the same style every time.
3. **Check references** — `../../brands/<brand_slug>/memory/published_posts.jsonl` for past videos, `~/Downloads/Apex User/reference/` for client swipes, and `../../.agents/training-references/social/` for creator training exemplars.
4. **Choose the opening visual hook** from `ideation/visual-hooks.md` to pair with the text hook — the first 0-3 seconds of visual matter as much as the opening line.
5. **Write the script** using the style-specific structure from `templates/video-styles.md`, in the shoot-ready format from `templates/reels.md` (explicit `[HOOK]` / `[BEAT]` / visual + voiceover cues).
6. **Check length against `settings.md`** (Section 3) for the target platform — don't write a 45-second script for a platform where 15 seconds is the default.
7. **Apply hashtags and CTA** per `strategy/hashtag-strategy.md` and `strategy/cta-strategy.md`, matched to the style (e.g. meme/trend-jack usually skips a hard CTA — see style notes).
8. **If the style needs external tooling** (Cinematic or Animated/Motion-Graphics only — other styles are filmed by a person) — run the two-stage system in `tools/prompt-builders.md` to derive a Design Brief and tool-ready prompt (or per-shot briefs for a multi-shot sequence) before checking `tools/mcp-requirements.md` for what's actually available and the fallback order.
9. **Run `compliance/checklist.md`** if the video makes a claim, involves a partnership, or uses sourced/licensed elements (music, stock footage), or is a technical-breakdown style video (run Section 6).
10. **Save output** to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/social/` with a clear filename and present it. Log it in `status-tracker.md` once picked or scheduled. Provide a direct link to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/`.

## Multi-Platform Video

If the same video needs to go to multiple platforms (e.g. Reels + YouTube Shorts + TikTok), check `workflows/cross-posting.md` — don't just assume identical specs; platform sizing/length limits still apply per `settings.md`.
