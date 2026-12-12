# Changelog — `apex-email`

All notable changes to the `apex-email` Tier A domain skill are documented here.

## [1.0.0] — 2026-12-12
- **Added:** Initial production release of `skills/apex-email/` (`SKILL.md`, 6 workflows covering Lifecycle Flows, Product Launches, Newsletters, B2B Cold Outbound, Subject Line Testing, and Deliverability Audits).
- **Added:** Copy frameworks, segmentation/timing guardrails, canonical `email-spec.md`, `sequence-map.md`, minimal responsive `html-minimal.md`, ESP playbooks (Klaviyo, HubSpot/ActiveCampaign, Beehiiv/Kit, Smartlead/Instantly), deliverability/CAN-SPAM/GDPR compliance checklist, and `tools/mcp-requirements.md` plugin priority ladder.
- **Integrated:** Wired into `scripts/self_heal.py`, `scripts/manage_memory.py` (`--channel email`), `scripts/validate_draft.py` (`email_subject`, `email_preview`, `email_body`, `cold_email` + spam-trigger checks), `scripts/run_campaign.py`, and `evals/` golden set & rubric.
