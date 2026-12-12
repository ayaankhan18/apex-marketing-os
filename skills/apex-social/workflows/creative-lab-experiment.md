# Workflow: Creative Lab Experiment

Runs automatically as the closing step for any Frontier or Hybrid mode content from `workflows/creative-ideation.md` — not a separate thing the user has to request. Exists because bold/contrarian/novel angles are exactly where brand-safety risk concentrates, so this shouldn't be optional or easy to skip.

## Steps

1. **Confirm the angle used** stayed within the Governing Rule in `workflows/creative-ideation.md` — voice, positioning, and values unchanged even though the angle/hook/format is new.
2. **Run `compliance/checklist.md` in full**, not just Section 5 — a novel angle can just as easily introduce an unsourced claim (Section 1) as a tone problem (Section 5).
3. **If the angle is Contrarian, Common Enemy, or Us-vs-Them** (`ideation/angle-matrix.md`) — these carry the highest brand-safety risk of the twelve — do an explicit second read specifically for: does this name or clearly imply a competitor? Does this read as bashing rather than a genuine alternate stance? If either is true, revise before presenting it as an option.
4. **Log the experiment** in `brands/<brand_slug>/memory/experiment_log.md` per its format, regardless of whether it ships — a rejected experiment is still useful data on what doesn't fit.
5. **If a creative brief was produced** (`templates/creative-briefs.md`), make sure its Brand Consistency Check boxes are actually true, not just present.
6. **Present the result with the angle/hook named explicitly** ("this uses a Contrarian angle with a Specificity hook") rather than just the finished copy — the user should be able to evaluate the creative choice, not just the output.

## When This Doesn't Apply

Anchor mode content (routine, reference-guided) doesn't route through this workflow — it still gets the normal `compliance/checklist.md` check via `workflows/content-creation.md`, but doesn't need the extra angle-specific scrutiny since it's reproducing an already-validated approach, not testing a new one.
