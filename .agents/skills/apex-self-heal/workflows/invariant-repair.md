# Invariant Repair Protocol (`invariant-repair.md`)

Defines the required structural directory tree and deterministic repair mechanisms.

---

## System Structural Invariants

The following directories MUST always exist:
- `temp/scratch/` (with `.gitkeep`)
- `scratch/` (with `.gitkeep`)
- `.agents/skills/apex-self-heal/` (Self-Healing Agent Skill)
- `.agents/prompt-library/inbox/` (with `.gitkeep`)
- `.agents/prompt-library/vault/` (Immutable Prompt Vault)
- `.agents/review-queue/` (with `INDEX.md`)
- `.agents/training-output/` (with `.gitkeep`)
- `.agents/training-references/.cache/` (with `.gitkeep`)
- `.agents/training-references/temp/` (with `.gitkeep`)
- `brands/` (with `.active_brand.json` and `channels.template/`)
- `evals/golden_sets/`
- `evals/rubrics/`
- `skills/` (containing ONLY the 5 domain marketing skills: `apex-blog`, `apex-brand`, `apex-prompts`, `apex-social`, `apex-strategy`)

---

## Domain Skill Separation Rule
- Root `skills/` is **strictly reserved** for external marketing skills.
- `.agents/skills/` is **strictly reserved** for internal agent capabilities (`apex-self-heal`).
- Marketing skills MUST NEVER be duplicated into `.agents/skills/`.
- Internal skills MUST NEVER pollute root `skills/`.
