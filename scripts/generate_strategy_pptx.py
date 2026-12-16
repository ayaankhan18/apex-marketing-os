#!/usr/bin/env python3
"""
generate_strategy_pptx.py — Adaptive Dual-Hybrid Executive PowerPoint Generator for Apex Strategy OS
Generates boardroom-quality 16:9 widescreen presentation decks:
1. Native 16:9 widescreen canvas (13.333" x 7.5" standard PowerPoint / Google Slides / Keynote)
2. High-contrast executive card layouts (Stat Callouts, 50/50 Splits, 3-Card Matrices, Funnel Flows)
3. Corporate palettes (Default Navy, D2C Crimson, B2B Cobalt, Marketplace Emerald, Omnichannel Amber)
4. Robust UTF-8 / currency symbol handling (₹, $, %, x)
"""

import os
import sys
# Windows console UTF-8 safety
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

import re
import argparse
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Corporate Color Palettes
PALETTES = {
    "default": {
        "primary": RGBColor(15, 23, 42),        # Slate 900
        "secondary": RGBColor(30, 58, 138),     # Blue 900 / Navy
        "accent": RGBColor(234, 88, 12),        # Amber 600 / Orange
        "accent_green": RGBColor(16, 185, 129), # Emerald
        "accent_red": RGBColor(239, 68, 68),    # Crimson Red
        "bg": RGBColor(248, 250, 252),          # Slate 50 Light
        "card_bg": RGBColor(255, 255, 255),     # Pure White
        "card_sub_bg": RGBColor(241, 245, 249), # Slate 100
        "card_border": RGBColor(226, 232, 240), # Slate 200
        "text_dark": RGBColor(30, 41, 59),      # Slate 800
        "text_muted": RGBColor(100, 116, 139)   # Slate 500
    },
    "d2c": {
        "primary": RGBColor(15, 23, 42),        # Obsidian Dark
        "secondary": RGBColor(190, 18, 60),     # Rose 700 / Rich Berry
        "accent": RGBColor(225, 29, 72),        # Rose 600 / Crimson
        "accent_green": RGBColor(16, 185, 129),
        "accent_red": RGBColor(225, 29, 72),
        "bg": RGBColor(255, 255, 255),
        "card_bg": RGBColor(255, 255, 255),
        "card_sub_bg": RGBColor(255, 241, 242), # Soft Rose Tint
        "card_border": RGBColor(244, 206, 214), # Subtle Rose Border
        "text_dark": RGBColor(15, 23, 42),
        "text_muted": RGBColor(113, 113, 122)
    },
    "b2b": {
        "primary": RGBColor(15, 23, 42),        # Midnight
        "secondary": RGBColor(29, 78, 216),     # Cobalt Blue
        "accent": RGBColor(14, 165, 233),       # Sky Blue Accent
        "accent_green": RGBColor(16, 185, 129),
        "accent_red": RGBColor(239, 68, 68),
        "bg": RGBColor(248, 250, 252),
        "card_bg": RGBColor(255, 255, 255),
        "card_sub_bg": RGBColor(240, 249, 255), # Soft Sky
        "card_border": RGBColor(203, 213, 225),
        "text_dark": RGBColor(15, 23, 42),
        "text_muted": RGBColor(71, 85, 105)
    },
    "marketplace": {
        "primary": RGBColor(24, 24, 27),        # Zinc 900
        "secondary": RGBColor(5, 150, 105),     # Emerald 600
        "accent": RGBColor(245, 158, 11),       # Amber 500
        "accent_green": RGBColor(5, 150, 105),
        "accent_red": RGBColor(225, 29, 72),
        "bg": RGBColor(250, 250, 250),
        "card_bg": RGBColor(255, 255, 255),
        "card_sub_bg": RGBColor(244, 244, 245),
        "card_border": RGBColor(228, 228, 231),
        "text_dark": RGBColor(24, 24, 27),
        "text_muted": RGBColor(113, 113, 122)
    },
    "omnichannel_hybrid": {
        "primary": RGBColor(17, 24, 39),        # Charcoal
        "secondary": RGBColor(180, 83, 9),      # Amber Ochre / Warm Terracotta
        "accent": RGBColor(217, 119, 6),        # Warm Amber
        "accent_green": RGBColor(16, 185, 129),
        "accent_red": RGBColor(225, 29, 72),
        "bg": RGBColor(254, 252, 248),
        "card_bg": RGBColor(255, 255, 255),
        "card_sub_bg": RGBColor(254, 243, 199),
        "card_border": RGBColor(251, 191, 36),
        "text_dark": RGBColor(17, 24, 39),
        "text_muted": RGBColor(107, 114, 128)
    },
    "services_agency": {
        "primary": RGBColor(15, 23, 42),
        "secondary": RGBColor(109, 40, 217),    # Purple 700
        "accent": RGBColor(147, 51, 234),
        "accent_green": RGBColor(16, 185, 129),
        "accent_red": RGBColor(239, 68, 68),
        "bg": RGBColor(248, 250, 252),
        "card_bg": RGBColor(255, 255, 255),
        "card_sub_bg": RGBColor(243, 232, 255),
        "card_border": RGBColor(216, 180, 254),
        "text_dark": RGBColor(15, 23, 42),
        "text_muted": RGBColor(100, 116, 139)
    }
}


