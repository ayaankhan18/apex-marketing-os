#!/usr/bin/env python3
"""
compile_carousel_html.py — Hybrid Python + HTML/CSS + Headless Chrome Carousel Studio for Apex Marketing OS
Compiles carousel markdown or JSON into:
1. Standalone interactive HTML/CSS Studio file (<name>.html) built on a true 1080x1350 (4:5) canvas
2. Vector 4:5 LinkedIn Carousel PDF (<name>.pdf) via Headless Chrome / Edge
3. High-resolution 1080x1350 PNG slide images (<name>_slides/slide_01.png .. slide_0N.png) via PyMuPDF (fitz) + Pillow

Features:
- Python Pillow (PIL) auto-trimming of transparent borders on Brand Logos and Product Packshots
- 5 Auto-Detected Figma-Grade Slide Layouts:
  1. COVER (Gradient hero + SVG architectural grid + radial glow + product packshot)
  2. SPLIT_COMPARISON (Myth vs. Reality / Do vs. Don't contrasting dual cards)
  3. STAT_CALLOUT (Oversized 110px metric hero badge + insight bento cards)
  4. BENTO_STEPS (Numbered elevated bento cards + editorial quote card mode)
  5. CTA_CLOSER (High-converting terminal CTA card + save/share engagement bar)
- Strict Multi-Brand Isolation: loads hex colors, tagline, logo, and SKU packshots exclusively from the active/specified brand.
"""

import os
import sys
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

import re
import json

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import base64
import shutil
import tempfile
import subprocess
import argparse
from io import BytesIO

try:
    from PIL import Image
except ImportError:
    Image = None

try:
    import pymupdf as fitz  # PyMuPDF
except ImportError:
    try:
        import fitz
    except ImportError:
        fitz = None


DEFAULT_PALETTES = {
    "default": {
        "primary": "#0F172A",      # Deep Slate Navy
        "secondary": "#2563EB",    # Royal Blue
        "accent": "#F97316",       # Vibrant Orange
        "bg_light": "#F8FAFC",     # Alabaster Slate
        "card_bg": "#FFFFFF",
        "text_dark": "#0F172A",
        "text_muted": "#475569",
        "border": "#E2E8F0"
    },
    "editorial": {
        "primary": "#1E2421",      # Forest Charcoal
        "secondary": "#2D5A46",    # Deep Botanical Green
        "accent": "#D48256",       # Warm Terracotta
        "bg_light": "#F8F6F0",     # Warm Alabaster Sand
        "card_bg": "#FFFFFF",
        "text_dark": "#1E2421",
        "text_muted": "#52525B",
        "border": "#E5E0D5"
    },
    "tech": {
        "primary": "#090D16",      # Obsidian Midnight
        "secondary": "#4F46E5",    # Indigo Electric
        "accent": "#06B6D4",       # Cyan Glow
        "bg_light": "#F1F5F9",     # Cool Ice
        "card_bg": "#FFFFFF",
        "text_dark": "#0F172A",
        "text_muted": "#475569",
        "border": "#CBD5E1"
    },
    "wellness": {
        "primary": "#064E3B",      # Deep Emerald
        "secondary": "#059669",    # Botanical Green
        "accent": "#D97706",       # Warm Amber
        "bg_light": "#F2FBF7",     # Mint Cream
        "card_bg": "#FFFFFF",
        "text_dark": "#064E3B",
        "text_muted": "#374151",
        "border": "#D1FAE5"
    },
    "vibrant": {
        "primary": "#3B0764",      # Deep Plum
        "secondary": "#7C3AED",    # Electric Violet
        "accent": "#EC4899",       # Hot Magenta
        "bg_light": "#FAF5FF",     # Lavender Mist
        "card_bg": "#FFFFFF",
        "text_dark": "#1F2937",
        "text_muted": "#4B5563",
        "border": "#E9D5FF"
    }
}


def preprocess_image_to_data_uri(img_path, max_dim=900):
    """
    Uses Python Pillow (PIL) to auto-trim dead transparent borders around a logo or product packshot,
    resize cleanly with LANCZOS, and encode as an inline base64 data URI.
    """
    if not img_path or not os.path.isfile(img_path):
        return ""
    ext = os.path.splitext(img_path)[1].lower()
    if ext == ".svg":
        try:
            raw = open(img_path, "rb").read()
            return f"data:image/svg+xml;base64,{base64.b64encode(raw).decode('ascii')}"
        except Exception:
            return ""

    if Image is not None:
        try:
            with Image.open(img_path) as im:
                im = im.convert("RGBA")
                # Auto-trim transparent borders so logos & bottles render large and tightly framed
                alpha = im.split()[-1]
                bbox = alpha.getbbox()
                if bbox:
                    im = im.crop(bbox)
                w, h = im.size
                if max(w, h) > max_dim:
                    scale = max_dim / float(max(w, h))
                    im = im.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.Resampling.LANCZOS)
                buf = BytesIO()
                im.save(buf, format="PNG", optimize=True)
                b64 = base64.b64encode(buf.getvalue()).decode("ascii")
                return f"data:image/png;base64,{b64}"
        except Exception:
            pass

    try:
        raw = open(img_path, "rb").read()
        mime = f"image/{ext.lstrip('.').replace('jpg', 'jpeg') or 'png'}"
        return f"data:{mime};base64,{base64.b64encode(raw).decode('ascii')}"
    except Exception:
        return ""


