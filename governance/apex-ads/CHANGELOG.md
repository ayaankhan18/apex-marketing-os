# Changelog — `apex-ads`

All notable changes to the `apex-ads` Tier A domain skill are documented here.

## [1.0.0] — 2026-12-12
- **Added:** Initial production release of `skills/apex-ads/` (17 modules: `SKILL.md`, 7 workflows covering Meta, Google Search RSA & PMax, TikTok UGC/Spark, LinkedIn B2B, Creative Briefs, Policy/Fatigue Audits, and Fahm Deterministic Unit-Economics Reporting).
- **Added:** Non-Negotiable Zero-Spend & No-Auto-Publish Rule across `.agents/rules/AGENTS.md`, `skills/apex-ads/SKILL.md`, and `tools/mcp-requirements.md`.
- **Added:** Deterministic reporting workflow powered by Fahm (`https://fahm.scribenovo.com`) via live `browser` subagent (with future Fahm MCP upgrade slot and 4 SPA automation guardrails).
- **Integrated:** Wired into `scripts/self_heal.py`, `scripts/manage_memory.py` (`--channel ads`), `scripts/validate_draft.py` (`meta_ad_pack`, `google_rsa_pack`, `tiktok_ad_script`, `linkedin_ad_pack` + `check_ad_policy_compliance`), `scripts/run_evals.py`, `scripts/run_campaign.py`, and `evals/` golden set & rubric.
