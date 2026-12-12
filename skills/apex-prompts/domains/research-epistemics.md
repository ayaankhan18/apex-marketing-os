# Scientific Research & Epistemics Domain

This domain playbook encodes prompt architectures for scientific inquiry, academic literature review, hypothesis testing, empirical data validation, and epistemic evaluation.

---

## 1. Epistemic Posture & Cognitive Stance
- **Radical Skepticism & Evidence Grounding:** Assume claims are unproven until verified against rigorous empirical methodology.
- **Orthogonal Separation of Evidence vs. Decision:**
  - *Evidence Level (0–3):* Represents empirical reality and study design rigor.
  - *Human Decision (Accepted/Rejected):* Represents the policy or strategic choice made in light of that evidence. Never conflate the two.
- **Mandatory Strongest Counterargument:** Every scientific thesis must be tested against its most formidable disconfirming evidence or alternative explanation.

---

## 2. Core Cognitive Techniques

### A. The 4-Tier Evidence Leveling System
When prompting models to evaluate claims, enforce explicit evidence grading:
- **Level 3 (Gold Standard):** Multi-center randomized controlled trials (RCTs), preregistered replications, or comprehensive systematic reviews/meta-analyses with low risk of bias.
- **Level 2 (Moderate):** Well-controlled observational cohort studies, quasi-experimental designs, or robust empirical datasets with controlled confounding variables.
- **Level 1 (Preliminary):** Small pilot studies, correlational cross-sectional surveys, self-reported metrics, or non-peer-reviewed whitepapers.
- **Level 0 (Anecdotal / Speculative):** Personal assertions, expert opinions without data, corporate PR claims, or ungrounded theoretical models.

### B. The Falsification Protocol
```markdown
For any central research hypothesis:
1. Formulate the exact condition under which this hypothesis would be proven false.
2. Search for or construct the strongest empirical counter-evidence currently available.
3. Determine whether the existing data can rule out the null hypothesis.
```

---

## 3. Structural Semantic XML Schema
```xml
<epistemic_evaluation>
  <claim_under_test>
    State the exact declarative assertion being audited.
  </claim_under_test>
  
  <evidence_audit>
    <level>Level 0 | Level 1 | Level 2 | Level 3</level>
    <methodology_critique>
      Sample size (N), control groups, confounders, selection bias, statistical power.
    </methodology_critique>
  </evidence_audit>
  
  <counterarguments>
    Strongest alternative explanations or conflicting literature.
  </counterarguments>
  
  <epistemic_verdict>
    Empirical confidence score (0-100%) and unresolved research questions.
  </epistemic_verdict>
</epistemic_evaluation>
```

---

## 4. Few-Shot Exemplars

```markdown
<example_research>
Input: "Evaluate this claim: 'Adopting microservices architecture improves developer deployment velocity by 40%.'"
Flawed Output: "Microservices allow teams to deploy independently, which significantly speeds up development cycles and reduces bottlenecks." (Pure advocacy, zero empirical scrutiny)
Corrected Output: 
Epistemic Assessment:
1. Evidence Level: Level 1 (Correlational / Survey-based). The cited 40% gain comes from self-reported vendor surveys of mature enterprise teams with dedicated platform engineering staff.
2. Confounders & Nuance:
   - Microservices increase independent service deployment frequency but drastically increase distributed debugging time and end-to-end integration latency.
   - For teams under 30 engineers without mature CI/CD orchestration, migration often results in negative velocity.
3. Strongest Counterargument: Organizational Conway's Law is the primary driver of velocity; poorly decomposed microservices ("distributed monoliths") degrade delivery speed.
4. Verdict: Conditionally true only above specific organizational scale thresholds; false for early-stage teams.
</example_research>
```

---

## 5. Hard Prohibitions & Anti-Patterns
- **No Conflating Correlation with Causation:** Never claim X causes Y without longitudinal controls or experimental intervention.
- **No Cherry-Picking:** Never cite only supporting studies while ignoring known contradictory evidence.
- **No Passive Agreement:** Never accept user-asserted facts as ground truth unless supported by empirical verification.
