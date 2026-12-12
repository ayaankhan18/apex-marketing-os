# Image Prompts

## Brand colors
See `../../brands/<brand_slug>/brand.md` for the current palette — don't duplicate the color list here, just read it from there each time.

## Sequencing — images generate AFTER the blog is written, never before

This stage never runs off an abstract concept invented mid-draft. It reads the **finished, final draft** of the post — actual headlines, actual section content, actual examples and stats used — and builds prompts from what's really on the page. If image generation is ever triggered before a draft exists, stop and write the post first.

## Step 1 — Ground every prompt in the actual post

For each image needed (feature + one per major H2, skipping sections that don't need one):
- Pull the real content of that section: the specific claim, example, stat, or idea it makes — not a generic paraphrase of the section's topic.
- The image's subject must visibly connect to that specific content. A section about "checkout abandonment on mobile" should not produce a generic shopping-cart icon — it should depict the actual scenario described (e.g. a frustrated mobile checkout flow, a cart with a specific friction point visualized).
- If nothing specific enough exists in the section to ground an image, say so and either skip that image or ask the founder what to depict — never default to a generic stock concept to fill the slot.

## Step 2 — Check references first

Check client references in `~/Downloads/Apex User/reference/` or creator training exemplars in `.agents/training-references/blog/` before writing any prompt. If visual references exist, extract the concrete shared pattern (subject treatment, style, color usage, composition) and match it explicitly. If empty, say so and proceed with the defaults below.

## Step 3 — Pick the tool, then write the prompt in THAT tool's phrasing style

Check `mcp-requirements/README.md`'s image chain for what's actually connected right now (Nano Banana → Higgsfield → Canva). **The prompt is written differently depending on which tool will actually generate it** — don't use one generic prompt for all three.

### If Nano Banana (Gemini image gen) is active
Responds well to natural-language scene descriptions, and can render inline text/typography instructions directly in the prompt. Write a full descriptive paragraph:
```
A [style] scene showing [grounded subject from Step 1], set in [composition/environment].
Color palette: white background, [accent color] used for [specific element].
Include the text "[short text, ≤4 words]" rendered as [font weight/placement] in [color].
In the bottom-right corner, add small text reading "the brand" as a subtle watermark,
[color/opacity], no larger than a corner signature.
Avoid: isolated object on plain background, stock-photo cutout look, generic icon,
floating subject with no scene or context.
```

### If Higgsfield is active
Responds better to shorter, tag/style-based phrasing rather than long natural language:
```
Style: [flat illustration / 3D render / photographic — pick one]
Subject: [grounded subject from Step 1, stated plainly]
Palette: white bg, [accent color] accent on [specific element]
Composition: [scene/full composition, NOT isolated centered object]
Text overlay: "[short text, ≤4 words]" — [placement/weight]
Watermark: small "the brand" text, bottom-right corner, low-opacity
Negative: no stock cutout, no generic icon, no isolated object on white
```

### If Canva is active (fallback — this is a design brief, not an image-gen prompt)
Canva is template/asset-based, not raw text-to-image — treat this as briefing a design, not prompting a model:
- Use `Canva:search-brand-templates` or `Canva:generate-design` with a description of the actual scene/composition wanted (grounded per Step 1), not an abstract concept.
- Specify the brand colors as exact values from `../../brands/<brand_slug>/brand.md`.
- Text elements (headline word/stat) get added as actual editable text layers, not baked into a generated image — use Canva's text tools for this, positioned per the typography rules below.
- Add "the brand" as a small text element, bottom-right, per the watermark rule below.

### If none of the three are available
Don't generate. Tell the founder which MCPs are missing and save prompts to `image-prompts.md` only.

## Typography rules (applies regardless of tool)

- Only short text renders reliably in generated images — a headline word, a single stat, or a 2-4 word label. Never attempt a full sentence in an image; it will render garbled.
- Decide per-image whether text is actually needed. Not every image needs text — use it where it adds a specific number/word that reinforces the section's point (e.g. a stat visualized), skip it where the image is purely illustrative.
- When text is used: high-contrast placement against the background, using one of the brand accent colors or white, positioned so it doesn't compete with the main subject (typically upper-third or lower-third of the frame, not overlapping the visual focus).

## Watermark rule (non-negotiable, every image)

Small "the brand" text, bottom-right corner, low-opacity/subtle — reads as a signature mark, not a distraction. Same size/placement/style across every image for consistency. Include this instruction explicitly in every prompt regardless of tool (see templates above).

## Step 4 — Test-image approval gate (while visual reference dropzone is still empty)

Because there's no approved visual reference yet, generate **one test image only** (the feature image) first. Show it to the founder before generating the rest of that post's image set. Once the founder approves a style (and drops it into `~/Downloads/Apex User/reference/`), this gate can relax for future posts using the same confirmed style.

## Step 5 — Self-check before presenting

Before showing any generated image, check it against:
- Does it visibly reflect the actual post content it's paired with (not generic)?
- Are the brand colors present and correctly used?
- Is the "the brand" watermark present, bottom-right, correctly sized?
- Does it avoid the "isolated sticker on white background" look — is it a real scene/composition?
- If text was requested, did it render legibly and correctly (not garbled)?
- **Accessibility:** is alt text specific and descriptive (not just the topic keyword stuffed in)? If any in-image text was rendered, does it have sufficient contrast against its background to be readable — not just aesthetically placed?

If an image fails any check, regenerate it before presenting — don't show a miss and ask the founder to catch it.

## Output of this stage

A prompts file (`image-prompts.md`, see `writing/output-spec.md`) listing each prompt actually used (in the tool-specific format from Step 3), which tool generated it, and whether it passed the self-check on the first try or needed a regenerate.
