# Workflow: Visual Creation

Process for getting a visual for a post — a graphic, carousel design, reel cover, or illustration.

## Steps

1. **Check client references in `~/Downloads/Apex User/reference/`** (or creator training exemplars in `.agents/training-references/social/`) for existing style examples to match — real examples beat the written description in `brand.md` Section 5.
1a. **Brand Logo & Product Reference Image Anchoring (Rule 18 Mandate):**
    - **Brand Logo Placement:** Always check `brands/<brand_slug>/assets/logo.png` (or `~/Downloads/Apex User/reference/<brand_slug>/brand/logo.png`). If missing, extract the official logo from the brand's website via `python scripts/manage_brand.py --update-logo "<LOGO_URL>"`. Embed or composite the authentic brand logo on carousel headers, cover slides, and branded graphics (`compile_carousel_html.py` embeds `brands/<brand_slug>/assets/logo.png` automatically in every slide header).
    - **Physical SKU Gate:** If this post features a physical product (bottle, jar, pack, device), **STRICTLY PROHIBIT pure text-to-image hallucination**. Never ask an AI generator to invent the brand's packaging.
    - **Locate or Autonomously Extract Real Asset:**
      * Check local storage: `~/Downloads/Apex User/reference/`, `brands/<brand_slug>/assets/`, or `assets/`.
      * *Autonomous Web Extraction (When Researching Products):* If creating content for a product discovered during brand research (e.g. best-selling SKU) and no authentic photo exists locally:
        1. Search or retrieve the authentic product packshot from the official brand store or CDN.
        2. Download using `python scripts/download_assets.py --url <packshot_url> --output assets/<product_slug>_packshot.png`.
        3. Register as `AST-001` (Authentic SKU Reference).
    - **Compositing Flow:** Use `canva` (via `upload-asset-from-url` or upload) or `photoshop` (via `photoshop_place_image`) to place the authentic product packshot onto the canvas. If generating an AI background, prompt *only* for the empty contextual scene/pedestal, and composite the physical SKU on top.
1b. **If this is a video/Reel/Short opening frame or a carousel cover slide**, choose a pattern-interrupt from `ideation/visual-hooks.md` to pair with the text hook/angle already chosen — don't default to a plain title-card open.
1c. **Consider whether a conceptual visual metaphor fits** (`ideation/visual-metaphors.md`) — this matters most for abstract topics that don't have an obvious literal subject (e.g. "hidden costs," "trade-offs," "process transparency"). If this request already came out of `workflows/creative-ideation.md`, the metaphor was likely already chosen there — don't re-pick one, just carry it forward into step 2. For a routine request that skipped ideation entirely, this is the only point where that conceptual layer gets considered — don't skip straight to execution-level reasoning for a topic that would benefit from one.
2. **Cross-Skill Prompt Engineering & Strategic Consultation (Rule 19 Mandate):**
    - **Consult `apex-prompts` for Execution Formats:** Never write ad-hoc generic prompts. The agent MUST consult `skills/apex-prompts/`:
      * For image generation / backgrounds: apply `skills/apex-prompts/techniques/image-prompting.md` and `guardrails/anti-hallucination.md` (lighting, textures, empty pedestals, negative constraints).
      * For Antigravity browser subagent execution: apply `skills/apex-prompts/platforms/coding-agents/antigravity.md` with explicit task scoping, DOM wait triggers, and slash command integration.
    - **Consult `apex-strategy` for Positioning & Claims:** Pull verified clinical claims from `claims_ledger.json` and competitive differentiators from `skills/apex-strategy/` so visuals and copy reflect the brand's core moat.
    - **Stage 1 (Creative Director Brief) -> Stage 2 (Architected Prompt):** Transform strategy into an engineered prompt with system role, mission, chain-of-thought, and output schema.
3. **Decide the sourcing method (Rule 17 Priority Ladder & Token Conservation):**
    - **Single-Engine Execution (Token Conservation Rule):** Run ONLY ONE visual engine per request to avoid wasting tokens and disk space with redundant deliverables. Do not compile HTML/CSS Studio when Canva is already selected and succeeds.
    - **Tier 1 (Templated Graphic):** `canva` MCP (carousels, quote cards, brand kit layouts).
      * Export slide PNGs cleanly using `python scripts/download_assets.py` to handle cloud URLs safely without PowerShell escaping bugs.
    - **Tier 2 (High-Fidelity Raster/Packshot):** `photoshop` MCP (product compositing, shadows, retouching).
    - **Tier 3 (Local Code Fallback / Explicit Mode):** Standalone HTML/CSS Studio export via `scripts/compile_carousel_html.py`.
      * **Ask User Upfront on Fallback:** If Canva or Photoshop fail, are offline, or time out (>90s):
        - Do NOT silently compile behind the user's back. Ask the user upfront:
          > *"Canva / Photoshop are currently unavailable or timed out. Can I use HTML/CSS Studio to compile your carousel instantly (0.2s local render with exact brand tokens)?"*
        - If user confirms: immediately compile with HTML/CSS Studio.
        - If user prefers to wait/reconnect: wait or provide plugin sign-in guidance.
      * Invoked ONLY IF:
        1. User approves HTML/CSS Studio fallback when cloud tools are offline/failing.
        2. OR the user explicitly requests HTML/CSS Studio / offline local deck.
        3. OR the user explicitly asks for "both Canva and HTML Studio".
3a. **Non-Blocking Canva Async Execution & Timer:**
    - When invoking Canva's `create-design` or `generate-design` for multi-slide carousels, post an upfront progress card to the user:
      > *"⏳ Canva Magic Design is laying out your 7-page carousel deck in the cloud (Job ID: `<id>`). Estimated completion: 45–60s..."*
    - Call Antigravity's `schedule` tool (`DurationSeconds: 45`) or background task rather than running 10x synchronous rapid-fire polling loops that cause timeouts.
    - **Fallback Handling:** If Canva cloud fails, times out (>90s), or Photoshop is offline:
      - Do NOT freeze or panic into dumping raw diffusion photos.
      - Ask the user upfront: *"Canva is currently unavailable or timed out. Can I use HTML/CSS Studio to compile your carousel instantly?"* Upon confirmation, compile locally in 0.2s using dynamic brand tokens.
4. **Match platform sizing** — see `settings.md` Section 1 for the current aspect ratio/dimensions table (canonical source — don't duplicate these numbers here).
5. **Save/present the result** — save to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/assets/` (or presented inline) alongside the caption it accompanies. Provide a direct link to `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/`.
