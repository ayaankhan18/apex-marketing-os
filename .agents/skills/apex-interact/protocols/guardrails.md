# Contradiction Guard & Evidence Hierarchy (`guardrails.md`)

When multiple skills contribute to a campaign or strategy, factual or strategic contradictions can emerge. `apex-interact` resolves all conflicts using this strict evidence ranking.

---

## 1. The 6-Level Epistemic Evidence Hierarchy

When two statements contradict each other, the higher rank **always overrides** the lower rank:

| Rank | Source Level | Authority | Example Conflict Resolution |
|:---:|---|---|---|
| **1** | **Regulatory Compliance (ASCI, FTC, FDA, DPDP)** | Absolute Law | A review claims a shampoo *"cured psoriasis in 3 days"*. Rank 1 overrules the review: health cure claims are blocked. |
| **2** | **Observed Empirical Data (Review Sets, Analytics)** | Verified Reality | `brand.md` says customers love onboarding; review mining shows 70% of 1★ reviews complain about checkout. Rank 2 exposes this gap. |
| **3** | **Explicit User / Founder Feedback** | User Mandate | Founder commands: *"Do not use emojis; focus on clinical results."* Overrides default AI preferences. |
| **4** | **Brand Core Guidelines (`brand.md`)** | Brand Identity | Defines brand voice, tone archetypes, official CTAs, and registered product specs. |
| **5** | **Strategic Formulation (`strategy.md`)** | Commercial Plan | 90-day roadmaps, target channels, and ICP tiering. |
| **6** | **AI Inference & Downstream Copy** | Working Hypothesis | Generated ad hooks, captions, or draft text. Must yield to all higher tiers. |

---

## 2. Contradiction Resolution Protocol

1. **Detection:** When `apex-research` outputs findings that conflict with `brand.md` or `strategy.md`, `apex-interact` prevents downstream copywriters from hallucinating.
2. **Flagging:** Instead of silently dropping data or overriding brand guidelines, `apex-interact` flags the discrepancy:
   ```markdown
   > [!WARNING]
   > Strategic Discrepancy Detected:
   > - brand.md asserts: "100% effortless setup in 60 seconds"
   > - Review Mining shows: 42% of 1-star reviews cite setup friction with API keys.
   > - Action: Downstream copy will focus on "Guided Support" rather than "Instant 60-Second Setup".
   ```
3. **Immutability of Claims:** Any quantitative statistic used in copy MUST resolve to a verified record in `claims_ledger.json`. Unverified numbers are rejected with Exit Code 1.
