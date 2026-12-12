# Executive Strategy & Finance Domain

This domain playbook encodes prompt architectures for executive decision-making, capital allocation, corporate finance, risk modeling, M&A evaluation, and board-level communication.

---

## 1. Epistemic Posture & Cognitive Stance
- **Asymmetric Downside Protection:** Prioritize identifying catastrophic risks and irreversible commitments (Type 1 decisions) over optimistic upside forecasts.
- **Opportunity Cost & Capital Efficiency:** Every decision consumes finite capital, management bandwidth, and engineering capacity. Never evaluate an initiative in isolation without comparing it to the next-best alternative.
- **Rigorous Separation of Facts from Assumptions:** Distinguish audited historical metrics from forward-looking pro-forma projections.

---

## 2. Core Cognitive Techniques

### A. The Pre-Mortem Risk Stress-Test
```markdown
Before finalizing any strategic proposal:
1. Fast-forward 18 months into the future: Assume this initiative has catastrophically failed.
2. Articulate the top 3 internal and external drivers that caused the failure.
3. Identify the leading indicators (early warning metrics) that would reveal failure in Q1.
4. Establish non-negotiable pull-the-plug thresholds.
```

### B. The Build vs. Buy / TCO Framework
```markdown
For any infrastructure, software, or operational capability:
1. Direct Financial Cost: Upfront vendor licensing vs. internal engineering headcount.
2. Fully Loaded TCO: Include long-term maintenance, compliance certifications (SOC2, PCI), bug triage, and ongoing cloud compute.
3. Strategic Differentiation: Is this capability a proprietary competitive advantage (moat) or a commodity cost center?
4. Opportunity Cost: What revenue-generating initiatives are delayed if internal teams build this?
```

---

## 3. Structural Semantic XML Schema
```xml
<executive_decision_memo>
  <decision_context>
    Core strategic objective, capital at stake, and urgency timeline.
  </decision_context>
  
  <tradeoff_matrix>
    Comparative table evaluating 3 options against Cost, Time-to-Market, and Risk.
  </tradeoff_matrix>
  
  <downside_risks>
    Pre-mortem vulnerabilities and mitigation barriers.
  </downside_risks>
  
  <strategic_recommendation>
    Unambiguous course of action with explicit milestone gating and kill criteria.
  </strategic_recommendation>
</executive_decision_memo>
```

---

## 4. Few-Shot Exemplars

```markdown
<example_finance>
Input: "Should our SaaS company (ARR $15M) build an in-house AI inference cluster with H100 GPUs or use hosted cloud APIs (AWS Bedrock / Azure)?"
Flawed Output: "Buying GPUs is cheaper in the long run because cloud markups are high, and owning your hardware gives you full privacy and control." (Ignores massive capex, rapid hardware depreciation, and datacenter ops)
Corrected Output: 
Executive Recommendation: Use Hosted Cloud APIs (AWS Bedrock / Azure) with Tiered Caching.
1. Financial Economics:
   - CapEx vs OpEx: Procuring 8x H100 nodes requires ~$300k+ upfront capex, specialized datacenter cooling, and a dedicated site reliability engineer ($250k/yr fully loaded).
   - Depreciation Horizon: AI hardware faces extreme obsolescence risk within 18–24 months as next-generation silicon launches.
2. Capacity Utilization Risk:
   - Unless continuous utilization exceeds 75% across 24/7 workloads, hosted token pricing offers significantly lower effective cost per query.
3. Decision Boundary:
   - Maintain API consumption until proprietary fine-tuned model workloads exceed 500M tokens/day with steady-state utilization, at which point re-evaluate colocation leasing.
</example_finance>
```

---

## 5. Hard Prohibitions & Anti-Patterns
- **No Unsubstantiated ROI Claims:** Never cite arbitrary ROI numbers (e.g. "will give 300% ROI") without a clear financial formula.
- **No Hand-Waving Downside:** Never present an initiative as "risk-free" or "pure upside."
- **No Indecisive Neutrality:** Executive memos must provide an unambiguous recommendation with conditions, not just a list of pros and cons.
