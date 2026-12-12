# Universal Handoff Contracts (`contracts.md`)

This protocol defines the structural contracts used when one Apex Marketing OS skill requests work from another. Standardizing contracts ensures zero dropped data, zero hallucinated parameters, and seamless pipeline execution.

---

## 1. The Skill Dispatch Contract (`dispatch-contract.json`)

Whenever `apex-interact` routes a task from Skill A to Skill B, it constructs a dynamic dispatch payload tailored to the active brand and topic:

```json
{
  "dispatch_id": "disp-<timestamp>-<hash>",
  "caller_skill": "<calling_skill_name>",
  "target_skill": "<target_skill_name>",
  "brand_slug": "<active_brand_slug>",
  "topic": "<campaign_topic_or_niche>",
  "objective": "<specific_deliverable_goal>",
  "required_output_format": "structured_contract | markdown_dossier | json_angle_bank",
  "constraints": {
    "zero_hallucination": true,
    "quote_source_mandatory": true,
    "forbidden_words": ["game-changer", "revolutionary", "delve", "supercharge", "unleash"]
  },
  "created_at": "<iso_timestamp>"
}
```

### Multi-Industry Dispatch Examples

#### Example 1: B2B Enterprise SaaS Dispatch
```json
{
  "dispatch_id": "disp-20261121-b2b",
  "caller_skill": "apex-blog",
  "target_skill": "apex-research",
  "brand_slug": "datacore-analytics",
  "topic": "Real-Time Pipeline Latency",
  "objective": "Mine G2 and TrustRadius reviews for enterprise data engineers complaining about silent ETL pipeline failures",
  "required_output_format": "structured_contract",
  "constraints": {
    "zero_hallucination": true,
    "quote_source_mandatory": true,
    "forbidden_words": ["synergy", "paradigm shift", "game-changer"]
  },
  "created_at": "2026-11-21T12:00:00Z"
}
```

#### Example 2: D2C Consumer Product Dispatch
```json
{
  "dispatch_id": "disp-20261121-d2c",
  "caller_skill": "apex-social",
  "target_skill": "apex-research",
  "brand_slug": "luna-wellness",
  "topic": "Magnesium Sleep Complex",
  "objective": "Extract 5 authentic customer pain phrases and 3 competitor weakness angles for carousel slide 1 and slide 3",
  "required_output_format": "markdown_bullet_cards",
  "constraints": {
    "zero_hallucination": true,
    "quote_source_mandatory": true,
    "forbidden_words": ["miracle", "cure", "instant"]
  },
  "created_at": "2026-11-21T12:00:00Z"
}
```

---

## 2. Standardized Return Formats

### A. Research Output Contract (Returned by `apex-research`)
Must return structured data with explicit source attribution:
- `executive_summary`: 1 paragraph synthesizing findings.
- `voice_of_customer`: List of verified customer quotes, sentiment rating, and core frustration/desire.
- `competitor_gaps`: Documented weaknesses in competitor offerings.
- `ad_angles`: Prioritized creative angles linked to Schwartz awareness stages.

### B. Simulation Output Contract (Returned by `apex-simulation`)
Must return expert council feedback:
- `verdict`: `APPROVED` | `REVISE` | `REJECT`
- `confidence_score`: 1-100 rating.
- `persona_feedback`: Dict of specific critiques by persona (`cmo`, `media_buyer`, `psychologist`, `skeptical_buyer`).
- `concrete_redlines`: Line-by-line rewrite suggestions.

### C. Prompt Output Contract (Returned by `apex-prompts`)
Must return a 6-pillar prompt:
- `<role>`, `<mission>`, `<rules>`, `<guardrails>`, `<examples>`, `<output_format>`.
