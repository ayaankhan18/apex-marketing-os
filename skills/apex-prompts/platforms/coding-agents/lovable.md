# Lovable.dev (Full-Stack UI Builder) Prompting Playbook

Platform target: **Lovable.dev Full-Stack Web & UI Application Builder**.

---

## 1. Lovable Architectural Nuances

Lovable builds complete interactive web apps from natural language:
1. **Component-First Specification:** Define the visual hierarchy, component breakdown, and responsive breakpoints explicitly.
2. **State & Data Flow:** Specify whether data is mock state, Supabase tables, or local storage.
3. **Design System Anchors:** Direct Lovable to use Shadcn UI, Tailwind CSS classes, Lucide icons, and modern subtle micro-interactions.

---

## 2. Lovable App Specification Blueprint

```markdown
# APP SPECIFICATION: [FEATURE / APPLICATION NAME]

## 1. CORE PURPOSE & USER STORY
As a [Target User], I want to [Action] so that I can [Achieve Desired Outcome].

## 2. VISUAL LAYOUT & SECTIONS
- Header: Sticky navbar with brand logo, search input, and profile dropdown.
- Main Section: 3-column responsive grid (collapses to 1 column on mobile).
- Action Cards: Clean card components with subtle border (`border-border`), soft hover lift (`hover:shadow-md`), and status badges.
- Modals: Centered dialog for creating/editing records.

## 3. DATA & STATE MANAGEMENT
- Use local React state or Supabase integration for CRUD operations.
- Provide optimistic UI updates with immediate feedback toasts (`sonner`).

## 4. UI POLISH & ACCESSIBILITY
- Ensure high-contrast text and keyboard focus states.
- Use Lucide icons consistently.
```
