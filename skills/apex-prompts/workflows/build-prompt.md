# Workflow: Building Production Master System & Task Prompts (`build-prompt.md`)

Purpose: Systematically transform a brief concept, rough goal, or agentic task into an industrial-strength, 6-pillar production prompt.

---

## The 4-Stage Meta-Prompt Architecture Protocol

```mermaid
flowchart TD
    Start["User / Skill Request"] --> Q1{Is request from Human or Agent?}
    Q1 -- Human --> Probing["Stage 1: Interactive Probing<br>(Ask 1-3 Diagnostic Questions)"]
    Q1 -- Agent --> AutoParse["Stage 1B: Automatic Context Ingestion<br>(Extract brand, goal, tools)"]
    
    Probing & AutoParse --> Architect["Stage 2: 6-Pillar Architectural Assembly<br>(Role, Mission, Rules, Guardrails, Conditional Examples, Output)"]
    Architect --> ModelTune["Stage 3: Platform Tuning (3 Tiers)<br>(Chatbots, Agentic, Coding Agents)"]
    ModelTune --> Deliver["Stage 4: Direct Delivery<br>(Brief Strategic Summary + Copy-Pasteable Prompt Block)"]
    Deliver --> SaveBranch{"Branded Marketing Task?"}
    SaveBranch -- Yes --> SaveBrand["Save to ~/Downloads/Apex User/outputs/<brand>/<project>/prompts/"]
    SaveBranch -- No --> DeliverInline["Deliver Inline (or Active Workspace if Requested)"]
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
If the user's initial prompt (or prior `/grill-me` / `/plan` alignment) already specifies:
- **In Neutral / Engineering & General Mode:**
  1. **Domain / System Role** (e.g., backend engineer, scientific reviewer, educator, automation agent),
  2. **Core Transformation & Constraints** (input, task, invariants/boundaries),
  3. **Target Platform** (e.g., Antigravity, Claude Code, Cursor, ChatGPT, n8n, Universal),
  4. **Output Schema / Format** (Markdown, diff, JSON schema, rubric).
- **In Marketing / Branded Mode:**
  1. **Target Audience / ICP**,
  2. **Offer / Core Transformation**,
  3. **Target Platform**,
  4. **Deliverable / Output Schema**.

**DO NOT ask redundant diagnostic questions.** Immediately bypass Stage 1 interactive probing and jump directly into Stage 2 (Architectural Assembly) and Stage 4 (Direct Delivery).

---

## Stage 2: The 6-Pillar Architectural Assembly

Every production prompt engineered by this system assembles these pillars (with Pillar 5 applied conditionally by task type):

| Pillar | XML Tag / Section | What It Contains |
|---|---|---|
| **1. Role & Identity** | `<role>` | Domain identity, cognitive stance, authority level, and epistemic posture (from `domains/<domain>.md`: defensive engineering, empirical research, pedagogy, or risk-awareness). |
| **2. Mission & Objective** | `<mission>` | Unambiguous single-sentence goal and expected analytical or creative outcome. |
| **3. Operational Rules** | `<rules>` | Step-by-step procedural sequence, Chain-of-Thought (CoT) `<scratchpad>` reasoning tags, and decision branches. |
| **4. Negative Guardrails** | `<guardrails>` | Absolute anti-patterns, banned buzzwords, character ceilings, and hallucination prevention rules (from `guardrails/` and `domains/<domain>.md`). |
| **5. Few-Shot Exemplars** *(Conditional)* | `<examples>` | **Required** for extraction, structured formatting, classification, and style-matching (`workflows/examples.md`). **Optional / omit** for open-ended architectural brainstorming or deep reasoning where rigid examples anchor creativity too narrowly. |
| **6. Output Schema** | `<output_format>` | Strict structural contract: Markdown layout, XML semantic blocks, or JSON schema (from `workflows/structured-json.md` or `domains/<domain>.md`). |

---

## Stage 3: Target Platform Calibration (3 Tiers)

Check the target tier and specific platform playbook under `platforms/`:
- **Tier 1 (Chatbots):** Apply `platforms/chatbots/<tool>.md` (ChatGPT, Claude, Gemini, Grok, Perplexity) or `universal.md`.
- **Tier 2 (Agentic Automations):** Apply `platforms/agentic/<tool>.md` (n8n, Make, CrewAI, LangChain) or `universal.md` (strict JSON schema, deterministic outputs, zero conversational chatter).
- **Tier 3 (Coding Agents):** Apply `platforms/coding-agents/<tool>.md` (Antigravity with native slash commands like `[/goal](slashCommand;goal)`, `[/teamwork](slashCommand;teamwork)`, `[/plan](slashCommand;plan)`, `[/boost](slashCommand;boost)`, Cursor with `.cursorrules`, Claude Code with `CLAUDE.md`, Lovable, Windsurf) or `universal.md`.

---

## Stage 4: Direct Delivery & Context-Aware Persistence

1. **Brief Strategic Summary (In Chat):** Lead with a concise summary:
   - Target Role & Cognitive Stance
   - Core Mechanism (CoT, Decision Trees, Rubric, or PAS)
   - Key Guardrails & Constraints
   - Expected Output Format
2. **Direct Prompt Delivery (Default):** Immediately include the complete prompt inside a clean, copy-pasteable Markdown code block in the same response (only hold for preview-first approval if the user explicitly asks to review an outline before drafting).
3. **Context-Aware Persistence:**
   - **Marketing / Branded Mode:** Save the prompt deliverable to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/prompts/<prompt_slug>.md` (with internal test copy in `.agents/training-output/<brand_slug>/<project_slug>/prompts/`) and provide a clickable link.
   - **Neutral / Engineering & General Mode:** Keep delivery clean inline in chat (or save to the path requested in the active project workspace) — never require or create a marketing `brand_slug` container.
