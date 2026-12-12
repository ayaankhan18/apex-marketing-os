# MCP, Browser & Plugin Connections — `apex-ads`

Central registry of every live browser tool, MCP server, Antigravity plugin, and fallback chain available to `apex-ads`. Workflow files point here so upgrading a tool or connecting a future MCP requires only a single row edit.

> **NON-NEGOTIABLE ZERO-SPEND & NO-AUTO-PUBLISH RULE:** Even when a Meta Ads, Google Ads, TikTok Ads, or LinkedIn Ads MCP/plugin is connected, **`apex-ads` MUST NEVER publish live campaigns, activate paused ads, change bids/budgets, or spend money unless the user explicitly instructs it to publish**. Default behavior is strictly read-only audits, paused draft staging, or local Markdown/CSV specs.

---

## 1. Deterministic Unit Economics & Executive Ad Reporting

Used by: `workflows/unit-economics-reporting.md`, `workflows/ad-compliance-audit.md`

| Priority | Tool / Engine | Status & Behavior |
|---:|---|---|
| 1A | **Fahm MCP** *(Future Upgrade Slot)* | When the official Fahm MCP is installed/connected, call it directly for deterministic 481-formula calculations and executive reports |
| 1B | **Fahm Live Browser Engine (`https://fahm.scribenovo.com`)** *(Active Default)* | Launch `invoke_subagent(TypeName="browser", Model="flash")` on `https://fahm.scribenovo.com` (zero login, 481 formulas, 66 benchmarks, 7 currencies, CSV/XLSX paste, Hill-curve scaling, Working Capital float, COD/RTO truth, Backward Solver, Share URL, `Copy Audit Data`, White-Label CFO/Audit PDF & Excel). Always follow the reset & default-disclosure protocol in `workflows/unit-economics-reporting.md` |
| 2 | **Connected Analytics / BI Plugins** (`looker`, `gsheets`) | Pull campaign metrics or export modeling tables when connected |
| 3 | **Verified Local Markdown Table Fallback** | Only if the browser is unreachable — show every formula explicitly and flag as unverified by Fahm |

---

## 2. Competitor Ad Library & Live Ad-Account Plugins

Used by: `workflows/meta-campaign.md`, `workflows/google-search-pmax.md`, `workflows/tiktok-ugc-scripts.md`, `workflows/linkedin-b2b-ads.md`, `workflows/ad-compliance-audit.md`

| Priority | Plugin / Tool | Best For |
|---:|---|---|
| 1 | **Live `browser` Subagent** | Inspect Meta Ad Library, Google Ads Transparency Center, TikTok Creative Center, and LinkedIn Ad Library during First-Time Harvest or competitor teardowns |
| 2 | **Connected Ad-Platform MCP / Plugin** (Meta Ads, Google Ads, TikTok Ads, LinkedIn Ads — discoverable via `search_marketplace`) | Read-only performance pulls or **paused draft staging only** (never publish live without explicit user command) |
| 3 | **Local CSV / Markdown Copy & Bulk Import Specs** | Universal fallback saved in `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/ads/` |

---

## 3. Ad Creative Design & Authentic SKU Compositing

Used by: `workflows/creative-brief-pack.md`, `workflows/meta-campaign.md`, `workflows/linkedin-b2b-ads.md`

| Priority | Tool / MCP | Role |
|---:|---|---|
| 1 | **`canva` MCP** | Static `4:5` & `9:16` banners, comparison cards, and carousel ads using the brand kit + uploaded authentic SKU PNG |
| 2 | **`photoshop` MCP** | High-fidelity product packshot compositing (`photoshop_place_image` / `photoshop_replace_smart_object_contents`) onto subject-free studio scenes (enforces Sovereign Physical SKU Packaging Rule) |
| 3 | **Designer Visual Brief Fallback** | Exact dimensions, safe zones, text overlays, hex tokens, and SKU packshot path |

---

## 4. Collaborative Copy Review & Campaign Validation

| Priority | Tool / CLI | Role |
|---:|---|---|
| 1 | **`readme` MCP (`readme-collab`)** | Publish ad copy decks, RSA sheets, or Fahm audit narratives to a live Readme Studio URL (`open_markdown_in_readme`) for line-by-line Highlight-to-Comment approval |
| 2 | **`gsheets` / `notion` MCP** | Maintain creative testing logs, RSA bulk matrices, and 70/20/10 sprint boards |
| 3 | **`scripts/validate_draft.py` (Mandatory)** | Run `--platform <meta_ad_pack|google_rsa_pack|tiktok_ad_script|linkedin_ad_pack|meta_primary|meta_headline|google_headline|google_description>` before finalizing |

## Adding a New Plugin or MCP Connector

Check connected tools and `list_plugin_accounts` first; if an ad/analytics plugin is missing, call `search_marketplace` and surface the official plugin card. Add new connectors as a single row here without editing workflow SOPs.
