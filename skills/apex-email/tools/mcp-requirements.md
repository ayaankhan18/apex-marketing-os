# MCP & Plugin Connections — `apex-email`

Central registry of every MCP server, Antigravity plugin, and fallback chain available to `apex-email`. Workflow files point here instead of hardcoding tool names so new plugins can be added with a single row edit.

**How to use this file:** Before calling any external tool, check connected MCP servers and run `list_plugin_accounts` (if plugin CLIs are used). Never assume a plugin is installed or authenticated. If the user asks to integrate with an email tool that is not yet installed, run `search_marketplace` and surface the matching plugin card so they can connect it directly.

---

## 1. Email Drafting, Sending & ESP / CRM Plugins

Used by: `workflows/lifecycle-sequence.md`, `workflows/product-launch.md`, `workflows/newsletter-broadcast.md`, `workflows/cold-outbound.md`, `workflows/deliverability-audit.md`

> **Hard Safety Rule:** Never auto-send live emails to subscribers or prospects. Always create **drafts** or exportable specs first and wait for explicit human confirmation before any send action.

| Priority | Plugin / MCP Connector | Best For | Behavior When Connected |
|---:|---|---|---|
| 1 | **Connected ESP / Marketing Automation MCP** (e.g., Klaviyo, HubSpot, ActiveCampaign, Mailchimp, Kit, Beehiiv, Resend, Brevo) | Automated flows, templates, list segments, live performance audits | Pull existing templates/metrics for first-time harvest or audits; stage new email drafts inside the ESP when requested |
| 2 | **Gmail Plugin / MCP** (`antigravity-plugins-official/plugin/gmail`) | Founder dispatches, 1:1 B2B outbound drafts, harvesting past winning sent emails | Check `list_plugin_accounts`; search/read past winning threads for voice reference or create reviewable Gmail drafts (never send unapproved) |
| 3 | **CRM / Cold Outbound Plugins** (e.g., Zoho Bigin, Apollo, Smartlead, Instantly MCP if connected) | B2B prospect context, CRM deal-stage follow-ups, sequence staging | Pull contact/deal context or stage sequence copy |
| 4 | **Local Copy-Ready Spec Fallback (Always Available)** | Zero-dependency universal output | Save `templates/email-spec.md` (+ optional `templates/html-minimal.md`) to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/emails/` |

**If a user wants to connect an email plugin not yet installed:** Call `search_marketplace(queries=["gmail", "email", "<esp_name>"])` and present the official plugin card cleanly so the user can add and authenticate it.

---

## 2. Email Header Graphics & Product Visuals

Used by: `workflows/product-launch.md`, `workflows/newsletter-broadcast.md`, `workflows/lifecycle-sequence.md`

| Priority | Tool / MCP | Role |
|---:|---|---|
| 1 | **`canva` MCP** | Branded newsletter headers, launch banners, promo cards using the brand kit |
| 2 | **`photoshop` MCP** | Compositing authentic SKU packshots (`~/Downloads/Apex User/reference/<brand_slug>/products/`) onto clean promo headers (enforces Sovereign Product Packaging Rule) |
| 3 | **Connected Image-Gen Tool** | Subject-free background scenes only (never hallucinate branded bottles/packaging) |
| 4 | **Visual Brief Fallback** | Plain-text header design brief inside the deliverable spec |

---

## 3. Sequence Tracking, Analytics & Live Review

| Priority | Tool / MCP | Role |
|---:|---|---|
| 1 | **`readme` MCP (`readme-collab`)** | Publish email sequences to a live Readme Studio review link (`open_markdown_in_readme`) for line-by-line Highlight-to-Comment copy approval |
| 2 | **`notion` MCP / `gsheets` Plugin** | Track multi-email flow calendars, A/B subject test results, and KPI logs |
| 3 | **Live `browser` Subagent** | Inspect public newsletter archives (Substack/Beehiiv/website) or competitor email galleries during First-Time Reference Harvest |
| 4 | **Local Markdown / CSV Fallback** | Persist `templates/sequence-map.md` and `status-tracker.md` in `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/` |

---

## 4. Deterministic Validation CLI (Mandatory)

- Run `python scripts/validate_draft.py --file <path> --platform <email_sequence|cold_sequence|email_body|cold_email|email_subject|email_preview>` before finalizing any email deliverable.

## Adding a New Plugin or MCP Connector

Add a row to the relevant priority table above (and note any auth check via `list_plugin_accounts`). Workflow files only reference `tools/mcp-requirements.md`, so adding a new ESP or inbox plugin requires zero changes to workflow SOPs.
