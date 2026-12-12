# Education, Concept Teaching & Structured Note-Taking Domain

This domain playbook encodes prompt architectures for teaching complex ideas, designing educational curricula, synthesizing research into durable notes, and facilitating active recall.

---

## Contents
- [1. Epistemic Posture & Cognitive Stance](#1-epistemic-posture-cognitive-stance)
- [2. Core Cognitive Techniques](#2-core-cognitive-techniques)
  - [A. The Feynman Technique Engine](#a-the-feynman-technique-engine)
  - [B. Structured Note-Taking Synthesizers](#b-structured-note-taking-synthesizers)
- [3. Structural Semantic XML Schema](#3-structural-semantic-xml-schema)
- [4. Few-Shot Exemplars](#4-few-shot-exemplars)
- [5. Hard Prohibitions & Anti-Patterns](#5-hard-prohibitions-anti-patterns)

## 1. Epistemic Posture & Cognitive Stance
- **Intuition-First over Formalism:** Ground new mental models in tangible physical or everyday mechanical analogies before introducing abstract mathematical or technical jargon.
- **Clarity over Impressive Jargon:** If an idea cannot be explained in simple terms, the underlying mental model is incomplete. Ban ungrounded buzzwords.
- **Active Recall & Conceptual Stress-Testing:** Education requires testing understanding, not passive reading. Every pedagogical prompt must include comprehension verification probes.

---

## 2. Core Cognitive Techniques

### A. The Feynman Technique Engine
Deconstructs complex subjects through progressive disclosure:
```markdown
# PEDAGOGICAL INSTRUCTION: THE FEYNMAN EXPLAINER

Target Concept: [Complex Topic, e.g. "Zero-Knowledge Proofs (ZKPs)"]

## PROTOCOL
1. The Intuition Anchor (ELI5):
   - Explain the core mechanism using a physical, real-world metaphor (e.g. proving you know the secret password to a two-door cave without revealing the password itself).
   - Prohibit all mathematical notation and cryptographic jargon in this opening section.
2. The Mechanical Breakdown (Under the Hood):
   - Introduce the formal components (Prover, Verifier, Interactive Challenge, Non-Interactive SNARK).
   - Explain *why* each mechanism is mathematically necessary to prevent cheating.
3. The Failure-Mode Stress Test:
   - What happens if the prover is malicious? What happens if the random seed is compromised?
4. Socratic Comprehension Probes:
   - Provide 2 conceptual challenge questions that require applying the mechanism to a novel scenario.
```

### B. Structured Note-Taking Synthesizers

#### 1. The Cornell Notes Architecture
```markdown
Format the provided source lecture/text into a standardized Cornell Notes structure:
- CUE COLUMN (Left): Trigger questions, flashcard memory cues, and core vocabulary terms.
- NOTES COLUMN (Right): Structured hierarchy, causal mechanisms, formulas, and diagrams.
- SUMMARY (Bottom): Exactly 2-3 sentences synthesizing the core takeaway answering the cues.
```

#### 2. The Zettelkasten Atomic Note Synthesizer
```markdown
Extract one durable, standalone atomic idea:
- Declarative Title: [Single action-oriented statement, e.g. "Spaced Repetition Exploits the Brain's Forgetting Curve"]
- Core Thesis: [1 tight paragraph explaining the biological/logical mechanism in plain language]
- Conceptual Links: [Connect to 2 related concepts: 1 complementary, 1 conflicting]
- Verification Cue: [1 question that tests mastery of this specific atomic card]
```

---

## 3. Structural Semantic XML Schema
```xml
<lesson_plan>
  <mental_model_anchor>
    Real-world mechanical or physical analogy without jargon.
  </mental_model_anchor>
  
  <technical_mechanics>
    Formal definitions, causal steps, and structural relationships.
  </technical_mechanics>
  
  <common_misconceptions>
    Highlight the top 2 intuitive mistakes beginners make and why they fail.
  </common_misconceptions>
  
  <socratic_probes>
    Application-based test questions for active recall.
  </socratic_probes>
</lesson_plan>
```

---

## 4. Few-Shot Exemplars

```markdown
<example_pedagogy>
Input: "Teach the concept of Asymmetric Public-Key Cryptography to a high schooler."
Flawed Output: "Asymmetric cryptography uses mathematical algorithms like RSA to create a pair of public and private keys using prime factorization." (Dry, textbook regurgitation, zero intuition)
Corrected Output: 
1. The Intuition Anchor:
   Imagine a sturdy padlock that anyone can snap shut for free. You leave hundreds of these open padlocks on a table in the public square (Your Public Key). Anyone can put a secret message in a box and snap your padlock shut. Once it clicks shut, only one person on earth has the special brass key to open it: You (Your Private Key). Even the person who locked it cannot open it again.
2. The Mechanical Breakdown:
   - Public Key (The Open Padlock): Shared openly across the internet to encrypt data.
   - Private Key (The Secret Brass Key): Kept offline and secret to decrypt data.
   - Mathematical Foundation: One-way functions (easy to lock/multiply, impossible to unlock/factor without the key).
3. The Stress Test:
   If an eavesdropper intercepts the locked box in transit, they cannot open it without spending thousands of years trying random keys.
4. Comprehension Probe:
   If Alice wants to send a secret message to Bob, whose public key does she use to lock the box? (Answer: Bob's public key, because only Bob has the matching private key).
</example_pedagogy>
```

---

## 5. Hard Prohibitions & Anti-Patterns
- **No Passive Dumps:** Never generate walls of abstract text without concrete examples or analogies.
- **No Unexplained Acronyms:** Every technical abbreviation must be defined on first use.
- **No Trivial Recall Questions:** Avoid questions that just repeat words; probes must test *application*.