def load_brand_tokens(brand_slug=None, palette_name="default", base_dir=REPO_ROOT):
    """
    Loads visual design tokens, auto-trimmed brand logo, and footer tagline from the active brand container.
    """
    if not brand_slug:
        try:
            from manage_brand import get_active_brand
            brand_slug = get_active_brand(base_dir)
        except Exception:
            brand_slug = None

    tokens = DEFAULT_PALETTES.get(palette_name, DEFAULT_PALETTES["default"]).copy()
    tokens["tagline"] = "Official Brand Playbook"
    tokens["handle"] = f"@{brand_slug}" if brand_slug else "@official"
    tokens["logo_data_uri"] = ""

    if brand_slug:
        brand_md = os.path.join(base_dir, "brands", brand_slug, "brand.md")
        if os.path.exists(brand_md):
            try:
                with open(brand_md, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()
                hex_codes = re.findall(r'#([A-Fa-f0-9]{6})\b', content)
                if hex_codes:
                    tokens["primary"] = f"#{hex_codes[0]}"
                    if len(hex_codes) > 1:
                        tokens["secondary"] = f"#{hex_codes[1]}"
                    if len(hex_codes) > 2:
                        tokens["accent"] = f"#{hex_codes[2]}"
                    if len(hex_codes) > 3:
                        tokens["bg_light"] = f"#{hex_codes[3]}"
                m_tag = re.search(r'\|\s*Brand Footer Tagline\s*\|\s*`?([^|\n`]+)`?', content)
                if m_tag and "[" not in m_tag.group(1):
                    tokens["tagline"] = m_tag.group(1).strip()
                m_handle = re.search(r'@([A-Za-z0-9_.]+)', content)
                if m_handle and "handle" not in m_handle.group(1).lower():
                    tokens["handle"] = f"@{m_handle.group(1)}"
            except Exception:
                pass

        settings_json = os.path.join(base_dir, "brands", brand_slug, "settings.json")
        if os.path.exists(settings_json):
            try:
                with open(settings_json, "r", encoding="utf-8") as f:
                    sdata = json.load(f)
                custom_tokens = sdata.get("design_tokens", {})
                tokens.update(custom_tokens)
            except Exception:
                pass

        user_brand_ref = os.path.join(os.path.expanduser("~/Downloads/Apex User"), "reference", brand_slug, "brand")
        for logo_dir in (os.path.join(base_dir, "brands", brand_slug, "assets"), user_brand_ref):
            if os.path.exists(logo_dir):
                for fn in os.listdir(logo_dir):
                    if fn.lower().startswith("logo.") and fn.lower().endswith((".png", ".svg", ".jpg", ".jpeg", ".webp")):
                        lpath = os.path.join(logo_dir, fn)
                        uri = preprocess_image_to_data_uri(lpath, max_dim=400)
                        if uri:
                            tokens["logo_data_uri"] = uri
                            break
            if tokens.get("logo_data_uri"):
                break

    return tokens


def resolve_slide_image_data_uri(img_ref, brand_slug=None, base_dir=REPO_ROOT):
    """
    Strictly resolves and Pillow-preprocesses a product packshot within the active brand's isolated folders.
    """
    if not img_ref:
        return ""
    ref = img_ref.strip().strip("\"'")
    if ref.startswith(("data:image/", "http://", "https://")):
        return ref

    candidates = [ref, os.path.join(base_dir, ref)]
    if brand_slug:
        user_prod_dir = os.path.join(os.path.expanduser("~/Downloads/Apex User"), "reference", brand_slug, "products")
        brand_assets_dir = os.path.join(base_dir, "brands", brand_slug, "assets")
        for d in (user_prod_dir, brand_assets_dir):
            candidates.append(os.path.join(d, ref))
            for ext in (".png", ".webp", ".jpg", ".jpeg", ".svg"):
                candidates.append(os.path.join(d, f"{ref}{ext}"))

    for cpath in candidates:
        if os.path.isfile(cpath):
            uri = preprocess_image_to_data_uri(cpath, max_dim=850)
            if uri:
                return uri
    return ""


META_LINE_SKIP_RE = re.compile(
    r"^(?:[-*•]\s*)?\*?\*?(?:"
    r"Design\s*&?\s*Layout\s*Notes|Visual\s*Anchor|Component|Slide\s*Copy|"
    r"Aspect\s*Ratio|Typography|Readability|Compliance|Platform|Topic|Brand|Visual\s*Style|Design\s*Tokens"
    r")\s*:?\*?\*?",
    re.IGNORECASE
)


def parse_carousel_content(source_path_or_text):
    """
    Parses carousel markdown or JSON into structured slide objects.
    Handles both simple (# Slide 1 / <!-- slide -->) and rich apex-social blueprint formats
    (### Slide 1: ..., - **Headline:** ..., ASCII boxes, CARD A / CARD B comparisons),
    while stripping internal designer meta-notes so only customer-facing copy is rendered.
    """
    text = source_path_or_text
    if os.path.exists(source_path_or_text):
        with open(source_path_or_text, "r", encoding="utf-8", errors="replace") as f:
            text = f.read()

    if text.strip().startswith("{") or text.strip().startswith("["):
        try:
            data = json.loads(text)
            if isinstance(data, list):
                return data
            elif "slides" in data:
                return data["slides"]
        except Exception:
            pass

    # Trim any trailing "## Technical Specifications" or "## Export Checklist" section
    text = re.split(r'\n##+\s+(?:Technical\s+Specifications|Export\s+Checklist|Caption|Post\s+Caption)\b', text, flags=re.IGNORECASE)[0]

    # Prefer explicit Slide headers if present
    slide_header_matches = list(re.finditer(r'(?:^|\n)(#{1,3}\s*Slide\s+\d+[^\n]*)', text, flags=re.IGNORECASE))
    if slide_header_matches:
        raw_slides = []
        for i, m in enumerate(slide_header_matches):
            start = m.start()
            end = slide_header_matches[i + 1].start() if i + 1 < len(slide_header_matches) else len(text)
            raw_slides.append(text[start:end].strip())
    elif "<!-- slide -->" in text:
        raw_slides = [s.strip() for s in text.split("<!-- slide -->") if s.strip()]
    elif "\n---\n" in text:
        chunks = [s.strip() for s in text.split("\n---\n") if s.strip()]
        # Filter out document metadata preambles that don't look like slides
        raw_slides = [c for c in chunks if not re.match(r'^#\s+[^\n]+\n+>\s+\*\*(?:Platform|Brand|Topic):', c, re.IGNORECASE)]
        if not raw_slides:
            raw_slides = chunks
    else:
        raw_slides = [s.strip() for s in re.split(r'\n(?=# )', text) if s.strip()]

    slides = []
    total_raw = len(raw_slides)

    for idx, raw in enumerate(raw_slides):
        # Extract fenced code blocks (often used for ASCII wireframes in apex-social) to mine comparison cards if needed
        code_blocks = re.findall(r'```[^\n]*\n([\s\S]*?)```', raw)
        body_no_code = re.sub(r'```[^\n]*\n[\s\S]*?```', '', raw).strip()

        lines = [l.strip() for l in body_no_code.split("\n") if l.strip()]
        slide_kicker = f"SLIDE 0{idx + 1}"
        title = ""
        subtitle = ""
        badge = ""
        bullets = []
        image_ref = ""
        cta_text = ""

        for line in lines:
            if line in ("---", "***") or line.startswith(">"):
                continue
            if META_LINE_SKIP_RE.match(line):
                continue

            # Image / Packshot detection
            m_img_md = re.search(r'!\[[^\]]*\]\(([^)]+)\)', line)
            m_img_kv = re.match(r'^(?:[-*•]\s*)?\*?\*?(?:Image|Packshot|Product\s+Image)\s*:\*?\*?\s*(.+)$', line, re.IGNORECASE)
            if m_img_kv:
                image_ref = m_img_kv.group(1).strip()
                continue
            elif m_img_md:
                image_ref = m_img_md.group(1).strip()
                continue

            # Slide Header e.g. "### Slide 1: The Pattern Interrupt (Cover Hook)"
            m_sh = re.match(r'^#{1,3}\s*Slide\s+\d+\s*[:\-–—]?\s*(.*)$', line, re.IGNORECASE)
            if m_sh:
                hdr_label = m_sh.group(1).strip()
                # Clean parenthetical stage notes like "(Cover Hook)"
                hdr_clean = re.sub(r'\s*\([^)]*\)\s*$', '', hdr_label).strip()
                if hdr_clean:
                    slide_kicker = hdr_clean.upper()
                continue

            # Explicit labeled fields (- **Headline:** ..., - **Supporting Text:** ..., - **CTA:** ...)
            m_field = re.match(r'^(?:[-*•]\s*)?\*\*([^*:]+):\*\*\s*(.+)$', line)
            if m_field:
                fkey = m_field.group(1).strip().lower()
                fval = m_field.group(2).strip().strip('"')
                if fkey in ("headline", "header", "title", "hook"):
                    title = fval
                elif fkey in ("subheadline", "subhead", "subtitle", "supporting text", "body", "core insight", "summary takeaway"):
                    if not subtitle:
                        subtitle = fval
                    else:
                        bullets.append(fval)
                elif fkey in ("metric badge", "badge", "micro-badge", "kicker"):
                    badge = fval
                elif fkey in ("swipe trigger", "cta", "cta button", "action"):
                    cta_text = fval
                else:
                    bullets.append(f"**{m_field.group(1).strip()}:** {fval}")
                continue

            if line.startswith("# ") and not title:
                title = line[2:].strip()
            elif line.startswith("## ") and not subtitle:
                subtitle = line[3:].strip()
            elif line.startswith("### ") and not title:
                title = line[4:].strip()
            elif line.startswith(("- ", "* ", "• ")):
                b_val = re.sub(r'^\d+[\.\)]\s*', '', line[2:].strip()).strip()
                if not META_LINE_SKIP_RE.match(b_val):
                    bullets.append(b_val)
            elif re.match(r'^\d+[\.\)]\s+', line):
                bullets.append(re.sub(r'^\d+[\.\)]\s+', '', line).strip())
            elif line.startswith("[") and line.endswith("]"):
                badge = line.strip("[] ")
            elif not title:
                title = line
            elif not subtitle:
                subtitle = line
            else:
                bullets.append(line)

        # If bullets are empty but the ASCII wireframe block had structured points (like CARD A / CARD B or numbered items), extract them!
        if not bullets and code_blocks:
            cb_text = "\n".join(code_blocks)
            for raw_cb_line in cb_text.splitlines():
                clean_cb = re.sub(r'[┌┐└┘├┤┬┴┼─│]', ' ', raw_cb_line).strip()
                if not clean_cb or clean_cb.startswith("[VISUAL"):
                    continue
                if any(k in clean_cb for k in ("✅", "❌", "⚠️", "•", "1.", "2.", "3.", "4.")):
                    bullets.append(re.sub(r'\s{2,}', ' | ', clean_cb))

        if not title:
            title = slide_kicker.title()
        if not badge:
            badge = slide_kicker if slide_kicker != title.upper() else (f"STEP 0{idx + 1}" if idx > 0 else "EXECUTIVE BRIEF")

        slides.append({
            "slide_num": idx + 1,
            "badge": badge,
            "title": title,
            "subtitle": subtitle,
            "bullets": bullets,
            "image": image_ref,
            "cta_text": cta_text,
            "is_cover": (idx == 0),
            "is_cta": (idx == total_raw - 1 and total_raw > 1)
        })

    return slides


def detect_slide_layout(slide):
    """
    Auto-selects 1 of 5 Figma-grade visual layouts based on slide position and content signals:
    - COVER
    - CTA_CLOSER
    - SPLIT_COMPARISON (Myth vs. Reality / Do vs. Don't / vs.)
    - STAT_CALLOUT (Prominent percentage/multiplier metric hero)
    - BENTO_STEPS (Numbered bento cards or editorial deep-dive card)
    """
    if slide.get("is_cover"):
        return "COVER"
    if slide.get("is_cta"):
        return "CTA_CLOSER"

    combined = f"{slide.get('title', '')} {slide.get('subtitle', '')} {' '.join(slide.get('bullets', []))}"
    lower = combined.lower()

    # Check for Split Comparison (Do vs Don't, Myth vs Reality, ✅/❌, vs.)
    if (
        ("✅" in combined and "❌" in combined)
        or re.search(r'\b(?:vs\.?|versus|myth\s+vs|do\s+vs|before\s+vs|old\s+way\s+vs)\b', lower)
        or any("|" in b for b in slide.get("bullets", []))
    ):
        return "SPLIT_COMPARISON"

    # Check for Big Stat / Metric Hero Callout
    stat_matches = re.findall(
        r'(\d+(?:\.\d+)?%|\b\d+(?:\.\d+)?x\b|[₹$€£]\s?\d+(?:,\d+)*(?:\.\d+)?(?:\s*(?:cr|crore|lakh|m|b))?|\b\d+\s*(?:to|–|-)\s*\d+\s*minutes\b)',
        combined,
        flags=re.IGNORECASE
    )
    if stat_matches and len(slide.get("bullets", [])) <= 3:
        slide["_hero_stat"] = stat_matches[0].upper()
        return "STAT_CALLOUT"

    return "BENTO_STEPS"


def format_inline_richtext(text):
    """Highlights percentages, multipliers, currency metrics, and **bold** markdown inside text."""
    if not text:
        return ""
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', text)
    s = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', s)
    s = re.sub(
        r'(?<![A-Za-z0-9#])(\d+(?:\.\d+)?%|\b\d+(?:\.\d+)?x\b|[₹$€£]\s*\d+(?:,\d+)*(?:\.\d+)?(?:\s*(?:Cr|Crore|Lakh|M|B))?|\b\d+\s*(?:to|–|-)\s*\d+\s*minutes\b)',
        r'<span class="stat-highlight">\1</span>',
        s,
        flags=re.IGNORECASE
    )
    return s


def format_bento_card_content(bullet_text):
    """
    Splits 'Lead Title: Supporting explanation' into a two-tier Figma card hierarchy:
    - .bento-step-title (bold primary lead header)
    - .bento-step-desc (readable body copy)
    """
    if not bullet_text:
        return ""
    cleaned = bullet_text.strip()
    m_bold = re.match(r'^\*\*([^*:]{2,48}):\*\*\s*(.+)$', cleaned)
    if m_bold:
        lead = format_inline_richtext(m_bold.group(1).strip())
        desc = format_inline_richtext(m_bold.group(2).strip())
        return f'<div class="bento-step-body"><div class="bento-step-title">{lead}</div><div class="bento-step-desc">{desc}</div></div>'

    m_colon = re.match(r'^([^:]{3,42}):\s+(.+)$', cleaned)
    if m_colon and "<" not in m_colon.group(1):
        lead = format_inline_richtext(m_colon.group(1).strip().strip("*"))
        desc = format_inline_richtext(m_colon.group(2).strip())
        return f'<div class="bento-step-body"><div class="bento-step-title">{lead}</div><div class="bento-step-desc">{desc}</div></div>'

    return f'<div class="bento-step-body"><div class="bento-step-text">{format_inline_richtext(cleaned)}</div></div>'


def build_carousel_html(slides, palette, brand_name="Brand", brand_slug=None, base_dir=REPO_ROOT):
    """
    Builds a true 1080x1350 native-resolution HTML/CSS Carousel Studio with 5 Figma-style slide layouts.
    """
    slides_html = ""
    logo_uri = palette.get("logo_data_uri", "")
    tagline = palette.get("tagline", "Official Brand Playbook")
    handle = palette.get("handle", f"@{brand_slug or 'official'}")

    brand_header_html = (
        f'<div class="brand-identity-pill">'
        f'<img src="{logo_uri}" alt="{brand_name}" class="brand-logo-img">'
        f'<span>{brand_name.upper()}</span>'
        f'</div>'
        if logo_uri else
        f'<div class="brand-identity-pill"><span class="brand-dot"></span><span>{brand_name.upper()}</span></div>'
    )

    total = len(slides)

    for s in slides:
        num = s["slide_num"]
        num_str = f"{num:02d}"
        tot_str = f"{total:02d}"
        badge = s.get("badge", f"STEP {num_str}")
        raw_title = s.get("title", "")
        title_html = format_inline_richtext(raw_title)
        subtitle_html = format_inline_richtext(s.get("subtitle", ""))
        bullets = s.get("bullets", [])
        cta_text = s.get("cta_text", "")
        img_uri = resolve_slide_image_data_uri(s.get("image", ""), brand_slug=brand_slug, base_dir=base_dir)
        layout = detect_slide_layout(s)

        total_chars = len(raw_title) + len(s.get("subtitle", "")) + sum(len(b) for b in bullets)
        density_cls = " density-compact" if (len(bullets) >= 4 or total_chars > 360) else ""

        if layout == "COVER":
            hero_visual = (
                f'<div class="cover-packshot-stage"><img src="{img_uri}" alt="Hero Product" class="cover-packshot-img"></div>'
                if img_uri else ""
            )
            cover_bullets = ""
            if bullets:
                b_items = "".join(f'<div class="cover-key-pill">{format_inline_richtext(b)}</div>' for b in bullets[:3])
                cover_bullets = f'<div class="cover-pills-stack">{b_items}</div>'

            swipe_label = cta_text if cta_text else "SWIPE FOR THE COMPLETE BREAKDOWN"

            slide_inner = f"""
            <div class="carousel-slide slide-cover{density_cls}" id="slide-{num}">
                <div class="bg-grid-overlay"></div>
                <div class="bg-radial-glow"></div>
                <div class="slide-header">
                    {brand_header_html}
                    <div class="slide-counter-pill">{num_str} / {tot_str}</div>
                </div>
                <div class="slide-main cover-main">
                    <div class="kicker-badge cover-kicker">{badge}</div>
                    <h1 class="cover-headline">{title_html}</h1>
                    {f'<p class="cover-lead">{subtitle_html}</p>' if subtitle_html else ''}
                    {hero_visual}
                    {cover_bullets}
                </div>
                <div class="slide-footer cover-footer">
                    <span class="footer-brand-tag">{brand_name} &bull; {tagline}</span>
                    <span class="swipe-cta-pill">{format_inline_richtext(swipe_label)} &rarr;</span>
                </div>
            </div>
            """

        elif layout == "SPLIT_COMPARISON":
            left_hdr = "COMMON MISTAKE / TRAP"
            right_hdr = "THE PROVEN PROTOCOL"
            m_vs = re.search(r'^([^:|\n]+?)\s+(?:vs\.?|versus)\s+([^:|\n]+)', raw_title, flags=re.IGNORECASE)
            if m_vs:
                lh_cand = re.sub(r'<[^>]+>', '', m_vs.group(1)).strip().upper()
                rh_cand = re.sub(r'<[^>]+>', '', m_vs.group(2)).strip().upper()
                if 2 <= len(lh_cand) <= 28 and 2 <= len(rh_cand) <= 28:
                    left_hdr = lh_cand
                    right_hdr = rh_cand

            left_items = []
            right_items = []
            for b in bullets:
                if "❌" in b or re.search(r'\b(?:myth|don\'t|avoid|pause|wrong)\b', b, re.I):
                    left_items.append(b.replace("❌", "").strip())
                elif "✅" in b or re.search(r'\b(?:reality|do|when to|protocol|right)\b', b, re.I):
                    right_items.append(b.replace("✅", "").strip())
                elif "|" in b:
                    parts = [p.strip() for p in b.split("|") if p.strip()]
                    if len(parts) >= 2:
                        left_items.append(parts[0])
                        right_items.append(parts[1])
                else:
                    if len(left_items) <= len(right_items):
                        left_items.append(b)
                    else:
                        right_items.append(b)

            if not left_items and subtitle_html:
                left_items = ["Common assumption: treating surface symptoms with harsh, stripping routines."]
            if not right_items and subtitle_html:
                right_items = [s.get("subtitle", "Evidence-backed protocol respecting biological equilibrium.")]

            def _clean_split_bullet(item_text, card_hdr):
                # Strip redundant "**Header:**" prefix if the card header already matches
                m_pref = re.match(r'^\*\*([^*:]+):\*\*\s*(.+)$', item_text.strip())
                if m_pref and m_pref.group(1).strip().upper() == card_hdr:
                    return m_pref.group(2).strip()
                return item_text

            left_li = "".join(
                f'<li class="split-item"><span class="split-icon-bad">&times;</span><span>{format_inline_richtext(_clean_split_bullet(x, left_hdr))}</span></li>'
                for x in left_items[:4]
            )
            right_li = "".join(
                f'<li class="split-item"><span class="split-icon-good">&#10003;</span><span>{format_inline_richtext(_clean_split_bullet(x, right_hdr))}</span></li>'
                for x in right_items[:4]
            )

            split_takeaway = cta_text or f"Diagnose carefully before choosing your {brand_name} protocol."

            slide_inner = f"""
            <div class="carousel-slide{density_cls}" id="slide-{num}">
                <div class="slide-header">
                    {brand_header_html}
                    <div class="slide-counter-pill">{num_str} / {tot_str}</div>
                </div>
                <div class="slide-main">
                    <div class="kicker-badge">{badge}</div>
                    <h2 class="slide-headline">{title_html}</h2>
                    {f'<p class="slide-lead">{subtitle_html}</p>' if subtitle_html else ''}
                    <div class="split-comparison-grid">
                        <div class="split-card split-card-negative">
                            <div class="split-card-header">
                                <span class="split-status-dot dot-red"></span>
                                <span>{left_hdr}</span>
                            </div>
                            <ul class="split-list">{left_li}</ul>
                        </div>
                        <div class="split-card split-card-positive">
                            <div class="split-card-header">
                                <span class="split-status-dot dot-green"></span>
                                <span>{right_hdr}</span>
                            </div>
                            <ul class="split-list">{right_li}</ul>
                        </div>
                    </div>
                    <div class="editorial-takeaway-bar split-takeaway-bar">
                        <span class="takeaway-label">DIAGNOSTIC RULE</span>
                        <span>{format_inline_richtext(split_takeaway)}</span>
                    </div>
                </div>
                <div class="slide-footer">
                    <span class="footer-brand-tag">{brand_name} &bull; {tagline}</span>
                    <span class="footer-handle">{handle} &rarr;</span>
                </div>
            </div>
            """

        elif layout == "STAT_CALLOUT":
            hero_stat = s.get("_hero_stat", "100%")
            if len(hero_stat) <= 6:
                stat_size_style = "font-size: 94px;"
            elif len(hero_stat) <= 11:
                stat_size_style = "font-size: 74px;"
            else:
                stat_size_style = "font-size: 62px;"

            # Filter out any short bullet that merely repeats the hero stat verbatim if other bullets exist
            filtered_bullets = [
                b for b in bullets
                if not (hero_stat.lower() in b.lower() and len(b) < 48 and len(bullets) > 1)
            ] or bullets

            bento_html = ""
            for b_idx, b in enumerate(filtered_bullets[:3], 1):
                bento_html += f"""
                <div class="bento-step-card">
                    <div class="bento-num-badge">0{b_idx}</div>
                    {format_bento_card_content(b)}
                </div>
                """
            if not bento_html and cta_text:
                bento_html = f"""
                <div class="bento-step-card">
                    <div class="bento-num-badge">&rarr;</div>
                    {format_bento_card_content(cta_text)}
                </div>
                """

            packshot_side = (
                f'<img src="{img_uri}" alt="Product" class="stat-packshot-img">'
                if img_uri else ""
            )

            slide_inner = f"""
            <div class="carousel-slide{density_cls}" id="slide-{num}">
                <div class="slide-header">
                    {brand_header_html}
                    <div class="slide-counter-pill">{num_str} / {tot_str}</div>
                </div>
                <div class="slide-main">
                    <div class="kicker-badge">{badge}</div>
                    <h2 class="slide-headline">{title_html}</h2>
                    <div class="stat-hero-card">
                        <div class="stat-hero-content">
                            <div class="stat-benchmark-pill">KEY METRIC &bull; VERIFIED PROTOCOL</div>
                            <div class="stat-giant-number" style="{stat_size_style}">{hero_stat}</div>
                            <div class="stat-giant-caption">{subtitle_html or title_html}</div>
                        </div>
                        {packshot_side}
                    </div>
                    <div class="bento-stack">{bento_html}</div>
                </div>
                <div class="slide-footer">
                    <span class="footer-brand-tag">{brand_name} &bull; {tagline}</span>
                    <span class="footer-handle">{handle} &rarr;</span>
                </div>
            </div>
            """

        elif layout == "CTA_CLOSER":
            recap_html = ""
            for b_idx, b in enumerate(bullets[:4], 1):
                recap_html += f"""
                <div class="bento-step-card cta-recap-card">
                    <div class="bento-num-badge">0{b_idx}</div>
                    {format_bento_card_content(b)}
                </div>
                """
            packshot_cta = (
                f'<div class="cta-packshot-wrap"><img src="{img_uri}" alt="Product" class="cta-packshot-img"></div>'
                if img_uri else ""
            )
            final_cta_line = cta_text or f"Follow {handle} & save this post for your next routine."

            slide_inner = f"""
            <div class="carousel-slide slide-cta-dark{density_cls}" id="slide-{num}">
                <div class="bg-grid-overlay"></div>
                <div class="bg-radial-glow"></div>
                <div class="slide-header">
                    {brand_header_html}
                    <div class="slide-counter-pill">{num_str} / {tot_str}</div>
                </div>
                <div class="slide-main">
                    <div class="kicker-badge cover-kicker">{badge}</div>
                    <h2 class="cover-headline" style="font-size:52px;">{title_html}</h2>
                    {f'<p class="cover-lead" style="font-size:26px;">{subtitle_html}</p>' if subtitle_html else ''}
                    {packshot_cta}
                    {f'<div class="bento-stack">{recap_html}</div>' if recap_html else ''}
                    <div class="cta-conversion-banner">
                        <div class="cta-banner-kicker">NEXT STEP &bull; {brand_name.upper()}</div>
                        <div class="cta-banner-text">{format_inline_richtext(final_cta_line)}</div>
                    </div>
                </div>
                <div class="slide-footer cover-footer">
                    <span class="save-share-pills">&#9829; LIKE &nbsp;&bull;&nbsp; &#128278; SAVE &nbsp;&bull;&nbsp; &#8599; SHARE</span>
                    <span class="swipe-cta-pill">{handle}</span>
                </div>
            </div>
            """

        else:  # BENTO_STEPS or Magazine Deep-Dive Card
            packshot_banner = (
                f'<div class="bento-packshot-stage"><img src="{img_uri}" alt="Product" class="bento-packshot-img"></div>'
                if img_uri else ""
            )
            if bullets:
                cards_html = ""
                for b_idx, b in enumerate(bullets[:4], 1):
                    cards_html += f"""
                    <div class="bento-step-card">
                        <div class="bento-num-badge">0{b_idx}</div>
                        {format_bento_card_content(b)}
                    </div>
                    """
                bottom_bar = ""
                if cta_text or len(bullets) <= 2:
                    bar_text = cta_text or f"Consistent execution compounds results — save this {brand_name} framework."
                    bottom_bar = f"""
                    <div class="editorial-takeaway-bar split-takeaway-bar">
                        <span class="takeaway-label">KEY TAKEAWAY</span>
                        <span>{format_inline_richtext(bar_text)}</span>
                    </div>
                    """
                body_block = f"""
                {f'<p class="slide-lead">{subtitle_html}</p>' if subtitle_html else ''}
                {packshot_banner}
                <div class="bento-stack">{cards_html}</div>
                {bottom_bar}
                """
            else:
                # Magazine Editorial Deep-Dive Card when slide has a headline + rich narrative paragraph
                takeaway_pill = (
                    f'<div class="editorial-takeaway-bar"><span class="takeaway-label">KEY TAKEAWAY</span><span>{format_inline_richtext(cta_text)}</span></div>'
                    if cta_text else
                    f'<div class="editorial-takeaway-bar"><span class="takeaway-label">VERIFIED INSIGHT</span><span>{brand_name} &bull; {tagline}</span></div>'
                )
                body_block = f"""
                {packshot_banner}
                <div class="editorial-feature-card">
                    <div class="editorial-quote-mark">&ldquo;</div>
                    <p class="editorial-feature-body">{subtitle_html or title_html}</p>
                    {takeaway_pill}
                </div>
                """

            slide_inner = f"""
            <div class="carousel-slide{density_cls}" id="slide-{num}">
                <div class="slide-header">
                    {brand_header_html}
                    <div class="slide-counter-pill">{num_str} / {tot_str}</div>
                </div>
                <div class="slide-main">
                    <div class="kicker-badge">{badge}</div>
                    <h2 class="slide-headline">{title_html}</h2>
                    {body_block}
                </div>
                <div class="slide-footer">
                    <span class="footer-brand-tag">{brand_name} &bull; {tagline}</span>
                    <span class="footer-handle">{handle} &rarr;</span>
                </div>
            </div>
            """

        slides_html += f'<div class="slide-preview-wrapper">{slide_inner}</div>\n'

    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{brand_name} — 1080x1350 Visual Carousel Studio</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
:root {{
    --color-primary: {palette["primary"]};
    --color-secondary: {palette["secondary"]};
    --color-accent: {palette["accent"]};
    --color-bg-light: {palette["bg_light"]};
    --color-card-bg: {palette["card_bg"]};
    --color-text-dark: {palette["text_dark"]};
    --color-text-muted: {palette["text_muted"]};
    --color-border: {palette["border"]};
    --font-display: 'Plus Jakarta Sans', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}}

* {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
}}

