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

## 5. Listmonk (Self-Hosted Newsletters & Transactional Campaigns)
- **Personalization & Template Tokens (Go `html/template`):** `{{ .Subscriber.FirstName }}`, `{{ .Subscriber.Email }}`, `{{ .Subscriber.Attribs.company }}`, `{{ TrackView }}`, `{{ UnsubscribeURL }}`.
- **Base-Template Containment Rule:** When authoring a Listmonk **base layout** template, it **must** include `{{ template "content" . }}` exactly where campaign body HTML injects (missing this causes empty sends or template validation errors). Campaign bodies inherit the base template and must not duplicate `<html>` / `<body>` wrappers.
- **Best Practices:** Keep inline CSS lightweight, include `{{ TrackView }}` before `</body>`, use explicit `{{ UnsubscribeURL }}` in the footer, and verify Go template expressions (`default` / `if .Subscriber.FirstName`) never render literal `<no value>`.
- **Key Metric:** Delivery Rate, Unique Click Rate, Unsubscribe / Bounce Rate.

## 6. EmailBuilder.js (Block-Based JSON Email Schema)
- **Document Root Structure:** JSON document keyed by block IDs starting at `"root"` (`type: "EmailLayout"`), with `data: { backdropColor, canvasColor, textColor, fontFamily, childrenIds: [...] }`.
- **Core Block Types:** `Heading`, `Text`, `Button`, `Image`, `Divider`, `Spacer`, `Html`, `Avatar`, and `ColumnsContainer`.
- **3-Slot `ColumnsContainer` JSON Schema Contract:** Multi-column rows use `type: "ColumnsContainer"` with explicit `columnsCount: 3`, `fixedWidths: [width1, width2, width3]`, and a 3-element `columns` array where **each slot holds `childrenIds`** referencing child block keys defined at the document root:
  ```json
  {
    "type": "ColumnsContainer",
    "data": {
      "style": { "padding": { "top": 16, "bottom": 16, "left": 24, "right": 24 } },
      "props": {
        "columnsCount": 3,
        "columnsGap": 16,
        "contentAlignment": "top",
        "fixedWidths": [180, 180, 180],
        "columns": [
          { "childrenIds": ["block-col-1"] },
          { "childrenIds": ["block-col-2"] },
          { "childrenIds": ["block-col-3"] }
        ]
      }
    }
  }
  ```
- **Best Practices:** Ensure every ID listed in `childrenIds` (both in `root.data.childrenIds` and inside each `columns[i].childrenIds`) resolves to a valid top-level block object in the JSON map with zero dangling or circular references.
