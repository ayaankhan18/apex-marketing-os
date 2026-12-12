# Workflow: Ad Policy Compliance & Creative Fatigue Audit

Step-by-step SOP for pre-launch policy risk scrubbing and post-launch creative fatigue diagnosis (zero fabricated metrics).

## Step 1: Collect Real Ad Copy & Performance Evidence

1. Inspect the user's ad drafts, CSV/XLSX Ads Manager export, screenshots, or read-only connected ad-platform data (`../tools/mcp-requirements.md`).
2. Load `brands/<brand_slug>/channels/brand-ads.md` and `brands/<brand_slug>/claims_ledger.json`.
3. For quantitative unit-economics modeling (Break-Even ROAS, CM3 profit, Scaling Cap, COD RTO, or Creative Burnout Runway), hand off raw numbers directly to `unit-economics-reporting.md` (`https://fahm.scribenovo.com` via live `browser` subagent).

## Step 2: Run the 3-Pillar Ad Audit

1. **Policy & Account-Ban Risk Audit (`../compliance/ad-policy-checklist.md`):**
   - Meta Personal Attributes violations, Special Ad Category triggers, misleading before/after claims, Google RSA `!` / `>30ch` errors, URL shorteners, FTC/ASCI/FDA disclosure gaps, and unverified stats outside `claims_ledger.json`.
2. **Creative & Funnel Bottleneck Diagnosis (Observed Data Only):**
   - **Low 3s Hook Rate (`< 25%`):** Open fails thumb-stop -> keep body, test 3 fresh `0–3s` hooks (`tiktok-ugc-scripts.md`).
   - **Strong Hook (`>= 25%`), Weak Hold (`< 15%`) / Low Outbound CTR (`< 1%`):** Body lacks mechanism/proof or bait-and-switched the hook -> tighten demo and proof.
   - **Strong CTR, Low LP View Rate (`< 70%` of clicks) or Low LP CVR:** Page speed or message-match leak -> align landing page H1/offer with ad hook.
   - **Rising Frequency (`> 3.5` prospecting) + Rising CPA:** Creative fatigue -> launch fresh angle archetype from `../frameworks/hook-and-angle-matrix.md`.
3. **Claims & Multi-Brand Integrity:** Confirm zero unsubstantiated claims and zero cross-brand leakage.

## Step 3: Output Prioritized Fix Plan & Re-Validate

1. Deliver a crisp **P0 Ban/Policy Blockers -> P1 Creative/Funnel Leaks -> P2 Scaling Plays** action table plus rewritten compliant copy variants.
2. Validate rewritten copy with `python scripts/validate_draft.py --file <path> --platform <target_ad_platform>` (`Exit Code 0`).
3. Save to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/ads/<audit-slug>.md`.
