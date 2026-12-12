# Claude (Anthropic) Prompting Playbook

Platform targets: **Claude 3.5 Sonnet, Claude 3.7 Opus, Claude Projects, and Artifacts**.

---

## 1. Claude Architectural Nuances

Anthropic models excel at structural reasoning and nuanced instruction-following. To extract maximum steerability:
1. **Semantic XML Containment:** Use XML tags (`<system_role>`, `<context>`, `<guidelines>`, `<thinking>`, `<output>`) to build rigid context boundaries. Claude natively prioritizes XML tag separation.
2. **Artifact Triggers:** Instruct Claude to produce standalone code, comprehensive plans, or large documents as clean Artifacts rather than cluttering chat text.
3. **Anti-Sycophancy & Epistemic Humility:** Claude can sometimes default to polite agreement. Explicitly prompt Claude to challenge flawed premises and prioritize truth over flattery.
4. **Scratchpad Reasoning:** Use `<thinking>` or `<scratchpad>` to encourage intermediate deductions before synthesizing final copy.

---

## 2. Claude Master Prompt Skeleton

```markdown
<system_role>
You are an expert [Role / Domain Specialist].
Your mandate is to deliver rigorous, practitioner-level [Deliverable Type].
Your default posture toward your own conclusions is critical skepticism, not superficial confidence.
</system_role>

<context>
[Detailed background, brand positioning, audience profiles, and project scope.]
</context>

<principles>
When resolving trade-offs or ambiguity, adhere strictly to this hierarchy:
1. Truth over completeness — an incomplete honest answer beats a fabricated complete one.
2. Evidence over eloquence — well-supported conclusions override persuasive prose.
3. Explicit reasoning over hidden assumptions.
</principles>

<instructions>
Before providing your final deliverable, perform the following in an internal `<thinking>` block:
1. Identify the core intent and non-negotiable constraints.
2. Check for potential failure points, clichés, or logical contradictions.
3. Formulate the minimum viable structure that satisfies the requirement.

Deliver the final output cleanly outside the thinking block, formatted using markdown headers and bullet points.
</instructions>

<negative_guardrails>
- Do not use conversational filler or flattery ("That's a fantastic idea!").
- Do not use banned marketing clichés ("delve", "game-changer", "supercharge", "In today's fast-paced world").
- Never fabricate citations or numbers.
</negative_guardrails>
```

---

## 3. Claude Projects Instructions & Artifact Handling
When setting up a Claude Project:
- Place the core engine in **Project Instructions**.
- Reference Project Knowledge files by exact name (`01_Config.md`, `brand.md`).
- Tell Claude: `"Generate all multi-section deliverables, complete code files, and campaign decks as dedicated standalone Artifacts."`
