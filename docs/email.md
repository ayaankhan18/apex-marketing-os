# Apex Email Marketing & Lifecycle Manual (`docs/email.md`)

Complete operator guide for **`skills/apex-email/`** — the brand-agnostic email marketing and lifecycle engine inside Apex Marketing OS.

## Contents

- [1. Scope & Capabilities](#1-scope--capabilities)
- [2. Architecture & File Map](#2-architecture--file-map)
- [3. Connected Plugins & MCP Priority Ladder](#3-connected-plugins--mcp-priority-ladder)
- [4. Validation, Compliance & Winner Promotion](#4-validation-compliance--winner-promotion)
- [5. Quick Commands & Natural Language Triggers](#5-quick-commands--natural-language-triggers)

## 1. Scope & Capabilities

`apex-email` covers both **Opt-In Lifecycle / D2C / SaaS Flows** and **B2B Cold Outbound**:
- **Automated Flows:** Welcome/Onboarding (4–5 touches), Abandoned Cart/Checkout Recovery (3 touches), Post-Purchase Activation, and Win-Back/Sunset flows.
- **Campaigns & Editorial:** 6-email Product Launch arcs, recurring newsletters, founder dispatches, and 3–4 touch B2B Cold Outbound sequences (`<120` words, plain-text only, soft interest CTA).
- **Optimization & Audits:** 5-angle Subject Line & Preview Text A/B/C testing matrices and 4-pillar deliverability & conversion audits.

## 2. Architecture & File Map

- **Entry Router:** [skills/apex-email/SKILL.md](../skills/apex-email/SKILL.md)
- **Channel Overlay Template:** [brands/channels.template/brand-email.template.md](../brands/channels.template/brand-email.template.md)
- **Dual-Plane Outputs:** `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/emails/` (mirrored to `.agents/training-output/<brand_slug>/<project_slug>/emails/`)
- **Isolated Brand Winners:** `~/Downloads/Apex User/reference/<brand_slug>/emails/top-email-winners.md`
- **Governance:** [governance/apex-email/OPERATING-STATE.md](../governance/apex-email/OPERATING-STATE.md)

## 3. Connected Plugins & MCP Priority Ladder

Before drafting or staging emails, `apex-email` inspects [skills/apex-email/tools/mcp-requirements.md](../skills/apex-email/tools/mcp-requirements.md):
1. **ESP / Inbox Plugins (if connected):** Klaviyo, HubSpot, ActiveCampaign, Mailchimp, Kit, Beehiiv, Resend, Brevo, Gmail plugin (`list_plugin_accounts`), Smartlead, or Instantly. If not connected, the agent can surface Marketplace plugin cards via `search_marketplace`. Platform syntax playbooks in [skills/apex-email/platforms/esp-playbooks.md](../skills/apex-email/platforms/esp-playbooks.md) also cover **Listmonk** (`{{ template "content" . }}` base-template containment) and **EmailBuilder.js** (3-slot `ColumnsContainer` JSON schema).
2. **Hard Send-Safety Rule:** Connected plugins stage **drafts** or pull past winning threads for voice reference — live sends always require explicit human approval.
3. **Visuals & Review:** Uses `canva` / `photoshop` MCP for branded headers (with authentic product packshots) and `readme` MCP (`readme-collab`) for line-by-line Highlight-to-Comment copy review.

## 4. Validation, Compliance & Winner Promotion

- **Deterministic QA Gate (`scripts/validate_draft.py`):**
  - `--platform email_subject` (`<= 60` chars, blocks ALL-CAPS hype, `!!!`, and fake `Re:`/`Fwd:`)
  - `--platform email_preview` (`<= 90` chars)
  - `--platform email_body` (`<= 2500` chars, embedded subject/preview checks, URL-shortener block, spam-trigger scrub, cliché check, `claims_ledger.json` verification)
  - `--platform email_sequence` (`<= 18000` chars total, `<= 2500` chars per `## Email N` section, embedded subject/preview & deliverability audit across every touch)
  - `--platform cold_email` (`<= 900` chars) / `--platform cold_sequence` (`<= 4500` chars total, `<= 900` chars per `## Touch N` section)
- **Pre-Save Simulation Gate:** Runs `skills/apex-simulation/` (`skeptical-buyer` 2-second inbox test + `psychologist` + `compliance`) before saving.
- **Promote Winners:** `python scripts/manage_memory.py promote-winner --brand <slug> --channel email --title "<Title>" --hook "<Subject>" --file "<DraftPath>"`

## 5. Quick Commands & Natural Language Triggers

- `/email:welcome` — Build a 4–5 touch Welcome/Onboarding sequence
- `/email:cart` — Build a 3-touch Abandoned Cart/Checkout recovery flow
- `/email:launch` — Build a 6-email Product Launch sequence
- `/email:newsletter` — Draft a weekly newsletter or founder broadcast
- `/email:cold` — Build a 3–4 touch B2B cold outbound sequence
- `/email:subjects` — Generate a 5-angle Subject Line & Preview Text A/B/C test matrix
- `/email:audit` — Run a 4-pillar deliverability, spam-trigger, and conversion audit
