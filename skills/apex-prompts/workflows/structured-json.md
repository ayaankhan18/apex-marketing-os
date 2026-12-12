# Workflow: Structured JSON & Pydantic Prompt Enforcement (`structured-json.md`)

Purpose: Engineer prompts that force 100% parseable, schema-compliant JSON outputs with zero markdown preamble or conversational noise.

---

## The 3 Enforcement Pillars

1. **Explicit Schema Specification:** Never say *"give me JSON"*. Provide the exact JSON schema with types (`string`, `integer`, `boolean`, `array`), required fields, and enums.
2. **Zero-Preamble Constraint:** Explicitly instruct the model:
   - *"Output ONLY raw, valid JSON."*
   - *"Do not include markdown code fences (```json), commentary, or explanations before or after the JSON."*
3. **Validation Demonstration Pair:** Always include 1 realistic JSON example demonstrating valid keys, proper escaping, and closed braces.

---

## Standard JSON Prompt Injection Block

```markdown
<output_contract>
You must respond with valid, parseable JSON matching the following schema.
Do NOT include any markdown formatting, preamble, or conversational commentary.

Schema:
{
  "type": "object",
  "required": ["status", "headline", "key_takeaways", "metrics"],
  "properties": {
    "status": { "type": "string", "enum": ["success", "needs_revision"] },
    "headline": { "type": "string", "maxLength": 60 },
    "key_takeaways": {
      "type": "array",
      "items": { "type": "string" },
      "minItems": 3,
      "maxItems": 5
    },
    "metrics": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["label", "value"],
        "properties": {
          "label": { "type": "string" },
          "value": { "type": "string" }
        }
      }
    }
  }
}
</output_contract>
```
