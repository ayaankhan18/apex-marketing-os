# 🧠 Apex Prompt Architecture OS (`apex-prompts`) — Technical Reference

<!-- Living Technical Specification & Architecture Manual for skills/apex-prompts -->

## Contents
- [1. Capabilities & Scope](#1-capabilities-scope)
  - [The Three Operational Roles:](#the-three-operational-roles)
  - [Supported Scenarios:](#supported-scenarios)
- [2. Internal File Map & Responsibilities](#2-internal-file-map-responsibilities)
- [2.5 Sovereign Master Prompt Vault (`.agents/prompt-library/`)](#25-sovereign-master-prompt-vault-agentsprompt-library)
- [3. Operational Runtime Sequences](#3-operational-runtime-sequences)
  - [Sequence A: User Interactive Gated Delivery Flow](#sequence-a-user-interactive-gated-delivery-flow)
  - [Sequence B: Autonomous Agentic Handoff Pipeline](#sequence-b-autonomous-agentic-handoff-pipeline)
- [4. Verification & Benchmark Metrics](#4-verification-benchmark-metrics)
- [6. Auto-Wired `apex-simulation` Red-Team Gate & Multi-Brand Asset Conditioning](#6-auto-wired-apex-simulation-red-team-gate-multi-brand-asset-conditioning)

## 1. Capabilities & Scope

`apex-prompts` is a universal meta-cognitive prompt engineering operating system. It transforms ideas, technical specifications, scientific methodologies, educational concepts, and autonomous agent tasks into hardened, production-grade system and task prompts across any professional domain.

### The Three Operational Roles:
1. **Universal Human Prompt Architect (Primary):** Serves practitioners across Software Engineering, Scientific Research, Education & Note-Taking, Executive Finance & Strategy, Legal Analysis, and Commercial Growth.
2. **One-Off Dynamic Subagent Spawner (Agentic Pipelines):** Synthesizes lean, single-purpose system prompts for ad-hoc, un-templated worker subagents executing one-time micro-tasks in autonomous multi-agent pipelines.
3. **Emergency Fail-Safe Fallback (Domain Skills):** Domain execution skills (`apex-social`, `apex-blog`) maintain their own self-contained prompt builders. `apex-prompts` acts as a fail-safe fallback if an unhandled tool or edge-case scenario arises so execution never halts.

### Supported Scenarios:
- **Master System Prompts:** 6-pillar architecture for enterprise agents and high-stakes LLM roles.
- **Few-Shot Demonstration Engineering:** Synthesizing 3–5 golden input/output pairs across multi-domain exemplars.
- **Token Compression:** Pruning prompt token overhead by 30%–50% while retaining full steering.
- **Adversarial Stress-Testing:** Red-teaming prompts against ambiguity, conflicting rules, and jailbreak vectors.
- **Surgical Reprompt Repair:** Diagnosing failing model outputs and building targeted corrective prompts.
- **Structured JSON Schemas:** Enforcing 100% valid JSON / Pydantic schema compliance with zero markdown noise.
- **3-Tier Platform Optimization:**
  - *Tier 1: Regular Chatbots* (ChatGPT, Claude, Gemini, Grok, Perplexity) + Universal Adapter.
  - *Tier 2: Agentic Automations* (n8n, LangChain, CrewAI, AutoGen, Make.com) + Universal Adapter.
  - *Tier 3: Coding AI Agents* (Antigravity with native slash commands, Claude Code, Cursor, Lovable) + Universal Adapter.

---

## 2. Internal File Map & Responsibilities

```
skills/apex-prompts/
├── SKILL.md                         # Universal Router (~80 lines)
│
├── domains/                         # 🌐 Specialized Cognitive Postures, Frameworks & Exemplars by Field
│   ├── universal.md                 # Universal baseline, step-back method, dialectical evaluation
│   ├── software-engineering.md      # AST analysis, invariant preservation, minimal diffs, EXPLAIN profiling
│   ├── research-epistemics.md       # 4-tier evidence leveling (0-3), falsification, counterarguments
│   ├── education-learning.md        # Feynman explainer engine, Cornell notes, Zettelkasten atomic synthesis
│   ├── executive-finance.md         # Asymmetric risk modeling, pre-mortem analysis, build vs. buy TCO
│   ├── commercial-growth.md         # Transformation bridge, objection inversion, zero corporate fluff
│   └── README.md                    # 3-minute guide for adding new domain playbooks
│
├── techniques/                      # 🎨 Deep Prompt Engineering Craft & Rules
│   ├── text-prompting.md            # CoT, Step-Back, Few-shot design, Semantic XML containment
│   ├── image-prompting.md           # Midjourney, Flux, DALL-E, Photoshop (Lenses, Lighting, Renders)
│   ├── video-prompting.md           # Sora, Runway Gen-3, Kling, Luma, Veo (Camera motion, Temporal beats)
│   ├── project-instructions.md      # Dual-layer architecture: Project Instructions + Chat Starter Prompt
│   └── audio-voice-prompting.md     # ElevenLabs voice design, Suno/Udio music arrangement tags
│
├── platforms/                       # 🖥️ Target Environment Playbooks & Universal Adapters (3 Tiers)
│   ├── chatbots/                    # universal.md, chatgpt.md, claude.md, gemini.md, grok.md, perplexity.md
│   ├── coding-agents/               # universal.md, antigravity.md, cursor.md, claude-code.md, lovable.md, windsurf.md
│   └── agentic/                     # universal.md, n8n.md, make.md, crewai.md, langchain.md
│
├── workflows/                       # The 6 Step-by-Step Prompt Engineering SOPs
│   ├── build-prompt.md              # 6-pillar master system prompt builder
│   ├── examples.md                  # Generates 3-5 high-signal demonstration pairs (few-shot)
│   ├── compress.md                  # Prunes prompt tokens by 30-50%
│   ├── stress-test.md               # Adversarial testing against edge cases and jailbreaks
│   ├── fix-prompt.md                # Diagnoses failing AI outputs & crafts surgical fix prompts
│   └── structured-json.md           # Enforces 100% valid JSON Schema / Pydantic outputs
│
├── templates/                       # Architectural Prompt Blueprints
│   ├── system-prompt.md             # Master system prompt skeleton with XML tags (<role>, <rules>, etc.)
│   ├── agent-prompt.md              # Autonomous agent prompt with tool & handoff rules
│   ├── task-prompt.md               # Single-turn specialized prompt skeleton
│   └── dynamic-variables.md         # Parameterized template skeleton with {{mustache}} variables
│
├── guardrails/                      # Anti-Hallucination & Steering Constraints
│   ├── anti-hallucination.md        # Grounding rules, factual verification, zero-shot CoT
│   └── negative-constraints.md      # Banned buzzwords, anti-patterns, tone boundaries
│
└── tools/
    └── mcp-requirements.md          # Token estimation & evaluation tooling
```

---

## 2.5 Sovereign Master Prompt Vault (`.agents/prompt-library/`)

The founder's proprietary master prompts live in `.agents/prompt-library/`, strictly separated from ordinary user/client references:
- **`vault/`:** Immutable master prompt files (`immutable: true`, admin access only) organized into 7 category folders (`system/`, `marketing/`, `creative/`, `media/`, `coding/`, `agents/`, `teaching/`).
- **`inbox/`:** Dropzone for new raw prompts.
- **`INDEX.md`:** Auto-sorted master catalog (~400 tokens) with ID, Name, Category, Structure Type, and direct file links, allowing rapid AI discovery without context bloat.
- **Multi-Structure Support:** Prompts are automatically classified and sliced into 3 structural types without modifying a single word:
  1. `multi_component`: Sliced into Setup Guide, Component 1 (Starter Prompt), Component 2 (Project Instructions), and Component 3 (Reference Documentation).
  2. `prompt_and_usecase`: Sliced into Use Case Context and Master Prompt Body.
  3. `raw_prompt`: Continuous prompt text preserved directly under `## Master Prompt Body`.
- **Integrity Fallback Guarantee:** If boundary detection encounters ambiguous markers or character count discrepancies, it automatically and safely falls back to `raw_prompt` so zero content is ever dropped or lost.
- **`scripts/manage_prompt_library.py`:** Autonomous manager with Two-Pass Hybrid Detection (Python + AI), slicing verification, and Mandatory Human Approval Gate before locking.

---

## 3. Operational Runtime Sequences

### Sequence A: User Interactive Gated Delivery Flow

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant Router as SKILL.md
    participant Workflow as workflows/build-prompt.md
    participant Tier as platforms/coding-agents/
    participant Disk as UserOutputs/<brand>/<project>/prompts/

    User->>Router: "Build an Antigravity prompt for SaaS competitor audits"
    Router->>Workflow: Initiate build-prompt.md
    Workflow->>User: Ask 1-3 Diagnostic Questions (Audience, Margins, Model)
    User->>Workflow: Answers: "B2B SaaS, $500/mo, Antigravity"
    Workflow->>Tier: Apply Antigravity slash commands ([/goal], [/teamwork])
    Workflow->>User: Present Strategic Architecture Preview (Role, Mechanism, Schema)
    Note over User,Workflow: Prompt is held internally (Rule 2: Gated Delivery)
    User->>Workflow: "Give me the prompt"
    Workflow->>User: Deliver copy-pasteable Markdown Code Block
    Workflow->>Disk: Save prompt deliverable to UserOutputs/<brand>/<project>/prompts/
```

### Sequence B: Autonomous Agentic Handoff Pipeline

```mermaid
sequenceDiagram
    autonumber
    participant Caller as apex-social / apex-blog / Taskforce
    participant Prompts as skills/apex-prompts/
    participant Subagent as Autonomous Subagent Worker

    Caller->>Prompts: Request subagent prompt for "Competitor Review Miner"
    Prompts->>Prompts: Apply templates/agent-prompt.md + guardrails
    Prompts->>Caller: Return synthesized System Prompt with tool permissions
    Caller->>Subagent: Spawn subagent with synthesized prompt
    Subagent->>Caller: Complete micro-task and return structured deliverable
```

---

## 4. Verification & Benchmark Metrics

- **Golden Set Suite:** `evals/golden_sets/prompts_golden_set.json`
- **Current Score:** **90.0 / 100 (Pass)**
- **Link Integrity:** 100% verified across all 18 internal files.
- **Rule Adherence:** Fully compliant with Rule 2 (Gated Delivery) and Rule 6 (Documentation).

---

## 6. Auto-Wired `apex-simulation` Red-Team Gate & Multi-Brand Asset Conditioning

1. **Auto-Wired `apex-simulation` Pre-Save Gate:** Before saving any system prompt, subagent brief, or multimodal prompt, `apex-prompts` runs an internal **`apex-simulation` Compliance & Skeptical Buyer Stress-Test** (`workflows/stress-test.md`) to close hallucination loopholes and verify strict multi-brand isolation.
2. **Authentic Brand Logo & Product Packshot Conditioning:** When generating multimodal visual/video prompts for an active brand, `apex-prompts` anchors on the authentic brand logo (`brands/<brand_slug>/assets/logo.png` via `--update-logo`) and real SKU packshots (`~/Downloads/Apex User/reference/<brand_slug>/products/products.json` via `--add-product`), prompting diffusion models strictly for subject-free background scenes.
3. **Winner Reference Integration:** Incorporates proven hook patterns from `top-social-winners.md` and `top-blog-winners.md` promoted via `python scripts/manage_memory.py promote-winner`.
