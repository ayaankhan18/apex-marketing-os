# Make.com (Integromat) Webhook Prompting Playbook

Platform target: **Make.com Scenarios, OpenAI / Anthropic Modules, and Webhooks**.

---

## 1. Make.com Architectural Nuances

Make scenarios pass data through connected modules with strict payload size limits:
1. **Token Economy:** Keep input and output tokens tightly bound to avoid scenario operation timeouts.
2. **Deterministic Delimiters:** Use pipe-delimited or clean JSON key-values so Make text parsers can map output variables without regex failure.
3. **HTTP Webhook Integration:** Ensure response payloads format correctly for Webhook Response modules.

---

## 2. Make.com Prompt Blueprint

```markdown
# MAKE.COM SCENARIO PROMPT

Task: Transform inbound data from Module [X] into a clean customer response object.

INPUT DATA:
- Name: {{1.name}}
- Inquiry: {{1.inquiry}}
- Priority: {{1.priority}}

RULES:
- Keep the generated summary under 100 words.
- Maintain a helpful, brand-aligned tone.
- Output the response formatted strictly as JSON with keys: "status", "category", "reply_text".
```
