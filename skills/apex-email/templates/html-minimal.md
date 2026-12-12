# Template: Minimal Responsive HTML Email Skeleton

Use **only** when the user explicitly requests HTML code (most B2B cold outbound and founder letters perform better as plain text). Replace brand hex tokens strictly from `brands/<brand_slug>/brand.md` and `settings.json`, and use only authentic brand logos/packshots from `brands/<brand_slug>/assets/logo.png` or `~/Downloads/Apex User/reference/<brand_slug>/products/`.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{{subject_line}}</title>
</head>
<body style="margin:0;padding:0;background-color:#f6f7f9;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;color:#111827;">
  <!-- Hidden Preview Text -->
  <div style="display:none;max-height:0;overflow:hidden;opacity:0;">{{preview_text}}</div>
  <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="background-color:#f6f7f9;padding:24px 12px;">
    <tr>
      <td align="center">
        <table role="presentation" width="600" cellspacing="0" cellpadding="0" style="max-width:600px;width:100%;background-color:#ffffff;border-radius:8px;overflow:hidden;border:1px solid #e5e7eb;">
          <tr>
            <td style="padding:28px 32px 12px 32px;">
              <strong style="font-size:16px;color:{{brand_primary_hex}};">{{brand_name}}</strong>
            </td>
          </tr>
          <tr>
            <td style="padding:12px 32px 24px 32px;font-size:16px;line-height:1.6;color:#1f2937;">
              {{email_body_paragraphs}}
              <p style="margin:24px 0;">
                <a href="{{cta_url}}" style="display:inline-block;background-color:{{brand_primary_hex}};color:#ffffff;text-decoration:none;font-weight:600;padding:12px 22px;border-radius:6px;">
                  {{cta_label}}
                </a>
              </p>
              <p style="margin-top:20px;font-size:15px;color:#374151;">{{sign_off}}</p>
            </td>
          </tr>
          <tr>
            <td style="padding:18px 32px;background-color:#f9fafb;font-size:12px;line-height:1.5;color:#6b7280;border-top:1px solid #e5e7eb;">
              {{brand_name}} &middot; {{physical_mailing_address}}<br />
              <a href="{{unsubscribe_url}}" style="color:#6b7280;text-decoration:underline;">Unsubscribe</a> &middot;
              <a href="{{preferences_url}}" style="color:#6b7280;text-decoration:underline;">Manage preferences</a>
            </td>
          </tr>
        </table>
      </td>
    </tr>
  </table>
</body>
</html>
```
