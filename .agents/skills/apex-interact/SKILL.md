---
name: apex-interact
description: The Central Inter-Skill Communication Bus & Dispatcher for Apex Marketing OS. Governs how skills communicate, routes dynamic prompt requests to apex-prompts, coordinates handoff contracts, and enforces the evidence hierarchy so research, copy, or ads never contradict active brand DNA or business strategy. Use when coordinating multi-skill handoffs, dispatching dynamic prompts, or resolving cross-skill evidence conflicts.
metadata:
  tier: agent-engine
  canonical_dir: .agents/skills/apex-interact/
---

# Apex Inter-Skill Communication Bus (`apex-interact`)

`apex-interact` is the internal operating system switchboard for Apex Marketing OS. It lives in the protected `.agents/skills/` infrastructure layer and acts as the central router between all domain skills (`apex-social`, `apex-email`, `apex-ads`, `apex-blog`, `apex-strategy`, `apex-research`, `apex-simulation`, `apex-prompts`, `apex-brand`).

Whenever a skill needs external capability (e.g. social needs customer reviews, or research needs dynamic prompts, or strategy needs creative angles), `apex-interact` manages the request, verifies input/output contracts, and prevents cross-skill contradictions.

---

## 1. Core Responsibilities

1. **Intelligent Skill Dispatching:**
   - Detects when a calling skill needs another skill's output.
   - Formulates a structured `dispatch-contract.json` specifying the caller identity, specific need, output format, and brand constraints.

2. **The Contradiction Guard (Evidence Hierarchy):**
   - Strictly enforces rule precedence so no downstream skill hallucinates or overrides core strategy:
     $$\text{Regulatory Compliance} \succ \text{Observed Real Data} \succ \text{Founder Feedback} \succ \text{brand.md} \succ \text{strategy.md} \succ \text{Downstream Copy}$$
   - If `apex-research` finds that customers hate a feature that `brand.md` highlights, `apex-interact` flags the contradiction as an opportunity gap rather than silently rewriting brand DNA.

3. **Dynamic Prompt Routing to `apex-prompts`:**
   - Evaluates whether the target skill requires a bespoke, dynamic prompt:
     - **Route to `apex-prompts`:** For situational prompts, custom research extraction prompts, or specialized persona prompts.
     - **Preserve Native Engine:** For skills with dedicated prompt structures (`apex-blog` SEO pillars, `apex-social` carousels).

4. **Universal Pre-Save `apex-simulation` & Multi-Brand Isolation Gate (All Current & Future Skills):**
   - Automatically routes every pre-save draft across `apex-social`, `apex-email`, `apex-ads`, `apex-blog`, `apex-strategy`, `apex-research`, `apex-prompts`, `apex-brand`, and **any future domain skill added to `skills/`** through the matching `apex-simulation` persona lens (`cmo`, `media-buyer`, `psychologist`, `compliance`, `skeptical-buyer` 3-Second Scroll / 2-Second Inbox Test).
   - Enforces strict **Multi-Brand Isolation**: verifies that every product SKU (`~/Downloads/Apex User/reference/<brand>/products/products.json`), logo (`brands/<brand>/assets/logo.png`), winner reference (`top-*-winners.md`), and claim (`brands/<brand>/claims_ledger.json`) belongs strictly to the active `<brand_slug>` with zero cross-brand leakage.

---

## 2. Universal Skill Handoff Protocol

When Skill A invokes Skill B:

```
[Calling Skill A]
       │
       ▼
[apex-interact Bus] ──► Inspects brand.md & active claims
       │
       ├─► (If custom prompt needed) ──► Calls apex-prompts
       ├─► (Dispatches task brief)   ──► Calls Target Skill B
       │
[Target Skill B executes]
       │
       ▼
[apex-interact Bus] ──► Validates output contract & contradiction check
       │
       ▼
[Returned to Calling Skill A]
```

---

## 3. Reference Protocols

- [contracts.md](protocols/contracts.md): Standardized JSON and Markdown data handoff schemas.
- [guardrails.md](protocols/guardrails.md): Contradiction prevention, data hierarchy, and ground-truth rules.
- [prompt-routing.md](protocols/prompt-routing.md): Guidelines on routing prompt generation to `apex-prompts`.

---

## When to Activate

- Coordinating multi-skill handoff contracts (`dispatch-contract.json`), routing dynamic prompt requests to `apex-prompts`, or resolving cross-skill evidence contradictions.

## Anti-Patterns

- Never allow downstream copy or ad hooks to override higher-ranked evidence (`Regulatory Compliance > Empirical Data > Founder Feedback > brand.md > strategy.md`).