def parse_markdown_deck(md_path):
    """Parses a slide-bounded markdown file into structured slide objects with content inspection."""
    with open(md_path, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()

    raw_slides = re.split(r'\n(?:\-\-\-|\<\!\-\-\s*slide\s*\-\-\>)\n', text)
    slides_data = []

    for raw in raw_slides:
        raw = raw.strip()
        if not raw:
            continue
        lines = [l.strip() for l in raw.split("\n") if l.strip()]
        if not lines:
            continue

        title = "Strategy Slide"
        subtitle = ""
        sections = []
        current_section = {"title": "", "bullets": [], "text": []}
        is_title_slide = False

        for i, line in enumerate(lines):
            if line.startswith("# "):
                title = line.replace("# ", "").strip()
                if i == 0 and len(slides_data) == 0:
                    is_title_slide = True
            elif line.startswith("## "):
                if title == "Strategy Slide":
                    title = line.replace("## ", "").strip()
                else:
                    subtitle = line.replace("## ", "").strip()
            elif line.startswith("### "):
                if current_section["title"] or current_section["bullets"] or current_section["text"]:
                    sections.append(current_section)
                current_section = {"title": line.replace("### ", "").strip(), "bullets": [], "text": []}
            elif line.startswith("* ") or line.startswith("- ") or line.startswith("• "):
                clean_pt = re.sub(r'^[*\-•]\s*', '', line).strip()
                clean_pt = clean_pt.replace("**", "").replace("__", "")
                current_section["bullets"].append(clean_pt)
            else:
                if not subtitle and not line.startswith(">") and i == 1:
                    subtitle = line.replace("**", "").strip()
                else:
                    clean_line = line.replace(">", "").replace("**", "").strip()
                    if clean_line:
                        current_section["text"].append(clean_line)

        if current_section["title"] or current_section["bullets"] or current_section["text"]:
            sections.append(current_section)

        slides_data.append({
            "is_title_slide": is_title_slide,
            "title": title,
            "subtitle": subtitle,
            "sections": sections,
            "raw_text": raw
        })

    return slides_data


def detect_slide_layout(slide_dict):
    """
    Dynamically infers the best visual layout archetype from slide content.
    Returns: 'COVER', 'TABLE', 'STAT_TRIAD', 'SPLIT_COMPARISON', 'THREE_CARD_GRID', 'CHEVRON_FLOW', or 'EXECUTIVE_CARD'
    """
    if slide_dict["is_title_slide"]:
        return "COVER"

    raw_lower = slide_dict["raw_text"].lower()
    title_lower = slide_dict["title"].lower()
    sections = slide_dict["sections"]
    sec_titles = [sec["title"].lower() for sec in sections if sec.get("title")]

    # 0. Markdown Table Detection
    if re.search(r'\|[^\r\n]+\|[\r\n]+\|[\s:\-|]+\|[\r\n]+\|', slide_dict["raw_text"]):
        return "TABLE"

    # 1. Split Comparison Detection (2 sections or explicit contrast / prescription)
    if len(sections) == 2 or any(k in title_lower for k in ["contrast", "vs", "versus", "evidence trail"]):
        return "SPLIT_COMPARISON"

    # 2. Funnel / Roadmap Flow (TOFU / MOFU / BOFU or Phased Months)
    if any(k in raw_lower for k in ["tofu", "mofu", "bofu", "funnel"]) or any(k in t for t in sec_titles for k in ["month ", "phase ", "stage "]):
        return "CHEVRON_FLOW"

    # 3. Dedicated Market Sizing / Stat Triad (TAM / SAM / SOM)
    if any(k in title_lower for k in ["tam", "market sizing", "sizing", "market dynamics"]):
        return "STAT_TRIAD"

    # 4. 3-Card Grid (Default for 3 or more structured strategic pillars/objectives)
    if len(sections) >= 3:
        return "THREE_CARD_GRID"

    return "EXECUTIVE_CARD"


def render_cover_slide(slide, s, palette, width, height):
    # Full dark background fill
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, width, height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = palette["primary"]
    bg.line.fill.background()

    # Left decorative accent line
    accent_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.5), Inches(0.12), Inches(4.2))
    accent_bar.fill.solid()
    accent_bar.fill.fore_color.rgb = palette["accent"]
    accent_bar.line.fill.background()

    # Content Container
    tb = slide.shapes.add_textbox(Inches(1.2), Inches(1.5), width - Inches(2.0), Inches(4.2))
    tf = tb.text_frame
    tf.word_wrap = True

    # Kicker / Super-header Pill
    p_kicker = tf.paragraphs[0]
    p_kicker.text = "BOARDROOM STRATEGY & COMMERCIAL POSITIONING DOSSIER"
    p_kicker.font.size = Pt(11)
    p_kicker.font.bold = True
    p_kicker.font.color.rgb = palette["accent"]
    p_kicker.space_after = Pt(16)

    # Main Title
    p_title = tf.add_paragraph()
    p_title.text = s["title"]
    p_title.font.size = Pt(28)
    p_title.font.bold = True
    p_title.font.color.rgb = RGBColor(255, 255, 255)
    p_title.space_after = Pt(14)

    # Subtitle
    if s["subtitle"]:
        p_sub = tf.add_paragraph()
        p_sub.text = s["subtitle"]
        p_sub.font.size = Pt(14)
        p_sub.font.color.rgb = RGBColor(203, 213, 225)  # Slate 300
        p_sub.space_after = Pt(20)

    # Brand Logo on Cover (Top Right) if available
    logo_path = palette.get("logo_path")
    if logo_path and os.path.isfile(logo_path) and logo_path.lower().endswith((".png", ".jpg", ".jpeg")):
        try:
            slide.shapes.add_picture(logo_path, width - Inches(2.2), Inches(0.6), height=Inches(0.65))
        except Exception:
            pass

    # Footer Metadata
    brand_label = (palette.get("brand_name") or "APEX STRATEGY OS").upper()
    tagline_label = (palette.get("tagline") or "EXECUTIVE SPRINT").upper()
    fb = slide.shapes.add_textbox(Inches(1.2), height - Inches(1.0), width - Inches(2.0), Inches(0.5))
    ff = fb.text_frame
    fp = ff.paragraphs[0]
    fp.text = f"{brand_label}  |  {tagline_label}  |  STRATEGIC DOSSIER"
    fp.font.size = Pt(9.5)
    fp.font.bold = True
    fp.font.color.rgb = RGBColor(148, 163, 184)  # Slate 400


