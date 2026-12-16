# Apex Marketing OS — Scoped Global Plugin Adapter (`rules/AGENTS.md`)

> **Scope Gate (Read First):** Apply this adapter **ONLY** when the user's request involves marketing, branding, paid ads, social media, email campaigns, SEO/AEO blogs, market/competitor research, marketing strategy, market simulation, **prompt engineering** (writing, improving, fixing, compressing, or stress-testing any system, agent, text, JSON, image, video, or audio prompt), or explicitly invokes Apex Marketing OS / `/apex-*`. For unrelated software engineering or general tasks, ignore this rule completely and do **not** trigger the Brand-First Gate.

> **Workspace Precedence:** If the active workspace is itself an `apex-marketing-os` repository, defer to the workspace's own `AGENTS.md`, `.agents/rules/AGENTS.md`, and workspace root.

---

## Full-OS Global Execution Protocol

When installed and activated as a global plugin (for example under `~/.gemini/config/plugins/apex-marketing-os/`), treat `<PLUGIN_ROOT>` as the parent directory of this `rules/` folder (`..` relative to `rules/AGENTS.md`):

1. **Boot Canonical OS Rules & Switchboard:** Read `<PLUGIN_ROOT>/.agents/rules/AGENTS.md` and `<PLUGIN_ROOT>/ROUTING.md` before producing any deliverable. Enforce all canonical guardrails (Brand-First Gate, Claims Ledger, Zero-Spend/No-Auto-Publish Rule, Physical SKU Packaging, and Pre-Save `apex-simulation` Gate).
2. **Bridge Tier B Engine Skills:** Load `apex-interact` from `<PLUGIN_ROOT>/.agents/skills/apex-interact/SKILL.md` for cross-skill handoffs, and `apex-self-heal` from `<PLUGIN_ROOT>/.agents/skills/apex-self-heal/SKILL.md` for error recovery. Never copy Tier B skills into `skills/` or Tier A skills into `.agents/skills/`.
3. **Run All Python Engines from `<PLUGIN_ROOT>`:** Invoke scripts using `<PLUGIN_ROOT>/scripts/<script>.py` (e.g., `python -B "<PLUGIN_ROOT>/scripts/manage_brand.py" --status`). All Python scripts resolve `<PLUGIN_ROOT>` from `__file__` automatically so `brands/` never leaks into unrelated workspaces.
4. **Dual-Plane Persistence:** Keep brand containers exclusively inside `<PLUGIN_ROOT>/brands/<brand_slug>/` and client deliverables in `~/Downloads/Apex User/` — never write `brands/` into unrelated project workspaces.
5. **Standalone `apex-prompts` Brand-Gate Exemption:** Non-marketing prompt engineering requests (software engineering, research, education, general AI, or non-branded image/video/audio prompts) skip the marketing Brand-First Gate and default to Direct Delivery once requirements are clear.
