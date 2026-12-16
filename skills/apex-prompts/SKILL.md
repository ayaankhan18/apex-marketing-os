---
name: apex-prompts
description: Universal prompt architecture & cognitive engineering operating system across all professional domains (Software Engineering, Scientific Research, Education & Note-Taking, Executive Strategy, and Commercial Growth) — engineers, optimizes, stress-tests, and refines production-grade system prompts, task prompts, few-shot exemplars, one-off dynamic subagent prompts, multimodal prompts (image, video, audio), project instructions, and token-compressed prompt templates across 3 model tiers (Chatbots, Coding Agents, and Agentic Automations) with dedicated platform playbooks and a sovereign founder prompt vault. Use when the user asks to "write a prompt," "improve a prompt," "make an agent prompt," "engineer a master prompt," "write an image/video prompt," or "build project instructions."
metadata:
  tier: domain-skill
  canonical_dir: skills/apex-prompts/
---

# Apex Prompt Architecture Operating System

A universal meta-cognitive prompt engineering operating system. It does not write casual or generic prompts — it deterministically architectures production-grade, hardened system prompts, multimodal prompts, and task instructions across any professional domain. It supports dual variable modes: **Interactive Mode** (asking 1–3 targeted questions to users) and **Template Mode** (`{{mustache}}` parameters for agents). For branded/marketing work, deliverables save to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/prompts/<name>.md` (with internal test sandbox in `.agents/training-output/<brand_slug>/<project_slug>/prompts/`). For standalone non-brand or software engineering prompts, deliver directly inline (and optionally save to the active project workspace without requiring a brand container). Creator training exemplars reside in `.agents/training-references/prompts/`.

## Contents
- [Autonomous Natural Language Intent Triggers (Zero-Command Execution)](#autonomous-natural-language-intent-triggers-zero-command-execution)
- [The Three Operational Roles of This Engine](#the-three-operational-roles-of-this-engine)
- [File Map](#file-map)
- [Routing: Which Module Applies](#routing-which-module-applies)
- [Always True, Regardless of Workflow](#always-true-regardless-of-workflow)
- [When to Activate](#when-to-activate)
- [Anti-Patterns](#anti-patterns)

## Autonomous Natural Language Intent Triggers (Zero-Command Execution)

Do NOT wait for the user to type `/prompt:*` commands. Whenever the user expresses natural language intent, immediately map to the module:
- *"I need a system prompt / custom instructions for [task]"* $\rightarrow$ `workflows/build-prompt.md`
- *"Create an image prompt for Midjourney / Flux / Photoshop"* $\rightarrow$ `techniques/image-prompting.md`
- *"Write a video generation prompt for Sora / Runway / Kling"* $\rightarrow$ `techniques/video-prompting.md`
- *"Make a prompt that outputs strict JSON / Pydantic schema"* $\rightarrow$ `workflows/structured-json.md`
- *"Give me 3-5 few-shot input/output examples for this task"* $\rightarrow$ `workflows/examples.md`
- *"Compress this verbose prompt to save tokens"* $\rightarrow$ `workflows/compress.md`
- *"Test / red-team this prompt for hallucinations or jailbreaks"* $\rightarrow$ `workflows/stress-test.md`
- *"Fix this prompt because the AI output was terrible"* $\rightarrow$ `workflows/fix-prompt.md`


## The Three Operational Roles of This Engine

1. **Universal Human Prompt Architect (Primary):**
   - Serves human practitioners across all fields: Software Engineering, Scientific & Clinical Research, Education & Structured Note-Taking, Executive Finance & Strategy, Legal Analysis, and Commercial Growth.
2. **One-Off Dynamic Subagent Spawner (Agentic Pipelines):**
   - Synthesizes lean, single-purpose system prompts for ad-hoc, un-templated worker subagents executing one-time micro-tasks in complex autonomous workflows.
3. **Emergency Fail-Safe Fallback (Domain Skills):**
   - Domain execution skills (`apex-social`, `apex-blog`) maintain their own native, self-contained prompt builders. `apex-prompts` acts as a fail-safe fallback if an edge-case tool or unhandled scenario arises so execution never halts.

## File Map

```
domains/                   Specialized cognitive postures, frameworks & exemplars by discipline
  universal.md               Domain-agnostic baseline, step-back method, dialectical evaluation
  software-engineering.md    AST analysis, invariant preservation, minimal diffs, EXPLAIN profiling
  research-epistemics.md     4-tier evidence leveling (0-3), falsification, counterarguments
  education-learning.md      Feynman explainer engine, Cornell notes, Zettelkasten atomic synthesis
  executive-finance.md       Asymmetric risk modeling, pre-mortem analysis, build vs. buy TCO
  commercial-growth.md       Transformation bridge, objection inversion, zero corporate fluff
  README.md                  3-minute guide for adding new domain playbooks
