# SOP: Automated Brand DNA Health Audit

This workflow audits any `brands/<brand_slug>/brand.md` file to evaluate its sharpness, specificity, and execution readiness. It flags vague positioning, missing anchors, banned clichés, and unverified claims.

---

## 1. The 7-Point Brand Audit Matrix

Every `brand.md` is audited against 7 criteria scored from 0 to 10:

```
┌────────────────────────────────────────────────────────────────────────┐
│                   7-POINT BRAND HEALTH MATRIX                          │
├────────────────────────────────────────────────────────────────────────┤
│  1. Specificity of ICP (0-10):                                         │
│     • Fail: "Anyone who wants to grow their business" (Generic)        │
│     • Pass: "E-Commerce Founders scaling from $50k to $500k/mo"        │
├────────────────────────────────────────────────────────────────────────┤
│  2. Value Proposition Clarity (0-10):                                  │
│     • Fail: "We deliver synergistic digital transformation" (Fluff)    │
│     • Pass: "We cut mobile checkout abandonment by fixing core speed"  │
├────────────────────────────────────────────────────────────────────────┤
│  3. Mandatory Conversion Anchors (0-10):                               │
│     • Check: Is there an explicit Primary CTA & Social DM Anchor?      │
│     • Pass: e.g. "DM us 'AUDIT' to review your site architecture"      │
├────────────────────────────────────────────────────────────────────────┤
│  4. Banned Cliché Detection (Pass/Fail):                               │
│     • Scans for: "fast-paced world", "supercharge", "delve",           │
│       "game-changer", "unleash", "elevate", "seamless".                │
├────────────────────────────────────────────────────────────────────────┤
│  5. Proof & Claims Ledger Alignment (0-10):                            │
│     • Checks if numbers cited in brand.md match claims_ledger.json.    │
├────────────────────────────────────────────────────────────────────────┤
│  6. Voice & Tone Distinctiveness (0-10):                               │
│     • Checks if sentence pacing, stance, and rhythm are specified.     │
├────────────────────────────────────────────────────────────────────────┤
│  7. Memory Hygiene:                                                    │
│     • Checks if active rules in memory/feedback_log.jsonl are          │
│       conflicting with brand.md instructions.                          │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Running the Audit via CLI or In-Chat

### CLI Execution:
```powershell
python scripts/manage_brand.py --audit <brand_slug>
```

### In-Chat Trigger:
User: *"Audit our brand file"* or *"Is our brand.md ready for production?"*

---

## 3. The Audit Output Report

The AI generates a clear score card with actionable recommendations:

```markdown
### 🛡️ Brand DNA Health Audit: [brand_slug]

**Overall Score: 92 / 100 [PRODUCTION READY]**

| Check | Status | Notes |
|---|---|---|
| **ICP Specificity** | ✅ PASSED (9/10) | Clear targets: Non-technical founders & E-com operators. |
| **Value Proposition** | ✅ PASSED (10/10) | Sharp before/after transformation defined. |
| **Mandatory CTA Anchor** | ✅ PASSED (10/10) | Official DM Anchor set to "DM us for product inquiries". |
| **Banned Clichés** | ✅ ZERO VIOLATIONS | Zero banned buzzwords detected. |
| **Claims Verification** | ⚠️ NOTICE (7/10) | 6 verified claims in ledger; 2 stats in text lack ledger links. |
| **Voice Sharpness** | ✅ PASSED (9/10) | Practitioner Authority stance with explicit cadence rules. |
| **Memory Sync** | ✅ CLEAN | 4 learned rules in feedback_log.jsonl aligned with brand core. |

#### Actionable Recommendations:
1. Stage the 2 unlinked statistics into `claims_ledger.json` using `python scripts/ingest_reference.py --sync-claims`.
```
