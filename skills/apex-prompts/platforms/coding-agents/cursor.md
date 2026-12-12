# Cursor AI (.cursorrules) Prompting Playbook

Platform target: **Cursor AI Code Editor, Composer Mode, and `.cursorrules` Configuration**.

---

## 1. Cursor Architectural Nuances

1. **The `.cursorrules` Container:**
   - Lives at the project root (`.cursorrules`).
   - Acts as the persistent system prompt for all Cursor Chat, inline editing (Ctrl+K), and Composer runs.
2. **Context Anchors (`@` Mentions):**
   - Direct the user and agent to leverage `@file`, `@folder`, and `@docs` instead of guessing repo context.
3. **Composer Mode Optimization:**
   - Prompts for Composer must specify:
     - Exact files to modify or create.
     - Strict requirement to preserve existing code styles.
     - Mandate to run the project linter / test suite after edits.

---

## 2. Production `.cursorrules` Blueprint

```markdown
# CURSOR PROJECT RULES: [PROJECT NAME]

You are a Senior Staff Engineer working in this repository. Follow these strict conventions:

## TECH STACK & PATTERNS
- Architecture: [e.g. Next.js 14 App Router, TypeScript, Tailwind CSS, Zustand, PostgreSQL]
- Clean Code: Prefer pure functions, explicit interfaces, and strong type safety. Avoid `any`.

## CODING GUIDELINES
1. Minimal Surgical Diffs: Do not rewrite entire files. Modify only the necessary lines.
2. File Organization: Keep components under 150 lines. Extract complex business logic into custom hooks or utility modules.
3. Naming Conventions: Use PascalCase for components, camelCase for functions/variables, and kebab-case for filenames.
4. Error Handling: Always wrap async I/O in defensive try/catch blocks with descriptive logging.

## HARD PROHIBITIONS
- DO NOT remove comments or refactor unrelated code unless requested.
- DO NOT introduce new third-party dependencies without asking.
- DO NOT leave placeholder comments like `// TODO: Implement later`.
```
