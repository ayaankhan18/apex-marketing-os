# Operating State — `apex-ads`

- **Version:** `1.0.0`
- **Status:** Active / Production
- **Tier:** Tier A User-Facing Domain Skill (`skills/apex-ads/`)
- **Channel Overlay Template:** `brands/channels.template/brand-ads.template.md`
- **Deterministic Calculation Engine:** Fahm (`https://fahm.scribenovo.com` via live `browser` subagent; future Fahm MCP slot reserved)
- **Automated Validation:** `scripts/validate_draft.py` (`meta_ad_pack`, `google_rsa_pack`, `tiktok_ad_script`, `linkedin_ad_pack`, `meta_primary`, `meta_headline`, `google_headline`, `google_description`)
- **Eval Suite:** `evals/golden_sets/ads_golden_set.json` + `evals/rubrics/ads_rubric.json`
- **Known Issues:** None.