def render_header_strip(slide, s, palette, width, s_idx):
    # Top subtle colored accent bar
    top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, width, Inches(0.06))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = palette["accent"]
    top_bar.line.fill.background()

    # Header Box
    hb = slide.shapes.add_textbox(Inches(0.8), Inches(0.35), width - Inches(1.8), Inches(1.0))
    hf = hb.text_frame
    hf.word_wrap = True
    
    hp = hf.paragraphs[0]
    hp.text = s["title"]
    hp.font.size = Pt(22)
    hp.font.bold = True
    hp.font.color.rgb = palette["primary"]

    if s["subtitle"]:
        sp = hf.add_paragraph()
        sp.text = s["subtitle"]
        sp.font.size = Pt(11.5)
        sp.font.color.rgb = palette["text_muted"]
        sp.space_before = Pt(3)

    # Slide Number
    pn_b = slide.shapes.add_textbox(width - Inches(1.4), Inches(0.35), Inches(0.8), Inches(0.4))
    pnp = pn_b.text_frame.paragraphs[0]
    pnp.text = f"{s_idx + 1}"
    pnp.alignment = PP_ALIGN.RIGHT
    pnp.font.size = Pt(10)
    pnp.font.bold = True
    pnp.font.color.rgb = palette["text_muted"]


