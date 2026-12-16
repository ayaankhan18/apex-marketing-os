# SOP: 3-Source Live Browser Extraction & First-Time Reference Harvester (`extract-from-source.md`)

This workflow runs whenever a user provides a website link, social media link/handle, pitch deck, or brand document during onboarding (or when refreshing brand references). It extracts the complete operational brand truth, cross-navigates across channels live in front of the user, and harvests top-performing reference exemplars so setup only happens once.

---

## Contents
- [1. The 3-Source Bidirectional Triangulation Protocol (`Website <-> Social <-> Docs`)](#1-the-3-source-bidirectional-triangulation-protocol-website-social-docs)
  - [Path A: User Provides Only a Website URL (e.g. `https://brand.com`)](#path-a-user-provides-only-a-website-url-eg-httpsbrandcom)
  - [Path B: User Provides Only a Social Media Link or Handle (e.g. `instagram.com/brand` or LinkedIn page)](#path-b-user-provides-only-a-social-media-link-or-handle-eg-instagramcombrand-or-linkedin-page)
  - [Path C: User Provides Documents / PDFs / Dropzone Files](#path-c-user-provides-documents-pdfs-dropzone-files)
- [2. Live Reference Harvesting (`Do It Once, Save Forever`)](#2-live-reference-harvesting-do-it-once-save-forever)
  - [A. Social Media Winner Harvest $\rightarrow$ `~/Downloads/Apex User/reference/<brand_slug>/social/top-social-winners.md`](#a-social-media-winner-harvest-rightarrow-downloadsapex-userreferencesocialtop-social-winnersmd)
  - [B. Blog & Search-Demand Winner Harvest $\rightarrow$ `~/Downloads/Apex User/reference/<brand_slug>/blogs/top-blog-winners.md`](#b-blog-search-demand-winner-harvest-rightarrow-downloadsapex-userreferenceblogstop-blog-winnersmd)
  - [C. Pre-Launch / Empty-Feed Fallback (Competitor Benchmark Harvest)](#c-pre-launch-empty-feed-fallback-competitor-benchmark-harvest)
- [3. Noise-Filtering & Claims Substantiation](#3-noise-filtering-claims-substantiation)
  - [What to Extract into `brand.md` & `claims_ledger.json`:](#what-to-extract-into-brandmd-claimsledgerjson)
- [4. Human Review & One-Time Commit](#4-human-review-one-time-commit)

## 1. The 3-Source Bidirectional Triangulation Protocol (`Website <-> Social <-> Docs`)

> [!IMPORTANT]
> **Never Stop at a Single Surface.**
> When a user gives you one link or file, use it as an entry point to discover their entire digital footprint via the live visual browser (`invoke_subagent(TypeName="browser", Model="flash")`).

### Path A: User Provides Only a Website URL (e.g. `https://brand.com`)
1. **Launch Live Browser on Website:**
   - Call `invoke_subagent(TypeName="browser", Model="flash", Role="Live Brand & Cross-Channel Inspector", Prompt=...)`.
   - Extract: Core product/service offerings, pricing tiers, hero value proposition, primary CTA buttons, CSS hex color palette, typography feel, official Brand Logo URL (header `<img>` / SVG / Apple-Touch-Icon / JSON-LD `logo`), and verifiable proof metrics ($X%, $Y, customer counts).
   - **Auto-Save Official Brand Logo & Visual Contrast Check:** Run `python scripts/manage_brand.py --brand <brand_slug> --update-logo "<LOGO_URL>"` to download the authentic logo directly into `brands/<brand_slug>/assets/logo.png` and `~/Downloads/Apex User/reference/<brand_slug>/brand/logo.png` so every photo, Canva/Photoshop creative, and HTML carousel displays the real brand logo. Immediately inspect `brands/<brand_slug>/assets/logo.png` visually (via `read_file`) to confirm actual logo colors and ink polarity (light vs. dark) so header/banner backgrounds maintain crisp contrast on Try #1 instead of guessing from website CSS alone.
   - **Auto-Harvest Top 3–5 Hero Product Packshots (`~/Downloads/Apex User/reference/<brand_slug>/products/`):** For the brand's best-selling or core products discovered on the site, run:
     `python scripts/manage_brand.py --brand <brand_slug> --add-product "<Product Name>" --price "<Price>" --image "<Packshot_URL>" --features "<Key Features>" --url "<Product_URL>"`
     This saves authentic product packshots and `products.json` inside `~/Downloads/Apex User/reference/<brand_slug>/products/` (strictly isolated per brand so `apex-marketing-os` stays lightweight and zero cross-brand SKU leakage can occur).
2. **Auto-Discover & Navigate to Social Media Links:**
   - Locate social media links in the website header, footer, or contact page (Instagram, LinkedIn, X/Twitter, YouTube, TikTok).
   - Navigate directly to those social profiles in the live browser to inspect their bio, visual grid aesthetic, posting cadence, and highest-engagement posts.
3. **Auto-Discover & Navigate to `/blog` or `/resources`:**
   - If the website has a blog, articles, or case studies section, navigate into it to inspect their top articles, heading depth, and editorial voice.

### Path B: User Provides Only a Social Media Link or Handle (e.g. `instagram.com/brand` or LinkedIn page)
1. **Launch Live Browser on Social Profile:**
   - Inspect bio positioning, follower/content focus, visual grid style, highlight reels, and top-performing posts.
2. **Follow Bio Link to Official Website:**
   - Click or extract the website/Linktree URL from the social profile bio and navigate to the official website in the live browser.
   - Extract full product catalog, pricing, core transformation, and proof claims from the website.

### Path C: User Provides Documents / PDFs / Dropzone Files
1. **Ingest Document:**
   - Run `python scripts/ingest_reference.py --file "<PATH>" --channel brand --sync-claims` (or `python scripts/ingest_dump.py` if dropped in `~/Downloads/Apex User/reference/`).
2. **Cross-Navigate Embedded URLs:**
   - Extract any website URLs or social handles mentioned inside the document and launch the live `browser` subagent to verify live storefront details and harvest visual/social references.

---

## 2. Live Reference Harvesting (`Do It Once, Save Forever`)

While the live `browser` subagent is inspecting the brand's social profiles and website/blog (either during initial brand onboarding or the first time `apex-social` / `apex-blog` runs), harvest and persist their real-world reference exemplars:

### A. Social Media Winner Harvest $\rightarrow$ `~/Downloads/Apex User/reference/<brand_slug>/social/top-social-winners.md`
1. **Tell the User Upfront:**
   - *"I am inspecting your live social media profiles to capture how you post and save your highest-engagement posts as permanent references in `~/Downloads/Apex User/reference/<brand_slug>/social/`."*
2. **What to Harvest via Live Browser:**
   - Identify the **top 3–5 most liked, most commented, or visually strongest posts/carousels/reels**.
   - Record for each winning post:
     - **Format & Platform:** (e.g., 7-slide Instagram Carousel, 45s Reel, LinkedIn Teardown Post)
     - **Engagement Signal:** Likes, comments, saves/shares, or pinned status
     - **Opening Hook & Copy Structure:** Verbatim first 2 lines, sentence pacing, emoji usage, and line-break rhythm
     - **Visual Art Direction:** Color palette (hex/tone), typography placement, product packshot framing, split-card or badge layout
     - **CTA & Hashtag Mechanic:** Exact CTA phrasing, DM keyword anchor, and hashtag count/style
3. **Auto-Populate `brands/<brand_slug>/channels/brand-social.md`:**
   - Replace all `[placeholders]` in `brands/<brand_slug>/channels/brand-social.md` with the observed social handles, visual aesthetic tokens, emoji policy, hashtag rules, and winning hook patterns.

### B. Blog & Search-Demand Winner Harvest $\rightarrow$ `~/Downloads/Apex User/reference/<brand_slug>/blogs/top-blog-winners.md`
1. **Tell the User Upfront:**
   - *"I am checking your live website blog and search demand to capture your strongest articles and configure `brands/<brand_slug>/channels/brand-blog.md` as a permanent reference."*
2. **What to Harvest via Live Browser + `search_web`:**
   - Inspect the brand's `/blog` (and Google search visibility / Google Trends / analytics if open in the browser) to identify their **top 3–5 most comprehensive, highest-ranking, or flagship articles** plus high-demand search queries in their niche.
   - Record for each winning article:
     - **Title, URL & Target Keyword / Search Intent**
     - **Structural Anatomy:** Word count depth, H2/H3 hierarchy, comparison tables, FAQ blocks, callout boxes
     - **Editorial Voice & Technical Depth:** How proof points, citations, and product tie-ins are woven into the narrative
3. **Auto-Populate `brands/<brand_slug>/channels/brand-blog.md`:**
   - Replace all `[placeholders]` in `brands/<brand_slug>/channels/brand-blog.md` with observed word-count standards, SEO heading style, citation rules, and internal linking patterns.

### C. Pre-Launch / Empty-Feed Fallback (Competitor Benchmark Harvest)
- If the brand is **brand-new** (no website blog yet, or 0 posts on their social profile):
  - Inform the user: *"Since `<Brand Name>` doesn't have live social posts / blog articles published yet, I'll harvest the top 3–5 highest-performing posts/articles from your #1 category benchmark (`<Competitor Name>`) into `reference/<brand_slug>/` so we have an elite reference standard from Day 1."*

---

## 3. Noise-Filtering & Claims Substantiation

### What to Extract into `brand.md` & `claims_ledger.json`:
1. **Core Business & Offering:** Tangible products/services sold, SKU architecture, and price bands.
2. **Real Customer Problems & ICP:** Who buys this and what exact friction or pain it solves.
3. **Primary Conversion Action:** Official CTA button, landing page URL, and social DM anchor.
4. **Verified Evidence & Proof Points:** Stage every verifiable metric ($X revenue, Y% lift, Z customers, clinical/lab percentages) into `brands/<brand_slug>/claims_ledger.json`.
5. **Visual & Voice Identity:** Primary/secondary hex colors, typography feel, and match to the 6 CMO Voice Archetypes.

---

## 4. Human Review & One-Time Commit

Present the synthesized brand DNA and harvested reference summary directly in chat:

```markdown
### 🔍 Extracted Brand Identity & Reference Library: [Brand Name]

* **Sources Inspected Live:** [Website URL] + [Discovered Social Profiles / Blog / Docs]
* **Core Offering & Price Band:** [1-sentence summary]
* **Target ICP & Core Pain:** [Specific buyer profile + primary pain point]
* **Observed Voice Archetype:** [Selected Archetype]
* **Primary Conversion CTA:** [Official CTA & Social Anchor]
* **Verified Claims Staged:** [N] proof points saved to `claims_ledger.json`
* **Harvested References Saved:**
  - Social Winners: `~/Downloads/Apex User/reference/<brand_slug>/social/top-social-winners.md` (`brands/<brand_slug>/channels/brand-social.md` populated)
  - Blog Winners: `~/Downloads/Apex User/reference/<brand_slug>/blogs/top-blog-winners.md` (`brands/<brand_slug>/channels/brand-blog.md` populated)

Does this accurately capture your brand, or would you like any adjustments before I lock it in as your active brand?
```

Once confirmed (or immediately if the user requested 1-click setup), run:
```powershell
python scripts/manage_brand.py --create <brand_slug> "<Brand Name>"
# Write populated brand.md, strategy.md, claims_ledger.json, channels/brand-social.md, channels/brand-blog.md
# Write harvested reference files in ~/Downloads/Apex User/reference/<brand_slug>/
python scripts/manage_brand.py --switch <brand_slug>
python scripts/bridge_user_workspace.py sync
```
