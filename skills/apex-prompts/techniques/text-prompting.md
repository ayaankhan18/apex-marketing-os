# Advanced Text Prompting & Cognitive Steering Techniques

This guide encodes the deep mechanics of prompt engineering for Large Language Models across all professional disciplines. It moves beyond superficial prompts to provide deterministic cognitive control over LLM reasoning and outputs.

---

## Contents
- [1. Domain Decoupling & Specialized Domain Playbooks](#1-domain-decoupling-specialized-domain-playbooks)
- [2. Education, Concept Teaching & Structured Note-Taking Craft](#2-education-concept-teaching-structured-note-taking-craft)
  - [A. The Feynman Technique Prompt Engine](#a-the-feynman-technique-prompt-engine)
  - [B. Structured Note-Taking Architectures](#b-structured-note-taking-architectures)
- [3. Cognitive Steering Methods across Multi-Domain Exemplars](#3-cognitive-steering-methods-across-multi-domain-exemplars)
  - [A. Step-Back Prompting (First Principles Abstraction)](#a-step-back-prompting-first-principles-abstraction)
  - [B. Few-Shot Demonstration Design (The Multi-Domain 3-5 Rule)](#b-few-shot-demonstration-design-the-multi-domain-3-5-rule)
  - [C. Directional-Stimulus Prompting (Semantic Anchors)](#c-directional-stimulus-prompting-semantic-anchors)
- [4. Structural Containment via Semantic XML Tagging](#4-structural-containment-via-semantic-xml-tagging)

## 1. Domain Decoupling & Specialized Domain Playbooks

Prompt engineering operates at the foundational cognitive layer beneath individual industries. To ensure the engine scales effortlessly to any field without bloating or coupling, domain-specific postures, frameworks, and exemplars are organized in dedicated files under [domains/](../domains/):

| Domain | Dedicated Playbook | Key Cognitive Mechanics |
|---|---|---|
| **Universal Baseline** | [domains/universal.md](../domains/universal.md) | First-principles step-back reasoning, dialectical evaluation, truth over completeness. |
| **Software Engineering** | [domains/software-engineering.md](../domains/software-engineering.md) | Invariant preservation, minimal surgical diffs, AST traversal, EXPLAIN profiling. |
| **Scientific Research** | [domains/research-epistemics.md](../domains/research-epistemics.md) | 4-tier evidence leveling (0–3), falsification protocol, counterargument requirements. |
| **Education & Notes** | [domains/education-learning.md](../domains/education-learning.md) | Feynman explainer engine, Cornell note synthesis, Zettelkasten atomic cards, Socratic probes. |
| **Executive & Finance** | [domains/executive-finance.md](../domains/executive-finance.md) | Asymmetric risk modeling, pre-mortem analysis, build vs. buy TCO, board memos. |
| **Commercial & Growth** | [domains/commercial-growth.md](../domains/commercial-growth.md) | Transformation bridge, objection inversion, messaging hierarchy, zero corporate fluff. |

See [domains/README.md](../domains/README.md) for instructions on adding new specialized domains (e.g. Healthcare, Legal, Supply Chain).

---

## 2. Education, Concept Teaching & Structured Note-Taking Craft

When prompting LLMs to teach concepts or synthesize research into permanent notes, avoid passive summaries. Use structured pedagogical frameworks:

### A. The Feynman Technique Prompt Engine
Forces the model to build authentic conceptual intuition by eliminating technical jargon and validating understanding through layered explanations:
```markdown
# PEDAGOGICAL INSTRUCTION: THE FEYNMAN EXPLAINER

Concept to Teach: [Complex Topic, e.g. "Distributed Raft Consensus Algorithm"]

## EXPLANATION PROTOCOL
1. The Intuition Anchor (ELIF - Explain Like I'm Five):
   - Explain the core mechanism using a tangible real-world analogy (e.g. a council of friends agreeing on a dinner spot over unstable phone lines).
   - Prohibit all technical jargon in this opening section.
2. The Mechanical Breakdown (Under the Hood):
   - Introduce the formal technical components (Leader election, Log replication, Heartbeats).
   - Explain *why* each mechanism exists by showing what fails without it.
3. The Failure-Mode Stress Test:
   - Identify the primary edge-case or bottleneck (e.g. network partition, split-vote).
4. The Comprehension Probe:
   - Formulate 2 Socratic challenge questions that test whether the learner understands the concept versus merely memorizing terms.
```

### B. Structured Note-Taking Architectures

#### 1. The Cornell Note-Taking Prompt Pattern
```markdown
# CORNELL NOTE SYNTHESIS
Format the provided source lecture/transcript into a rigorous Cornell Notes structure:
- CUE COLUMN (Left): High-impact trigger questions, core vocabulary terms, and flashcard recall prompts.
- NOTES COLUMN (Right): Concise bullet points, formula derivations, key mechanisms, and causal diagrams.
- SUMMARY (Bottom): Exactly 2-3 sentences capturing the foundational takeaway that answers the cue questions.
```

#### 2. The Zettelkasten Atomic Note Prompt Pattern
```markdown
# ZETTELKASTEN ATOMIC NOTE MAKER
Extract the single most durable, reusable insight from the provided context:
- Title: [Action-oriented declarative statement, e.g. "Cache Invalidation Causes Cascading System Failures"]
- Core Thesis: [1 paragraph explaining the mechanism in your own words]
- Connections: [Link to related concepts or opposing ideas]
- Context/Origin: [Source citation with specific page/section]
```

---

## 3. Cognitive Steering Methods across Multi-Domain Exemplars

### A. Step-Back Prompting (First Principles Abstraction)
When dealing with complex technical, scientific, or strategic problems, force the model to state first principles before diving into surface execution:
```markdown
Before addressing the specific problem, take a step back and answer:
1. What fundamental physical, economic, algorithmic, or behavioral law governs this domain?
2. What is the established baseline consensus?
Now, apply those first principles to evaluate the specific situation: [Target Query].
```

### B. Few-Shot Demonstration Design (The Multi-Domain 3-5 Rule)
Few-shot exemplars teach patterns far more effectively than abstract rules. Demonstrate excellence across diverse fields:

```markdown
<!-- Software Engineering Exemplar -->
<example_engineering>
Input: "Optimize this SQL query for customer orders."
Flawed Output: "Here is a faster query with some indexes." (Vague, unprofiled, zero execution plan reasoning)
Corrected Output: "Analysis of EXPLAIN ANALYZE reveals a sequential scan on the 10M-row orders table due to a missing composite index on (customer_id, created_at). Applying:
CREATE INDEX idx_orders_customer_created ON orders(customer_id, created_at DESC);
This converts the cost from 45,200 to 12.4 with an index-only scan."
</example_engineering>

<!-- Epistemic Research Exemplar -->
<example_research>
Input: "Evaluate this finding: 'Remote work increases software developer productivity by 35%.'"
Flawed Output: "Remote work is great and helps developers focus better without office distractions." (Sycophantic, zero evidence rigor)
Corrected Output: "Evidence Assessment: Level 1 (Observational). Source relies on self-reported survey data from a single vendor report with self-selection bias. Triangulated engineering commits across GitHub show neutral to modest output gains (+4-7%) with increased async code-review latency.
Strongest Counterargument: Self-reported productivity conflates perceived personal comfort with team-level delivery velocity."
</example_research>

<!-- Executive Strategy Exemplar -->
<example_strategy>
Input: "Should we build our own custom billing infrastructure?"
Flawed Output: "Building your own billing gives you maximum flexibility and saves SaaS subscription fees." (Ignores maintenance cost and compliance liability)
Corrected Output: "Recommendation: Buy / Integrate Established Solution (e.g. Stripe/Orb).
1. Total Cost of Ownership: A custom recurring billing engine requires 2 dedicated engineers for PCI-DSS compliance, tax calculation, and edge-case proration ($350k/yr ongoing).
2. Opportunity Cost: 6 months of delayed core product roadmap.
3. Decision Boundary: Only build in-house if transaction volume exceeds $50M GMV and payment margin optimization represents your primary competitive moat."
</example_strategy>
```

### C. Directional-Stimulus Prompting (Semantic Anchors)
Provide low-token hint anchors that steer tone, vocabulary, and cognitive trajectory without dictating every word:
- *Engineering:* `[HINT: Focus on AST traversal, thread-safety, and deterministic memory limits.]`
- *Pedagogy:* `[HINT: Use concrete mechanical analogies, avoid textbook jargon, test mental models.]`
- *Strategy:* `[HINT: Emphasize downside protection, capital efficiency, and irreversible commitments.]`

---

## 4. Structural Containment via Semantic XML Tagging

Frontier LLMs (especially Claude, Gemini, and GPT-4o) treat XML tags as strict context boundaries. Use standardized tags to build impenetrable instruction containers:

| Tag | Multi-Domain Purpose |
|---|---|
| `<system_role>` | Domain identity, technical authority level, and epistemic posture. |
| `<context>` | Background parameters, system state, research files, or data payloads. |
| `<principles>` | Tie-breaking priority order when goals compete (e.g. Truth over Completeness). |
| `<rules>` | Hard non-negotiable negative constraints and boundaries. |
| `<thinking>` | Internal scratchpad where the model verifies intermediate logic before final output. |
| `<output_format>` | Exact visual, algorithmic, or schema structure required. |
