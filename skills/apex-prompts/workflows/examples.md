# Workflow: Few-Shot Demonstration Generator (`examples.md`)

Purpose: Synthesize 3 to 5 diverse, high-signal input/output demonstration pairs (few-shot exemplars) to anchor the model's in-context learning.

---

## Why Few-Shot Demonstrations Win

Models frequently misinterpret abstract written rules (*"write punchy copy"*). Showing concrete input-output pairs eliminates ambiguity and forces the model to mimic the exact cadence, formatting, and depth of the demonstrations.

---

## The 3-Pair Golden Demonstration Standard

Every demonstration block must include 3 distinct varieties of inputs:

```
<examples>
  <!-- Example 1: The Canonical Winner (Standard happy-path execution) -->
  <example>
    <input>[Realistic, everyday input]</input>
    <output>[Flawless, production-grade output adhering to all rules]</output>
  </example>

  <!-- Example 2: The Complex Edge Case (Overcoming ambiguity or dense requirements) -->
  <example>
    <input>[Complex or multi-variable input with potential pitfalls]</input>
    <output>[Rigorous execution showing how edge cases are navigated]</output>
  </example>

  <!-- Example 3: The Negative Contrast / Borderline Case (Showing what NOT to do) -->
  <example>
    <input>[Input tempting the model to use banned clichés or fluff]</input>
    <output>[Discipline demonstrated: zero buzzwords, tight execution]</output>
  </example>
</examples>
```

---

## Execution Steps

1. **Analyze Target Format:** Identify the exact structural schema required (e.g. JSON object, Markdown table, carousel slide deck).
2. **Draft Realistic Inputs:** Never use toy inputs like *"input: hello"*. Use realistic market scenarios (e.g., *"A B2B SaaS company selling SOC-2 compliance automation to CTOs"*).
3. **Draft Verified Outputs:** Write the outputs using the active brand's verified facts and tone rules. Ensure zero banned clichés appear in the output.
4. **Embed into Prompt:** Wrap the pairs inside `<examples>` tags in the prompt template.
