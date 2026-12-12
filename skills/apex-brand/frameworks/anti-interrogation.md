# The Anti-Interrogation Protocol & 3-Tier Information Model

The #1 complaint users have when interacting with brand strategy AI agents is **The Interrogation Trap**: being forced to answer 15–20 broad, exhausting essay questions (*"What is your brand essence?", "Describe your brand in 5 adjectives", "What are your 10-year core values?"*).

This document enshrines the strict cognitive protocol for `apex-brand`.

---

## 1. The Golden Law of Frictionless Intake

> [!IMPORTANT]
> **Never interrogate the user for information you can extract, infer, or defer.**
>
> 1. **Extract First:** If an asset exists (URL, pitch deck, one-pager), extract 90% of the facts silently.
> 2. **Infer Second:** If an attribute can be derived from the product type or industry norms, pick the smartest default and let the user tweak it.
> 3. **Ask Last:** Only ask what is strictly necessary to anchor the brand, and ask in conversational, human language.

---

## 2. The 3-Tier Information Model

```
┌────────────────────────────────────────────────────────────────────────┐
│                   THE 3-TIER INFORMATION MODEL                         │
├────────────────────────────────────────────────────────────────────────┤
│  TIER 1: CORE ANCHORS (The ONLY items asked upfront if no source)       │
│  1. What is the business and what is the core product/service sold?    │
│  2. Who is the target buyer / audience (and what pain is solved)?      │
│  3. What is the primary Call to Action (DM anchor, consultation, demo)?│
├────────────────────────────────────────────────────────────────────────┤
│  TIER 2: INFERRED & AUTO-DERIVED (NEVER asked as open-ended questions) │
│  • Tone & Stance: Selected via 6 preset archetypes OR Voice Mimicry.  │
│  • Banned Clichés: Auto-injected from global anti-hallucination lists. │
│  • Visual Styling: Scraped from site CSS or clean modern default.      │
│  • Author Persona: Derived from founder name or clean placeholder.     │
├────────────────────────────────────────────────────────────────────────┤
│  TIER 3: EARNED & PROGRESSIVE (Configured ONLY during campaign runs)   │
│  • Social Overlay (brand-social.md): Configured when apex-social runs. │
│  • Blog Overlay (brand-blog.md): Configured when apex-blog runs.       │
│  • Ad Overlay (brand-ads.md): Configured when ad campaigns launch.     │
│  • Claims & Proof: Captured dynamically from testimonials or reviews.  │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 3. The 4 Non-Irritating Operational Rules

### Rule 1: Step 0 Asset Inquiry
Before firing off questions, always give the user the zero-friction off-ramp:
```
"To get started, do you have a website URL, pitch deck, or brand document you can share? 
(If yes, just drop the link or file here. If not, no worries at all—we can answer a few quick questions!)"
```
If the user shares a URL or document, immediately switch to `workflows/extract-from-source.md` and ask **zero** intake questions.

### Rule 2: Minimum Viable Intake (MVI)
If the user has no source material, ask at most **2–3 focused questions**:
1. *Brand Name & Core Offering*: What's the company name and what do you actually sell?
2. *Target Customer & Pain*: Who buys this and what friction or headache does it remove?
3. *Primary Action / CTA*: What should a prospect do after seeing your content (e.g. DM us 'GROW', book a call, visit site)?

Let the user answer naturally. Never reject brief answers; infer and flesh out the details.

### Rule 3: Multiple-Choice Over Blank-Screen Invention
Never ask: *"What tone of voice do you want?"* (Users will give vague answers like "professional yet friendly").
Instead, present the **6 Expert-Calibrated CMO Archetypes**:
- `[1] Practitioner Authority` (Direct, data-grounded, zero fluff — Stripe/Linear style)
- `[2] Bold Contrarian` (Challenges legacy thinking, strong hooks — Basecamp/DHH style)
- `[3] Educational Specialist` (Actionable teardowns, visual frameworks — Reforge/Lenny style)
- `[4] Conversational Operator` (Authentic founder, building in public, community peer)
- `[5] High-Performance Growth` (High-urgency, benefit-first, objection crushing — Hormozi style)
- `[6] Elevated Premium` (Understated confidence, quiet luxury, high restraint — Apple/Aesop style)
- `[7] Voice Mimicry` (Paste 2-3 past posts/emails and the AI auto-extracts your cadence)

### Rule 4: Draft-First, Refine In-Flight
Human beings are 10x better at **critiquing an existing draft** than filling out a blank form.
Once the AI has the Core Anchors and Voice Archetype, it immediately compiles the complete `brand.md` and presents a crisp 4-bullet executive preview:
- Target ICP
- Core Transformation Hook
- Voice Stance & Negative Cliché Guardrails
- Primary CTA Anchor

Then ask a single closing question:
```
"Here is your brand DNA draft. Does this capture your positioning, or is there an angle you'd like to adjust?"
```
Once approved, the brand container is committed to disk.
