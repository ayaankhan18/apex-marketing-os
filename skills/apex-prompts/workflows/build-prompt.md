# Workflow: Building Production Master System & Task Prompts (`build-prompt.md`)

Purpose: Systematically transform a brief concept, rough goal, or agentic task into an industrial-strength, 6-pillar production prompt.

---

## The 4-Stage Meta-Prompt Architecture Protocol

```mermaid
flowchart TD
    Start["User / Skill Request"] --> Q1{Is request from Human or Agent?}
    Q1 -- Human --> Probing["Stage 1: Interactive Probing<br>(Ask 1-3 Diagnostic Questions)"]
    Q1 -- Agent --> AutoParse["Stage 1B: Automatic Context Ingestion<br>(Extract brand, goal, tools)"]
    
    Probing & AutoParse --> Architect["Stage 2: 6-Pillar Architectural Assembly<br>(Role, Mission, Context, Rules, Examples, Output)"]
    Architect --> ModelTune["Stage 3: Platform Tuning (3 Tiers)<br>(Chatbots, Agentic, Coding Agents)"]
    ModelTune --> StrategicPreview["Stage 4: Strategic Architecture Preview<br>(Role, Constraints & Schema presented)"]
    StrategicPreview --> Gate{"User asks: 'Give me the prompt'?"}
    Gate -- Yes --> Deliver["Render Copy-Pasteable Markdown Block<br>Save to ~/Downloads/Apex User/outputs/<brand>/<project>/prompts/"]
```

---

## Stage 1: Intake & Variable Discovery

### Path A: For Human Users (Interactive Multi-Domain Probing)
Never assume crucial domain context. Present 1 to 3 crisp, low-friction diagnostic questions:
1. **Domain & Operational Role:** What field, industry, or specialist role does this prompt serve? (e.g. Software Engineering, Scientific Research, Education & Note-Taking, Executive Strategy, Commercial Growth)
2. **Core Transformation & Deliverable:** What specific input does the model receive, and what exact structured artifact or analytical deliverable must it produce?
3. **Target Platform (Dedicated vs. Universal):**
   - *Chatbots:* ChatGPT, Claude, Gemini, Grok, Perplexity, or Universal.
   - *Coding Agents:* Antigravity (native slash commands), Cursor (.cursorrules), Claude Code, Lovable, Windsurf, or Universal.
   - *Agentic Automations:* n8n, Make.com, CrewAI, LangChain, or Universal.
   - *Works for All:* Select Universal (`platforms/<tier>/universal.md`) for zero-tool portability.

### Path B: For Dynamic Subagents & Emergency Skill Fallback
When invoked by an autonomous taskforce or workflow:
- **One-Off Dynamic Subagent Spawning:** When an autonomous pipeline needs an ad-hoc, single-use worker agent for an un-templated micro-task, apply `templates/agent-prompt.md` to output a lean, self-terminating subagent contract with strict tool boundaries.
- **Fail-Safe Fallback for Domain Skills:** If a domain skill (`apex-social`, `apex-blog`) encounters an unhandled tool or edge-case scenario, `build-prompt.md` synthesizes an emergency prompt so execution never stalls.

### Path C: Turn-1 Fast-Path Bypass (Zero-Interrogation Protocol)
If the user's initial prompt is already fully specified and provides:
1. **Target Audience / ICP** (who the prompt serves),
2. **Offer / Core Transformation** (the specific problem solved or value delivered),
3. **Target Platform** (e.g. Antigravity, ChatGPT, Claude, Cursor, n8n),
4. **Deliverable / Output Schema** (the expected artifact structure and tone),
**DO NOT ask redundant diagnostic questions.** Immediately bypass Stage 1 interactive probing and jump directly into Stage 2 (6-Pillar Architectural Assembly) and Stage 4 (Strategic Architecture Preview).

---

## Stage 2: The 6-Pillar Architectural Assembly

Every production prompt engineered by this system must assemble these 6 pillars:

| Pillar | XML Tag / Section | What It Contains |
|---|---|---|
| **1. Role & Identity** | `<role>` | Domain identity, cognitive stance, authority level, and epistemic posture (from `domains/<domain>.md`: defensive engineering, empirical research, pedagogy, or risk-awareness). |
| **2. Mission & Objective** | `<mission>` | Unambiguous single-sentence goal and expected analytical or creative outcome. |
| **3. Operational Rules** | `<rules>` | Step-by-step procedural sequence, Chain-of-Thought (CoT) `<scratchpad>` reasoning tags, and decision branches. |
| **4. Negative Guardrails** | `<guardrails>` | Absolute anti-patterns, banned buzzwords, character ceilings, and hallucination prevention rules (from `guardrails/` and `domains/<domain>.md`). |
| **5. Few-Shot Exemplars** | `<examples>` | 2–3 golden input/output demonstration pairs showing exact expected depth and formatting (from `domains/<domain>.md` or `workflows/examples.md`). |
| **6. Output Schema** | `<output_format>` | Strict structural contract: Markdown layout, XML semantic blocks, or JSON schema (from `workflows/structured-json.md` or `domains/<domain>.md`). |

---

## Stage 3: Target Platform Calibration (3 Tiers)

Check the target tier and specific platform playbook under `platforms/`:
- **Tier 1 (Chatbots):** Apply `platforms/chatbots/<tool>.md` (ChatGPT, Claude, Gemini, Grok, Perplexity) or `universal.md`.
- **Tier 2 (Agentic Automations):** Apply `platforms/agentic/<tool>.md` (n8n, Make, CrewAI, LangChain) or `universal.md` (strict JSON schema, deterministic outputs, zero conversational chatter).
- **Tier 3 (Coding Agents):** Apply `platforms/coding-agents/<tool>.md` (Antigravity with native slash commands like `[/goal](slashCommand;goal)`, `[/teamwork](slashCommand;teamwork)`, `[/plan](slashCommand;plan)`, `[/boost](slashCommand;boost)`, Cursor with `.cursorrules`, Claude Code with `CLAUDE.md`, Lovable, Windsurf) or `universal.md`.

---

## Stage 4: Strategic Preview & Gated Delivery Protocol

1. **In Chat:** Present the strategic summary:
   - Target Role & Cognitive Stance
   - Core Mechanism (PAS, CoT, Decision Trees)
   - Banned Words & Key Guardrails
   - Expected Output Format
2. **Hold the Prompt:** Do NOT dump the code block until the user approves or says *"give me the prompt"*.
3. **When Demanded:** Deliver the prompt inside a clean, copy-pasteable Markdown block.
4. **Persistence:** Save the prompt deliverable to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/prompts/<prompt_slug>.md` (with internal test copy in `.agents/training-output/<brand_slug>/<project_slug>/prompts/`). Provide a clickable link to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/`.
