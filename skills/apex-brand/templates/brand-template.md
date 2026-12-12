# [Brand Name] — Master Brand Reference & Core Truth

This is the single global source of truth for the company. Every campaign, blog, carousel, video script, strategy dossier, or ad copy produced by Apex Marketing OS must pull from this file.

---

## 1. Company Snapshot
- **Brand Name:** [Brand Name]
- **Website:** [Website URL]
- **Industry / Category:** [e.g. B2B SaaS, E-Commerce, D2C, Agency, Healthcare]
- **Core Offerings / Services:**
  1. [Primary Product/Service 1]
  2. [Primary Product/Service 2]
  3. [Primary Product/Service 3]

---

## 2. Positioning & Transformation
- **Core Transformation:** [Before state: The specific pain, delay, or frustration the customer experiences] $\rightarrow$ [After state: The tangible, measurable outcome delivered]
- **Primary Differentiator:** [The exact reason customers choose you over legacy alternatives or competitors]
- **Value Proposition:** [One-sentence clear, high-impact proposition]

---

## 3. Target Audience & ICPs
- **Primary ICP Segment:**
  - *Role / Title:* [e.g. E-Commerce Founder / Head of Growth / Mid-Market CTO]
  - *Company Profile:* [e.g. 10-50 employees, $1M-$10M ARR, DTC Shopify Plus]
  - *Core Pain Point:* [What keeps them awake at night? Specific operational friction]
  - *Primary Desire:* [What measurable outcome are they seeking? e.g. lower CAC, faster page load]
  - *Key Objections:* [Why might they hesitate to buy? e.g. migration risk, price perception]

---

## 4. Official Calls-to-Action (Mandatory Brand Anchors)
- **Primary Conversion CTA:** [e.g. "Book a 15-Minute Architecture Review", "Start Your 14-Day Free Trial"]
- **Official Social DM Anchor:** [e.g. "DM us 'AUDIT' to review your checkout pipeline", "Comment 'SCALE' for the guide"]
- **Primary Link / Landing Page:** [e.g. https://brand.com/demo]

---

## 5. Voice & Tone Rules (Universal Core)
- **Base Voice Archetype:** [Practitioner Authority / Bold Contrarian / Educational Specialist / Conversational Operator / High-Performance Growth / Elevated Premium]
- **Formality (1-10):** [e.g. 5 = Conversational & professional]
- **Writing Stance:** [e.g. Speaks from real engineering and growth experience. Uses "we" for company perspective, "you" for reader instructions.]
- **Humor Tolerance:** [none / dry_witty / meme_friendly / irreverent]
- **Mandatory Standards:**
  - Direct and clear; avoid corporate fluff or empty buzzwords.
  - Sourced facts and numbers must match verified entries in `claims_ledger.json`.
- **Negative Constraints (Strict Banned Words & Clichés):**
  - Never use: *"In today's fast-paced world"*, *"delve"*, *"game-changer"*, *"supercharge"*, *"unleash"*, *"elevate"*, *"seamless"*, *"unlock the power"*, *"revolutionize"*.

---

## 6. Competitive Landscape
- **Tier-1 Competitors:**
  1. [Competitor A - Primary alternative]
  2. [Competitor B - Legacy incumbent]
- **Our Positioning Advantage:** [How we win against them: faster, cheaper, more specialized, higher ROI]

---

## 7. Visual Identity & Brand Styling
| Element | Specification |
|---|---|
| Primary Accent Color | `[Hex or CSS color, e.g. #2563eb]` |
| Secondary Accent | `[Hex or CSS color, e.g. #0ea5e9]` |
| Background / Space | `[Light / Dark / Clean White]` |
| Typography Feel | `[Modern Sans-Serif / Clean Monospace / Editorial]` |

---

## 8. Author Profile(s)
- **Primary Author:**
  - *Name:* [Author / Founder Name]
  - *Role:* [Title, e.g. Founder & Lead Architect]
  - *Short Bio:* [2-sentence bio emphasizing hands-on expertise and credibility]
  - *Socials:* [LinkedIn URL, Twitter/X handle]

---

## 9. Modular Channel Overlays (`brands/<brand_slug>/channels/`)
Channel-specific execution rules are added progressively when specific campaigns run:
- `brands/<brand_slug>/channels/brand-social.md` (template: `brands/channels.template/brand-social.template.md`) — Social handles, hashtag limits, visual aesthetics, carousel components, emoji policy.
- `brands/<brand_slug>/channels/brand-blog.md` (template: `brands/channels.template/brand-blog.template.md`) — Word count targets, SEO heading style, schema rules, citation standards.
- `brands/<brand_slug>/channels/brand-ads.md` (template: `brands/channels.template/brand-ads.template.md`) — Ad compliance, prohibited words, approved offers, primary text formats.
- `brands/<brand_slug>/channels/brand-email.md` (template: `brands/channels.template/brand-email.template.md`) — Sender identity, newsletter tone, whitespace pacing, sequence playbooks.
