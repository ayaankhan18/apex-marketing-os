# Architectural Decision Log — `apex-email`

## ADR-001: Dual-Scope Design (Opt-In Lifecycle + B2B Cold Outbound) — 2026-12-12
- **Decision:** House both Opt-In Lifecycle/Newsletter flows (D2C + SaaS) and B2B Cold Outbound inside `skills/apex-email/` with strictly separated workflows and validator limits (`email_body` vs. `cold_email`).
- **Why:** Prevents skill sprawl while guaranteeing cold outbound never inherits HTML/promo habits (enforces plain-text, `<120` words, zero fake `Re:`, and soft interest CTAs).

## ADR-002: Markdown Specs First + Optional Minimal HTML + Plugin-Aware Draft Staging — 2026-12-12
- **Decision:** Default to copy-ready Markdown specs (`templates/email-spec.md`) with optional `templates/html-minimal.md` and plugin/MCP detection via `tools/mcp-requirements.md` (Gmail, ESPs, Canva/Photoshop, Readme Studio).
- **Guardrail:** Connected inbox/ESP plugins may **draft** or **read** reference emails, never auto-send live campaigns without explicit human confirmation.

## ADR-003: Hard Fail on Email Spam Triggers in `validate_draft.py` — 2026-12-12
- **Decision:** Enforce spam-trigger phrase, ALL-CAPS subject hype, and excessive punctuation checks as blocking failures strictly when `--platform` is `email_*` or `cold_email` (zero impact on existing social/blog validation).
