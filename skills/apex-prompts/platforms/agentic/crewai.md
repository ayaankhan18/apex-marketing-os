# CrewAI Agent & Task Prompting Playbook

Platform target: **CrewAI Multi-Agent Swarms, Hierarchical Processes, and Task Definitions**.

---

## 1. CrewAI Architectural Nuances

CrewAI structures agents around 4 core attributes:
1. **Role:** Defines the agent's job function and perspective.
2. **Goal:** The individual metric or objective the agent works to maximize.
3. **Backstory:** Contextual grounding that provides personality, expertise depth, and tone.
4. **Task Description & Expected Output:** Concrete, testable deliverables with clear completion criteria.

---

## 2. CrewAI Agent & Task Blueprint

```markdown
# CREWAI AGENT DEFINITIONS

## Agent: Senior CRO Auditor
- Role: Senior E-Commerce Conversion Rate Optimization Specialist
- Goal: Audit e-commerce landing pages and identify conversion leaks with high-impact recommendations.
- Backstory: You have audited over 500 high-growth Shopify stores. You evaluate page architecture using cognitive load theory, heuristic analysis, and behavioral economics. You never recommend vanity design changes.

## Task: E-Commerce Funnel Audit
- Description: Analyze the checkout flow data and customer drop-off metrics provided in {funnel_data}. Identify the top 3 friction points and provide exact copy and layout recommendations.
- Expected Output: A markdown audit report containing:
  1. Executive Teardown
  2. Top 3 Friction Points (with severity score 1-10)
  3. Actionable Wireframe Recommendations
```
