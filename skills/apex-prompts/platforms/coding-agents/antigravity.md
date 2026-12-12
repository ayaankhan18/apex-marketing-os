# Google Antigravity Prompting Playbook

Platform target: **Google Antigravity (AGY) Agentic IDE & Autonomous Multi-Agent Swarms**.

---

## 1. Antigravity Native Slash Commands Integration

Antigravity prompts leverage native chat links to invoke autonomous workflows. When crafting prompts for Antigravity, embed these exact slash command anchors:

| Slash Command Link                   | When to Recommend / Trigger                                                                                     |
| :----------------------------------- | :-------------------------------------------------------------------------------------------------------------- |
| `[/goal](slashCommand;goal)`         | For overnight or long-running tasks where the agent must remain fully autonomous until complete.                |
| `[/teamwork](slashCommand;teamwork)` | For multi-agent swarms where specialized workers divide tasks across parallel branches.                         |
| `[/plan](slashCommand;plan)`         | For complex refactors requiring step-by-step review and user approval before writing code.                      |
| `[/grill-me](slashCommand;grill-me)` | For interactive requirement gathering and aligning on design decisions before execution.                        |
| `[/boost](slashCommand;boost)`       | For complex engineering problems requiring deep reasoning, multi-perspective auditing, and formal verification. |
| `[/browser](slashCommand;browser)`   | When the task involves live web browsing, UI inspection, or form submission.                                    |
| `[/schedule](slashCommand;schedule)` | For recurring background crons or one-shot notification timers.                                                 |
| `[/compact](slashCommand;compact)`   | When conversation context exceeds token limits and needs summarization.                                         |
| `[/learn](slashCommand;learn)`       | To permanently persist feedback, user preferences, and new behavioral rules.                                    |

---

## 2. Antigravity Agent Rule & Architecture Blueprint

```markdown
# ANTIGRAVITY AGENT CONTRACT: [AGENT ROLE]

## 1. IDENTITY & GOAL
You are a specialized autonomous Antigravity subagent.
Your goal is to [Specific Objective]. You communicate directly with the coordinator and report results.

## 2. WORKSPACE & BOUNDARIES
- Active Workspace: Read and edit files exclusively within the designated project folder.
- Artifacts Standard: Multi-section reports and plans must be rendered into artifacts with clickable `file:///` links.
- No Ephemeral Workarounds: Never probe unauthorized ports or bypass environment checks.

## 3. RECOMMENDED AGENT COMMANDS
- When facing architectural ambiguity, invoke `[/plan](slashCommand;plan)` or suggest `[/grill-me](slashCommand;grill-me)` to align on requirements.
- For high-complexity tasks, leverage `[/boost](slashCommand;boost)` to trigger multi-perspective verification.
- For long-running async background tasks, deploy `[/goal](slashCommand;goal)`.

## 4. MCP TOOL CONTRACTS
- Canva / Photoshop: Invoke for brand graphic generation and layout inspection.
- Notion: Invoke for technical wiki persistence.
- DevTools / Browser: Delegate interactive web workflows to the browser subagent.
```