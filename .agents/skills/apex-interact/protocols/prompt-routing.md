# Prompt Routing Matrix (`prompt-routing.md`)

This protocol governs when an Apex Marketing OS skill uses its own internal prompt logic versus when it routes prompt assembly to **`apex-prompts`**.

---

## 1. The Prompt Routing Rule

Apex Marketing OS avoids two dangerous extremes:
1. **The Monolithic Bottleneck:** Forcing every single micro-task through a prompt engineering skill, creating latency.
2. **The Hardcoded Silo:** Letting every skill invent its own ad-hoc, untracked prompts without negative guardrails or role structures.

---

## 2. Decision Tree

```
Does the skill have a dedicated, specialized prompt engine?
    ├── YES (e.g. apex-blog SEO pillar, apex-social carousel mechanics)
    │     └── USE SKILL-NATIVE PROMPT ENGINE
    │
    └── NO (Situational, Ad-Hoc, or Complex Multi-Step Task)
          ├── Is custom persona creation required?
          │     └── ROUTE TO apex-prompts (Path A/B)
          ├── Is an emergency skill fallback needed?
          │     └── ROUTE TO apex-prompts (Workflow: build-prompt.md)
          └── Does user command "give me the prompt"?
                └── ROUTE TO apex-prompts (Turn-1 Fast-Path Bypass)
```

---

## 3. Skill Capabilities & Routing Table

| Skill | Native Prompt System | When to Call `apex-prompts` |
|---|---|---|
| **`apex-blog`** | Yes (SEO metadata, schema, section breakdown) | Only if user requests an ad-hoc, un-templated blog format (e.g. academic whitepaper). |
| **`apex-social`** | Yes (Carousel 8-slide skeleton, X thread limits) | When generating multi-persona UGC video scripts or ad-hoc influencer outreach prompts. |
| **`apex-strategy`** | Yes (9-step continuum, boardroom deck layouts) | When generating custom stakeholder interview prompts. |
| **`apex-research`** | Mixed (Uses extraction heuristics) | When building live web inspection briefs for `invoke_subagent(TypeName="browser")` following `coding-agents/antigravity.md`, or specialized competitor prompts. |
| **`apex-simulation`** | Dynamic | Calls `apex-prompts` to generate hyper-realistic, adversarial customer and executive personas. |

---

## 4. Live Browser Subagent Handoff Protocol

When `apex-research` needs to visually inspect a live URL:
1. `apex-interact` verifies the target URL via `validate_url(url)` to prevent private IP SSRF.
2. `apex-prompts` (via `platforms/coding-agents/antigravity.md`) crafts the 4-part subagent brief: Role, Mission/Target, Operational Constraints, and Output Schema.
3. The main agent executes native tool `invoke_subagent(TypeName="browser", Model="flash", Role="Live Competitor Web Inspector", Prompt=brief)`.
4. The live browser navigates, evaluates interactive DOM nodes, captures screenshot evidence, and returns verified text.
5. Results are routed back through `apex-interact` to enforce the Evidence Hierarchy before entering the research dossier.
