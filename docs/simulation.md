# 🎭 Apex Real-Life Simulation Skill (`docs/simulation.md`)
### *Universal Market Simulation, Expert Persona Council & Skeptical Customer Testing*

---

## 1. Overview & Purpose

`skills/apex-simulation` provides adversarial, real-world pre-flight validation for Apex Marketing OS. In marketing, subjective self-praise leads to wasted ad spend and compliance bans. `apex-simulation` subjects candidate copy, ad angles, pitch decks, and commercial strategies to a **multi-perspective expert council** and **adversarial buyer personas** before any deliverable is published.

---

## 2. Component Architecture

```
skills/apex-simulation/
├── SKILL.md                         # Master Simulation Router
├── expert-personas/                 # Calibrated Expert Profiles
│   ├── cmo.md                       # Strategic defensibility, positioning & category wedge
│   ├── media-buyer.md               # Hook velocity, thumb-stop rate, CTR & paid ROAS
│   ├── psychologist.md              # Subconscious friction, status elevation & cognitive load
│   ├── compliance.md                # Advertising law, substantiation & platform safety
│   └── skeptical-buyer.md           # 3-second scroll test, price resistance & believability
├── workflows/                       # Operational Deliberation SOPs
│   ├── deliberation.md              # Multi-perspective council debate & consensus
│   └── customer-reaction.md         # Adversarial buyer reaction & scroll-stopping analysis
└── templates/
    └── verdict.md                   # Production verdict artifact template
```

---

## 3. The 5 Calibrated Personas

| Persona | Core Focus | Critical Question Asked |
|---|---|---|
| **Chief Marketing Officer (`cmo.md`)** | Category Wedge & Positioning | *"Does this defend our pricing power, or does it sound like a generic commodity?"* |
| **Head of Performance (`media-buyer.md`)** | Paid Media Feasibility | *"Will this hook stop the thumb in 3 seconds, or will CPMs eat the profit margin?"* |
| **Consumer Psychologist (`psychologist.md`)** | Subconscious Drivers | *"What unstated emotional fear or status elevation does this actually trigger?"* |
| **Compliance Officer (`compliance.md`)** | Legal & Platform Safety | *"Can this claim be substantiated under FTC/ASCI scrutiny without ad account bans?"* |
| **Skeptical Buyer (`skeptical-buyer.md`)** | Customer Resistance | *"Why should I believe this isn't just another overhyped gimmick?"* |

---

## 4. Deliverable Standard: The Simulation Verdict (`templates/verdict.md`)

Every simulation run produces a structured artifact containing:
1. **Commercial Readiness Score (1–100):** Weighted score across clarity, persuasion, objection resistance, and compliance.
2. **Status Determination:**
   - `APPROVED FOR LAUNCH` (Score $\ge 85$, zero compliance redlines)
   - `NEEDS REVISION` (Score 70–84, minor objections or hook improvements required)
   - `HIGH RISK / REJECT` (Score $< 70$, fatal compliance violation or extreme customer disbelief)
3. **Executive Council Breakdown:** Specific, in-character assessments from CMO, Media Buyer, Psychologist, and Compliance Officer.
4. **Skeptical Customer Scroll Test:** 3-second scroll verdict, primary purchase objection, and believability friction trigger.
5. **Mandatory Redlines Table:** Concrete, line-by-line rewrites replacing weak buzzwords or risky assertions with high-converting, compliant phrasing.

---

## 5. Slash Commands & Shortcuts

| Command | Sub-Module | Description |
|---|---|---|
| `/simulation:deliberate <asset>` | `workflows/deliberation.md` | Runs full executive council debate across CMO, Media Buyer, Psychologist, and Compliance. |
| `/simulation:reaction <copy>` | `workflows/customer-reaction.md` | Simulates raw prospect objection, 3-second scroll test, and believability challenges. |
| `/simulation:compliance <copy>` | `expert-personas/compliance.md` | Screens copy for unsubstantiated claims and platform ban risks (FTC, ASCI, FDA, DPDP). |

---

## 5. Universal Auto-Wired Pre-Save Gate (All Current & Future Skills)

In addition to standalone `/simulation:deliberate` invocations, `apex-simulation` is **auto-wired as a mandatory Pre-Save Quality & Multi-Brand Isolation Gate** across every skill in `skills/` (and any future skill added later):

- **`apex-social` & Future Ad/Email Skills:** `skeptical-buyer.md` (3-Second Scroll-Stopper Check on Line 1 / Slide 1) + `media-buyer.md` + `compliance.md`.
- **`apex-blog`:** `skeptical-buyer.md` (H1/lead hook check) + `psychologist.md` + `compliance.md`.
- **`apex-strategy`:** `cmo.md` (positioning moat, unit economics, "So What?" test) + `media-buyer.md` + `skeptical-buyer.md`.
- **`apex-research`:** `skeptical-buyer.md` + `psychologist.md` + `media-buyer.md` to filter and rank the 10-Archetype Angle Bank.
- **`apex-prompts` & `apex-brand`:** `compliance.md` + `cmo.md` + `skeptical-buyer.md` to eliminate hallucination loopholes and verify positioning differentiation.
- **Multi-Brand Isolation Check:** Confirms that 100% of cited SKUs (`products.json` via `--add-product`), logos (`--update-logo`), winner references (`top-social-winners.md` / `top-blog-winners.md` via `promote-winner`), and claims (`claims_ledger.json`) belong strictly to the active `<brand_slug>`.
