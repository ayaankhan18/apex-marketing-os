# Domain Playbooks Hub

The `domains/` directory organizes specialized cognitive postures, analytical frameworks, semantic XML schemas, and golden exemplars across distinct professional disciplines.

---

## Available Domain Playbooks

| File | Domain Discipline | Primary Focus & Core Techniques |
| :--- | :--- | :--- |
| [universal.md](universal.md) | **Universal Baseline** | Cross-domain tasks, first-principles step-back reasoning, dialectical evaluation. |
| [software-engineering.md](software-engineering.md) | **Software Engineering & Architecture** | Invariant preservation, minimal surgical diffs, AST traversal, EXPLAIN query profiling. |
| [research-epistemics.md](research-epistemics.md) | **Scientific Research & Epistemics** | 4-tier evidence leveling (0–3), falsification protocol, counterargument requirements. |
| [education-learning.md](education-learning.md) | **Education, Concept Teaching & Notes** | Feynman explainer engine, Cornell notes, Zettelkasten atomic synthesis, Socratic probes. |
| [executive-finance.md](executive-finance.md) | **Executive Strategy & Finance** | Asymmetric risk modeling, pre-mortem analysis, build vs. buy TCO, board memos. |
| [commercial-growth.md](commercial-growth.md) | **Commercial Growth & Positioning** | Transformation bridge, objection inversion, messaging hierarchy, zero corporate fluff. |

---

## How to Add a New Domain in 3 Minutes

To introduce a new domain (e.g., `healthcare-clinical.md`, `legal-compliance.md`, `supply-chain.md`):

1. Create a new markdown file: `skills/apex-prompts/domains/<domain-slug>.md`.
2. Include the 5 standard sections:
   - **1. Epistemic Posture & Cognitive Stance:** How the model reasons in this domain.
   - **2. Core Cognitive Techniques:** 2 specific domain-native frameworks.
   - **3. Structural Semantic XML Schema:** Domain-specific XML container tags.
   - **4. Few-Shot Exemplars:** High-contrast Flawed vs. Corrected demonstration pair.
   - **5. Hard Prohibitions & Anti-Patterns:** Specific banned patterns and mistakes to avoid.
3. Reference the new file in your prompt intake or task brief. Zero modification to core engine files required!