body {{
    background-color: #090D16;
    color: var(--color-text-dark);
    font-family: var(--font-sans);
    padding: 36px 24px;
    display: flex;
    flex-direction: column;
    align-items: center;
    min-height: 100vh;
}}

.studio-toolbar {{
    width: 100%;
    max-width: 1380px;
    background: #131B2E;
    border: 1px solid #26324D;
    border-radius: 16px;
    padding: 18px 28px;
    margin-bottom: 36px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    color: #F8FAFC;
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.4);
}}

.studio-title {{
    font-family: var(--font-display);
    font-size: 18px;
    font-weight: 800;
    display: flex;
    align-items: center;
    gap: 12px;
}}

.studio-pill {{
    background: var(--color-secondary);
    color: white;
    font-size: 12px;
    padding: 4px 12px;
    border-radius: 999px;
    font-weight: 700;
    letter-spacing: 0.04em;
}}

.studio-actions {{
    display: flex;
    gap: 14px;
}}

.btn {{
    background: var(--color-accent);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 20px;
    font-size: 13.5px;
    font-weight: 700;
    cursor: pointer;
    transition: all 0.2s;
}}

.btn:hover {{
    opacity: 0.92;
    transform: translateY(-1px);
}}

.btn-secondary {{
    background: #26324D;
    color: #F8FAFC;
}}

