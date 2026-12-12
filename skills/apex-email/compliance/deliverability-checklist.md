# Email Deliverability & Legal Compliance Checklist

Run this pre-save gate on every single email and sequence before finalizing deliverables.

## 1. Legal & Regulatory Requirements (Hard Stop)
- **CAN-SPAM (US):** Accurate `From` name & domain, non-deceptive subject line, valid physical mailing address in footer, clear opt-out/unsubscribe mechanism honored within 10 business days.
- **GDPR / UK PECR (EU/UK):** Opt-in consent for consumer marketing; documented legitimate interest + effortless opt-out for B2B outreach; never fabricate consent.
- **CASL (Canada):** Express or valid implied consent required prior to commercial messages.
- **Google & Yahoo Bulk Sender Rules (RFC 8058):** Custom domain SPF + DKIM + DMARC authentication, one-click unsubscribe header, and spam complaint rate kept under `0.1%` (never `>= 0.3%`).

## 2. Claims Ledger & Zero-Hallucination Check
- Every percentage lift, ROI figure, dollar outcome, customer count, or timeframe promise MUST match an approved entry in `brands/<brand_slug>/claims_ledger.json`.
- Never invent fake scarcity (*"Only 2 spots left!"*), fake countdowns, or unapproved discount codes.

## 3. Spam-Filter Hygiene (Hard Block in `validate_draft.py`)
- **Subject Line:** `<= 60` characters (`<= 45` optimal for mobile); zero ALL-CAPS hype words; zero multiple exclamation marks (`!!!`) or dollar chains (`$$$`); zero deceptive `"Re:"` / `"Fwd:"` prefixes on cold or first-touch emails.
- **Preview Text:** `<= 90` characters; complements the subject line without repeating it.
- **Prohibited Spam-Trigger Phrases:** Never use `"FREE!!!"`, `"ACT NOW"`, `"URGENT RESPONSE"`, `"100% GUARANTEED"`, `"CLICK HERE NOW"`, `"RISK-FREE TRIAL!!!"`, `"MAKE MONEY FAST"`, or `"CONGRATULATIONS YOU WON"`.
- **Link & Image Ratio:** Never send image-only emails; avoid URL shorteners (`bit.ly`, `tinyurl`); keep cold outbound Touch 1 to plain text with `0–1` clean domain link.

## 4. Safe Sending Guardrail (Connected Plugins / MCPs)
- Even when Gmail or an ESP plugin is connected, **never send live emails automatically** — always stage as a draft or copy spec and wait for explicit human approval.
