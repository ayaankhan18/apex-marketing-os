# Workflow: Prompt Token Compression (`compress.md`)

Purpose: Prune verbose, rambling prompts by 30% to 50% while retaining 100% of their operational steering, behavioral guardrails, and structural constraints.

---

## The 4 Pruning Principles

1. **Strip Conversational Fluff:** Eliminate polite phrases (*"Please ensure that you...", "It would be great if you could...", "Remember to always..."*). Replace with direct imperative commands (*"Enforce X", "Never Y"*).
2. **Convert Prose to Tables & Bullet Lists:** Tables compress token count significantly compared to multi-sentence narrative explanations.
3. **Use Markdown Semantic Symbols:** Replace wordy transition phrases with symbols:
   - *"If the user asks for X, then you must route to Y"* ➔ `X → Y`
   - *"This is strictly forbidden"* ➔ `Banned: [List]`
4. **Consolidate Redundant Rules:** Group related constraints into single-line negative guardrails.

---

## Token Reduction Benchmarks

| Prompt Segment | Original Verbose Style | Compressed Directive Style | Token Savings |
|---|---|---|---|
| Role & Mission | 85 tokens | 28 tokens | ~67% |
| Formatting Rules | 140 tokens | 52 tokens | ~63% |
| Negative Guardrails | 110 tokens | 38 tokens | ~65% |
| Output Layout | 95 tokens | 35 tokens | ~63% |

---

## Compression Protocol

1. **Calculate Baseline Tokens:** Estimate input tokens (`words * 1.33`).
2. **Execute Pruning Pass:** Apply the 4 pruning principles above.
3. **Fidelity Verification:** Verify that:
   - No negative constraint was lost.
   - Output schema remained intact.
   - Model role authority is preserved.
4. **Report Metrics:** Output original tokens, compressed tokens, and percentage reduction achieved.