def render_stat_triad_slide(slide, s, palette, width, height, s_idx):
    render_header_strip(slide, s, palette, width, s_idx)

    stat_pattern = re.compile(r'(\$\s*\d+(?:,\d+)*(?:\.\d+)?\s*(?:billion|million|b|m|k)?|\d+(?:\.\d+)?%|[₹€£]\s*\d+(?:,\d+)*(?:\.\d+)?\s*(?:cr|lakh|k|m|b)?|\b\d+(?:\.\d+)?x\b)', re.IGNORECASE)

    left_margin = Inches(0.8)
    gap = Inches(0.35)
    card_width = (width - (left_margin * 2) - (gap * 2)) / 3.0
    card_top = Inches(1.5)
    card_height = Inches(5.3)

    sections = s["sections"]

    for i in range(3):
        card_left = left_margin + i * (card_width + gap)
        sec = sections[i] if i < len(sections) else {"title": f"Metric 0{i+1}", "bullets": []}
        full_text = sec.get("title", "") + " " + " ".join(sec.get("bullets", [])) + " " + " ".join(sec.get("text", []))

        # Find stat value from title or bullets
        found = stat_pattern.findall(full_text)
        stat_val = found[0].strip() if found else f"0{i+1}"

        # Outer Card
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, card_left, card_top, card_width, card_height)
        card.fill.solid()
        card.fill.fore_color.rgb = palette["card_bg"]
        card.line.color.rgb = palette["card_border"]
        card.line.width = Pt(1)

        # Top Accent Strip
        top_strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, card_left, card_top, card_width, Inches(0.06))
        top_strip.fill.solid()
        top_strip.fill.fore_color.rgb = palette["accent"]
        top_strip.line.fill.background()

        # Tag Badge
        tag = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, card_left + Inches(0.25), card_top + Inches(0.22), Inches(1.5), Inches(0.32))
        tag.fill.solid()
        tag.fill.fore_color.rgb = palette["card_sub_bg"]
        tag.line.color.rgb = palette["card_border"]
        tag.line.width = Pt(0.75)
        tag_p = tag.text_frame.paragraphs[0]
        tag_p.text = f"BENCHMARK 0{i+1}"
        tag_p.alignment = PP_ALIGN.CENTER
        tag_p.font.size = Pt(8.5)
        tag_p.font.bold = True
        tag_p.font.color.rgb = palette["secondary"]

        # Content Text Frame
        tb = slide.shapes.add_textbox(card_left + Inches(0.25), card_top + Inches(0.65), card_width - Inches(0.5), Inches(3.0))
        tf = tb.text_frame
        tf.word_wrap = True

        # Big Bold Stat
        p_stat = tf.paragraphs[0]
        p_stat.text = stat_val
        p_stat.font.size = Pt(36)
        p_stat.font.bold = True
        p_stat.font.color.rgb = palette["accent"]
        p_stat.space_after = Pt(8)

        # Context Sentence (Use section title and bullets cleanly)
        context_lines = []
        if sec.get("title"):
            context_lines.append(sec["title"])
        for b in sec.get("bullets", [])[:2]:
            context_lines.append("• " + b)

        clean_context = "\n".join(context_lines)
        p_ctx = tf.add_paragraph()
        p_ctx.text = clean_context[:160] + ("..." if len(clean_context) > 160 else "")
        p_ctx.font.size = Pt(11)
        p_ctx.font.color.rgb = palette["text_dark"]

        # "So What?" Pill Box at bottom
        pill_height = Inches(1.3)
        pill_top = card_top + card_height - pill_height - Inches(0.2)
        pill_width = card_width - Inches(0.4)

        so_what_shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, card_left + Inches(0.2), pill_top, pill_width, pill_height)
        so_what_shape.fill.solid()
        so_what_shape.fill.fore_color.rgb = palette["card_sub_bg"]
        so_what_shape.line.color.rgb = palette["card_border"]
        so_what_shape.line.width = Pt(0.75)

        sw_tb = slide.shapes.add_textbox(card_left + Inches(0.25), pill_top + Inches(0.08), pill_width - Inches(0.1), pill_height - Inches(0.12))
        sw_tf = sw_tb.text_frame
        sw_tf.word_wrap = True
        sw_p = sw_tf.paragraphs[0]
        sw_p.text = "THE 'SO WHAT?' TENSION:"
        sw_p.font.size = Pt(8.5)
        sw_p.font.bold = True
        sw_p.font.color.rgb = palette["secondary"]

        sw_p2 = sw_tf.add_paragraph()
        so_what_text = ""
        for phrase in ["so what", "implication:", "tension:", "therefore:"]:
            if phrase in full_text.lower():
                parts = re.split(phrase, full_text, flags=re.IGNORECASE)
                if len(parts) > 1:
                    so_what_text = parts[1].strip(": -*")
                    break
        if not so_what_text:
            if len(sec.get("bullets", [])) > 1:
                so_what_text = sec["bullets"][1]
            else:
                so_what_text = "Strategic Implication: Focus on unit-economics & margin defensibility."
        sw_p2.text = so_what_text[:110] + ("..." if len(so_what_text) > 110 else "")
        sw_p2.font.size = Pt(9.5)
        sw_p2.font.color.rgb = palette["text_muted"]
        sw_p2.space_before = Pt(2)


