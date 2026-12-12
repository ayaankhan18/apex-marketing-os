# Architectural Decision Log — `apex-ads`

## ADR-001: Hard Zero-Spend & No-Auto-Publish Guardrail — 2026-12-12
- **Decision:** Codify an explicit, non-negotiable rule in `.agents/rules/AGENTS.md`, `skills/apex-ads/SKILL.md`, and `tools/mcp-requirements.md` prohibiting any autonomous campaign publishing, ad activation, or bid/budget edits unless the user explicitly instructs the agent to publish.
- **Why:** Protects client budgets and ad accounts when external Ad Platform MCPs/plugins are connected.

## ADR-002: Fahm (`fahm.scribenovo.com`) as Tier 1 Deterministic Calculation & Reporting Engine — 2026-12-12
- **Decision:** Route quantitative paid-media modeling (CM3/CM4, Break-Even ROAS, COD RTO, Hill-curve Peak Profit Spend Cap, Working Capital float, Backward Budget Solver, and CFO Audit PDFs) through `https://fahm.scribenovo.com` via the live `browser` subagent, with a Tier 1A upgrade slot reserved for the future Fahm MCP.
- **Why:** Eliminates LLM arithmetic errors across 481 deterministic formulas while requiring zero login/cost and preserving client-side privacy.

## ADR-003: Multi-Asset Ad-Pack & Policy Enforcement in `validate_draft.py` — 2026-12-12
- **Decision:** Add `meta_ad_pack`, `google_rsa_pack`, `tiktok_ad_script`, and `linkedin_ad_pack` with embedded bold-colon-safe line-level checks (`Headline <= 30/40/70`, Google `!` ban, Meta Personal Attributes ban, prohibited guarantee/cure phrases, and URL shorteners) as hard failures (`Exit 1`) scoped strictly to ad platforms.
