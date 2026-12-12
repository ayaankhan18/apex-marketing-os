# Windsurf (Codeium) Prompting Playbook

Platform target: **Windsurf IDE, Cascade Flows, and Codeium Agent Architecture**.

---

## 1. Windsurf Architectural Nuances

Windsurf features **Cascade** — an agentic chat flow with deep codebase indexing:
1. **Flow Awareness:** Cascade tracks multi-file interactions and terminal commands across turns.
2. **Context Directives:** Instruct Cascade on which directory boundaries to inspect before generating code.
3. **Multi-File Refactor Protocols:** Keep task scopes modular so Cascade can confirm edits stage-by-stage.

---

## 2. Windsurf Cascade Blueprint

```markdown
# CASCADE TASK BRIEF: [REFACTOR / MODULE]

## GOAL
[Direct statement of the refactor or new feature implementation.]

## SCOPE & ENTRY POINTS
- Main Entry File: `src/index.ts`
- Associated Modules: `src/controllers/`, `src/services/`

## CASCADE INSTRUCTIONS
1. Trace the execution path starting from the main entry file.
2. Formulate a multi-step implementation plan.
3. Edit each module sequentially, verifying type signatures across boundaries.
4. Execute unit tests in the integrated terminal to confirm stability.
```
