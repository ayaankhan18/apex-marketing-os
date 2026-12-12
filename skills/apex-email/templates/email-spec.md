# Template: Canonical Email Copy Spec (`email-spec.md`)

Use this exact structure for every authored email so any marketer or ESP operator can paste, test, or push it through a connected plugin/MCP cleanly.

```markdown
## Email [N]: [Short Descriptive Title]

- **Flow / Campaign:** [e.g. Welcome Sequence / Q4 Launch / Cold Outbound]
- **Target Segment:** [Exact audience segment]
- **Trigger & Delay:** [e.g. Subscribed to Lead Magnet -> Immediate / +2 Days]
- **Exit Condition:** [e.g. Placed Order / Booked Call / Replied]
- **Goal / Single CTA:** [Exact desired action]
- **From Name / Reply-To:** [Pulled from brands/<brand_slug>/channels/brand-email.md]

### Subject Lines & Preview Text (A/B/C Test)
- **Subject A (Direct / Specific):** [<= 60 chars]
- **Subject B (Curiosity / Tension):** [<= 60 chars]
- **Subject C (Short Conversational):** [<= 45 chars]
- **Preview Text:** [<= 90 chars — complements subject, never repeats it]

### Email Body

[Line 1: Immediate hook — zero throat-clearing]

[1–2 sentence scannable paragraphs with crisp rhythm]

[Verified proof point strictly from brands/<brand_slug>/claims_ledger.json, if applicable]

**[Primary CTA Text -> URL Placeholder or Brand CTA Anchor]**

[Sign-off Name]

**P.S.** [Restate core benefit, real deadline, or low-friction reply question]

---
### QA & Compliance Metadata
- **Claims Cited:** [Claim ID(s) from claims_ledger.json, or "None"]
- **Compliance Footer:** [Physical address + One-Click Unsubscribe note]
- **Simulation Check:** [PASS — 2-Second Inbox Scan, Psychologist, Compliance]
```
