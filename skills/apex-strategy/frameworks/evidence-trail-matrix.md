# Framework: The Golden Evidence Trail Matrix

> **Core Principle:** In an elite strategy, there are zero disconnected ideas. Every tactical prescription in Steps 6 and 7 must be backed by an unbroken chain of diagnostic evidence from Steps 2, 3, 4, or 5.

---

## 1. The Traceability Architecture

The Golden Evidence Trail connects **Diagnosis** to **Prescription**:

$$\text{Diagnostic Evidence (Steps 2–5)} \quad \Longrightarrow \quad \text{Strategic Prescription (Steps 6–7)}$$

```
Step 2: Market Overview (Where is money moving?) ──┐
Step 3: Competitor Audit (Where is the gap?)    ──┼──► STEP 6: CHANNEL MIX (Where to invest)
Step 5: Audience Personas (Where do they browse?)──┘

Step 4: Brand Audit (What is our perception gap?)──┐
Step 3: Competitor Positioning (What is our wedge?)─┼──► STEP 7: CREATIVE & MESSAGING (What to say)
Step 5: Persona Pain Points (What stops their scroll?)┘
```

---

## 2. The Verification Traceability Table

Every strategic recommendation in `strategy-dossier.md` must pass this verification audit:

| Strategic Prescription | Channel / Initiative | Mandatory Justification #1 | Mandatory Justification #2 | Mandatory Justification #3 |
|---|---|---|---|---|
| **Prescription 1** | Amazon Brand Defense Ads | **Step 5 Persona:** Buying journey begins on marketplace search bar. | **Step 3 Competitor:** Competitor is bidding heavily on our branded terms. | **Step 2 Market:** 70%+ of category GMV transacts on marketplaces. |
| **Prescription 2** | YouTube Long-Form Teardowns | **Step 5 Persona:** High-ticket buyers require 15-minute video proof before buying. | **Step 4 Brand Audit:** Brand currently has zero credible technical reviews online. | **Step 3 Competitor:** Competitors only post 15-second music clips; technical review space is open. |
| **Prescription 3** | Zero-Friction 48-Hour Swap Warranty | **Step 4 Perception Gap:** 3-star reviews cite anxiety over broken hardware after 90 days. | **Step 5 Decision Criteria:** Reliability is the #1 dealbreaker for professional buyers. | **Step 3 Competitor:** Competitor has a hostile 14-day return policy and slow support. |

---

## 3. Automated Validation Rule

The Python script `scripts/validate_strategy.py` automatically scans every recommendation in the strategy deliverable:
* If a channel is proposed without an explicit `[Evidence Trail: Step X, Step Y]` block, the build fails with exit code 1.
* This eliminates fabricated or generic recommendations.
