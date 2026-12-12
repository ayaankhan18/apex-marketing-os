# Apex Blog — Decision Log

Architectural decisions, design trade-offs, and deprecations for `apex-blog`.

## ADR-001: Centralization of Governance & Purging of Internal State
- **Status:** Accepted (2026-11-16)
- **Context:** Individual skill directories contained `output/`, `references/`, and `memory/` folders, creating clutter and violating universal multi-brand decoupling.
- **Decision:** Remove all internal state directories from `skills/apex-blog/`. All deliverables write to root `outputs/<project>/`, references are read from root `references/blog/`, and memory is managed under `brands/<brand>/memory/`.
- **Consequences:** `apex-blog` becomes a 100% stateless, reusable, pure executable SOP.

## ADR-002: Direct Repurposing Linkage to Apex Social
- **Status:** Accepted (2026-11-16)
- **Context:** Blog repurposing originally used disconnected, rudimentary text templates that lacked social hook optimization and platform formatting.
- **Decision:** Route all blog repurposing through `skills/apex-social/`, reusing its 24 skeletons, platform playbooks, and visual carousel templates.
- **Consequences:** Repurposed blog content inherits production-grade social engineering without duplicating social logic inside `apex-blog`.
