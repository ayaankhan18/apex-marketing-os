# Architectural Decision Log — `apex-research`

## ADR-001: Live Browser First + Zero-Hallucination Verbatim Quotes — 2026-12-12
- **Decision:** Require live `browser` subagent (`invoke_subagent(TypeName="browser", Model="flash")`) for competitor/review URLs with graceful offline fallback to `scripts/run_research.py`, and forbid fabricated quotes or pricing.