.carousel-viewport {{
    display: flex;
    flex-wrap: wrap;
    gap: 28px;
    justify-content: center;
    max-width: 1420px;
}}

/* Screen preview wrapper scales native 1080x1350 slide down to 432x540 (0.4x) */
.slide-preview-wrapper {{
    width: 432px;
    height: 540px;
    position: relative;
    border-radius: 20px;
    overflow: hidden;
    box-shadow: 0 20px 45px -10px rgba(0, 0, 0, 0.55);
    border: 1px solid rgba(255, 255, 255, 0.08);
}}

/* True Native 1080x1350 Instagram/LinkedIn 4:5 Canvas */
.carousel-slide {{
    width: 1080px;
    height: 1350px;
    background: var(--color-bg-light);
    padding: 72px 76px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    position: relative;
    overflow: hidden;
    transform: scale(0.4);
    transform-origin: top left;
}}

/* Subtle background architectural grid & radial glow */
.bg-grid-overlay {{
    position: absolute;
    inset: 0;
    background-image:
        linear-gradient(to right, rgba(255, 255, 255, 0.045) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(255, 255, 255, 0.045) 1px, transparent 1px);
    background-size: 54px 54px;
    pointer-events: none;
    z-index: 0;
}}

.bg-radial-glow {{
    position: absolute;
    width: 680px;
    height: 680px;
    right: -140px;
    top: -140px;
    background: radial-gradient(circle, var(--color-accent) 0%, transparent 70%);
    opacity: 0.22;
    pointer-events: none;
    z-index: 0;
}}