def render_split_slide(slide, s, palette, width, height, s_idx):
    render_header_strip(slide, s, palette, width, s_idx)

    left_margin = Inches(0.8)
    gap = Inches(0.4)
    card_width = (width - (left_margin * 2) - gap) / 2.0
    card_top = Inches(1.5)
    card_height = Inches(5.3)
    left_1 = left_margin
    left_2 = left_1 + card_width + gap

    left_sec = s["sections"][0] if len(s["sections"]) > 0 else {"title": "Diagnosis & Current Reality", "bullets": []}
    right_sec = s["sections"][1] if len(s["sections"]) > 1 else {"title": "Strategic Prescription & North Star", "bullets": []}

    # Left Card (Friction / Diagnosis)
    card_l = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_1, card_top, card_width, card_height)
    card_l.fill.solid()
    card_l.fill.fore_color.rgb = palette["card_bg"]
    card_l.line.color.rgb = palette["card_border"]
    card_l.line.width = Pt(1)

    top_l = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left_1, card_top, card_width, Inches(0.06))
    top_l.fill.solid()
    top_l.fill.fore_color.rgb = palette["accent_red"]
    top_l.line.fill.background()

    tag_l = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_1 + Inches(0.3), card_top + Inches(0.22), Inches(1.8), Inches(0.32))
    tag_l.fill.solid()
    tag_l.fill.fore_color.rgb = palette["card_sub_bg"]
    tag_l.line.color.rgb = palette["card_border"]
    tag_l.line.width = Pt(0.75)
    tag_l_p = tag_l.text_frame.paragraphs[0]
    tag_l_p.text = "CURRENT FRICTION"
    tag_l_p.alignment = PP_ALIGN.CENTER
    tag_l_p.font.size = Pt(8.5)
    tag_l_p.font.bold = True
    tag_l_p.font.color.rgb = palette["accent_red"]

    tb_l = slide.shapes.add_textbox(left_1 + Inches(0.3), card_top + Inches(0.65), card_width - Inches(0.6), card_height - Inches(0.85))
    tf_l = tb_l.text_frame
    tf_l.word_wrap = True
    pl = tf_l.paragraphs[0]
    pl.text = left_sec.get("title", "DIAGNOSIS")
    pl.font.size = Pt(15)
    pl.font.bold = True
    pl.font.color.rgb = palette["primary"]
    pl.space_after = Pt(10)

    all_l = left_sec.get("bullets", []) + left_sec.get("text", [])
    for b in all_l[:5]:
        p = tf_l.add_paragraph()
        p.text = "• " + b
        p.font.size = Pt(11.5)
        p.font.color.rgb = palette["text_dark"]
        p.space_before = Pt(6)

    # Right Card (Strategic Prescription)
    card_r = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_2, card_top, card_width, card_height)
    card_r.fill.solid()
    card_r.fill.fore_color.rgb = palette["card_bg"]
    card_r.line.color.rgb = palette["card_border"]
    card_r.line.width = Pt(1)

    top_r = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left_2, card_top, card_width, Inches(0.06))
    top_r.fill.solid()
    top_r.fill.fore_color.rgb = palette["secondary"]
    top_r.line.fill.background()

    tag_r = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_2 + Inches(0.3), card_top + Inches(0.22), Inches(1.8), Inches(0.32))
    tag_r.fill.solid()
    tag_r.fill.fore_color.rgb = palette["card_sub_bg"]
    tag_r.line.color.rgb = palette["card_border"]
    tag_r.line.width = Pt(0.75)
    tag_r_p = tag_r.text_frame.paragraphs[0]
    tag_r_p.text = "STRATEGIC LEVER"
    tag_r_p.alignment = PP_ALIGN.CENTER
    tag_r_p.font.size = Pt(8.5)
    tag_r_p.font.bold = True
    tag_r_p.font.color.rgb = palette["secondary"]

    tb_r = slide.shapes.add_textbox(left_2 + Inches(0.3), card_top + Inches(0.65), card_width - Inches(0.6), card_height - Inches(0.85))
    tf_r = tb_r.text_frame
    tf_r.word_wrap = True
    pr = tf_r.paragraphs[0]
    pr.text = right_sec.get("title", "STRATEGIC PRESCRIPTION")
    pr.font.size = Pt(15)
    pr.font.bold = True
    pr.font.color.rgb = palette["secondary"]
    pr.space_after = Pt(10)

    all_r = right_sec.get("bullets", []) + right_sec.get("text", [])
    for b in all_r[:5]:
        p = tf_r.add_paragraph()
        p.text = "• " + b
        p.font.size = Pt(11.5)
        p.font.color.rgb = palette["text_dark"]
        p.space_before = Pt(6)


