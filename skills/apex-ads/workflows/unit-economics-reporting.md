# Workflow: Deterministic Unit Economics & Executive Ad Reporting (`Fahm`)

Step-by-step SOP for running deterministic paid-media math, scaling simulations, backward budget planning, and White-Label CFO/Audit reports via **Fahm (`https://fahm.scribenovo.com`)** using the live `browser` subagent (zero login, 481 deterministic formulas, 66 benchmarks, 7 currencies).

## Contents

- [Step 1: Prepare Verified Inputs Before Opening Fahm](#step-1-prepare-verified-inputs-before-opening-fahm)
- [Step 2: Mandatory Live Browser Protocol on Fahm](#step-2-mandatory-live-browser-protocol-on-fahm)
- [Step 3: Choose the Right Fahm Diagnostic Modules](#step-3-choose-the-right-fahm-diagnostic-modules)
- [Step 4: Extract, Disclose Assumptions & Save Report](#step-4-extract-disclose-assumptions--save-report)

## Step 1: Prepare Verified Inputs Before Opening Fahm

1. Check `../tools/mcp-requirements.md` first: if a future **Fahm MCP** is connected, use it directly; otherwise use the active default — **live `browser` subagent** (`invoke_subagent(TypeName="browser", Model="flash")`) on `https://fahm.scribenovo.com`.
2. Pull brand economics from `brands/<brand_slug>/channels/brand-ads.md` and user-provided campaign data (or CSV/XLSX Ads Manager export):
   - **Setup:** Currency (`INR ₹`, `USD $`, `EUR €`, `GBP £`, `AUD`, `CAD`, `AED`), Ad Platform (`Meta`, `Google`, `YouTube`, `LinkedIn`, `TikTok`, `Omnichannel`), Business Model (`E-Commerce/D2C`, `Lead Gen`, `SaaS`, `B2B High Ticket`), Vertical, Objective.
   - **Level 1–3 Raw Metrics:** Spend, Impressions, Reach, Clicks/Link Clicks, LP Visitors, Leads/Carts, Paid Conversions, Gross Revenue, COGS (`flat` or `% Rev`), AOV/MRR/CLV.
   - **Advanced Economics (when available):** COD RTO %, Returns %, Payment Gateway Fee %, GST/VAT %, Ad Tax %, First-Time Customer %, Fixed Opex.

## Step 2: Mandatory Live Browser Protocol on Fahm

Always include these **4 exact SPA automation guardrails** in the `browser` subagent prompt:
1. **Reset Demo State First:** Fahm boots pre-loaded with demo data (`Q4 Winter Skincare Launch`, `META`, `SAAS`, `INR`). Navigate to `Step 3: Raw Data Input`, click **`Clear all inputs`**, and confirm the `alertdialog` modal (`Clear All Inputs`) before entering real numbers.
2. **Configure Step 1 & Currency:** Set the exact Currency in the header, then configure `1. Setup & Platform` (Platform, Business Model, Vertical, Objective) so the 66 benchmarks (`v2026.08`) calibrate accurately.
3. **Enter Raw Data or Paste Table:** Populate Step 3 inputs cleanly (or use **`Paste Ads Table`** for `.csv`/`.xlsx`/`.tsv` exports). Override Advanced Unit Economics fields with brand values whenever known.
4. **Use Deterministic Outputs Only:** Navigate via left-sidebar SPA buttons (do not rely on deep URLs except `/glossary` and `/inbuilt-benchmarks`), and ignore the beta `Ask AI` placeholder button.

## Step 3: Choose the Right Fahm Diagnostic Modules

Run only the diagnostic modules matching the user's question:
- **Core Profitability & Health (`4. Live Dashboard`):** Net Contribution Margin (CM3), Ad CAC vs. Break-Even CPA, ROAS vs. Break-Even ROAS, Health Index (`0–100`), Revenue Leakage Waterfall, +10% Bottleneck Impact Ranker, and 2D CTR×CVR Sensitivity Matrix.
- **Scaling Budget Decisions (`Scaling & Saturation` + `What-If Simulator`):** Hill-curve diminishing returns (`Peak Net Profit Spend Cap`) and marginal ROAS under CAC inflation.
- **Budget Planning from Targets (`Backward Solver`):** Reverse-engineer required spend, clicks, LP visitors, and leads from a target Revenue / Customers goal.
- **D2C Cash Flow & COD Truth (`Cash & Working Capital` + `Omnichannel & COD Truth`):** 90-day working capital cash trough, Max Safe Daily Ad Spend, COD RTO freight drag, and platform over-attribution haircut.
- **Creative Fatigue (`Creative Scorecard`):** Import/add creatives for Hook/Hold rate verdicts and Audience Reach Burnout Runway.
- **Incrementality & Cohorts (`Incremental Lift (iROAS)` / `LTV Cohort Curve` / `New Customer Matrix`):** Geo-holdout `iROAS`, 30/60/90-day payback velocity, and `NC-ROAS` vs. blended `MER`.

## Step 4: Extract, Disclose Assumptions & Save Report

1. Capture Fahm's **`Copy Audit Data`** structured snapshot, **`Share`** URL-encoded link (if helpful for interactive client review), and/or **`Export Report`** (**CFO 1-Page Brief**, **Full Audit**, **White-Label** toggle, PDF/Excel).
2. **Zero Silent Defaults Rule:** Explicitly list any optional Fahm defaults that were not overridden by user data (e.g., `2%` payment gateway fee or `70%` new-customer share) in a brief *Assumptions* block.
3. Synthesize executive takeaways + next actions using [fahm-metrics-strategy-matrix.md](../templates/fahm-metrics-strategy-matrix.md) (never dump raw numbers without `Data -> So What? -> Strategic Action`) and save to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/ads/<report-slug>-fahm-report.md` (and optionally open in Readme Studio via `open_markdown_in_readme` for collaborative review).