.slide-header, .slide-main, .slide-footer {{
    position: relative;
    z-index: 2;
}}

.slide-header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    width: 100%;
}}

.brand-identity-pill {{
    display: inline-flex;
    align-items: center;
    gap: 14px;
    background: var(--color-primary);
    color: #FFFFFF;
    font-family: var(--font-display);
    font-size: 23px;
    font-weight: 800;
    letter-spacing: 0.08em;
    padding: 12px 26px;
    border-radius: 999px;
    box-shadow: 0 6px 18px rgba(15, 23, 42, 0.14);
}}

.brand-logo-img {{
    height: 36px;
    width: auto;
    max-width: 130px;
    object-fit: contain;
    border-radius: 4px;
}}

.brand-dot {{
    width: 12px;
    height: 12px;
    border-radius: 50%;
    background: var(--color-accent);
    display: inline-block;
}}

.slide-counter-pill {{
    font-family: var(--font-display);
    font-size: 24px;
    font-weight: 800;
    color: var(--color-text-muted);
    background: rgba(15, 23, 42, 0.06);
    padding: 10px 22px;
    border-radius: 999px;
}}

.slide-main {{
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: center;
    margin: 28px 0;
}}

.kicker-badge {{
    display: inline-flex;
    align-self: flex-start;
    background: rgba(37, 99, 235, 0.1);
    color: var(--color-secondary);
    border: 2px solid var(--color-secondary);
    font-family: var(--font-display);
    font-size: 21px;
    font-weight: 800;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    padding: 8px 22px;
    border-radius: 12px;
    margin-bottom: 24px;
}}

