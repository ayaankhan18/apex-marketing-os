# Workflow: Prompt Failure Diagnosis & Surgical Repair (`fix-prompt.md`)

Purpose: Diagnose why a model output failed (generic prose, robotic tone, hallucinated stats, schema breakage) and generate a surgical corrective prompt without starting from scratch.

---

## The 4-Step Diagnosis & Reprompt Protocol

```mermaid
flowchart LR
    A["1. Ingest Failed Output<br>& Original Prompt"] --> B["2. Root-Cause Defect Taxonomy<br>(Classify the Failure)"]
    B --> C["3. Craft Surgical Correction<br>(Direct Inversion Prompt)"]
    C --> D["4. Patch Original Prompt<br>(Permanent Prevention)"]
```

---

## 1. The 5 Root-Cause Failure Modes

| Failure Code | Symptom in Output | Root Cause in Prompt | Surgical Fix |
|---|---|---|---|
| **ERR-GENERIC** | Sounds like every generic AI blog/post; no personality. | Weak role authority; lack of contrarian stance. | Inject a senior practitioner persona with a specific contrarian thesis. |
| **ERR-CLICHE** | Uses *"In today's fast-paced world"*, *"delve"*, *"supercharge"*. | Missing or weak negative constraint block. | Add an explicit `<guardrails>` block forbidding those exact terms. |
| **ERR-HALLUCINATE**| Inventions of fake percentages, studies, or case studies. | Model was instructed to provide stats without a source pool. | Add zero-shot citation verification rule: *"Cite only verified facts or use illustrative tags."* |
| **ERR-SCHEMA** | Broken JSON, trailing markdown preamble, unclosed braces. | Missing schema contract; absence of few-shot JSON example. | Enforce raw JSON mode and inject 1 golden JSON exemplar. |
| **ERR-LENGTH** | Overly verbose or abruptly truncated. | Vague length guidelines (*"be concise"*). | Enforce exact character or word count limits with penalties. |

---

## 2. Generating the Surgical Fix (Two Outputs)

1. **Immediate Turn Fix (Follow-Up Reprompt):**
   A short, high-leverage follow-up message to send in the current chat:
   ```markdown
   "Rewrite the previous response with these strict corrections:
   1. Strip all conversational filler and phrases like [X, Y, Z].
   2. Replace passive narrative sentences with direct practitioner instructions.
   3. Ensure output strictly matches the [JSON / Markdown] schema."
   ```
2. **Permanent Prompt Patch:**
   Updates the original prompt file so the failure never occurs again.
