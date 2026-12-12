# 🧭 Apex Marketing OS — Master Intent & Tool Routing Guide (`ROUTING.md`)

Quick-reference dispatch table mapping user intents to skills, deterministic scripts, and output locations.  
**Root Entry Pointers:** [SKILL.md](SKILL.md) (single-skill / Readme Studio) · [AGENTS.md](AGENTS.md) (Antigravity / Cursor / Codex / Windsurf) · [CLAUDE.md](CLAUDE.md) (Claude Code) · **Canonical Rules:** [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md)

---

## 1. Intent-to-Skill Routing Matrix

| User Goal / Intent | Target Skill | Native Tool / CLI Script | Primary Output Location |
|---|---|---|---|
| **Live Competitor & Review Research** | `apex-research` | `invoke_subagent(TypeName="browser", Model="flash")` | `~/Downloads/Apex User/outputs/<brand>/research/` |
| **Offline Review Dataset Analysis** | `apex-research` | `python scripts/run_research.py --reviews <file>` | `~/Downloads/Apex User/outputs/<brand>/research/` |
| **Market Simulation & Persona Council** | `apex-simulation` | `workflows/deliberation.md` & `customer-reaction.md` | In-chat verdict + project `research/` or `social/` |
| **Brand Onboarding, Audit & Claims Sync** | `apex-brand` | `python scripts/manage_brand.py` & `ingest_reference.py --sync-claims` | `brands/<brand_slug>/brand.md` & `claims_ledger.json` |
| **Brand Logo, Colors & Product Catalog** | `apex-brand` | `python scripts/manage_brand.py --update-logo / --update-colors / --add-product` | `~/Downloads/Apex User/reference/<brand>/products/` |
| **Promote Winning Post/Blog to Reference** | `apex-brand` | `python scripts/manage_memory.py promote-winner --brand <slug> --channel <ch>` | `~/Downloads/Apex User/reference/<brand>/<ch>/top-*-winners.md` |
| **Multi-Brand Switching** | `apex-brand` | `python scripts/switch_brand.py <slug>` | `brands/.active_brand.json` |
| **Organic Social (Carousels, Reels, Posts)** | `apex-social` | Canva/Photoshop MCP or `python scripts/compile_carousel_html.py` | `~/Downloads/Apex User/outputs/<brand>/<project>/social/` |
| **Email Sequences, Newsletters & Cold Outbound** | `apex-email` | Connected ESP/Gmail plugin + `python scripts/validate_draft.py --platform email_sequence` | `~/Downloads/Apex User/outputs/<brand>/<project>/emails/` |
| **Paid Ads (Meta, Google RSA/PMax, TikTok, LinkedIn)** | `apex-ads` | `python scripts/validate_draft.py --platform meta_ad_pack` + Canva/Photoshop MCP (Zero-Spend Drafts Only) | `~/Downloads/Apex User/outputs/<brand>/<project>/ads/` |
| **Ad Unit Economics, ROAS/CAC & Executive CFO Reports** | `apex-ads` | `invoke_subagent(TypeName="browser", Model="flash")` on `https://fahm.scribenovo.com` | `~/Downloads/Apex User/outputs/<brand>/<project>/ads/` |
| **Long-Form SEO Pillar Article & Schema** | `apex-blog` | Writing engine + `python scripts/validate_draft.py` | `~/Downloads/Apex User/outputs/<brand>/<project>/blogs/` |
| **9-Step Marketing Strategy & Deck** | `apex-strategy` | `python scripts/run_strategy.py` + `generate_strategy_pptx.py` | `~/Downloads/Apex User/outputs/<brand>/<project>/strategy/` |
| **Production System & Multimodal Prompts** | `apex-prompts` | `workflows/build-prompt.md` + `manage_prompt_library.py` | `~/Downloads/Apex User/outputs/<brand>/<project>/prompts/` |
| **Dropzone Sorting & Reference Ingestion** | `apex-brand` | `python scripts/ingest_dump.py` & `ingest_reference.py` | `~/Downloads/Apex User/reference/<brand>/` |
| **Multi-Channel Campaign Scaffolding** | `apex-interact` | `python scripts/run_campaign.py --topic "<topic>"` | `~/Downloads/Apex User/outputs/<brand>/<project>/` |
| **Draft & Strategy Compliance Validation** | `apex-self-heal` | `python scripts/validate_draft.py` & `validate_strategy.py` | Exit Code `0` (PASS) or `1` (FAIL) |
| **Benchmark & Output Eval Suite** | `apex-self-heal` | `python scripts/run_evals.py` | In-chat scorecard (Target: PASS) |
| **System Health & Skill Sync** | `apex-self-heal` | `python scripts/self_heal.py` | Restores invariants & syncs `.agents/skills/` |

---

## 2. Core Execution Loop (Setup First, Harvest Once, Execute Fast)

1. **Step 1 — Hard Brand & Channel Readiness Gate (`python scripts/manage_brand.py --status`):**
   - **No Active Brand (`active_brand: null`):** Stop and run `skills/apex-brand` (`workflows/onboarding-flow.md` & `workflows/extract-from-source.md`) first. Cross-navigate `Website <-> Social <-> Docs` via `invoke_subagent(TypeName="browser", Model="flash")` to build `brand.md`, `claims_ledger.json`, `strategy.md`, and `channels/`.
   - **Active Brand Exists, First-Time Channel Run:** If `~/Downloads/Apex User/reference/<brand_slug>/social/` (or `blogs/`) is empty or `brands/<brand_slug>/channels/brand-social.md` (or `brands/<brand_slug>/channels/brand-blog.md`) has `[placeholders]`, notify the user upfront, harvest top-performing live social posts or blog articles via the `browser` subagent into `~/Downloads/Apex User/reference/<brand>/`, and populate the channel overlay so future runs never repeat setup.
   - **Active Brand & Channel Ready:** Bind silently and proceed directly to Step 2.
   - **Future Brand / Reference Update Requested:** Route to `skills/apex-brand/workflows/update-brand.md` to surgically update `brand.md`, `channels/`, or re-harvest fresh references.
2. **Step 2 — Load Domain Skill On-Demand:** Read the target skill's `SKILL.md` and only the specific workflow/template required for the task.
3. **Step 3 — Author, Persist & Validate:** Write real domain-specific deliverables (never boilerplate Mad-Libs) to `~/Downloads/Apex User/outputs/<brand>/<project>/`, mirror to `.agents/training-output/<brand>/<project>/`, sync `~/Downloads/Apex User/index.md` via `python scripts/bridge_user_workspace.py sync`, and verify with `validate_draft.py` / `validate_strategy.py`.
