---
name: apex-email
description: >-
  Universal direct-response & lifecycle email marketing operating system for Apex Marketing OS —
  architects, drafts, audits, and optimizes welcome/onboarding flows, abandoned cart & browse
  recovery, product launch sequences, B2B cold outbound campaigns, recurring newsletters, win-back
  flows, subject line A/B/C tests, and deliverability/compliance checklists across Klaviyo, HubSpot,
  ActiveCampaign, Beehiiv, Kit, Gmail, and cold outbound platforms. Use when the user asks to
  "write an email sequence," "draft a newsletter," "build a welcome flow," "write abandoned cart
  emails," "write a cold email campaign," "create a launch sequence," "test subject lines," or
  "audit email deliverability."
metadata:
  tier: domain-skill
  canonical_dir: skills/apex-email/
---

# Apex Email Marketing & Lifecycle Operating System (`apex-email`)

A universal, brand-agnostic email marketing engine covering both **Opt-In Lifecycle / D2C / SaaS Flows** and **B2B Cold Outbound**. It routes deterministically to the exact workflow, copy framework, template, ESP playbook, or connected plugin/MCP needed for the task.

Brand identity and sender rules live in `brands/<brand_slug>/brand.md` and `brands/<brand_slug>/channels/brand-email.md`; harvested winners live in `~/Downloads/Apex User/reference/<brand_slug>/emails/top-email-winners.md`; creator swipe exemplars live in `.agents/training-references/email/`; finished deliverables save to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/emails/` (mirrored to `.agents/training-output/<brand_slug>/<project_slug>/emails/`); and governance logs live in `governance/apex-email/`.

## Contents

- [Standing Rule 0: Upstream Strategic Contract Inheritance](#standing-rule-0-upstream-strategic-contract-inheritance)
- [Autonomous Natural Language Intent Triggers](#autonomous-natural-language-intent-triggers)
- [Module Routing & Direct Links](#module-routing--direct-links)
- [Always True, Regardless of Workflow](#always-true-regardless-of-workflow)
- [When to Activate](#when-to-activate)
- [Anti-Patterns](#anti-patterns)

## Standing Rule 0: Upstream Strategic Contract Inheritance

Before drafting any sequence or broadcast from scratch, check `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/strategy/handoff-briefs/handoff-email.md` (or `.agents/training-output/<brand_slug>/<project_slug>/strategy/handoff-briefs/handoff-email.md`). If an approved upstream strategy handoff exists:
1. **Inherit Positioning & Offer Framing:** Use the approved North Star value proposition, ICP pain points, and primary conversion CTA.
2. **Ground Proof Points:** Pull numerical stats strictly from `brands/<brand_slug>/claims_ledger.json`.
3. **Preserve Funnel Role:** Match each email's objective to the assigned stage (activation, nurture, conversion, retention, or win-back).

## Autonomous Natural Language Intent Triggers

Do not wait for `/email:*` commands — route natural language intents immediately:
- *"Write a welcome / onboarding / cart recovery / post-purchase / win-back flow"* -> [workflows/lifecycle-sequence.md](workflows/lifecycle-sequence.md)
- *"Build a product launch or promo email sequence"* -> [workflows/product-launch.md](workflows/product-launch.md)
- *"Write a weekly newsletter or founder broadcast"* -> [workflows/newsletter-broadcast.md](workflows/newsletter-broadcast.md)
- *"Write a B2B cold email outbound sequence"* -> [workflows/cold-outbound.md](workflows/cold-outbound.md)
- *"Give me subject line & preview text A/B test variants"* -> [workflows/subject-line-testing.md](workflows/subject-line-testing.md)
- *"Audit our email copy, open/click rates, or spam deliverability"* -> [workflows/deliverability-audit.md](workflows/deliverability-audit.md)

## Module Routing & Direct Links

| User Goal / Request | Primary Module |
|---|---|
| Automated lifecycle flows (Welcome, Cart, Post-Purchase, Win-Back) | [workflows/lifecycle-sequence.md](workflows/lifecycle-sequence.md) |
| Product launch, waitlist, or time-bound promo sequence | [workflows/product-launch.md](workflows/product-launch.md) |
| Recurring newsletter, editorial issue, or founder update | [workflows/newsletter-broadcast.md](workflows/newsletter-broadcast.md) |
| B2B cold outbound sequence (plain-text, <120 words, soft CTA) | [workflows/cold-outbound.md](workflows/cold-outbound.md) |
| Subject line & preheader A/B/C testing matrix | [workflows/subject-line-testing.md](workflows/subject-line-testing.md) |
| Deliverability, spam-trigger, and campaign performance audit | [workflows/deliverability-audit.md](workflows/deliverability-audit.md) |

### Frameworks, Templates, ESPs, Compliance & Connected Plugins

- **Frameworks:** [copy-frameworks.md](frameworks/copy-frameworks.md) · [segmentation-and-timing.md](frameworks/segmentation-and-timing.md)
- **Templates:** [email-spec.md](templates/email-spec.md) · [sequence-map.md](templates/sequence-map.md) · [html-minimal.md](templates/html-minimal.md)
- **ESP & Platform Playbooks:** [esp-playbooks.md](platforms/esp-playbooks.md) (Klaviyo, HubSpot/ActiveCampaign, Beehiiv/Kit, Smartlead/Instantly)
- **Compliance & Deliverability:** [deliverability-checklist.md](compliance/deliverability-checklist.md) (CAN-SPAM, GDPR, CASL, RFC 8058, spam-trigger scrub)
- **MCP & Plugin Connectors:** [mcp-requirements.md](tools/mcp-requirements.md) (Gmail, ESP/CRM plugins, Canva/Photoshop headers, Notion/Sheets trackers)

## Always True, Regardless of Workflow

1. **Hard Brand-First Gate:** Run `python scripts/manage_brand.py --status`. If `active_brand` is `null` or `brands/<brand_slug>/brand.md` is unpopulated, **STOP** and route to `skills/apex-brand/workflows/onboarding-flow.md` first.
2. **First-Time Email Reference & Overlay Harvest Gate (`Setup Once, Use Forever`):**
   - Check `~/Downloads/Apex User/reference/<brand_slug>/emails/` and `brands/<brand_slug>/channels/brand-email.md`.
   - If empty or filled with `[placeholders]`, notify the user upfront, inspect any shared past emails, newsletter archives (via live `browser` subagent or Gmail/ESP plugin if connected), or top category email benchmarks, save top exemplars to `~/Downloads/Apex User/reference/<brand_slug>/emails/top-email-winners.md`, and populate `brands/<brand_slug>/channels/brand-email.md`.
   - Once populated (`READY`), skip setup on all future runs.
3. **Check Connected Plugins & MCPs First:** Consult [tools/mcp-requirements.md](tools/mcp-requirements.md) before drafting or pushing into an ESP/Gmail. **Never auto-send live emails** to real recipients without explicit user approval; create drafts or Markdown/HTML specs by default.
4. **One Email = One Goal = One Primary CTA:** Never stack three competing offers in a single email.
5. **Auto-Wired `apex-simulation` Inbox-Open & Multi-Brand Gate (Pre-Save):**
   - Before saving any email or sequence, run an internal pass via `skills/apex-simulation/`:
     - `skeptical-buyer` (2-Second Inbox Scan: would they open this subject + preview and keep reading Line 1, or archive/mark spam?)
     - `psychologist` (emotional resonance, curiosity loop, friction check)
     - `compliance` (CAN-SPAM/GDPR footer, unsubscribe clarity, zero spam triggers, every stat verified in `brands/<brand_slug>/claims_ledger.json`, 100% multi-brand isolation)
6. **Mandatory Deterministic QA Gate:** Validate every email deliverable with `python scripts/validate_draft.py --file <path> --platform <email_sequence|cold_sequence|email_body|cold_email|email_subject|email_preview>` and confirm `Exit Code 0` before presenting as final.
7. **Dual-Plane Persistence & Winner Promotion:**
   - Save deliverables to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/emails/` (mirror to `.agents/training-output/<brand_slug>/<project_slug>/emails/`).
   - When an email or sequence outperforms benchmarks, promote it via `python scripts/manage_memory.py promote-winner --brand <brand_slug> --channel email --title "<Title>" --hook "<Subject / Angle>" --file "<DraftPath>"`.
   - Record standing feedback rules in `brands/<brand_slug>/memory/feedback_log.jsonl`.
8. **Skill Governance:** All changes and decisions are logged in `governance/apex-email/`.

## When to Activate

- Drafting or optimizing welcome/onboarding flows, abandoned cart recovery, product launch sequences, recurring newsletters, win-back/retention flows, B2B cold outbound sequences, subject line tests, or email deliverability audits.

## Anti-Patterns

- Never auto-send emails to live lists or prospects via Gmail/ESP plugins without explicit human confirmation; always stage as drafts or copy specs first.
- Never use fake `"Re:"` / `"Fwd:"` subject lines, clickbait deception, ALL-CAPS spam phrases, or unverified metrics absent from `brands/<brand_slug>/claims_ledger.json`.
- Never write dense 6-line paragraphs in email body copy; keep paragraphs to 1–2 scannable sentences for mobile readers.
