# Apex Marketing OS — Centralized Governance Registry

This directory serves as the unified administrative, version control, and operational state repository for all skills operating within the Apex Marketing OS ecosystem.

---

## Why Governance is Centralized

In a multi-agent system scaling to 100+ skills, burying changelogs, operational state files, and decision logs inside individual skill directories causes extreme folder bloat and navigation fatigue. Centralizing governance ensures:
1. **Clean Skill Directory:** `skills/<skill_name>/` contains exclusively executable logic (SOPs, workflows, templates, platform playbooks).
2. **Unified Audit Trail:** Developers, maintainers, and agents can inspect system updates, deprecations, and active states in a single location.
3. **Stateless Skills:** Skills remain pure procedural tools that can be versioned, tested, and distributed independently of client data.

---

## Active Skills Registry

| Skill Slug | Name | Version | Operational State | Governance Path |
|---|---|---|---|---|
| `apex-brand` | Apex Brand Architecture & Onboarding | `1.0.0` | Active / Production | `governance/apex-brand/` |
| `apex-social` | Apex Social Media Engine | `1.0.0` | Active / Production | `governance/apex-social/` |
| `apex-blog` | Apex Long-Form & SEO Blog Engine | `1.0.0` | Active / Production | `governance/apex-blog/` |
| `apex-strategy` | Apex Commercial Strategy & PPTX Decks | `1.0.0` | Active / Production | `governance/apex-strategy/` |
| `apex-prompts` | Apex Prompt Architecture OS | `1.0.0` | Active / Production | `governance/apex-prompts/` ([OPERATING-STATE.md](apex-prompts/OPERATING-STATE.md), [DECISION-LOG.md](apex-prompts/DECISION-LOG.md)) |
| `apex-email` | Apex Email Marketing & Lifecycle Engine | `1.0.0` | Active / Production | `governance/apex-email/` ([CHANGELOG.md](apex-email/CHANGELOG.md), [DECISION-LOG.md](apex-email/DECISION-LOG.md), [OPERATING-STATE.md](apex-email/OPERATING-STATE.md), [README-USER.md](apex-email/README-USER.md)) |
| `apex-ads` | Apex Paid Advertising & Performance Creative Engine | `1.0.0` | Active / Production | `governance/apex-ads/` ([CHANGELOG.md](apex-ads/CHANGELOG.md), [DECISION-LOG.md](apex-ads/DECISION-LOG.md), [OPERATING-STATE.md](apex-ads/OPERATING-STATE.md), [README-USER.md](apex-ads/README-USER.md)) |
| `apex-research` | Apex Forensic Research & Competitor Intelligence | `1.0.0` | Active / Production | `governance/apex-research/` ([CHANGELOG.md](apex-research/CHANGELOG.md), [DECISION-LOG.md](apex-research/DECISION-LOG.md), [OPERATING-STATE.md](apex-research/OPERATING-STATE.md), [README-USER.md](apex-research/README-USER.md)) |
| `apex-simulation` | Apex Real-Life Market Simulation & Expert Council | `1.0.0` | Active / Production | `governance/apex-simulation/` ([CHANGELOG.md](apex-simulation/CHANGELOG.md), [DECISION-LOG.md](apex-simulation/DECISION-LOG.md), [OPERATING-STATE.md](apex-simulation/OPERATING-STATE.md), [README-USER.md](apex-simulation/README-USER.md)) |

---

## Standard Governance Artifacts per Skill

Each skill subfolder within `governance/<skill_slug>/` maintains:
- `CHANGELOG.md` — Semantic version history, platform algorithm adaptations, and feature additions.
- `DECISION-LOG.md` — Architectural Decision Records (ADRs) explaining the "why" behind structural changes.
- `OPERATING-STATE.md` (or `dashboard.md`) — Current health metrics, active configuration flags, and platform compliance status.
