# SOP: Dynamic Brand Voice Evolution Engine

Brand identity is not static. Over weeks of running campaigns, founders provide feedback, critique hooks, and reject copy patterns. 
This workflow extracts standing patterns from `brands/<brand_slug>/memory/` and evolves `brand.md` so the brand permanently improves.

---

## 1. When This Workflow Runs

- **Trigger 1 (Automatic):** Every 10 completed campaigns or after 15 entries in `feedback_log.jsonl`.
- **Trigger 2 (User Request):** User says: *"Evolve our brand voice based on my recent feedback"* or *"Update our brand DNA with what worked."*

---

## 2. Analysis Protocol

1. **Read Learned Feedback Rules:**
   - Scan `brands/<brand_slug>/memory/feedback_log.jsonl` for rules with `status == "active"`.
   - Identify rules flagged as `BANNED_PHRASE`, `TONE_CORRECTION`, or `HOOK_PREFERENCE`.
2. **Read Winning Campaign Plays:**
   - Scan `brands/<brand_slug>/memory/learnings.jsonl` for high-performing hooks or angles.
3. **Compare Against `brand.md`:**
   - Check if current `brand.md` contains outdated assumptions or lacks these newly discovered rules.

---

## 3. The Proposal & Human Gate

Never mutate `brand.md` silently without human confirmation. Present a clean diff proposal:

```markdown
### 🧬 Proposed Brand Voice Evolution: [Brand Name]

Based on your recent feedback across campaigns, I identified 3 permanent rules that should be baked into your core `brand.md`:

1. **Negative Constraint Addition:**
   - Add: *"Never use rhetorical question hooks (e.g. 'Have you ever wondered...?') — always open with a direct statement."*
   *(Logged from your feedback on 2026-11-10)*

2. **Audience Refinement:**
   - Shift primary ICP focus from generic "business owners" to "E-commerce founders doing $500k+ ARR".
   *(Logged from your targeting corrections)*

3. **CTA Anchor Update:**
   - Update primary DM anchor to: *"Comment 'SCALE' for our private CRO breakdown."*
   *(Logged from top-performing carousel play)*

Would you like me to commit these updates directly to `brands/<brand_slug>/brand.md`?
```

- When the user confirms, the updates are surgically merged into `brands/<brand_slug>/brand.md`.