techniques/                Deep prompt engineering craft & rules
  text-prompting.md          CoT, Step-Back, Few-shot design, Semantic XML containment, Extensible Domain Registry
  image-prompting.md         Midjourney, Flux, DALL-E, Photoshop (Lenses, Lighting, Renders)
  video-prompting.md         Sora, Runway Gen-3, Kling, Luma, Veo (Camera motion, Temporal beats)
  project-instructions.md    Dual-layer architecture: Project Instructions + Chat Starter Prompt
  audio-voice-prompting.md   ElevenLabs voice design, Suno/Udio music arrangement tags
platforms/                 Target environment playbooks & universal adapters (3 Tiers)
  chatbots/                  universal.md, chatgpt.md, claude.md, gemini.md, grok.md, perplexity.md
  coding-agents/             universal.md, antigravity.md, cursor.md, claude-code.md, lovable.md, windsurf.md
  agentic/                   universal.md, n8n.md, make.md, crewai.md, langchain.md
workflows/                 Step-by-step prompt engineering SOPs
  build-prompt.md            Turns a rough idea into a complete 6-pillar production system prompt
  examples.md                Generates 3-5 high-signal input/output demonstration pairs (few-shot)
  compress.md                Prunes prompt tokens by 30-50% while preserving steering
  stress-test.md             Adversarial testing against edge cases, ambiguities & jailbreaks
  fix-prompt.md              Diagnoses failing AI outputs & crafts a surgical fix prompt
  structured-json.md         Enforces 100% valid JSON Schema / Pydantic outputs
templates/                 Standard architectural prompt blueprints & skeletons
  system-prompt.md           Master system prompt skeleton with XML tags (<role>, <rules>, etc.)
  agent-prompt.md            Autonomous dynamic subagent prompt with single-use contract & teardown
  task-prompt.md             High-precision single-turn execution prompt skeleton
  dynamic-variables.md       Parameterized template skeleton with {{mustache}} variables
guardrails/                Anti-hallucination & steering constraints
  anti-hallucination.md      Grounding rules, factual verification, zero-shot CoT
  negative-constraints.md    Banned buzzwords, anti-patterns, tone boundaries
tools/
  mcp-requirements.md        Token estimation, prompt evaluation, and testing tools
