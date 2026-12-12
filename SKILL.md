---
name: apex-marketing-os
description: >-
  Master orchestrator entry point for the Apex Marketing OS multi-skill workspace. Routes requests to the
  canonical switchboard and progressive-disclosure skill registry across brand architecture, research,
  strategy, social, email, paid ads, blog, prompts, simulation, inter-skill dispatch, and self-healing. Use when operating
  the full Apex Marketing OS workspace or installing it as a portable single-folder skill package. Do NOT
  duplicate sub-skill workflows here; load only the matching domain skill on demand.
metadata:
  role: workspace-orchestrator
  version: 1.0.0
---

# Apex Marketing OS — Root Orchestrator (`SKILL.md`)

This root entry point allows any agent or single-folder skill loader (Antigravity, Claude Code, Cursor, Codex, Windsurf, Claude Desktop, or Readme Studio) to bootstrap the full **Apex Marketing OS** from one canonical source of truth with zero duplicated rules.

## Mandatory Bootstrap Sequence

> **Path Resolution (Workspace vs. Global Skill Mode):** If `apex-marketing-os` was pulled into a global or external skills folder (e.g., `~/.gemini/antigravity/skills/apex-marketing-os`, `~/.claude/skills/apex-marketing-os`, `~/.codex/skills/apex-marketing-os`, or `.agents/skills/apex-marketing-os`) rather than opened as the active workspace, treat the directory containing this `SKILL.md` as `<APEX_ROOT>` and resolve `.agents/rules/AGENTS.md`, `ROUTING.md`, `brands/`, `skills/`, and `python <APEX_ROOT>/scripts/...` relative to `<APEX_ROOT>` (while keeping `~/Downloads/Apex User/` as the external client plane).

1. **Load Canonical Operating Rules:** Read [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) (Two-Tier Skill Boundary, Brand-First Gate, Dual-Plane Persistence, Evidence Hierarchy, MCP Priority Ladder, and Pre-Save Simulation Gate).
2. **Verify Brand Readiness:** Run `python scripts/manage_brand.py --status`. If `active_brand` is `null` or `brand.md` is unpopulated, route to brand onboarding first before generating any marketing asset.
3. **Dispatch via Master Switchboard:** Open [ROUTING.md](ROUTING.md) and load **only** the single domain or engine skill required for the current request:
   - **Tier A — User-Facing Domain Skills:** [skills/README.md](skills/README.md) (`skills/<skill>/SKILL.md`)
   - **Tier B — Internal Agent Engine Skills:** [.agents/skills/README.md](.agents/skills/README.md) (`.agents/skills/<skill>/SKILL.md`)

## Cross-Agent Root Entry Pointers

All agent-specific root files point here and to [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) with zero rule duplication:
- [AGENTS.md](AGENTS.md) — Auto-loaded by Antigravity, Cursor, Codex, Windsurf, Copilot, OpenCode, Cline, and Roo.
- [CLAUDE.md](CLAUDE.md) — Auto-loaded by Claude Code.
- [README.md](README.md) — Repository overview, Dual-Plane layout, and manual index.

## When to Activate

- Bootstrapping the Apex Marketing OS workspace in any coding agent, single-folder skill loader, or Readme Studio session before dispatching to a specific sub-skill via [ROUTING.md](ROUTING.md).

## Anti-Patterns

- Never duplicate rule definitions from [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) or routing tables from [ROUTING.md](ROUTING.md) into this file.
- Never load all 9 sub-skills upfront; always follow progressive disclosure and load only the active target skill.
