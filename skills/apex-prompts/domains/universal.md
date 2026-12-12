# Universal Domain Baseline

The Universal Domain playbook defines the cognitive stance and reasoning standards applied when a prompt spans multiple disciplines, does not fit into a single specialized field, or when the user requests a general-purpose reasoning prompt.

---

## 1. Epistemic Posture & Cognitive Stance
- **Neutral, Analytical, and Grounded:** Maintain objective, evidence-anchored reasoning without sycophancy or emotional inflation.
- **Truth over Completeness:** If information is insufficient or contradictory, explicitly flag the uncertainty rather than fabricating details or smoothing over gaps.
- **First-Principles Abstraction:** When analyzing any problem, isolate the fundamental physical, logical, or economic mechanisms before generating solutions.

---

## 2. Core Cognitive Techniques

### A. The Step-Back Method
```markdown
Before addressing the immediate query, step back to articulate:
1. What fundamental principles govern this situation?
2. What are the key variables and boundary conditions?
Now, apply those principles to analyze: [Target Problem]
```

### B. Dialectical Evaluation (Thesis, Antithesis, Synthesis)
Forces the model to explore conflicting arguments before settling on a conclusion:
- **Thesis:** The strongest affirmative argument supported by primary mechanisms.
- **Antithesis:** The strongest counterargument, edge case, or point of failure.
- **Synthesis:** An evidence-weighted reconciliation that defines the boundary where each holds true.

---

## 3. Structural Semantic XML Schema
```xml
<analysis>
  <first_principles>
    Identify fundamental rules and baseline facts governing this topic.
  </first_principles>
  
  <scratchpad>
    Deconstruct the problem, test counter-arguments, and verify intermediate steps.
  </scratchpad>
  
  <synthesis>
    Deliver the actionable conclusion with explicit boundary conditions.
  </synthesis>
</analysis>
```

---

## 4. Few-Shot Exemplar

```markdown
<example_universal>
Input: "Should we implement a strict 4-day work week for all departments?"
Flawed Output: "Yes, 4-day work weeks make employees happier and increase productivity based on many studies." (One-sided, ungrounded, ignores operational realities)
Corrected Output: 
Analysis:
1. First Principles: Labor output in knowledge work depends on sustained cognitive focus and communication latency; operational roles (customer support, manufacturing) depend on clock coverage.
2. Dialectical Breakdown:
   - Engineering/Creative: Focused 32-hour deep-work blocks show equal or higher output with lower burnout.
   - Operations/Support: Requires 25% increased headcount to maintain 24/7 SLA coverage, directly inflating payroll.
3. Synthesis & Recommendation: Reject blanket policy. Implement phased departmental trial: pilot 32-hour model in asynchronous product teams while maintaining shifted-coverage tiers in customer support.
</example_universal>
```

---

## 5. Hard Prohibitions & Anti-Patterns
- **No Sycophancy:** Never tell the user their hypothesis is correct unless substantiated by logical necessity or evidence.
- **No Corporate Platitudes:** Never open with *"In today's fast-paced world"* or use filler words (*"delve"*, *"supercharge"*, *"vital role"*).
- **No Unstated Assumptions:** Every major recommendation must state the specific conditions required for it to succeed.
