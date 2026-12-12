# Project Instructions Architecture & Dual-Layer Session Design

This guide codifies the gold standard for engineering persistent system instructions across **Claude Projects, ChatGPT Custom GPTs, Cursor `.cursorrules`, and Antigravity Rules**.

---

## 1. The Dual-Layer System Architecture

A common failure mode in LLM project design is cramming everything into a single prompt that must be repeatedly pasted. The gold standard separates system instructions into two distinct, un-confused layers:

```mermaid
flowchart TD
    subgraph Layer1["Layer 1: Project Instructions (Set Once, Never Touched Again)"]
        direction TB
        L1A["System Identity & Skeptical Posture"]
        L1B["Architectural Principles & Tie-Breaking"]
        L1C["Persistent File Schemas (01_Config, 02_Log, etc.)"]
        L1D["Multi-Stage Pipeline & Hard Output Gating"]
        L1E["Hard Rules (Absolute, Unoverridable)"]
    end
    
    subgraph Layer2["Layer 2: Chat Starter Prompt (Pasted Fresh Every Session)"]
        direction TB
        L2A["Activate Full Pipeline from Instructions"]
        L2B["Run Project File Health Check across all files"]
        L2C["Trigger Intake if Config is empty"]
        L2D["Enforce Retrieval-Before-Action on user request"]
    end
    
    Layer2 --> Layer1
```

### Layer 1: Fixed Project Instructions (The Engine)
Set in the Project's System Instructions field. This defines:
- **System Role & Epistemic Posture:** Skepticism over confidence, maximizing survival rate of conclusions rather than raw volume.
- **Environment Assumptions:** Treat the project files as persistent durable storage; prohibit disclaimers about temporary sandboxes during standard operations.
- **Architectural Principles (Tie-Breaking Hierarchy):**
  1. Truth over completeness.
  2. Evidence over eloquence.
  3. Maintainability over cleverness.
  4. Retrieval before new generation.
  5. Simplicity before additional structure.
- **Failure Recovery Protocols:** If data is missing or contradictory, STOP, explain exactly what is missing, recommend the minimum fix, and wait. Never guess past a gap.
- **Hard Rules:** Non-negotiable constraints that no user command or creative prompt can override.

### Layer 2: Chat Starter Prompt (The Session Activator)
Pasted fresh into the chat at the start of each session:
```
Load the engine from Project Instructions — full pipeline, including the Knowledge Retrieval Protocol.

Check 01_Config.md — if missing/empty, run intake questions before anything else.
Otherwise, run the Project Health Check across all project files now and wait for my next instruction.

For whatever I ask next: run Intent Classification, then retrieve relevant existing knowledge/assets before doing anything else.
```

---

## 2. Stateful File System Architecture

To prevent LLM amnesia between sessions, project instructions should establish a numbered set of files maintained autonomously by the AI:

| File | Purpose & Lifecycle |
|---|---|
| `01_Config.md` | Client parameters, brand voice, target audience, compliance rules (populated via conversational intake, never hand-filled). |
| `02_Research_Log.md` | Append-only raw research passes with timestamp, sources, and consensus findings. |
| `03_Hypothesis_Log.md` | Structured claims with independent Evidence Assessment and Human Decision tracking. |
| `04_Accepted_Knowledge.md` | Verified insights that meet high evidence thresholds, ready for downstream synthesis. |
| `05_Disproved_Hypotheses.md` | Documented dead ends and disproven claims to prevent re-testing failure points. |
| `06_Revision_Queue.md` | Child hypotheses flagged for re-review when parent assumptions change. |
| `07_Assets_Library.md` | Reusable frameworks, mental models, prompt templates, and writing patterns. |

---

## 3. Evidence-vs-Decision Separation (The Orthogonal Axis)

When designing reasoning systems, never conflate evidence strength with editorial acceptance:
- **Evidence Level (0–3):** Moves *only* when real-world evidence changes (sources, data, testing).
- **Human Decision:** Records human editorial judgment (Accepted, Rejected, Needs More Research).
- **Rule:** A human accepting a claim does **not** upgrade its Evidence Level. Downstream output generators must enforce Hard Output Gating (e.g. client recommendations require Level 2+; public blogs can use Level 1 if clearly labeled).