.slide-headline {{
    font-family: var(--font-display);
    font-size: 56px;
    font-weight: 800;
    line-height: 1.15;
    letter-spacing: -0.025em;
    color: var(--color-primary);
    margin-bottom: 20px;
}}

.slide-lead {{
    font-size: 29px;
    font-weight: 500;
    color: var(--color-text-muted);
    line-height: 1.45;
    margin-bottom: 28px;
}}

.stat-highlight {{
    color: var(--color-accent);
    font-weight: 800;
}}

/* Layout 1: Cover Slide */
.slide-cover, .slide-cta-dark {{
    background: linear-gradient(145deg, var(--color-primary) 0%, #09111E 100%);
    color: #FFFFFF;
}}

.slide-cover .brand-identity-pill, .slide-cta-dark .brand-identity-pill {{
    background: rgba(255, 255, 255, 0.14);
    border: 1px solid rgba(255, 255, 255, 0.22);
}}

.slide-cover .slide-counter-pill, .slide-cta-dark .slide-counter-pill {{
    background: rgba(255, 255, 255, 0.12);
    color: rgba(255, 255, 255, 0.85);
}}

.cover-kicker {{
    background: var(--color-accent);
    color: #FFFFFF;
    border-color: var(--color-accent);
}}

.cover-headline {{
    font-family: var(--font-display);
    font-size: 66px;
    font-weight: 900;
    line-height: 1.12;
    letter-spacing: -0.03em;
    color: #FFFFFF;
    margin-bottom: 28px;
}}

.cover-headline .stat-highlight {{
    color: #FDBA74;
    text-decoration: underline;
    text-decoration-color: var(--color-accent);
    text-underline-offset: 8px;
}}

.cover-lead {{
    font-size: 32px;
    font-weight: 500;
    color: rgba(248, 250, 252, 0.86);
    line-height: 1.48;
    margin-bottom: 32px;
}}

.cover-packshot-stage {{
    display: flex;
    justify-content: center;
    align-items: center;
    margin: 12px 0 24px 0;
    max-height: 360px;
}}

.cover-packshot-img {{
    max-height: 340px;
    max-width: 80%;
    object-fit: contain;
    filter: drop-shadow(0 24px 36px rgba(0, 0, 0, 0.55));
}}

.cover-pills-stack {{
    display: flex;
    flex-direction: column;
    gap: 16px;
    margin-top: 12px;
}}

.cover-key-pill {{
    background: rgba(255, 255, 255, 0.1);
    border-left: 6px solid var(--color-accent);
    padding: 18px 26px;
    border-radius: 14px;
    font-size: 26px;
    font-weight: 600;
    color: #F8FAFC;
}}

/* Layout 2: Split Comparison Grid */
.split-comparison-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 24px;
    align-items: stretch;
    margin-bottom: 24px;
}}

.split-card {{
    border-radius: 24px;
    padding: 34px 30px;
    display: flex;
    flex-direction: column;
    box-shadow: 0 14px 32px rgba(15, 23, 42, 0.06);
}}

.split-card-negative {{
    background: #FFF5F5;
    border: 2px solid #FECACA;
}}

.split-card-positive {{
    background: #F0FDF4;
    border: 2px solid #BBF7D0;
}}

.split-card-header {{
    display: flex;
    align-items: center;
    gap: 12px;
    font-family: var(--font-display);
    font-size: 21px;
    font-weight: 800;
    letter-spacing: 0.06em;
    margin-bottom: 24px;
    padding-bottom: 16px;
    border-bottom: 2px solid rgba(0, 0, 0, 0.06);
}}

.split-card-negative .split-card-header {{
    color: #991B1B;
}}

.split-card-positive .split-card-header {{
    color: #166534;
}}

.split-status-dot {{
    width: 14px;
    height: 14px;
    border-radius: 50%;
}}

