# Apex Prompts — Decision Log

Architectural decisions, design trade-offs, and deprecations for `apex-prompts`.

## ADR-001: 3-Tier Platform Categorization
- **Status:** Accepted (2026-11-16)
- **Context:** Different LLM deployment environments require completely different prompt architectures. Lumping ChatGPT prompts with n8n JSON nodes or Antigravity subagent prompts causes severe format failure.
- **Decision:** Segment platform optimization into 3 distinct tiers: `chatbots/`, `agentic/`, and `coding-agents/`.
- **Consequences:** Clean separation of concerns; easy to add new models or frameworks without touching unrelated prompt SOPs.

## ADR-002: Dual-Mode Variable Handling (Interactive vs Mustache)
- **Status:** Accepted (2026-11-16)
- **Context:** Forcing human users to edit ugly `{{PLACEHOLDERS}}` creates friction. Conversely, hardcoding text breaks programmatic agent pipelines.
- **Decision:** Adopt Interactive Mode (AI asks 1-3 questions to populate text) for humans, and Template Mode (`{{mustache}}`) for agentic pipelines.
- **Consequences:** Maximum UX simplicity for human users + 100% automation compatibility for agents.

## ADR-003: Antigravity Native Slash Command Syntax Embedding
- **Status:** Accepted (2026-11-16)
- **Context:** Antigravity users need prompt templates that can trigger cognitive modes directly from chat.
- **Decision:** Embed standard markdown slash command links (`[/goal](slashCommand;goal)`, `[/teamwork](slashCommand;teamwork)`, `[/plan](slashCommand;plan)`, `[/boost](slashCommand;boost)`).
- **Consequences:** Users can click commands directly from generated prompts to trigger Antigravity modes with 1 click.
