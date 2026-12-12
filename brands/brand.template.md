# Brand Specification Template — Global Core Source of Truth

This is the single global source of truth for the company. When starting with a new brand or client, copy this template to `brands/<brand_slug>/brand.md` or attach it directly in chat.

To keep context lean and prevent rule collision, channel-specific execution rules live in `brands/<brand_slug>/channels/` (using templates from `brands/channels.template/`).

---

## 1. Company Snapshot
- **Brand Name:** [e.g. Acme Tech]
- **Website:** [e.g. https://acmetech.io]
- **Industry / Category:** [e.g. B2B SaaS, E-Commerce, D2C, Agency]
- **Core Offerings / Services:**
  1. [Offering 1]
  2. [Offering 2]
  3. [Offering 3]

---

## 2. Positioning & Transformation
- **Core Transformation:** [What tangible result do you deliver for clients? Before vs After state]
- **Primary Differentiator:** [Why do customers pick you over alternatives?]
- **Value Proposition:** [One-sentence clear, high-impact proposition]

---

## 3. Target Audience & ICPs
- **Primary ICP Segment:**
  - *Role / Title:* [e.g. E-Commerce Founder / Head of Growth / Enterprise CTO]
  - *Company Profile:* [e.g. 10-50 employees, $1M-$10M ARR]
  - *Core Pain Point:* [What keeps them awake at night? Specific friction]
  - *Primary Desire:* [What measurable outcome are they seeking?]
  - *Key Objections:* [Why might they hesitate to buy?]

---

## 4. Official Calls-to-Action (Mandatory Brand Anchor)
- **Primary Conversion CTA:** [e.g. "Book a 15-Minute Architecture Review", "Start Your 14-Day Free Trial"]
- **Official Social DM Anchor:** [e.g. "DM us 'AUDIT' to review your checkout pipeline", "Comment 'SCALE' for the guide"]
- **Primary Link / Landing Page:** [e.g. https://acmetech.io/demo]

---

## 5. Voice & Tone Rules (Universal Core)
- **Base Voice Archetype:** [e.g. Direct Practitioner Authority, Educational Teardown, Contrarian Architect]
- **Formality (1-10):** [e.g. 5 = Conversational & professional]
- **Writing Stance:** [e.g. Speaks from real engineering and growth experience. Uses "we" for company perspective, "you" for reader instructions.]
- **Humor Tolerance:** [none / dry_witty / meme_friendly / irreverent]
- **Mandatory Standards:**
  - Direct and clear; avoid corporate fluff or empty buzzwords.
  - Sourced facts and numbers must match verified entries in `claims_ledger.json`.
- **Negative Constraints (Strict Banned Words & Clichés):**
  - Never use: *"In today's fast-paced world"*, *"delve"*, *"game-changer"*, *"supercharge"*, *"unleash"*, *"elevate"*, *"seamless"*, *"unlock the power"*.

---

## 6. Competitive Landscape
- **Tier-1 Competitors:**
  1. [Competitor A - Primary alternative]
  2. [Competitor B - Legacy incumbent]
- **Our Positioning Advantage:** [How we win against them: faster, cheaper, more specialized, higher ROI]

---

## 7. Visual Identity, Logo & Brand Styling
| Element | Specification |
|---|---|
| Brand Logo File | `brands/<brand_slug>/assets/logo.png` (Mirrored in `~/Downloads/Apex User/reference/<brand_slug>/brand/logo.png`) |
| Brand Logo Source URL | `[Official Logo URL extracted from website header / JSON-LD]` |
| Primary Accent Color | `[Hex or CSS color, e.g. #2563eb]` |
| Secondary Accent | `[Hex or CSS color, e.g. #0ea5e9]` |
| Background / Space | `[Light / Dark / Clean White, e.g. #F8FAFC]` |
| Typography Feel | `[Modern Sans-Serif / Clean Monospace / Editorial]` |
| Brand Footer Tagline | `[Short 2-4 word footer tag for carousels & decks, e.g. Borderless Beauty]` |

---

## 8. Author Profile(s)
- **Primary Author:**
  - *Name:* [Author / Founder Name]
  - *Role:* [Title, e.g. Founder & Lead Architect]
  - *Short Bio:* [2-sentence bio emphasizing hands-on expertise and credibility]
  - *Socials:* [LinkedIn URL, Twitter/X handle]

---

## 9. Modular Channel Overlays (`brands/<brand_slug>/channels/`)
To configure channel-specific rules, populate the matching file from `brands/channels.template/`:
- `brands/<brand_slug>/channels/brand-social.md` (scaffolded from [brand-social.template.md](channels.template/brand-social.template.md)) — Social handles, hashtag limits, visual aesthetics, carousel components, emoji policy.
- `brands/<brand_slug>/channels/brand-blog.md` (scaffolded from [brand-blog.template.md](channels.template/brand-blog.template.md)) — Word count targets, SEO heading style, schema rules, citation standards.
- `brands/<brand_slug>/channels/brand-ads.md` (scaffolded from [brand-ads.template.md](channels.template/brand-ads.template.md)) — Ad compliance, prohibited words, approved offers, primary text formats.
- `brands/<brand_slug>/channels/brand-email.md` (scaffolded from [brand-email.template.md](channels.template/brand-email.template.md)) — Sender identity, newsletter tone, whitespace pacing, sequence playbooks.