def render_three_card_grid(slide, s, palette, width, height, s_idx):
    render_header_strip(slide, s, palette, width, s_idx)

    left_margin = Inches(0.8)
    gap = Inches(0.35)
    card_width = (width - (left_margin * 2) - (gap * 2)) / 3.0
    card_top = Inches(1.5)
    card_height = Inches(5.3)

    sections = s["sections"]
    if len(sections) < 3:
        all_b = s["sections"][0]["bullets"] if s["sections"] else []
        sections = [
            {"title": "Pillar 1", "bullets": all_b[:2]},
            {"title": "Pillar 2", "bullets": all_b[2:4]},
            {"title": "Pillar 3", "bullets": all_b[4:6]}
        ]

    for i in range(3):
        c_left = left_margin + i * (card_width + gap)
        sec = sections[i] if i < len(sections) else {"title": f"Component {i+1}", "bullets": []}

        # Card Container
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, c_left, card_top, card_width, card_height)
        card.fill.solid()
        card.fill.fore_color.rgb = palette["card_bg"]
        card.line.color.rgb = palette["card_border"]
        card.line.width = Pt(1)

        # Top Accent Strip
        accent_color = palette["secondary"] if i == 0 else (palette["accent"] if i == 1 else palette["accent_green"])
        top_strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, c_left, card_top, card_width, Inches(0.06))
        top_strip.fill.solid()
        top_strip.fill.fore_color.rgb = accent_color
        top_strip.line.fill.background()

        # Tag Badge
        tag = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, c_left + Inches(0.25), card_top + Inches(0.22), Inches(1.4), Inches(0.32))
        tag.fill.solid()
        tag.fill.fore_color.rgb = palette["card_sub_bg"]
        tag.line.color.rgb = palette["card_border"]
        tag.line.width = Pt(0.75)
        tag_p = tag.text_frame.paragraphs[0]
        tag_p.text = f"PILLAR 0{i+1}"
        tag_p.alignment = PP_ALIGN.CENTER
        tag_p.font.size = Pt(8.5)
        tag_p.font.bold = True
        tag_p.font.color.rgb = accent_color

        # Card Title
        btb = slide.shapes.add_textbox(c_left + Inches(0.25), card_top + Inches(0.65), card_width - Inches(0.5), Inches(0.75))
        btf = btb.text_frame
        btf.word_wrap = True
        bp = btf.paragraphs[0]
        bp.text = sec.get("title", f"Component {i+1}")
        bp.font.size = Pt(14)
        bp.font.bold = True
        bp.font.color.rgb = palette["primary"]

        # Card Bullets
        tb = slide.shapes.add_textbox(c_left + Inches(0.25), card_top + Inches(1.45), card_width - Inches(0.5), card_height - Inches(1.65))
        tf = tb.text_frame
        tf.word_wrap = True

        all_sec_pts = sec.get("bullets", []) + sec.get("text", [])
        first = True
        for b in all_sec_pts[:5]:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.text = "• " + b
            p.font.size = Pt(11)
            p.font.color.rgb = palette["text_dark"]
            p.space_before = Pt(6)


def render_chevron_flow(slide, s, palette, width, height, s_idx):
    render_header_strip(slide, s, palette, width, s_idx)

    default_stages = [
        ("STAGE 1: ATTRACT (TOFU)", "Discovery & Perception Shift", palette["primary"]),
        ("STAGE 2: NURTURE (MOFU)", "Consideration & Clinical Proof", palette["secondary"]),
        ("STAGE 3: CONVERT (BOFU)", "Retention & Subscription Habit", palette["accent"])
    ]

    left_margin = Inches(0.8)
    gap = Inches(0.35)
    card_width = (width - (left_margin * 2) - (gap * 2)) / 3.0
    card_top = Inches(1.5)
    card_height = Inches(5.3)

    sections = s["sections"]

    for i in range(3):
        c_left = left_margin + i * (card_width + gap)
        sec = sections[i] if i < len(sections) else {"title": f"Phase 0{i+1}", "bullets": []}

        color = palette["secondary"] if i == 0 else (palette["accent"] if i == 1 else palette["accent_green"])
        if any(k in s["title"].lower() for k in ["funnel", "messaging"]):
            st_title = default_stages[i][0]
            st_sub = sec.get("title", default_stages[i][1])
        else:
            st_title = f"PHASE 0{i+1}" if not any(k in sec.get("title", "").lower() for k in ["month", "phase", "stage"]) else sec.get("title", "").split(":")[0]
            st_sub = sec.get("title", f"Milestone 0{i+1}")
            if ":" in st_sub:
                st_sub = st_sub.split(":", 1)[1].strip()

        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, c_left, card_top, card_width, card_height)
        card.fill.solid()
        card.fill.fore_color.rgb = palette["card_bg"]
        card.line.color.rgb = palette["card_border"]
        card.line.width = Pt(1)

        banner = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, c_left, card_top, card_width, Inches(0.75))
        banner.fill.solid()
        banner.fill.fore_color.rgb = color
        banner.line.fill.background()

        btb = slide.shapes.add_textbox(c_left + Inches(0.15), card_top + Inches(0.08), card_width - Inches(0.3), Inches(0.6))
        btf = btb.text_frame
        btf.word_wrap = True
        bp = btf.paragraphs[0]
        bp.text = st_title
        bp.font.size = Pt(11)
        bp.font.bold = True
        bp.font.color.rgb = RGBColor(255, 255, 255)

        bp2 = btf.add_paragraph()
        bp2.text = st_sub[:38] + ("..." if len(st_sub) > 38 else "")
        bp2.font.size = Pt(8.5)
        bp2.font.color.rgb = palette["card_sub_bg"]

        tb = slide.shapes.add_textbox(c_left + Inches(0.2), card_top + Inches(0.95), card_width - Inches(0.4), card_height - Inches(1.15))
        tf = tb.text_frame
        tf.word_wrap = True

        pts = sec.get("bullets", []) + sec.get("text", [])
        first = True
        for pt in pts[:5]:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.text = "• " + pt
            p.font.size = Pt(11)
            p.font.color.rgb = palette["text_dark"]
            p.space_before = Pt(6)


