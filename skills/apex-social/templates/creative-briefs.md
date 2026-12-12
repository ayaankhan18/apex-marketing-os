# Creative Briefs

Standardized brief format for the **strategic/creative concept** side of a novel idea coming out of `workflows/creative-ideation.md` (Frontier or Hybrid mode) — the angle, hook, framework, and core message. For the **visual execution** side, this defers entirely to `tools/prompt-builders.md`'s Design Brief system rather than duplicating it — that system's aesthetic-direction reasoning, consistency anchors, and accessibility/QC checks are more rigorous than a static visual-concept field here could be.

## Format

```
## Creative Brief: [short title]

**Angle:** [from ideation/angle-matrix.md]
**Hook:** [the actual opening line, from ideation/hook-taxonomies.md logic]
**Framework:** [from ideation/storytelling-frameworks.md, if narrative-driven]
**Platform(s):** [where this runs]
**Format:** [post type, per templates/post-types.md, or video style, per templates/video-styles.md]

**Core message (one line):** [what this needs to communicate, stripped to its essence]

**Copy (if applicable):** [full caption/script, or a placeholder note if copy comes later]

**Tone/Mode:** [from `templates/voice-tones.md`, chosen per `templates/tone-autopicker.md`]

**Visual execution:** [if this concept needs a visual, run `tools/prompt-builders.md`'s Stage 1 (Creative Director) separately using this brief's angle/hook/core-message as input — don't re-describe the visual concept here, it'll drift out of sync with whatever prompt-builders.md actually produces]

**Brand consistency check:**
- [ ] Matches brand.md voice/positioning
- [ ] Passes compliance/checklist.md (if it makes a claim, involves a comparison, or uses sourced assets)

**Execution notes:** [anything a human writer/editor needs to know beyond what's already in this brief — references to match if any exist, what NOT to do]
```

## Usage

- Fill every field that applies — an empty brief is as unusable as an empty `brand.md`. The Visual Execution field can stay a pointer ("see attached Design Brief") rather than restating what `tools/prompt-builders.md` already produced.
- This brief format is for the copy/concept handoff. If the entire deliverable is visual with minimal copy (e.g. a quote card), `tools/prompt-builders.md`'s Design Brief on its own may be sufficient and this file doesn't need to be used at all — don't fill out a redundant copy-focused brief for a visual-only asset.
- Save completed briefs alongside the content they accompany in `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/assets/`, not in a separate location.
