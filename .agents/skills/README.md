# ⚙️ Tier B: Internal Agent Engine Skills (`.agents/skills/`)

> [!CAUTION]
> **STRICT DIRECTORY BOUNDARY — DO NOT MIX WITH** `skills/`
> This folder (`.agents/skills/`) houses **ONLY the 2 internal agent infrastructure skills**:
>
> 1. `apex-interact` — Inter-skill communication bus, handoff contracts, and contradiction guard
> 2. `apex-self-heal` — Autonomous error diagnosis, invariant repair, and directory boundary enforcement
>
> **Never copy user-facing marketing domain skills (**`apex-blog`**,** `apex-brand`**,** `apex-prompts`**,** `apex-research`**,** `apex-simulation`**,** `apex-social`**,** `apex-strategy`**) into** `.agents/skills/`**.**
> Those belong exclusively in root `skills/`. Antigravity discovers both directories natively via `.agents/skills.json`, and `scripts/self_heal.py` automatically deletes any misplaced domain skill copies from `.agents/skills/`.