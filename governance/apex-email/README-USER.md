# User Guide — `apex-email`

Quick guide for operating the Apex Email Marketing & Lifecycle Engine.

## What `apex-email` Builds
- **Automated Flows:** Welcome/Onboarding, Abandoned Cart & Checkout Recovery, Post-Purchase Activation, Win-Back/Sunset.
- **Campaigns:** Product Launch sequences, recurring newsletters, founder dispatches, and B2B cold outbound sequences.
- **Optimization:** 5-angle Subject Line & Preview Text A/B/C test matrices and 4-pillar deliverability audits.

## How Plugins & MCPs Work
- If you connect **Gmail**, an **ESP MCP** (Klaviyo, HubSpot, Kit, Beehiiv, Mailchimp, Resend), **Canva**, **Photoshop**, or **Notion/Sheets**, `apex-email` detects them automatically via `skills/apex-email/tools/mcp-requirements.md`.
- Live emails are **never sent automatically** — `apex-email` creates reviewable drafts or clean Markdown/HTML specs under `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/emails/`.
- Promote high-converting emails to your brand's isolated winner library via `python scripts/manage_memory.py promote-winner --brand <brand_slug> --channel email ...`.
