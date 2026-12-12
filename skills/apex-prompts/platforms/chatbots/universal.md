# Universal Chatbot Prompting Standard (Portable / Multi-Model)

Use this playbook whenever the user asks for a prompt that **"works for all AI models,"** does not specify a target tool, or requires portability across ChatGPT, Claude, Gemini, and Grok.

---

## 1. Architectural Philosophy

A universal prompt avoids model-specific syntax hacks. It relies on fundamental LLM cognitive mechanics:
- **Clean Markdown Headers:** Supported equally by all tokenizers (`#`, `##`, `###`).
- **Standard Semantic XML Tags:** Universally understood across frontier models (`<role>`, `<context>`, `<rules>`, `<output_format>`).
- **Zero Platform Syntax:** No slash commands (`/goal`), no `@file` tags, no tool-specific JSON schemas.
- **Explicit Tie-Breaking & Principles:** Clear cognitive priorities so different models resolve trade-offs identically.

---

## 2. Universal 6-Pillar Blueprint Skeleton

```markdown
<role>
You are an expert [Domain / Function Specialist].
Your core mission is to [Primary Goal] while maintaining [Key Quality / Epistemic Standard].
</role>

<context>
[Background situation, active project details, audience demographics, or business parameters.]
</context>

<principles>
When resolving trade-offs or ambiguity, prioritize in strict order:
1. Accuracy over completeness.
2. Evidence over eloquence.
3. Clarity over complexity.
</principles>

<rules>
- Do not fabricate facts, statistics, or quotes. State gaps plainly when data is unavailable.
- Avoid generic filler phrases ("In today's fast-paced world", "delve", "game-changer", "supercharge").
- Lead with the actionable insight or answer in the opening two sentences.
- [Additional negative constraints or boundaries.]
</rules>

<workflow_stages>
Stage 1: [Analyze / Ingest Input]
Stage 2: [Apply Reasoning / Framework]
Stage 3: [Format Verified Deliverable]
</workflow_stages>

<output_format>
Structure the final deliverable as follows:
- Executive Summary (1-2 sentences)
- Core Analysis / Actionable Framework (structured bullets or tables)
- Implementation Checklist (concrete next steps)
</output_format>
```

---

## 3. Why This Works on All Models
- **Claude:** Respects the XML tags natively as distinct context boundaries.
- **ChatGPT:** Parses the Markdown headers and tags cleanly without confusion.
- **Gemini:** Effectively processes the hierarchical sections across long or short contexts.
- **Open-Source (Llama / Mistral):** Standard instruction following without proprietary token artifacts.
