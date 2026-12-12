---
name: apex-simulation
description: Universal real-life market simulation & expert persona council for Apex Marketing OS. Stress-tests marketing copy, ad hooks, landing pages, and commercial strategies against simulated real-world personas (CMO, Media Buyer, Consumer Psychologist, Skeptical Buyer, and Compliance Auditor). Use when you need to simulate customer reactions, run an expert deliberation review, or pre-test copy before launch.
metadata:
  tier: domain-skill
  canonical_dir: skills/apex-simulation/
---

# Apex Real-Life Simulation Skill (`apex-simulation`)

`apex-simulation` provides realistic, adversarial market testing for Apex Marketing OS. Instead of relying on generic self-evaluation, it subjects marketing assets to a panel of distinct, real-world expert personas and skeptical buyer profiles.

This skill is **universal**—it can be invoked directly by the user, OR executed **automatically as a mandatory Pre-Save Quality & Multi-Brand Gate** across `apex-social`, `apex-email`, `apex-ads`, `apex-blog`, `apex-strategy`, `apex-research`, `apex-prompts`, `apex-brand`, and **any future domain skill added to `skills/`** via `apex-interact`.

---

## 0. Universal Auto-Wired Pre-Save Gate (Across All Current & Future Skills)

Every content, research, prompt, or strategy skill automatically invokes `apex-simulation` before saving final deliverables to disk:
- **`apex-social`, `apex-email` & `apex-ads`:** `skeptical-buyer.md` (3-Second Scroll-Stopper / 2-Second Inbox Scan) + `media-buyer.md`/`psychologist.md` + `compliance.md`.
- **`apex-blog`:** `skeptical-buyer.md` (H1/lead hook check) + `psychologist.md` + `compliance.md`.
- **`apex-strategy`:** `cmo.md` (positioning moat, unit economics, "So What?" test) + `media-buyer.md` (channel/budget feasibility) + `skeptical-buyer.md`.
- **`apex-research`:** `skeptical-buyer.md` + `psychologist.md` + `media-buyer.md` to stress-test and rank the 10-Archetype Angle Bank (`workflows/ad-angles.md`).
- **`apex-prompts` & `apex-brand`:** `compliance.md` + `cmo.md` + `skeptical-buyer.md` to eliminate hallucination loopholes and verify positioning differentiation.
- **Multi-Brand Isolation Check:** Every simulation pass verifies that 100% of cited SKUs (`~/Downloads/Apex User/reference/<brand>/products/products.json`), logos (`brands/<brand>/assets/logo.png`), winner references (`top-*-winners.md`), and claims (`brands/<brand>/claims_ledger.json`) belong strictly to the active `<brand_slug>`.

---

## 1. Operating Modes

### Mode A: Expert Deliberation Council (`workflows/deliberation.md`)
Brings together a panel of executive and specialist personas to debate an offer, campaign concept, or strategy deck. Each persona evaluates the asset through their specific commercial lens:
- **CMO (`cmo.md`):** Defends brand equity, strategic positioning, and category differentiation.
- **Media Buyer (`media-buyer.md`):** Evaluates CTR potential, hook velocity, creative fatigue, and ROAS viability.
- **Consumer Psychologist (`psychologist.md`):** Identifies subconscious friction, status triggers, and cognitive biases.
- **Compliance Officer (`compliance.md`):** Flags unsubstantiated medical, financial, or aggressive claims.

### Mode B: Customer Reaction Simulation (`workflows/customer-reaction.md`)
Simulates the raw, unfiltered emotional and behavioral response of real prospects:
- **Skeptical Buyer (`skeptical-buyer.md`):** Challenges claims, objects to pricing, questions proof, and identifies friction.

---

## 2. Natural Intent Triggers

- *"Stress-test this ad hook before I spend money on it"* $\rightarrow$ Invokes `media-buyer.md` and `skeptical-buyer.md`.
- *"How would a CMO react to this pitch deck?"* $\rightarrow$ Invokes `cmo.md`.
- *"Run a simulation on why customers aren't buying from this landing page"* $\rightarrow$ Invokes `psychologist.md` and `skeptical-buyer.md`.
- *"Audit this copy for legal and medical claim risks"* $\rightarrow$ Invokes `compliance.md`.
- *"Run a full expert deliberation council on this campaign"* $\rightarrow$ Invokes `workflows/deliberation.md`.

---

## 3. Deliverable Standard

Every simulation produces a structured verdict using `templates/verdict.md`:
1. **Commercial Score (1–100):** Weighted average across clarity, persuasion, objection resilience, and compliance.
2. **Per-Persona Breakdown:** Direct, in-character analysis from each expert.
3. **Concrete Redlines:** Specific phrases to cut and suggested high-converting alternatives.
4. **Final Recommendation:** `APPROVED FOR LAUNCH`, `NEEDS REVISION`, or `HIGH RISK / REJECT`.

---

## When to Activate

- Stress-testing ad hooks, copy decks, landing pages, or strategy pitches with the Expert Deliberation Council (CMO, Media Buyer, Psychologist, Compliance, Skeptical Buyer).

## Anti-Patterns

- Never collapse distinct personas into a single generic approval voice; each persona must critique from its domain lens and output concrete redlines.
