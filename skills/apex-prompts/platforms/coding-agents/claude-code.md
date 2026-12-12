# Claude Code (CLI Agent) Prompting Playbook

Platform target: **Claude Code (Anthropic CLI Agent for the Terminal)**.

---

## 1. Claude Code Architectural Nuances

Claude Code operates directly inside the developer's terminal with deep bash and git integration:
1. **Terminal-Centric Reasoning:** Claude Code executes bash commands, runs tests, reads diffs, and inspects git history natively.
2. **Compact Instruction Framing:** Keep prompts focused on concrete file paths, error logs, and verification commands.
3. **Safety Directives:** Instruct Claude Code to run dry-runs or test commands before committing changes.

---

## 2. Claude Code Task Prompt Blueprint

```markdown
# TASK OBJECTIVE
[Concise description of the bug to fix, feature to implement, or refactor to execute.]

# SCOPE & CONTEXT
- Target Files: `src/path/to/target.ts`, `tests/target.test.ts`
- Expected Behavior: [Specific output or functionality]
- Current Error / Behavior: [Paste exact terminal error or stack trace]

# EXECUTION INSTRUCTIONS
1. Inspect the failing test or reproduction command using `npm test` or `pytest`.
2. Locate the root cause in the target files without modifying unrelated modules.
3. Apply the minimal surgical fix.
4. Re-run tests to confirm the fix passes and no regressions were introduced.
5. Provide a crisp summary of the changes made.
```
