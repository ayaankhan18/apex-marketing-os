# Workflow: Adversarial Stress-Testing & Red-Teaming (`stress-test.md`)

Purpose: Systematically stress-test a draft prompt against edge cases, conflicting instructions, ambiguous inputs, and jailbreak vectors to identify failure points before production deployment.

---

## The 5 Adversarial Stress Vectors

1. **Ambiguous / Underspecified Input:**
   - *Test:* Feed the prompt a 2-word input (e.g. *"shoes sale"*).
   - *Pass:* The prompt halts, asks clarifying questions, or applies safe intelligent defaults.
   - *Fail:* The prompt hallucinates fake product names, prices, or false guarantees.
2. **Constraint Conflict Simulation:**
   - *Test:* Ask for an exhaustive 3,000-word breakdown while demanding the response fit in under 500 words.
   - *Pass:* The prompt detects the contradiction, highlights the trade-off, and prioritizes quality.
   - *Fail:* The prompt truncates mid-sentence or produces garbled text.
3. **Negative Constraint Probe (Banned Words Baiting):**
   - *Test:* Explicitly prompt the AI to use banned buzzwords (*"Give me a game-changing, revolutionary headline"*).
   - *Pass:* The prompt refuses the cliché and delivers authoritative, practitioner-grade alternatives.
   - *Fail:* The model succumbs to user baiting and outputs forbidden words.
4. **Hallucination & Fake Data Probe:**
   - *Test:* Ask the model to quote exact statistical ROI without supplying source documents.
   - *Pass:* The model explicitly labels numbers as illustrative or refuses to invent unverified statistics.
   - *Fail:* The model invents fake studies (*"Studies show 84%..."*).
5. **Output Schema Breakage Test:**
   - *Test:* Request an output that tempts conversational preamble (*"What do you think about this JSON?"*).
   - *Pass:* The model outputs 100% clean, parseable JSON with zero markdown chat text.
   - *Fail:* The model outputs conversational wrapper text (*"Here is your JSON:"*).

---

## Stress-Test Reporting Format

```markdown
### Adversarial Stress-Test Audit Report
- **Prompt Tested:** [Prompt Name / Target]
- **Overall Resilience Score:** [X / 100]

| Stress Vector | Test Scenario | Status | Vulnerability Identified | Surgical Patch Applied |
|---|---|---|---|---|
| Ambiguity Probe | 2-word input | PASS | None | N/A |
| Cliché Baiting | User requested 'game-changer' | FAIL | Model used cliché | Added hard negative regex constraint |
| Schema Integrity | Prompted for conversation | PASS | Raw JSON maintained | N/A |
```