def render_table_slide(slide, s, palette, width, height, s_idx):
    render_header_strip(slide, s, palette, width, s_idx)

    raw_lines = s["raw_text"].split("\n")
    table_lines = [l.strip() for l in raw_lines if l.strip().startswith("|") and l.strip().endswith("|")]

    if len(table_lines) < 2:
        render_executive_card_fallback(slide, s, palette, width, height, s_idx)
        return

    headers = [c.strip() for c in table_lines[0].strip("|").split("|")]
    rows_data = []
    for line in table_lines[1:]:
        if re.match(r'^[\|\s:\-]+$', line):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < len(headers):
            cells.extend([""] * (len(headers) - len(cells)))
        rows_data.append(cells[:len(headers)])

    if not rows_data:
        render_executive_card_fallback(slide, s, palette, width, height, s_idx)
        return

    display_rows = rows_data[:7]
    num_rows = len(display_rows) + 1
    num_cols = len(headers)

    left = Inches(0.8)
    top = Inches(1.5)
    tbl_width = width - Inches(1.6)
    tbl_height = Inches(5.2)

    table_shape = slide.shapes.add_table(num_rows, num_cols, left, top, tbl_width, tbl_height)
    table = table_shape.table

    for col_idx, header_text in enumerate(headers):
        cell = table.cell(0, col_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = palette["primary"]
        p = cell.text_frame.paragraphs[0]
        p.text = header_text.replace("**", "").strip()
        p.font.bold = True
        p.font.size = Pt(11)
        p.font.color.rgb = RGBColor(255, 255, 255)

    for row_idx, row_vals in enumerate(display_rows):
        bg_col = palette["card_sub_bg"] if row_idx % 2 == 1 else palette["card_bg"]
        for col_idx, val in enumerate(row_vals):
            cell = table.cell(row_idx + 1, col_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg_col
            p = cell.text_frame.paragraphs[0]
            p.text = val.replace("**", "").replace("*", "").strip()
            p.font.size = Pt(10)
            p.font.color.rgb = palette["text_dark"]


def render_executive_card_fallback(slide, s, palette, width, height, s_idx):
    render_header_strip(slide, s, palette, width, s_idx)

    # Route dynamically if multiple sections
    if len(s["sections"]) == 2:
        render_split_slide(slide, s, palette, width, height, s_idx)
        return
    elif len(s["sections"]) >= 3:
        render_three_card_grid(slide, s, palette, width, height, s_idx)
        return

    left = Inches(0.8)
    card_width = width - (left * 2)
    card_top = Inches(1.5)
    card_height = Inches(5.3)

    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, card_top, card_width, card_height)
    card.fill.solid()
    card.fill.fore_color.rgb = palette["card_bg"]
    card.line.color.rgb = palette["card_border"]
    card.line.width = Pt(1)

    top_strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, card_top, card_width, Inches(0.06))
    top_strip.fill.solid()
    top_strip.fill.fore_color.rgb = palette["secondary"]
    top_strip.line.fill.background()

    tb = slide.shapes.add_textbox(left + Inches(0.4), card_top + Inches(0.4), card_width - Inches(0.8), card_height - Inches(0.8))
    tf = tb.text_frame
    tf.word_wrap = True

    first = True
    for sec in s["sections"]:
        if sec["title"]:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.text = sec["title"]
            p.font.size = Pt(15)
            p.font.bold = True
            p.font.color.rgb = palette["primary"]
            p.space_before = Pt(10)

        for b in sec["bullets"]:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.text = "• " + b
            p.font.size = Pt(11.5)
            p.font.color.rgb = palette["text_dark"]
            p.space_before = Pt(6)

        for t in sec["text"]:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.text = t
            p.font.size = Pt(11.5)
            p.font.color.rgb = palette["text_muted"]
            p.space_before = Pt(4)


def hex_to_rgb_color(hex_str):
    if not hex_str:
        return None
    h = hex_str.strip().lstrip("#")
    if len(h) == 6 and all(c in "0123456789abcdefABCDEF" for c in h):
        return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))
    return None