```

## Routing: Which Module Applies

| The user or agent is asking for... | Go to |
|---|---|
| A new master system prompt or agent prompt from an idea | `workflows/build-prompt.md` |
| Domain-specific cognitive posture, frameworks & exemplars | `domains/<domain>.md` (Engineering, Research, Education, Finance, Commercial, Universal) |
| Image prompt craft (Midjourney, Flux, DALL-E, Photoshop) | `techniques/image-prompting.md` |
| Video prompt craft (Runway Gen-3, Sora, Kling, Luma, Veo) | `techniques/video-prompting.md` |
| Persistent project rules, .cursorrules, or Custom Instructions | `techniques/project-instructions.md` |
| Educational breakdowns, conceptual teaching, or note-taking | `techniques/text-prompting.md` |
| Voice or music generation prompts (ElevenLabs, Suno, Udio) | `techniques/audio-voice-prompting.md` |
| 3-5 input/output demonstration pairs to teach an AI a format | `workflows/examples.md` |
| Reducing the length/cost of a verbose prompt by 30-50% | `workflows/compress.md` |
| Finding breaking points, hallucinations, or edge cases | `workflows/stress-test.md` |
| Fixing a prompt that generated poor, generic, or broken outputs | `workflows/fix-prompt.md` |
| Enforcing strict JSON Schema or Pydantic output formatting | `workflows/structured-json.md` |

### Templates, Guardrails & Platform Playbook Index

- **Prompt Blueprints:** [system-prompt.md](templates/system-prompt.md) · [agent-prompt.md](templates/agent-prompt.md) · [task-prompt.md](templates/task-prompt.md) · [dynamic-variables.md](templates/dynamic-variables.md)
- **Guardrails:** [anti-hallucination.md](guardrails/anti-hallucination.md) · [negative-constraints.md](guardrails/negative-constraints.md)
- **Chatbots (`platforms/chatbots/`):** [universal.md](platforms/chatbots/universal.md) · [chatgpt.md](platforms/chatbots/chatgpt.md) · [claude.md](platforms/chatbots/claude.md) · [gemini.md](platforms/chatbots/gemini.md) · [grok.md](platforms/chatbots/grok.md) · [perplexity.md](platforms/chatbots/perplexity.md)
- **Coding Agents (`platforms/coding-agents/`):** [universal.md](platforms/coding-agents/universal.md) · [antigravity.md](platforms/coding-agents/antigravity.md) · [claude-code.md](platforms/coding-agents/claude-code.md) · [cursor.md](platforms/coding-agents/cursor.md) · [lovable.md](platforms/coding-agents/lovable.md) · [windsurf.md](platforms/coding-agents/windsurf.md)
- **Agentic Automations (`platforms/agentic/`):** [universal.md](platforms/agentic/universal.md) · [crewai.md](platforms/agentic/crewai.md) · [langchain.md](platforms/agentic/langchain.md) · [make.md](platforms/agentic/make.md) · [n8n.md](platforms/agentic/n8n.md)

## Always True, Regardless of Workflow

1. **The Interactive Probing Rule:** When a human user gives a brief prompt request, ask 1–3 diagnostic questions (Domain/Role, Core Transformation, Platform/Model Target). Never assume or restrict to marketing.
2. **Direct Delivery Default (Requirements-Clear Protocol):**
   - Once core requirements are clear (either on Turn 1 or after 1–3 probing / `/grill-me` alignment questions), deliver a concise **strategic architecture summary** (Role, Core Mechanism, Negative Constraints, Output Schema) **alongside the complete, ready-to-copy Markdown prompt block** right away.
   - Only pause with a preview-only outline if the user explicitly asks to review the architecture before generating the prompt.
3. **Platform Targeting Standard (Dedicated vs. Universal):**
   - If the user specifies a tool (e.g. Antigravity, Cursor, ChatGPT, Claude), apply that tool's dedicated playbook under `platforms/<tier>/<tool>.md`.
   - If the user asks for a prompt that **"works for all AI models"** or does not specify, route to `platforms/<tier>/universal.md` (clean Markdown headers, universal XML tags, zero platform-specific syntax).
4. **Coding Agents (Antigravity Native Slash Commands):**
   - For Antigravity, embed native clickable links: `[/goal](slashCommand;goal)`, `[/teamwork](slashCommand;teamwork)`, `[/plan](slashCommand;plan)`, `[/boost](slashCommand;boost)`, `[/grill-me](slashCommand;grill-me)`, `[/browser](slashCommand;browser)`.
5. **The Sovereign Master Prompt Library (`.agents/prompt-library/`):**
   - The master library is **Founder / Admin Eyes Only** and strictly **read-only to AI** (`immutable: true`).
   - Check `.agents/prompt-library/INDEX.md` (~300 tokens) before drafting to see if a proven prompt exists in the vault.
   - Any new prompt dropped in `inbox/` requires Pass 1 + Pass 2 analysis and **mandatory human approval** before locking into the vault.
6. **Auto-Wired `apex-simulation` Red-Team & Multi-Brand Guard (Pre-Save Gate):**
   - Before saving any production system prompt, subagent instruction, or multimodal image/video prompt, run an automatic internal **`apex-simulation` Compliance & Skeptical Buyer Stress-Test** (`workflows/stress-test.md` + `skills/apex-simulation/personas/compliance.md`) to close hallucination loopholes and verify that any brand-specific tokens (`brands/<brand_slug>/assets/logo.png`, `~/Downloads/Apex User/reference/<brand_slug>/products/products.json`) belong strictly to the active `<brand_slug>`.
7. **Context-Aware Persistence:**
   - **Marketing / Branded Mode:** Save finished prompts in `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/prompts/<name>.md` (with internal test sandbox in `../../.agents/training-output/<brand_slug>/<project_slug>/prompts/<name>.md`) and provide a clickable link.
   - **Non-Brand / Engineering Mode:** Deliver the ready-to-copy prompt block inline in chat (no brand onboarding or `outputs/<brand_slug>/` directory required unless the user asks to save to a file).
8. **Skill Governance:** All changes and decisions are logged in `../../governance/apex-prompts/`.

---

## When to Activate

- Engineering, compressing, stress-testing, or fixing production system prompts, subagent instructions, JSON schema prompts, or multimodal image/video prompts.

## Anti-Patterns

- Never force marketing vocabulary (`ICP`, `Offer`) or `outputs/<brand_slug>/` onto standalone engineering, research, or general-purpose prompts.
- Never withhold a ready prompt behind an extra confirmation turn once requirements are already aligned.
- Never mutate locked vault prompts in `.agents/prompt-library/vault/` directly.
