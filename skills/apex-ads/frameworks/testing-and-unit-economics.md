# Creative Testing & Unit-Economics Guardrails (`apex-ads`)

Ad accounts fail when teams optimize for platform-reported ROAS while ignoring real Contribution Margin (CM3), COD RTO drag, and creative fatigue. Align all paid-media evaluation with Fahm's 3-level hierarchy (`https://fahm.scribenovo.com` via `../workflows/unit-economics-reporting.md`).

## 1. The 3-Level Performance Hierarchy

- **Level 1 — Advertising Efficiency:** CPM, Outbound CTR, CPC, 3s Hook Rate (`>= 25%` video target), Hold Rate (`>= 15%` video target), Frequency (`< 3.5` cold prospecting).
- **Level 2 — Funnel Conversion:** Click -> LP View Rate (`>= 70%`), Add-to-Cart / Lead Form Rate, Checkout / SQL Completion Rate.
- **Level 3 — Real Unit Economics:** Break-Even ROAS, Max Allowable CPA, Net Contribution Margin (`CM3` after COGS, shipping/RTO, gateway fees, and ad spend; `CM4` after fixed opex), New-Customer ROAS (`NC-ROAS`) vs. Blended `MER`, and Hill-curve Peak Net Profit Spend Cap.

## 2. The 70 / 20 / 10 Budget & Testing Allocation

| Bucket | Share | Objective |
|---|---:|---|
| **Core Scaling Winners** | `70%` | Proven creative angles & intent-matched campaigns meeting or beating Break-Even CPA / target CM3 |
| **Controlled Iterations** | `20%` | Fresh `0–3s` hooks, headline/primary-text tests, and new static formats built on winning angles |
| **Frontier / Big Bets** | `10%` | Net-new angle archetypes, unproven channels, or geo-holdout incrementality (`iROAS`) tests |

## 3. Scaling & Kill Rules (Never Over-React on Thin Data)

- **Minimum Signal Before Judging:** Wait for `1.5x–2x` Target CPA spend (or statistically meaningful click volume) before killing a new ad test.
- **Scale Profitably:** Use Fahm's `Scaling & Saturation` Hill-curve and `Cash & Working Capital` float check before increasing daily budgets by `> 20%` per step.
