# SOP: Frictionless Brand Onboarding & First-Time Reference Setup (`onboarding-flow.md`)

This workflow is the mandatory first procedure whenever `brands/.active_brand.json` is `null` or when a user asks to onboard a new client/brand into Apex Marketing OS.

---

## Contents
- [Phase 0: Step 0 Asset & Reference Inquiry (The Zero-Friction Off-Ramp)](#phase-0-step-0-asset-reference-inquiry-the-zero-friction-off-ramp)
  - [Branch Logic:](#branch-logic)
- [Phase 1: Minimum Viable Intake (Core 3 Anchors + Reference Benchmark)](#phase-1-minimum-viable-intake-core-3-anchors-reference-benchmark)
- [Phase 2: Tone & Voice Calibration (Preset or Mimicry)](#phase-2-tone-voice-calibration-preset-or-mimicry)
- [Phase 3: Automated Synthesis & Reference Library Compilation](#phase-3-automated-synthesis-reference-library-compilation)
- [Phase 4: Human Confirmation & Workspace Activation](#phase-4-human-confirmation-workspace-activation)

## Phase 0: Step 0 Asset & Reference Inquiry (The Zero-Friction Off-Ramp)

When no active brand exists (or when the user asks to set up a new brand), open with this welcoming upfront prompt:

```markdown
"Before we create any content, let's set up your Brand DNA (`brand.md`) and Reference Library so everything we produce matches your exact standard—and we only have to do this setup once.

Do you have any of the following to share?
• **Website URL** (I'll inspect it live and automatically navigate to your linked social media & blog)
• **Social Media Link / Handle** (I'll inspect your top-performing posts live and follow your bio link to your website)
• **Brand Brief / Pitch Deck / Reference Docs** (Drop them in chat or in `~/Downloads/Apex User/reference/`)

If you don't have links or files yet, no problem—we can build your brand from scratch with 3 quick questions and pull benchmark references from your top category competitor!"
```

### Branch Logic:
- **If User shares ANY Website URL, Social Link, or Document:**
  - Route immediately to `workflows/extract-from-source.md`.
  - Execute the **3-Source Bidirectional Live Browser Triangulation (`Website <-> Social <-> Docs`)** and **First-Time Reference Harvest (`top-social-winners.md` & `top-blog-winners.md`)**.
  - Skip Phase 1 unless a critical anchor (like a custom DM CTA) is missing.
- **If User has no links/docs (Pre-Launch / Scratch Setup):**
  - Proceed directly to Phase 1.

---

## Phase 1: Minimum Viable Intake (Core 3 Anchors + Reference Benchmark)

If starting from scratch with no live website or social profile yet, ask at most 3 focused questions:

```markdown
Great, let's nail down your core identity with 3 quick points:

1. **Company & Offering:** What is the brand name and the main product or service you sell (plus any website or social handle if live)?
2. **Ideal Customer (ICP) & Pain:** Who is the specific buyer you want to reach, and what is the #1 problem you solve for them?
3. **Primary Call to Action & Aspirational Reference:** What is the main action you want people to take (e.g. DM us 'AUDIT', book a call, shop now), and is there 1 competitor or brand whose social media / blog style you admire so I can harvest their top posts as your initial reference benchmark?
```

> [!NOTE]
> Let the user answer freely in bullet points, fragments, or a single sentence. Never demand rigid formatting. If they name an admired competitor/reference brand, launch the live `browser` subagent via `workflows/extract-from-source.md` to harvest that brand's top-performing social and blog structures into `~/Downloads/Apex User/reference/<brand_slug>/`.

---

## Phase 2: Tone & Voice Calibration (Preset or Mimicry)

If voice was not already inferred from their live website/social posts in `extract-from-source.md`, present the 6 calibrated archetypes:

```markdown
Which voice style best fits your brand? (Pick a number, or paste 2–3 past posts/emails to mimic your exact writing cadence):

[1] Practitioner Authority: Direct, engineering/growth-grounded, zero fluff (e.g. Stripe, Linear, Vercel)
[2] Bold Contrarian: Challenges legacy industry dogma, high-hook polarity, data-backed takes (e.g. Basecamp/DHH)
[3] Educational Specialist: Masterclass breakdowns, patient analogies, visual framework teardowns (e.g. Reforge, Lenny)
[4] Conversational Operator: Transparent founder, building in public, casual peer-to-peer tone (e.g. indie founders)
[5] High-Performance Growth: High-urgency, benefit-centric, objection crushing, transformation-first ($100M Offers style)
[6] Elevated Premium: Understated confidence, quiet luxury, sophisticated restraint (e.g. Apple, Aesop)
[7] Voice Mimicry: Paste 2–3 real posts or emails below, and I'll extract your exact rhythm and cadence.
```

- If user picks `[1]–[6]`: Load the corresponding archetype from `templates/archetypes/<name>.md`.
- If user chooses `[7]` or pastes writing samples: Route to `workflows/voice-mimicry.md`.

---

## Phase 3: Automated Synthesis & Reference Library Compilation

Compile the complete brand container using `templates/brand-template.md`:
1. **Master Brand DNA (`brands/<brand_slug>/brand.md`):** Company Snapshot, Transformation, ICP Matrix, Official CTA Anchors, Voice Rules, Competitive Landscape, Visual Hex Tokens.
2. **Strategic Foundation (`brands/<brand_slug>/strategy.md`):** Core positioning moat and content pillars.
3. **Claims Ledger (`brands/<brand_slug>/claims_ledger.json`):** Verified quantitative proof metrics extracted from their site/docs.
4. **Channel Overlays (`brands/<brand_slug>/channels/brand-social.md` & `brand-blog.md`):** Populated with real handles, hashtag rules, visual tokens, word-count targets, and formatting norms (no unfilled `[placeholders]`).
5. **Reference Winner Dossiers (`~/Downloads/Apex User/reference/<brand_slug>/`):**
   - `~/Downloads/Apex User/reference/<brand_slug>/social/top-social-winners.md` (harvested from their live social feed or benchmark reference)
   - `~/Downloads/Apex User/reference/<brand_slug>/blogs/top-blog-winners.md` (harvested from their live `/blog` + search demand or benchmark reference)

---

## Phase 4: Human Confirmation & Workspace Activation

Present a crisp executive summary of the compiled brand DNA and harvested references, then provision and activate the brand container:

```powershell
# 1. Create Brand Container
python scripts/manage_brand.py --create <brand_slug> "<Brand Name>"

# 2. Populate brand.md, strategy.md, claims_ledger.json, channels/brand-social.md, channels/brand-blog.md
# 3. Save harvested references in ~/Downloads/Apex User/reference/<brand_slug>/social/ and blogs/

# 4. Activate Brand & Verify Readiness
python scripts/manage_brand.py --switch <brand_slug>
python scripts/manage_brand.py --status
python scripts/bridge_user_workspace.py sync
```

Once activated, every downstream skill (`apex-social`, `apex-blog`, `apex-strategy`, `apex-research`, `apex-simulation`) will automatically bind to `<brand_slug>` and its harvested references without ever asking setup questions again!
