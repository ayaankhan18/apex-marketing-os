# Apex Brand — User Guide & Operator Manual

Welcome to **Apex Brand Architecture** (`apex-brand`) — the brand onboarding, voice mimicry, and identity governance engine for Apex Marketing OS.

---

## 1. What Apex Brand Delivers
1. **Zero-Friction Brand Intake**: Onboard any company in under 60 seconds using the Anti-Interrogation Protocol (URL extraction, 3 Core Anchors, or 6 CMO voice presets).
2. **One-Shot Voice Mimicry**: Paste 2–3 past posts or emails to extract your exact sentence cadence, whitespace density, and vocabulary patterns.
3. **The 4-File Sovereign Brand Container**: Automatically provisions `brand.md`, `claims_ledger.json`, `settings.json`, and `strategy.md`.
4. **Automated Diagnostic Health Auditing**: Run `manage_brand.py --audit` to evaluate ICP clarity, CTA specificity, proof points, and eliminate 17 banned corporate buzzwords.
5. **Team Collaboration**: Export and import complete brand packages via `~/Downloads/Apex User/shared-brands/`.

---

## 2. Quick-Start Commands & Natural Language Triggers

### Natural Language
You do not need to memorize commands. You can simply say:
* *"I want to create a new brand for my agency."*
* *"Here is my website URL: https://acme.com — build my brand identity."*
* *"Audit the health of my active brand."*
* *"Here are 3 LinkedIn posts I wrote — mimic my exact voice."*
* *"Export my brand package so I can share it with my team."*

### CLI / Slash Commands
```bash
# Onboard a brand via Anti-Interrogation Protocol
/brand:new

# Audit brand container health (Scores 0–100)
python scripts/manage_brand.py --audit [brand_slug]

# Mimic voice from past writing
/brand:mimic

# Switch globally active brand
python scripts/manage_brand.py --switch <brand_slug>

# Export portable brand package for colleagues
python scripts/manage_brand.py --export <brand_slug>

# Import brand package received from a teammate
python scripts/manage_brand.py --import <brand_slug_or_path>
```
