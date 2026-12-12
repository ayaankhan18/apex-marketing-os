# Guardrail: Anti-Hallucination Protocols (`anti-hallucination.md`)

Purpose: Provide modular guardrail blocks to inject into prompts to eliminate model confabulation, false claims, and ungrounded statements.

---

## 1. Zero-Shot Verification Constraint Block

Inject this standard block into any factual research, copywriting, or analysis prompt:

```markdown
<verification_guardrails>
1. Zero Unsupported Claims: Never state a statistic, percentage, dollar figure, or case study result unless it is explicitly provided in the verified context pool or verified source file.
2. Labeling Estimates: If an illustrative number is necessary for demonstration purposes, explicitly label it: "(Illustrative Estimate based on industry benchmarks)".
3. Unknown Over Guessing: If a specific fact, URL, author bio, or metric cannot be confirmed from available files, explicitly write "UNKNOWN / NOT PROVIDED" rather than improvising.
4. Attribution Integrity: Never fabricate quotes, customer testimonials, or author names.
</verification_guardrails>
```

---

## 2. Chain-of-Thought (CoT) Grounding Pass

Instruct the model to perform a silent cross-check before emitting text:
```markdown
Before delivering the output, review each cited figure against the verified context:
- Does this claim match an exact entry in the source document?
- If NO: remove or soften the statement immediately.
```
