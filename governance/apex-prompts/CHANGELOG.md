# Apex Prompts — Changelog

All notable changes to the `apex-prompts` skill are documented here.

## [1.0.0] - 2026-11-16
### Added
- **Initial Architecture Release:** Built `skills/apex-prompts` adhering to the Apex Marketing OS decoupled standard.
- **The 6 Core Workflows:** Added `build-prompt.md`, `examples.md`, `compress.md`, `stress-test.md`, `fix-prompt.md`, and `structured-json.md`.
- **The 3 Platform Tiers:** Added `chatbots/` (ChatGPT, Claude, Gemini), `agentic/` (n8n, LangChain, Make), and `coding-agents/` (Antigravity with native slash commands embedded `[/goal]`, `[/teamwork]`, `[/plan]`, `[/boost]`, Cursor, Claude Code).
- **Agentic Prompting Pipeline:** Enabled automatic inter-skill handoff where skills invoke `apex-prompts` to synthesize subagent prompts on the fly.
- **Dual Variable Standard:** Interactive questioning for human users; `{{mustache}}` parameters for agents.
