# Workflow: Creative Ideation

The zero-reference (and reference-guided) ideation engine. Use this whenever the request is genuinely about generating ideas/angles/hooks — "brainstorm 10 angles for X," "give me something new," "I don't want the usual approach" — as opposed to `workflows/content-creation.md`, which assumes the angle/direction is already known and just needs writing.

## The Governing Rule

**Must stay consistent, always:** brand identity, brand voice (`brand.md`, `templates/voice-tones.md`), audience, positioning, values, messaging boundaries, visual identity rules.

**Should continuously evolve, deliberately:** hooks, angles, storytelling structures, creative concepts, visual treatments, formats, content themes, experiments.

References (`~/Downloads/Apex User/reference/` or `.agents/training-references/social/`) should influence execution, not limit imagination. Brand consistency is mandatory; creative sameness is not. Every step below exists to protect the first list while actively pursuing variety in the second.

## Step 1: Select a Mode

Infer from the request — don't ask unless genuinely ambiguous:

- **Frontier / Zero-Reference Mode** — launching something new, testing an untested angle, "give me something brand new," a cold-start topic with no past posts to reference. Pulls only `brand.md` + `ideation/` — deliberately skips references so past work doesn't anchor the idea.
- **Anchor / High-Consistency Mode** — routine weekly batch posting, reproducing a proven winning format, "more like our usual stuff." Uses references directly per the normal `workflows/content-creation.md` process — this workflow doesn't need to run at all for pure Anchor-mode requests; route there instead.
- **Hybrid / Creative Lab Mode** — a proven format/vehicle (a carousel shape, a video style) with a genuinely new angle or message injected into it. The most common real-world case: "same kind of post as usual, but say something different."

If the request doesn't specify and isn't obviously one or the other, default to Hybrid — it's the lowest-risk option that still delivers real variety.

## Step 2: Generate (Frontier or Hybrid)

1. **Pull the core problem/audience** from `brand.md` — nothing else yet.
2. **Select 2-3 distinct angles** from `ideation/angle-matrix.md` — genuinely different stances, not three versions of the same angle reworded. Check the Repetition Guard (below) before finalizing the selection.
3. **Craft a hook for each angle** using `ideation/hook-taxonomies.md` — match the hook mechanism to the angle, don't default to the same hook type for all three.
4. **Pick a storytelling framework** from `ideation/storytelling-frameworks.md` for whichever angle(s) move forward.
5. **If Hybrid mode:** keep the existing proven format/structure (`templates/post-types.md` or `templates/video-styles.md`) exactly as-is, and only swap in the new angle/hook/message — this is the whole point of Hybrid, don't also change the vehicle.
6. **If a visual is involved,** pull a concept from `ideation/visual-metaphors.md` matched to the chosen angle/framework.

## Step 3: Repetition Guard

Before finalizing, check `brands/<brand_slug>/memory/experiment_log.md` for the last several angles used (Frontier/Hybrid entries only — Anchor-mode content doesn't count here). Don't repeat the same angle back-to-back unless the user specifically asks for it or the topic genuinely doesn't fit any other angle well. This is a rotation nudge, not a hard rule — a good fit beats forced variety (see `ideation/angle-matrix.md`'s "Choosing an Angle").

## Step 4: Output

1. **Write the actual content** following `workflows/content-creation.md` from its "Pick post type and template" step onward (hashtags, CTA, compliance check, save, log) — this workflow generates the *idea*, that one still handles execution.
2. **For Hybrid/Frontier content specifically,** also log the experiment — see `workflows/creative-lab-experiment.md`.
3. **Present 2-3 distinct options** when the request is open-ended ("brainstorm angles for X") rather than committing to one — let the user pick before full execution. If the request already specifies a direction, skip straight to full execution instead of presenting alternatives nobody asked for.

## When NOT to Use This Workflow

If the user already knows exactly what they want written (topic, angle, and platform are all clear), go straight to `workflows/content-creation.md` — running the full ideation process on an already-decided post just adds friction.