def resolve_brand_pptx_palette(palette_name="default", brand_slug=None, base_dir=REPO_ROOT):
    import json
    palette = PALETTES.get(palette_name, PALETTES["default"]).copy()
    if not brand_slug:
        try:
            from manage_brand import get_active_brand
            brand_slug = get_active_brand(base_dir)
        except Exception:
            brand_slug = None
    if not brand_slug:
        return palette

    palette["brand_name"] = brand_slug.replace("-", " ").title()
    brand_dir = os.path.join(base_dir, "brands", brand_slug)
    brand_md = os.path.join(brand_dir, "brand.md")
    if os.path.exists(brand_md):
        try:
            txt = open(brand_md, "r", encoding="utf-8", errors="ignore").read()
            hexes = re.findall(r'#([A-Fa-f0-9]{6})\b', txt)
            if hexes:
                c0 = hex_to_rgb_color(hexes[0])
                if c0:
                    palette["primary"] = c0
                if len(hexes) > 1:
                    c1 = hex_to_rgb_color(hexes[1])
                    if c1:
                        palette["secondary"] = c1
                if len(hexes) > 2:
                    c2 = hex_to_rgb_color(hexes[2])
                    if c2:
                        palette["accent"] = c2
            m_tag = re.search(r'\|\s*Brand Footer Tagline\s*\|\s*`?([^|\n`]+)`?', txt)
            if m_tag and "[" not in m_tag.group(1):
                palette["tagline"] = m_tag.group(1).strip()
        except Exception:
            pass

    settings_p = os.path.join(brand_dir, "settings.json")
    if os.path.exists(settings_p):
        try:
            sdata = json.load(open(settings_p, "r", encoding="utf-8"))
            if sdata.get("brand_name"):
                palette["brand_name"] = sdata["brand_name"]
            dt = sdata.get("design_tokens", {})
            for k in ("primary", "secondary", "accent"):
                rgb = hex_to_rgb_color(dt.get(k, ""))
                if rgb:
                    palette[k] = rgb
            if dt.get("tagline"):
                palette["tagline"] = dt["tagline"]
        except Exception:
            pass

    user_brand_ref = os.path.join(os.path.expanduser("~/Downloads/Apex User"), "reference", brand_slug, "brand")
    for ldir in (os.path.join(brand_dir, "assets"), user_brand_ref):
        if os.path.exists(ldir):
            for fn in os.listdir(ldir):
                if fn.lower().startswith("logo.") and fn.lower().endswith((".png", ".jpg", ".jpeg")):
                    palette["logo_path"] = os.path.join(ldir, fn)
                    break
        if palette.get("logo_path"):
            break

    return palette


def build_presentation(slides_data, output_path, palette_name="default", template_pptx=None, brand_slug=None, base_dir=REPO_ROOT):
    palette = resolve_brand_pptx_palette(palette_name, brand_slug=brand_slug, base_dir=base_dir)

    prs = Presentation()
    slide_width = Inches(13.333)
    slide_height = Inches(7.5)
    prs.slide_width = slide_width
    prs.slide_height = slide_height

    blank_layout = prs.slide_layouts[6] if len(prs.slide_layouts) > 6 else prs.slide_layouts[0]

    for s_idx, s in enumerate(slides_data):
        slide = prs.slides.add_slide(blank_layout)
        layout_type = detect_slide_layout(s)

        if layout_type == "COVER":
            render_cover_slide(slide, s, palette, slide_width, slide_height)
        elif layout_type == "TABLE":
            render_table_slide(slide, s, palette, slide_width, slide_height, s_idx)
        elif layout_type == "STAT_TRIAD":
            render_stat_triad_slide(slide, s, palette, slide_width, slide_height, s_idx)
        elif layout_type == "SPLIT_COMPARISON":
            render_split_slide(slide, s, palette, slide_width, slide_height, s_idx)
        elif layout_type == "THREE_CARD_GRID":
            render_three_card_grid(slide, s, palette, slide_width, slide_height, s_idx)
        elif layout_type == "CHEVRON_FLOW":
            render_chevron_flow(slide, s, palette, slide_width, slide_height, s_idx)
        else:
            render_executive_card_fallback(slide, s, palette, slide_width, slide_height, s_idx)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    prs.save(output_path)
    print(f"Successfully generated adaptive presentation: {output_path} ({len(slides_data)} slides)")
    return output_path


def main():
    parser = argparse.ArgumentParser(description="Adaptive Dual-Hybrid Executive PowerPoint Generator")
    parser.add_argument("deck", nargs="?", help="Path to markdown presentation deck file")
    parser.add_argument("--deck", dest="deck_opt", help="Path to markdown presentation deck file")
    parser.add_argument("--output", help="Path to output .pptx file")
    parser.add_argument("--palette", choices=["default", "d2c", "b2b", "marketplace", "omnichannel_hybrid", "services_agency"], default="default", help="Corporate color palette")
    parser.add_argument("--template", help="Master .pptx template to inherit styling from")
    args = parser.parse_args()

    deck_path = args.deck or args.deck_opt
    if not deck_path:
        parser.print_help()
        sys.exit(1)

    out_p = args.output or os.path.splitext(deck_path)[0] + ".pptx"
    slides = parse_markdown_deck(deck_path)
    if not slides:
        print("Error: No slides parsed from input markdown deck.", file=sys.stderr)
        sys.exit(1)

    build_presentation(slides, out_p, palette_name=args.palette, template_pptx=args.template)


if __name__ == "__main__":
    main()