.dot-red {{ background: #EF4444; }}
.dot-green {{ background: #22C55E; }}

.split-list {{
    list-style: none;
    display: flex;
    flex-direction: column;
    gap: 20px;
}}

.split-item {{
    display: flex;
    align-items: flex-start;
    gap: 14px;
    font-size: 25px;
    line-height: 1.44;
    color: var(--color-text-dark);
    font-weight: 500;
}}

.split-icon-bad {{
    background: #FEE2E2;
    color: #DC2626;
    font-weight: 900;
    width: 34px;
    height: 34px;
    border-radius: 50%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    margin-top: 2px;
}}

.split-icon-good {{
    background: #DCFCE7;
    color: #16A34A;
    font-weight: 900;
    width: 34px;
    height: 34px;
    border-radius: 50%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    margin-top: 2px;
}}

.split-takeaway-bar {{
    background: var(--color-card-bg) !important;
    border: 2px solid var(--color-border);
    border-left: 8px solid var(--color-accent) !important;
    box-shadow: 0 10px 24px rgba(15, 23, 42, 0.05);
    margin-top: 22px !important;
}}

/* Layout 3: Big Stat Callout */
.stat-hero-card {{
    background: linear-gradient(135deg, var(--color-primary) 0%, var(--color-secondary) 100%);
    color: #FFFFFF;
    border-radius: 26px;
    padding: 36px 40px;
    margin-bottom: 24px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 28px;
    box-shadow: 0 18px 36px rgba(15, 23, 42, 0.16);
}}

.stat-benchmark-pill {{
    display: inline-block;
    background: rgba(255, 255, 255, 0.16);
    color: #FDE68A;
    font-family: var(--font-display);
    font-size: 16px;
    font-weight: 800;
    letter-spacing: 0.09em;
    padding: 6px 16px;
    border-radius: 999px;
    margin-bottom: 14px;
}}

.stat-giant-number {{
    font-family: var(--font-display);
    font-size: 88px;
    font-weight: 900;
    line-height: 1.04;
    color: #FFFFFF;
    letter-spacing: -0.03em;
    margin-bottom: 12px;
}}

.stat-giant-caption {{
    font-size: 26px;
    font-weight: 500;
    line-height: 1.42;
    color: rgba(255, 255, 255, 0.92);
}}

.stat-giant-caption .stat-highlight {{
    color: #FDE68A;
}}

.stat-packshot-img {{
    max-height: 210px;
    max-width: 220px;
    object-fit: contain;
    filter: drop-shadow(0 14px 24px rgba(0, 0, 0, 0.35));
}}

/* Layout 4: Bento Step Cards & Editorial Feature Card */
.bento-stack {{
    display: flex;
    flex-direction: column;
    gap: 18px;
}}

.bento-step-card {{
    background: var(--color-card-bg);
    border: 2px solid var(--color-border);
    border-left: 8px solid var(--color-secondary);
    border-radius: 22px;
    padding: 24px 28px;
    display: flex;
    align-items: center;
    gap: 22px;
    box-shadow: 0 10px 24px rgba(15, 23, 42, 0.05);
}}

.bento-num-badge {{
    background: var(--color-primary);
    color: #FFFFFF;
    font-family: var(--font-display);
    font-size: 22px;
    font-weight: 800;
    min-width: 52px;
    height: 52px;
    border-radius: 14px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}}

.bento-step-body {{
    display: flex;
    flex-direction: column;
    gap: 4px;
    flex: 1;
}}

.bento-step-title {{
    font-family: var(--font-display);
    font-size: 27px;
    font-weight: 800;
    line-height: 1.28;
    color: var(--color-primary);
}}

.bento-step-desc {{
    font-size: 24px;
    line-height: 1.42;
    color: var(--color-text-dark);
    font-weight: 500;
}}

.bento-step-text {{
    font-size: 26px;
    line-height: 1.44;
    color: var(--color-text-dark);
    font-weight: 500;
}}

.bento-packshot-stage {{
    display: flex;
    justify-content: center;
    align-items: center;
    margin: 6px 0 20px 0;
    max-height: 240px;
}}

.bento-packshot-img {{
    max-height: 230px;
    max-width: 75%;
    object-fit: contain;
    filter: drop-shadow(0 16px 28px rgba(0, 0, 0, 0.2));
}}

.editorial-feature-card {{
    background: var(--color-card-bg);
    border: 2px solid var(--color-border);
    border-radius: 28px;
    padding: 46px 44px;
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    position: relative;
    box-shadow: 0 16px 36px rgba(15, 23, 42, 0.06);
}}

.editorial-quote-mark {{
    font-family: Georgia, serif;
    font-size: 120px;
    line-height: 0.7;
    color: var(--color-secondary);
    opacity: 0.18;
    margin-bottom: 10px;
}}

.editorial-feature-body {{
    font-size: 34px;
    font-weight: 600;
    line-height: 1.48;
    color: var(--color-text-dark);
}}

.editorial-takeaway-bar {{
    margin-top: 28px;
    background: var(--color-bg-light);
    border-left: 6px solid var(--color-accent);
    padding: 20px 24px;
    border-radius: 16px;
    display: flex;
    flex-direction: column;
    gap: 6px;
    font-size: 24px;
    font-weight: 600;
    color: var(--color-primary);
}}

.takeaway-label {{
    font-size: 17px;
    font-weight: 800;
    letter-spacing: 0.08em;
    color: var(--color-accent);
}}

/* Layout 5: CTA Closer */
.cta-recap-card {{
    background: rgba(255, 255, 255, 0.08);
    border-color: rgba(255, 255, 255, 0.16);
    border-left-color: var(--color-accent);
}}

.cta-recap-card .bento-step-title {{
    color: #FDE68A;
    font-size: 25px;
}}

.cta-recap-card .bento-step-desc,
.cta-recap-card .bento-step-text {{
    color: #F8FAFC;
    font-size: 23.5px;
}}

.cta-recap-card .bento-num-badge {{
    background: var(--color-accent);
}}

/* Adaptive Compact Density Mode (4+ bullets or high character count) */
.carousel-slide.density-compact .slide-headline {{
    font-size: 48px;
    margin-bottom: 14px;
}}
.carousel-slide.density-compact .slide-lead {{
    font-size: 25px;
    margin-bottom: 18px;
}}
.carousel-slide.density-compact .bento-stack {{
    gap: 14px;
}}
.carousel-slide.density-compact .bento-step-card {{
    padding: 18px 24px;
}}
.carousel-slide.density-compact .bento-step-title {{
    font-size: 24px;
}}
.carousel-slide.density-compact .bento-step-desc,
.carousel-slide.density-compact .bento-step-text {{
    font-size: 22px;
}}

.cta-packshot-wrap {{
    display: flex;
    justify-content: center;
    margin: 10px 0 20px 0;
}}

.cta-packshot-img {{
    max-height: 220px;
    object-fit: contain;
    filter: drop-shadow(0 18px 28px rgba(0, 0, 0, 0.45));
}}

.cta-conversion-banner {{
    margin-top: 24px;
    background: var(--color-accent);
    color: #FFFFFF;
    border-radius: 22px;
    padding: 28px 34px;
    text-align: center;
    box-shadow: 0 16px 32px rgba(0, 0, 0, 0.3);
}}

.cta-banner-kicker {{
    font-size: 19px;
    font-weight: 800;
    letter-spacing: 0.1em;
    opacity: 0.9;
    margin-bottom: 8px;
}}

.cta-banner-text {{
    font-family: var(--font-display);
    font-size: 30px;
    font-weight: 800;
    line-height: 1.3;
}}

/* Slide Footer */
.slide-footer {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-top: 24px;
    border-top: 2px solid rgba(15, 23, 42, 0.08);
    font-size: 22px;
    font-weight: 700;
    color: var(--color-text-muted);
}}

.cover-footer {{
    border-top-color: rgba(255, 255, 255, 0.14);
    color: rgba(255, 255, 255, 0.8);
}}

.swipe-cta-pill {{
    background: var(--color-accent);
    color: #FFFFFF;
    padding: 12px 26px;
    border-radius: 999px;
    font-size: 21px;
    font-weight: 800;
    letter-spacing: 0.06em;
}}

.save-share-pills {{
    font-size: 21px;
    font-weight: 800;
    letter-spacing: 0.05em;
    color: #F8FAFC;
}}

/* Native 1080x1350 Print / Headless Chrome PDF Export Rules */
@media print {{
    @page {{
        size: 11.25in 14.0625in;
        margin: 0;
    }}
    html, body {{
        width: 1080px !important;
        margin: 0 !important;
        padding: 0 !important;
        background: transparent !important;
    }}
    .studio-toolbar {{
        display: none !important;
    }}
    .carousel-viewport {{
        display: block !important;
        margin: 0 !important;
        padding: 0 !important;
        max-width: none !important;
    }}
    .slide-preview-wrapper {{
        width: 1080px !important;
        height: 1350px !important;
        border: none !important;
        border-radius: 0 !important;
        box-shadow: none !important;
        page-break-after: always !important;
        break-after: page !important;
        margin: 0 !important;
        padding: 0 !important;
    }}
    .carousel-slide {{
        transform: none !important;
        width: 1080px !important;
        height: 1350px !important;
        border-radius: 0 !important;
        box-shadow: none !important;
        margin: 0 !important;
    }}
}}
</style>
<script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js" crossorigin="anonymous"></script>
</head>
<body>

<div class="studio-toolbar">
    <div class="studio-title">
        <span>{brand_name} Carousel Studio</span>
        <span class="studio-pill">{len(slides)} SLIDES &bull; NATIVE 1080&times;1350 (4:5)</span>
    </div>
    <div class="studio-actions">
        <button class="btn btn-secondary" onclick="window.print()">1-Click LinkedIn PDF (4:5)</button>
        <button class="btn" id="export-png-btn" onclick="exportAllSlidesPNG()">1-Click Export All Slides (PNG)</button>
    </div>
</div>

<div class="carousel-viewport">
    {slides_html}
</div>

<script>
async function exportAllSlidesPNG() {{
    const btn = document.getElementById('export-png-btn');
    if (typeof html2canvas === 'undefined') {{
        window.print();
        return;
    }}
    const slides = document.querySelectorAll('.carousel-slide');
    const origText = btn.innerText;
    btn.disabled = true;
    for (let i = 0; i < slides.length; i++) {{
        btn.innerText = `Rendering Slide ${{i + 1}}/${{slides.length}}...`;
        const el = slides[i];
        const prevTransform = el.style.transform;
        el.style.transform = 'none';
        const canvas = await html2canvas(el, {{
            width: 1080,
            height: 1350,
            scale: 1,
            useCORS: true
        }});
        el.style.transform = prevTransform;
        const link = document.createElement('a');
        const num = String(i + 1).padStart(2, '0');
        link.download = `{brand_slug or 'brand'}_slide_${{num}}.png`;
        link.href = canvas.toDataURL('image/png');
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
        await new Promise(r => setTimeout(r, 250));
    }}
    btn.innerText = origText;
    btn.disabled = false;
}}
</script>
</body>
</html>
"""
    return full_html


def find_headless_browser():
    """Locates installed Google Chrome or Microsoft Edge binary for native PDF/PNG rendering."""
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("msedge"),
    ]
    for c in candidates:
        if c and os.path.isfile(c):
            return c
    return None


def export_pdf_and_pngs_via_python(html_path, pdf_path=None, slides_dir=None):
    """
    Uses Headless Chrome/Edge (--print-to-pdf) + PyMuPDF (fitz) to automatically generate:
    1. Vector 4:5 LinkedIn PDF (<name>.pdf)
    2. Exact 1080x1350 PNG slide images (<slides_dir>/slide_01.png .. slide_0N.png)
    """
    browser_bin = find_headless_browser()
    if not browser_bin:
        return None, []

    base_no_ext = os.path.splitext(os.path.abspath(html_path))[0]
    target_pdf = os.path.abspath(pdf_path or (base_no_ext + ".pdf"))
    target_slides_dir = os.path.abspath(slides_dir or (base_no_ext + "_slides"))

    file_url = "file:///" + os.path.abspath(html_path).replace("\\", "/")
    user_data_tmp = tempfile.mkdtemp(prefix="apex_chrome_")
    try:
        cmd = [
            browser_bin,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            "--virtual-time-budget=1500",
            f"--user-data-dir={user_data_tmp}",
            f"--print-to-pdf={target_pdf}",
            file_url
        ]
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
    except Exception:
        pass
    finally:
        shutil.rmtree(user_data_tmp, ignore_errors=True)

    png_files = []
    if os.path.isfile(target_pdf) and fitz is not None:
        os.makedirs(target_slides_dir, exist_ok=True)
        try:
            doc = fitz.open(target_pdf)
            for idx, page in enumerate(doc):
                rect = page.rect
                sx = 1080.0 / rect.width if rect.width else 1.3333
                sy = 1350.0 / rect.height if rect.height else 1.3333
                pix = page.get_pixmap(matrix=fitz.Matrix(sx, sy), alpha=False)
                out_png = os.path.join(target_slides_dir, f"slide_{idx + 1:02d}.png")
                pix.save(out_png)
                png_files.append(out_png)
            doc.close()
        except Exception:
            pass

    return (target_pdf if os.path.isfile(target_pdf) else None), png_files


def compile_carousel(input_path, output_path=None, brand=None, palette="default", base_dir=REPO_ROOT, export_media=True):
    """Compiles carousel markdown/json into standalone HTML, LinkedIn PDF, and 1080x1350 PNG slides."""
    slides = parse_carousel_content(input_path)
    if not slides:
        print("Error: No slide content could be parsed from source.", file=sys.stderr)
        return False

    if not brand:
        try:
            from manage_brand import get_active_brand
            brand = get_active_brand(base_dir)
        except Exception:
            brand = None

    palette_tokens = load_brand_tokens(brand, palette_name=palette, base_dir=base_dir)
    brand_name = brand.replace("-", " ").title() if brand else "Apex Brand"

    html_content = build_carousel_html(slides, palette_tokens, brand_name=brand_name, brand_slug=brand, base_dir=base_dir)

    if not output_path:
        output_path = os.path.splitext(input_path)[0] + ".html"

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)

    pdf_out, png_outs = (None, [])
    if export_media:
        pdf_out, png_outs = export_pdf_and_pngs_via_python(output_path)

    print("=" * 68)
    print("  HYBRID PYTHON + HTML/CSS CAROUSEL STUDIO: COMPILED SUCCESSFULLY")
    print("=" * 68)
    print(f"  Brand:         {brand_name}")
    print(f"  Total Slides:  {len(slides)} (Native 1080x1350 4:5 Canvas)")
    print(f"  Output HTML:   {output_path}")
    if pdf_out:
        print(f"  LinkedIn PDF:  {pdf_out}")
    if png_outs:
        print(f"  1080x1350 PNGs:{os.path.dirname(png_outs[0])} ({len(png_outs)} PNG slides)")
    print("=" * 68)
    return output_path


def main():
    parser = argparse.ArgumentParser(description="Hybrid Python + HTML/CSS Carousel Studio for Apex Marketing OS")
    parser.add_argument("input", help="Path to carousel markdown or JSON file")
    parser.add_argument("--output", "-o", help="Target output HTML file path")
    parser.add_argument("--brand", default=None, help="Brand slug for color palette and tokens (auto-detects active brand if omitted)")
    parser.add_argument("--palette", default="default", choices=["default", "editorial", "tech", "wellness", "vibrant"], help="Visual archetype palette")
    parser.add_argument("--no-media", action="store_true", help="Compile HTML only without running headless Chrome PDF/PNG export")
    parser.add_argument("--root", default=REPO_ROOT, help="Root workspace directory")
    args = parser.parse_args()

    compile_carousel(args.input, output_path=args.output, brand=args.brand, palette=args.palette, base_dir=args.root, export_media=not args.no_media)


if __name__ == "__main__":
    main()
