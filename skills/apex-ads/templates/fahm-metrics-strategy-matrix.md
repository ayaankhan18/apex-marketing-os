# Template: Fahm Calculation & Paid-Media Strategy Matrix

Use this canonical deliverable template alongside `../workflows/unit-economics-reporting.md` whenever running calculations or executive audits on **Fahm (`https://fahm.scribenovo.com`)**. It pairs every deterministic Fahm metric directly with its **Strategic Verdict (`Healthy` / `Optimize` / `At Risk`)** and concrete next media-buying/creative play — never dump raw numbers without a strategy.

```markdown
# [Brand Name] — Paid-Media Calculation & Strategy Matrix (`Fahm Verified`)

- **Calculation Engine:** Fahm (`https://fahm.scribenovo.com`) · **Platform:** [Meta / Google / TikTok / LinkedIn / Omnichannel]
- **Business Model & Vertical:** [D2C / SaaS / Lead Gen / B2B High Ticket] · **Currency:** [INR ₹ / USD $ / EUR €]
- **Fahm Shareable Snapshot URL:** [Paste Share URL or "Local Audit"]
- **Fahm Health Index:** `[XX / 100]` · **Report Date:** `[YYYY-MM-DD]`

---

## 1. Deterministic Calculation & Decision Matrix (Level 1 -> Level 3)

| Layer | Metric (Fahm Output) | Observed Value | Break-Even / Benchmark | Verdict | Strategic Action & Next Play |
|---|---|---|---|---|---|
| **L1 — Ads** | 3s Hook Rate / Outbound CTR | `[X%]` | `>= 25%` Hook / `>= 1.2%` CTR | `[Healthy/Optimize/At Risk]` | If At Risk -> keep body, shoot 3 new `0–3s` hooks (`workflows/tiktok-ugc-scripts.md`) |
| **L1 — Ads** | Hold Rate / Frequency | `[X%]` / `[X.Xx]` | `>= 15%` Hold / `< 3.5x` Freq | `[Healthy/Optimize/At Risk]` | If Freq `> 3.5x` -> rotate fresh angle archetype (`frameworks/hook-and-angle-matrix.md`) |
| **L2 — Funnel** | Click -> LP View Rate | `[X%]` | `>= 70%` | `[Healthy/Optimize/At Risk]` | If `< 70%` -> fix mobile page speed & trim render-blocking scripts before scaling spend |
| **L2 — Funnel** | Landing Page CVR | `[X%]` | `[Fahm Vertical Benchmark]` | `[Healthy/Optimize/At Risk]` | If weak -> align H1/offer with ad hook & surface proof above fold |
| **L3 — Profit** | Reported ROAS vs. Break-Even ROAS | `[X.XXx]` vs `[X.XXx]` | Must exceed Break-Even ROAS | `[Healthy/Optimize/At Risk]` | If below BE-ROAS -> pause bleeding ad sets (with user approval), fix AOV/offer |
| **L3 — Profit** | Ad CAC vs. Max Allowable CPA | `[Val]` vs `[Val]` | `Ad CAC <= Max CPA` | `[Healthy/Optimize/At Risk]` | Governs daily scale ceiling and bid cap guardrails |
| **L3 — Profit** | Net Contribution Margin (`CM3`) | `[Val]` (`[X%]`) | Positive after COGS, RTO, fees & spend | `[Healthy/Optimize/At Risk]` | True bankable profit; overrides vanity platform ROAS |
| **L3 — Scale** | `NC-ROAS` vs. Blended `MER` | `[X.XXx]` / `[X.XXx]` | Verify new-customer acquisition | `[Healthy/Optimize/At Risk]` | If MER is high only via repeat buyers -> tighten prospecting exclusions |
| **L3 — Scale** | COD / RTO & Attribution Haircut | `[X%]` RTO / `[X%]` Ghost | Platform inflation check | `[Healthy/Optimize/At Risk]` | If COD poisons signal -> optimize CAPI for delivered/prepaid orders |
| **L3 — Scale** | Hill-Curve Peak Profit Spend Cap | `[Max Spend / Period]` | From Fahm `Scaling & Saturation` | `[Scale / Hold / Cap]` | Never scale past Peak Profit Cap without net-new creative angles or channels |
| **L3 — Cash** | 90-Day Working Capital Trough | `[Cash Trough]` / `[Safe Daily Spend]` | From Fahm `Cash & Working Capital` | `[Safe / Tight / Danger]` | Cap daily ad spend at Max Safe Daily Spend to prevent cash crunch |

---

## 2. Highest-Leverage Bottleneck (+10% Sensitivity Rank from Fahm)

1. **#1 Profit Lever:** `[Metric from Fahm +10% Bottleneck Ranker]` -> `+10%` improvement adds `[Currency Impact]` to CM3.
2. **#2 Profit Lever:** `[Metric]` -> `+10%` improvement adds `[Currency Impact]` to CM3.
3. **Backward Solver Target Plan (if goal-driven):** To reach `[Target Customers / Revenue]`, Fahm calculates `[Required Spend]`, `[Required Clicks]`, and `[Required LP Visitors]`.

---

## 3. 70 / 20 / 10 Strategic Action Plan (Zero-Spend Until User Approves)

- **70% Scale (Protect Profit):** `[Exact winning angles/campaigns within Max Safe Daily Spend & Peak Profit Cap]`
- **20% Fix & Iterate (Attack #1 Bottleneck):** `[Exact creative hook tests, RSA refreshes, or LP CRO fixes]`
- **10% Test (Next Growth Lever):** `[Geo-holdout iROAS test, new angle archetype, or expansion channel]`

---

## 4. Explicit Assumptions & Disclosed Defaults

- **Confirmed Brand Inputs (`brand-ads.md`):** `[COGS %, Gateway Fee %, Tax %, COD/RTO %, AOV]`
- **Fahm Defaults Used (Not Overridden):** `[Explicitly list any default left unchanged, e.g. 2.0% gateway fee or 70% new-buyer share — or "None"]`
- **Zero-Spend Notice:** All budget or campaign changes above are staged recommendations only; no live spend or ad-account mutations occur without explicit user command.
```
