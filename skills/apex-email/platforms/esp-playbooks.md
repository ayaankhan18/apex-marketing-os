# ESP & Cold Outbound Platform Playbooks (`apex-email`)

Adapt merge tags, flow triggers, and layout style to the brand's actual ESP recorded in `brands/<brand_slug>/channels/brand-email.md`.

## 1. Klaviyo (D2C & E-Commerce Lifecycle)
- **Personalization Tokens:** `{{ first_name|default:'there' }}`, dynamic checkout URL `{{ event.extra.checkout_url }}`.
- **Best Practices:** Split flows by *First-Time vs. Repeat Buyer* and *Cart Value Tier*; enable Smart Sending (`16h`) on nurture flows (disable on Checkout Recovery Email 1); pair clean minimal HTML blocks with authentic SKU packshots.
- **Key Metric:** Placed Order Rate & Revenue Per Recipient (RPR).

## 2. HubSpot / ActiveCampaign (B2B SaaS & Pipeline Nurture)
- **Personalization Tokens:** `{{ contact.firstname }}` (HubSpot) / `%FIRSTNAME%` (ActiveCampaign).
- **Best Practices:** Plain-text founder/AE-style emails outperform heavy corporate templates for B2B reply and demo rates; set automatic goal exit (*Lifecycle Stage = Opportunity* or *Meeting Booked*); attach UTM parameters cleanly.
- **Key Metric:** Reply Rate, Demo Booked Rate, Pipeline Influenced.

## 3. Beehiiv / Kit (Creator & Editorial Newsletters)
- **Personalization Tokens:** `{{ first_name }}` / `{{ subscriber.first_name }}`.
- **Best Practices:** Optimize for clean mobile reading (`350–750` words), single-column layout, 1 main story + 1 clear CTA, and explicit reply prompts in Welcome Email 1 to train Gmail Primary tab placement.
- **Key Metric:** Unique Click Rate, Reply Rate, 30-Day Active Retention.

## 4. Instantly / Smartlead / Gmail (B2B Cold Outbound)
- **Personalization Tokens:** `{{firstName}}`, `{{companyName}}`, `{{customObservation}}`.
- **Best Practices:** Strict plain-text only, disable open-tracking pixels where possible, warm secondary domains (`2–3` weeks minimum before scaling), cap at `30–50` sends/inbox/day, include an authentic opt-out line, and stop sequence immediately on reply.
- **Key Metric:** Positive Reply Rate (`>= 2%` target), Bounce Rate (`< 2%`), Spam Rate (`< 0.1%`).
