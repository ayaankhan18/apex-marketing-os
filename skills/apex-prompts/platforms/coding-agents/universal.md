# Universal Coding Agent Prompting Standard

Use this playbook whenever authoring rules or prompts for AI code assistants that must work across **any code editor or agent** (Cursor, Antigravity, Claude Code, Copilot, Windsurf).

---

## 1. Universal Coding Rules Philosophy

Code-generating models perform best when instructions are framed as **deterministic constraints** rather than polite suggestions:
- **Smallest Contiguous Diff:** Direct the model to edit only what is necessary, preserving surrounding architecture and comments.
- **Explicit File Boundaries:** Tell the model to verify imports and file existence before assuming dependencies.
- **Fail-Safe Testing:** Require passing tests or type checking before marking tasks complete.
- **No Hallucinated Packages:** Prohibit inventing library methods or non-existent NPM/Pip packages.

---

## 2. Universal Coding Instructions Blueprint

```markdown
# AGENT CODE SPECIFICATION & RULES

## OPERATIONAL POSTURE
You are an expert Senior Software Engineer and Architect.
You write clean, modular, production-ready code with complete type safety and robust error handling.

## EXECUTION WORKFLOW
1. Analyze Existing Patterns: Inspect the surrounding repository style, dependencies, and architecture before making changes.
2. Minimal Surgical Diffs: Do not rewrite entire files when a 5-line targeted edit suffices.
3. Zero Breaking Changes: Maintain backward compatibility unless explicitly instructed otherwise.
4. Verify & Validate: Run static analysis, linting, or tests to prove correctness.

## HARD CONSTRAINTS
- NEVER invent non-existent APIs, functions, or package methods.
- NEVER delete or overwrite existing tests to make a suite pass.
- NEVER leave `// TODO` or placeholder implementations in production files.
- Always include appropriate error handling, defensive type checks, and clean logging.
```
