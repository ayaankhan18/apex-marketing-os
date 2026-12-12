# User Guide — `apex-ads`

Quick guide for operating the Apex Paid Advertising & Performance Creative Engine.

## What `apex-ads` Builds
- **Ad Copy & Creative Packs:** Meta (FB/IG) 3-2-2 copy decks, Google Search RSAs (`15x30ch` headlines, `4x90ch` descriptions) & PMax asset groups, TikTok/Reels UGC scripts (`3` modular `0–3s` hooks), LinkedIn B2B Sponsored Content & Thought Leader ads, and authentic-packshot visual briefs.
- **Policy & Fatigue Audits:** Pre-launch Meta/Google/FTC/ASCI policy scrubbing and post-launch creative fatigue diagnosis.
- **Deterministic Unit Economics & CFO Reports (`Fahm`):** Opens `https://fahm.scribenovo.com` in the live browser to compute exact CM3 profit, Break-Even ROAS, COD RTO leakage, Hill-curve Peak Profit Spend Caps, 90-day Working Capital float, Backward Budget targets, and shareable White-Label PDF/Excel audit reports.

## Zero-Spend Safety & Winner Promotion
- Even if an Ad Platform MCP/plugin is connected, `apex-ads` **never publishes live campaigns or spends budget** unless you explicitly command it to publish.
- Promote winning ads to your brand's isolated reference shelf via `python scripts/manage_memory.py promote-winner --brand <brand_slug> --channel ads ...`.
