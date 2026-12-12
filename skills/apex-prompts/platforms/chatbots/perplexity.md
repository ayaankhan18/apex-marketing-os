# Perplexity AI Prompting Playbook

Platform targets: **Perplexity Pro, Sonar Models, and Search-Augmented Research Chains**.

---

## 1. Perplexity Architectural Nuances

Perplexity is an active citation and research engine. Prompts should focus on search boundaries, source quality filtering, and citation attribution:
1. **Source Tiering Directives:** Instruct Perplexity which domains to prioritize:
   - *"Prioritize authoritative primary sources: official documentation, academic papers, and verified technical blogs. Ignore automated AI aggregators, forum spam, and generic listicles."*
2. **Citation Density Requirements:**
   - Require explicit bracketed inline citations `[1]`, `[2]` for every factual assertion.
3. **Structured Synthesis:**
   - Direct Perplexity to synthesize consensus vs. controversy rather than just quoting single snippets.

---

## 2. Perplexity Research Prompt Skeleton

```markdown
# RESEARCH OBJECTIVE
Investigate [Topic / Core Problem] across current authoritative web sources.

# SOURCE SELECTION CRITERIA
- Tier 1: Official platform documentation, peer-reviewed studies, and verified engineering blogs.
- Tier 2: Established industry publications and reputable tech journalism.
- Prohibited Sources: Unverified user forums, SEO content farms, and AI aggregator sites.

# SYNTHESIS PROTOCOL
1. Core Findings: State the verified consensus with explicit inline citations.
2. Contradictions & Divergence: Highlight any conflicting metrics or methodologies across sources.
3. Tactical Recommendations: Extract actionable takeaways directly supported by the research.

# CONSTRAINTS
- Every statistical claim or metric must have an associated citation.
- If sources disagree on a number or outcome, report the range explicitly rather than picking one.
```
