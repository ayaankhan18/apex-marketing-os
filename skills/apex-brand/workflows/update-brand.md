# SOP: In-Place Brand DNA Updates & Live Reference Refresh (`update-brand.md`)

While Apex Marketing OS follows the **"Setup Once, Use Forever"** rule during daily work, brands evolve over time. This workflow provides a dedicated, friction-free process whenever the user wants to **update an existing brand's DNA, add new products/claims, or re-harvest fresh social media and blog references in the future**.

---

## 1. When This Workflow Activates

Trigger this workflow whenever the user says:
- *"Update our brand / change our CTA / add a new product / update our ICP"* $\rightarrow$ **Mode A: Surgical Attribute Update**
- *"Refresh our social media references / re-scan our Instagram or LinkedIn / check our latest winning posts"* $\rightarrow$ **Mode B: Live Social Reference Re-Harvest**
- *"Refresh our blog references / re-scan our website blog / check our new top articles"* $\rightarrow$ **Mode C: Live Blog & Search Demand Re-Harvest**
- *"We redesigned our website / rebranded — re-sync our entire brand file"* $\rightarrow$ **Mode D: Full Cross-Channel Re-Triangulation**
- *"I dropped new reference files in the reference folder — update our brand"* $\rightarrow$ **Mode E: Dropzone Reference Sync**

---

## 2. Mode A: Surgical Attribute Update (`brand.md`, `strategy.md`, `claims_ledger.json`)

| User Intent | Target File & Section | Action |
|---|---|---|
| *"Change our CTA to book a demo"* | `brand.md` Section 4 & `channels/brand-*.md` | Updates Primary Conversion CTA & Social DM Anchor |
| *"We are now targeting CTOs, not founders"* | `brand.md` Section 3 & `strategy.md` | Updates ICP Segment roles, pains, and desires |
| *"Add [New Product/SKU] to our offerings"* | `brand.md` Section 1 & `claims_ledger.json` | Appends offering, price tier, and any new proof metrics |
| *"Make our tone more contrarian"* | `brand.md` Section 5 | Updates voice archetype, stance, and hook rules |
| *"Our new hex palette is #1E2421 and #D48256"* | `brand.md` Section 7, `settings.json`, & `brands/<brand_slug>/channels/brand-social.md` | Runs `python scripts/manage_brand.py --update-colors "#1E2421" "#D48256"` to cascade colors everywhere |
| *"Update our brand logo to this new file/URL"* | `brands/<slug>/assets/logo.png`, `settings.json`, & `Apex User/reference/<slug>/brand/` | Runs `python scripts/manage_brand.py --update-logo "<PATH_OR_URL>"` |
| *"We repositioned our brand from X to Y"* | `brand.md` Section 2, `strategy.md`, & `channels/brand-*.md` | Updates Core Transformation, Value Proposition, and channel messaging |
| *"Add this new case study stat: 42% lift"* | `claims_ledger.json` | Adds verified claim entry with `public_approved: true` |

### Execution Steps (Mode A):
1. Read `brands/<brand_slug>/brand.md` (and `claims_ledger.json` / `channels/brand-*.md` if affected).
2. Apply the surgical edit in place using `edit_file` while preserving all other brand DNA.
3. Run `python scripts/manage_brand.py --status` and show the user a concise before/after confirmation.

---

## 3. Mode B & C: Live Channel Reference Re-Harvest (`Social` or `Blog`)

When the user wants to refresh their saved reference winners (e.g., after publishing new viral posts or new flagship blog articles):

1. **Launch Live Browser Subagent (`invoke_subagent(TypeName="browser", Model="flash")`):**
   - **For Social Refresh (Mode B):** Navigate to the brand's Instagram / LinkedIn / X profiles recorded in `brand.md` or `brands/<brand_slug>/channels/brand-social.md`. Scroll their latest feed, identify the newest top-performing / highest-engagement posts, and update `~/Downloads/Apex User/reference/<brand_slug>/social/top-social-winners.md` and `brands/<brand_slug>/channels/brand-social.md`.
   - **For Blog Refresh (Mode C):** Navigate to the brand's `/blog` via the live browser + check current search demand via `search_web` (and Google Analytics / Search Console if open). Identify the newest top-performing articles and update `~/Downloads/Apex User/reference/<brand_slug>/blogs/top-blog-winners.md` and `brands/<brand_slug>/channels/brand-blog.md`.
2. **Preserve Historical Learnings:**
   - Keep `brands/<brand_slug>/memory/feedback_log.jsonl` intact so standing founder rules are never lost during a reference refresh.
3. **Sync Workspace Dashboard:**
   - Run `python scripts/bridge_user_workspace.py sync`.

---

## 4. Mode D & E: Full Cross-Channel Re-Sync or Dropzone Ingestion

- **Mode D (Website Redesign / Full Rebrand):**
  - Run the 3-Source Triangulation protocol in `workflows/extract-from-source.md` across their updated website and social links, present a diff summary of what changed (new offerings, new positioning, new visual tokens, new claims), and update `brands/<brand_slug>/` upon confirmation.
- **Mode E (New Files Dropped in `~/Downloads/Apex User/reference/`):**
  - Run `python scripts/ingest_dump.py --brand <brand_slug>` and `python scripts/ingest_reference.py --sync-claims`, then merge any newly discovered product facts or approved metrics into `brand.md` and `claims_ledger.json`.
