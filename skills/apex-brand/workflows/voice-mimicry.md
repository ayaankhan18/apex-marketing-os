# SOP: One-Shot Voice Mimicry Engine

This workflow analyzes 2–3 real writing samples (LinkedIn posts, newsletters, emails, or blog excerpts) provided by the user, reverse-engineers their exact stylistic DNA, and bakes it into `brand.md`.

---

## 1. The Voice Deconstruction Rubric

When analyzing writing samples, evaluate across 5 quantifiable dimensions:

```
┌────────────────────────────────────────────────────────────────────────┐
│                   VOICE DECONSTRUCTION RUBRIC                          │
├────────────────────────────────────────────────────────────────────────┤
│  1. Sentence Length & Rhythm:                                          │
│     • Micro (1-5 words): Punchy, staccato, emphasis.                   │
│     • Short (6-15 words): Direct, conversational statements.           │
│     • Complex (16-30 words): Nuanced, multi-clause arguments.          │
│     • Pacing Ratio: e.g. 40% Short / 40% Micro / 20% Complex.          │
├────────────────────────────────────────────────────────────────────────┤
│  2. Formatting & Visual Cadence:                                       │
│     • Whitespace: 1-sentence paragraphs vs. dense blocks.              │
│     • Punctuation: Heavy em-dash usage (—), colons, parentheses.       │
│     • Typography: Sentence-case headers, clean bullet hierarchy.       │
├────────────────────────────────────────────────────────────────────────┤
│  3. Stance & Perspective:                                              │
│     • Point of View: First-person singular ("I"), plural ("we"),       │
│       or direct second-person address ("you").                         │
│     • Authority Framing: Practitioner who has built it vs. consultant. │
│     • Polarity Level: Neutral / Moderate / High Contrarian.            │
├────────────────────────────────────────────────────────────────────────┤
│  4. Vocabulary & Anti-Patterns:                                        │
│     • Preferred phrasing, industry shorthand, analogies used.          │
│     • Idiosyncratic words or recurring signature sign-offs.            │
│     • Complete absence of marketing fluff or passive voice.            │
├────────────────────────────────────────────────────────────────────────┤
│  5. Hook & Transition Mechanics:                                       │
│     • Pattern interrupts: Opening with a single bold contrarian claim. │
│     • Transitions: Rapid bridge from problem to mechanical proof.      │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Extraction Protocol

When the user pastes 2–3 writing samples:

1. **Calculate Rhythm & Pacing:**
   - Measure average sentence length and paragraph density.
   - Detect signature opening hook structures.
2. **Identify Tone Blend:**
   - Match against the 6 core archetypes (e.g. 70% Practitioner Authority + 30% Bold Contrarian).
3. **Draft the Voice Specification:**
   Synthesize into the `Voice & Tone` section of `brand.md`:

```markdown
## 4. Voice & Tone Rules (Custom Mimicry Profile)
- **Base Voice Archetype:** [e.g. Practitioner Authority / Founder-Led]
- **Sentence Rhythm:** Short, high-velocity pacing. 60% of sentences under 12 words. Heavy use of single-line paragraphs for pattern breaks.
- **Punctuation & Formatting:** Frequent em-dashes (—) for parenthetical clarity. Strict lowercase or sentence-case headers. Zero emoji clutter (maximum 1 functional emoji per post).
- **Writing Stance:** Direct, practitioner-first. Uses "I built this" or "we observed this across 40 projects" rather than academic theory.
- **Negative Constraints (Custom & Global):**
  - Never use: *"In today's fast-paced world"*, *"delve"*, *"game-changer"*, *"supercharge"*, *"seamless"*.
  - Never open posts with rhetorical questions (*"Have you ever wondered...?"*).
```

---

## 3. Human Confirmation

Present the extracted voice profile back to the user:

```markdown
### 🎙️ Extracted Voice Profile

I analyzed your writing samples and extracted your signature cadence:

* **Rhythm:** Short, punchy lines with generous whitespace (average 8–12 words per sentence).
* **Tone Blend:** [e.g. 75% Practitioner Authority + 25% Contrarian Architect].
* **Signature Mechanics:** Strong one-line openers, em-dash transitions, practitioner "we/you" address.
* **Banned Habits:** Zero fluff, no rhetorical question openers, zero corporate buzzwords.

Would you like to lock this voice profile into your `brand.md`?
```

Upon confirmation, the profile is written into `brands/<brand_slug>/brand.md`.
