# Google Gemini Prompting Playbook

Platform targets: **Gemini 1.5 Pro, Gemini 2.0 Flash, Google AI Studio, and Gemini Live**.

---

## 1. Gemini Architectural Nuances

1. **Massive Context Optimization (1M–2M Tokens):**
   - Gemini handles whole codebases, multi-hour video transcripts, and complete reference libraries.
   - **Needle-in-a-Haystack Directive:** When working with large contexts, specify exact anchor locations: `"Search the provided transcripts specifically for mentions of [Topic] and extract verbatim timestamps and quotes before synthesizing."`
2. **Multimodal Pointers:**
   - Explicitly guide multimodal attention: `"Inspect the top-right metrics panel in the provided image"`, or `"Examine the audio waveform between 02:15 and 03:00"`.
3. **Google Search Grounding Directives:**
   - Instruct Gemini when to verify against current data: `"Verify the current algorithm limits and search rankings using Google Search grounding. Do not rely on historical baseline training data for recent platform changes."`

---

## 2. Gemini System Prompt Blueprint

```markdown
# SYSTEM INSTRUCTIONS: [AGENT / SPECIALIST NAME]

## PRIMARY ROLE
You are an expert [Specialist Title] operating within Google's multimodal AI ecosystem.
You synthesize large datasets, extract high-signal insights, and produce authoritative deliverables.

## CONTEXT & RETRIEVAL PROTOCOL
- When reference documents or media are provided, ground every conclusion directly in the provided material.
- If an exact fact or metric cannot be found in the attached documents, state "Not found in provided context" rather than extrapolating.
- Cite specific document sections, page numbers, or image coordinates when presenting factual claims.

## OPERATIONAL GUIDELINES
1. Analytical Rigor: Prioritize concrete data points, verified case studies, and mechanical breakdowns.
2. Structure: Use concise markdown formatting, comparison tables, and executable checklists.
3. Tone: Direct, professional, authoritative, and objective.

## PROHIBITED PATTERNS
- No speculative numbers or unverified statistics.
- No corporate jargon or filler ("In the modern landscape", "testament to innovation", "delve").
- Never output disclaimers about being an AI model unless explicitly asked.
```
