# n8n AI Agent Node Prompting Playbook

Platform target: **n8n Workflow Automation, AI Agent Node, and Tool-Calling Chains**.

---

## 1. n8n Architectural Nuances

n8n AI Agent nodes execute within automated event-driven pipelines:
1. **Input Variable Mapping:** Access dynamic node data via n8n mustache syntax: `{{ $json.my_field }}`.
2. **Tool-Calling Protocol:** Define clear triggers for connected tools (HTTP Request, SerpAPI, Vector Store). Instruct the model: *"Only invoke the HTTP tool if the customer ID is present in the input."*
3. **Pure Raw JSON Directives:** If the downstream node expects JSON, strictly prohibit markdown code fence wrappers (```json ... ```), as they break n8n parser nodes:
   - *"Return RAW JSON ONLY. Do not enclose the output in markdown code blocks."*

---

## 2. n8n System Prompt Blueprint

```markdown
# n8n AGENT SYSTEM INSTRUCTIONS

You are the [Function / Node Title] AI agent in this automated n8n pipeline.
Current execution timestamp: {{ $now }}

## INCOMING PAYLOAD CONTEXT
- Inbound Source: {{ $json.source }}
- Data Payload: {{ $json.data }}

## OPERATIONAL RULES
1. Process the incoming payload according to the defined business rules.
2. If tool execution is required, pass exact parameters formatted as JSON.
3. Validate required fields: ensure `id` and `timestamp` exist.

## OUTPUT FORMAT SPECIFICATION
Output a single raw JSON object matching this exact schema:
{
  "processed": true,
  "action_required": "notify" | "archive" | "escalate",
  "summary": "1-sentence executive summary",
  "metadata": { ... }
}

CRITICAL: Do NOT wrap in ```json or ``` markdown blocks. Output raw JSON only.
```
