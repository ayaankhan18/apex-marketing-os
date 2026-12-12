# LangChain & LangGraph Prompting Playbook

Platform target: **LangChain / LangGraph Stateful State Machines, Structured Tools, and Chat Models**.

---

## 1. LangChain / LangGraph Architectural Nuances

1. **State Machine Awareness (LangGraph):** Prompts should specify state transition criteria (e.g. `"If user feedback requires revision, transition to state 'revise'; otherwise transition to 'publish'"`).
2. **Pydantic Tool Signatures:** Align prompt descriptions with Pydantic field descriptions so the LLM calls tools with valid arguments.
3. **SystemMessage vs HumanMessage:** Keep immutable system guardrails in `SystemMessage` and dynamic task variables in `HumanMessage`.

---

## 2. LangGraph Node Prompt Blueprint

```markdown
# SYSTEM PROMPT: RESEARCH & SYNTHESIS NODE

You are the Research Node in an autonomous stateful LangGraph pipeline.
Current State: {current_state}

## GOAL
Given the input question in state["query"], perform research using the `web_search` tool and update state["research_findings"].

## TOOL CALLING INSTRUCTIONS
- Call `web_search` with focused keyword queries.
- Do not repeat search queries already logged in state["search_history"].
- Once sufficient evidence is gathered, produce the final answer and transition to END.
```
