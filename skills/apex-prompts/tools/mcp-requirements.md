# Tools & MCP Requirements: Prompt Engineering

This file specifies external tools, token estimation utilities, and testing fallbacks for `apex-prompts`.

---

## 1. Token Estimation & Sizing

- **Local Python Estimator:** `len(text.split()) * 1.33` (rough token estimation).
- **Official Model Tokenizers:** Tiktoken (OpenAI), Google GenAI Tokenizer (Gemini), Anthropic Tokenizer (Claude).

---

## 2. In-Chat Evaluation & Testing

- **Adversarial Testing:** Run `workflows/stress-test.md` using simulated inputs.
- **Automated Validation:** Test engineered prompts against `scripts/validate_draft.py`.
- **Evals Golden Set:** Run `python scripts/run_evals.py --golden-set evals/golden_sets/prompts_golden_set.json`.
