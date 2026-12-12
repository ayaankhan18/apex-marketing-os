# Apex Marketing OS — Claude Code Entry Pointer (`CLAUDE.md`)

> **Single Source of Truth:** Do not edit or duplicate rules in this pointer file. All canonical operational rules live in [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md).

## Mandatory Startup Sequence (Claude Code)

1. **Read Canonical Rules:** Load [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) first (strictly governs Brand-First Gate, Two-Tier Skill Boundary, Dual-Plane Persistence, Evidence Hierarchy, and Pre-Save Simulation).
2. **Consult Master Switchboard:** Open [ROUTING.md](ROUTING.md) (and [SKILL.md](SKILL.md) when operating as a unified skill suite) to dispatch to the matching skill and Python CLI script.
3. **Progressive Disclosure Only:** Load only the single matching `SKILL.md` under `skills/` (Tier A) or `.agents/skills/` (Tier B) and only the workflow/template required for the active request.
4. **Verify Brand State First:** Run `python scripts/manage_brand.py --status` before generating any marketing deliverable.
