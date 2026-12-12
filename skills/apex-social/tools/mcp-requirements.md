# Tool Connections & Fallback Chains

Every point in this skill where an external tool (MCP connector, generation tool) could plug in, listed in one place with a priority order — so swapping a tool later is a one-line edit here, not a rewrite across multiple workflow files. Other files point here instead of hardcoding tool logic.

**How to use this file:** before reaching for an external tool, check what's actually connected in the current session — don't assume a tool is available just because it's listed here as a preference. If the top-priority option isn't connected, fall to the next one down. If none are available, fall to the manual/brief fallback — always the last resort, never skipped over silently.

---

## 1. Image Generation / Design

Used by: `workflows/visual-creation.md`

**Priority order:**
1. **Canva (MCP connector)** — best for finished, templated, on-brand graphics (carousels, quote cards, promo graphics), especially with a brand kit set up. Surface as a connector option if not already in use — don't assume the user wants it without asking, per the standing MCP-suggestion rule. Use this tier when the output needs to look like a structured brand asset, not a freeform image.
2. **Nano Banana (default AI image generation)** — for original illustrative visuals (backgrounds, abstract concepts, illustration-style graphics, stat/data visuals) where a templated Canva graphic isn't the right fit. Set as the default generation model for now — check it's actually connected this session before assuming it's available.
3. **GPT Image 2** — secondary AI image-generation option, used if Nano Banana isn't connected/available this session, or if a specific request suits it better once there's real usage data to compare against.
4. **Other connected image-generation MCP tool, if neither of the above is available.**
5. **Design brief only (no image produced)** — fallback when none of the above are available/appropriate, or the user wants to hand this to a human designer. Full brief per `workflows/visual-creation.md`.

### HTML/CSS Studio — separate path, not part of the priority chain above

A locally-rendered HTML+CSS export (using design tokens from `brand.md` Section 5, rendered client-side, no external API call) — this isn't a generation tool competing with Canva/Nano Banana/GPT Image 2, it's a different *medium*: hand-composed layout from defined components, not AI-generated imagery. It exists specifically because AI image generators are unreliable at combining precise embedded body text/numbers with clean vector-style components (split-cards, progress bars, metric badges, comparison diagrams) — they tend to misspell or garble on-image text.

**When this gets offered (not auto-selected):**
- The asset is **any format** — single feed post, quote card, carousel, or promo post — where the Design Brief involves specific text or numbers that must render exactly right as part of the image itself (a stat callout, a before/after metric, a testimonial line, a multi-point comparison, a quote where the typography *is* the content). This isn't limited to carousels — a single promo post's social-proof stat or a quote/insight post's exact wording has the identical risk of AI-generated text coming out garbled.
- Not needed for images where any text is decorative/minor (a small watermark, a background label) rather than the actual point of the visual — for those, standard AI generation is fine and this option adds unnecessary friction.

When the trigger condition is met, present this as an additional option alongside the standard image-gen chain above — per the standing rule of surfacing tool choices rather than assuming one, the same way Canva gets surfaced rather than auto-picked. Never substitute this in automatically just because the conditions match; the user picks. If the user has explicitly said to default to this for a recurring content type, that's a standing instruction (`brands/<brand_slug>/memory/feedback_log.jsonl`) and can be treated as such going forward — but that's an explicit, remembered preference, not a new default baked into this file.

**Output format:** a single self-contained HTML file with inline CSS (using `brand.md` Section 5's exact hex/font values) and a client-side export button (e.g. via `html2canvas` or equivalent) — no server dependency, no rate limit. See `tools/prompt-builders.md`'s HTML/CSS Studio output shape for how a Design Brief gets translated into this format specifically.

## 2. Video Generation / Editing

Used by: `workflows/video-scripting.md`, specifically for `templates/video-styles.md`'s Cinematic and Animated/Motion-Graphics styles.

**Priority order:**
1. **Higgsfield (default video generation)** — check if connected first; strong fit for stylized/effects-driven and social-native video generation.
2. **Veo (default fallback if Higgsfield isn't connected/available)** — strong general video-generation quality, use when Higgsfield can't handle the specific request or isn't connected.
3. **Other connected video/motion-graphics MCP tool, if neither of the above is available** — check what's connected in the current session before assuming none exists.
4. **Nano Banana for individual frames/storyboard stills** — useful for previsualizing a cinematic shot list or animated concept even without full video generation, using the same tool as the image-generation default above for consistency.
5. **Script + shot-list/brief only** — final fallback when no video-generation tool is available or connected. Write the script shoot-ready per `templates/reels.md`'s format so it can be handed to a human videographer/editor.

**Note:** UGC, Screen-record/tutorial, Talking-head, and Meme/trend-jack styles are typically filmed by a person, not generated — this fallback chain mainly matters for Cinematic and Animated styles.

## 3. Research / Trends

Used by: `workflows/trend-research.md`, `strategy/content-strategy.md`'s topic selection

**Priority order:**
1. **Connected research/social-listening MCP tool, if any.**
2. **Web search (built-in)** — default and generally sufficient for trend/topic research.
3. **`~/Downloads/Apex User/reference/`** — check saved client research already on file before running a fresh search on the same question.

## 4. Scheduling / Publishing

**Status: not connected, by design.** This skill produces content and calendars but does not publish or schedule directly — that was explicitly deferred (see `CHANGELOG.md`, 2026-08-24 entry). If this changes later, add the priority order here rather than building ad hoc scheduling logic into `workflows/content-calendar.md`.

---

## Adding a New Tool

When a new MCP connector or generation tool becomes available that fits one of the categories above (or a new category), add it to the relevant priority list here — don't scatter tool-specific instructions into the workflow files that use it. Workflow files should only ever say "check `tools/mcp-requirements.md`," never hardcode a specific tool by name.
