# Segmentation, Timing & Fatigue Guardrails

Deliverability and revenue per recipient come from sending the right message to active segments — not blasting the entire list every week.

## 1. Engagement Tier Segments

| Segment | Definition | Send Policy |
|---|---|---|
| **Core Engaged (30d)** | Clicked, replied, purchased, or verified active in last 30 days | Full cadence (newsletters, launches, promos) |
| **Warm (31–90d)** | Active in last 90 days | Core broadcasts + major launches |
| **At-Risk (91–120d)** | No clicks/replies/purchases in 90+ days | Route to 3-email Win-Back / Sunset flow; exclude from routine promos |
| **Suppressed (120d+)** | Unresponsive after Win-Back flow | Suppress automatically to protect domain reputation and inbox placement |

*(Note: Because Apple Mail Privacy Protection inflates open rates, prioritize **clicks, replies, site visits, and orders** over opens alone when defining engagement.)*

## 2. Behavioral Flow Triggers & Exit Rules

- **Always define an Exit Condition:** Every automated sequence must specify when a contact leaves early (e.g., *Placed Order* exits Abandoned Cart & Launch Promo; *Booked Demo* exits B2B Nurture; *Replied* exits Cold Outbound immediately).
- **Smart Sending / Fatigue Caps:**
  - Opt-in lists: max `1` marketing email per `16–24` hours (exempt transactional order confirmations and cart recovery Email 1).
  - B2B cold outbound: space touches `3–6` business days apart; max `30–50` sends/day per warmed inbox.

## 3. Send Window Defaults

- **B2B / SaaS:** Tuesday–Thursday, `08:30–10:30` in recipient's local time zone.
- **D2C / Consumer:** Mid-morning (`09:30–11:00`) or evening wind-down (`19:00–21:00`) local time; test weekend digests for editorial newsletters.
