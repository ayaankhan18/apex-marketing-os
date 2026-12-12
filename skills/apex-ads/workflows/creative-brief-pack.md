# Workflow: Static & Motion Ad Creative Brief Pack

Step-by-step SOP for performance static ad banners, split-comparison cards, Us-vs-Them matrices, and packshot creatives that preserve **100% authentic physical product packaging**.

## Step 1: Stage Authentic Brand Assets First (Mandatory)

1. Locate official logo at `brands/<brand_slug>/assets/logo.png` and hex/font tokens in `brands/<brand_slug>/brand.md` and `brands/<brand_slug>/settings.json`.
2. Locate authentic product packshots from `~/Downloads/Apex User/reference/<brand_slug>/products/products.json`.
3. **Hard Prohibition:** Never prompt pure text-to-image generators to invent or hallucinate branded product bottles, boxes, or typography.

## Step 2: Select Proven Performance Static Formats

Pick 2–3 distinct visual structures (matched to `../frameworks/hook-and-angle-matrix.md`):
- **Us vs. Legacy Comparison Card:** Side-by-side feature/mechanism truth table (no misleading competitor trademarks).
- **Annotated Product Anatomy:** Authentic SKU packshot centered with 3–4 crisp callout arrows pointing to key differentiators.
- **Verbatim Review / Press Proof Card:** Real customer quote (from `apex-research`) + 5-star visual anchor + authentic product packshot.
- **Problem / Solution Split-Screen:** Visual contrast of the old painful workflow vs. clean product mechanism.

## Step 3: Execute via Connected Design MCP (One Engine Only)

Check `../tools/mcp-requirements.md` and execute the highest connected tier:
1. **Tier 1 (`canva` MCP):** Upload real SKU PNG and assemble `4:5` (`1080x1350`) and `9:16` (`1080x1920`) ad layouts with brand kit typography.
2. **Tier 2 (`photoshop` MCP):** Generate subject-free studio/lifestyle scene if needed, then composite the real SKU packshot (`photoshop_place_image` / `photoshop_replace_smart_object_contents`) with realistic shadows and color grade.
3. **Tier 3 (Designer-Ready Brief Fallback):** Output exact canvas dimensions, safe zones (`../platforms/social-ads-specs.md`), headline text overlay (`<= 6` words), subhead, CTA pill, hex codes, and packshot file path.

## Step 4: Simulation & Persistence

1. Run `../compliance/ad-policy-checklist.md` and `apex-simulation` (`skeptical-buyer` 3-Second Thumb-Stop + `media-buyer`).
2. Save briefs/asset links to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/ads/<campaign-slug>-creative-briefs.md`.
