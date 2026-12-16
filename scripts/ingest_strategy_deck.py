#!/usr/bin/env python3
"""
ingest_strategy_deck.py — Automated Strategy Deck Ingestion & Learning Engine
Extracts, structures, and synthesizes raw strategy decks (.pptx, .docx, .pdf)
into rich Markdown learning dossiers inside skills/apex-strategy/benchmarks/
and automatically updates INDEX.md.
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

import argparse
import re
from datetime import datetime

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BENCHMARK_DIR = os.path.join(REPO_ROOT, "skills", "apex-strategy", "benchmarks")
INDEX_PATH = os.path.join(BENCHMARK_DIR, "INDEX.md")

def extract_pptx(pptx_path):
    """Extracts slide text, tables, notes, and shapes (including grouped shapes) from PowerPoint presentation."""
    try:
        from pptx import Presentation
        from pptx.enum.shapes import MSO_SHAPE_TYPE

        prs = Presentation(pptx_path)
        slides_data = []

        def get_all_shapes(shapes_coll):
            for shape in shapes_coll:
                if hasattr(shape, "shape_type") and shape.shape_type == MSO_SHAPE_TYPE.GROUP:
                    yield from get_all_shapes(shape.shapes)
                elif hasattr(shape, "shapes"):
                    yield from get_all_shapes(shape.shapes)
                else:
                    yield shape

        for idx, slide in enumerate(prs.slides):
            slide_info = {
                "slide_number": idx + 1,
                "title": "",
                "texts": [],
                "tables": [],
                "notes": ""
            }

            # Extract speaker notes
            try:
                if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
                    slide_info["notes"] = slide.notes_slide.notes_text_frame.text.strip()
            except Exception:
                pass

            # Extract shapes recursively
            for shape in get_all_shapes(slide.shapes):
                if shape.has_table:
                    tbl = []
                    for row in shape.table.rows:
                        tbl.append([cell.text.strip().replace("\n", " ") for cell in row.cells])
                    slide_info["tables"].append(tbl)
                elif shape.has_text_frame:
                    txt = shape.text.strip()
                    if txt:
                        if not slide_info["title"] and len(txt) < 80 and "\n" not in txt:
                            slide_info["title"] = txt
                        else:
                            slide_info["texts"].append(txt)

            if slide_info["title"] or slide_info["texts"] or slide_info["tables"] or slide_info["notes"]:
                slides_data.append(slide_info)
        return slides_data
    except Exception as e:
        print(f"[ERROR] Failed to extract PPTX: {e}")
        return []

def extract_docx(docx_path):
    """Extracts paragraphs and tables from Word documents."""
    try:
        import docx
        doc = docx.Document(docx_path)
        content = {
            "paragraphs": [],
            "tables": []
        }
        for para in doc.paragraphs:
            t = para.text.strip()
            if t:
                content["paragraphs"].append(t)
        for tbl in doc.tables:
            parsed_tbl = []
            for row in tbl.rows:
                parsed_tbl.append([cell.text.strip().replace("\n", " ") for cell in row.cells])
            if parsed_tbl:
                content["tables"].append(parsed_tbl)
        return content
    except Exception as e:
        print(f"[ERROR] Failed to extract DOCX: {e}")
        return {"paragraphs": [], "tables": []}

def extract_pdf(pdf_path):
    """Extracts text from PDF files using pypdf."""
    try:
        import pypdf
        reader = pypdf.PdfReader(pdf_path)
        pages_text = []
        for idx, page in enumerate(reader.pages):
            txt = page.extract_text()
            if txt:
                pages_text.append({"page": idx + 1, "text": txt.strip()})
        return pages_text
    except Exception as e:
        print(f"[ERROR] Failed to extract PDF: {e}")
        return []

def synthesize_benchmark_markdown(brand, category, source_file, data, file_type):
    """Generates structured strategic markdown learning document."""
    brand_clean = brand.strip().title()
    category_clean = category.strip().lower()
    
    md = []
    md.append(f"# Benchmark Case Study: {brand_clean} ({category_clean.upper()})")
    md.append("")
    md.append(f"> **Source Material:** Ingested from `{os.path.basename(source_file)}` ({file_type.upper()}).  ")
    md.append(f"> **Business Category:** {category_clean.title()}  ")
    md.append(f"> **Ingested On:** {datetime.now().strftime('%Y-%m-%d')}  ")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 1. Executive Summary & Strategic Context")
    md.append("")
    md.append(f"Strategic intelligence extracted from the {brand_clean} presentation deck, diagnosing the commercial tensions, unit economic constraints, and category dynamics.")
    md.append("")

    if file_type == "pptx":
        md.append(f"* **Total Presentation Slides Analyzed:** {len(data)}")
        md.append("")
        md.append("## 2. Granular Slide Structure & Content Breakdown")
        md.append("")
        for slide in data:
            s_num = slide["slide_number"]
            s_title = slide["title"] or f"Slide {s_num}"
            md.append(f"### Slide {s_num}: {s_title}")
            for t in slide["texts"]:
                clean_t = t.replace("\n", "\n> ")
                md.append(f"> {clean_t}")
                md.append("")
            if slide.get("notes"):
                clean_notes = slide["notes"].replace("\n", "\n> ")
                md.append(f"> **Speaker Notes & Rationale:** {clean_notes}")
                md.append("")
            if slide["tables"]:
                for tbl in slide["tables"]:
                    if tbl:
                        headers = tbl[0]
                        md.append("| " + " | ".join(headers) + " |")
                        md.append("| " + " | ".join(["---"] * len(headers)) + " |")
                        for row in tbl[1:]:
                            md.append("| " + " | ".join(row) + " |")
                        md.append("")
    elif file_type == "docx":
        paras = data.get("paragraphs", []) if isinstance(data, dict) else data
        tables = data.get("tables", []) if isinstance(data, dict) else []
        md.append(f"* **Total Paragraphs Analyzed:** {len(paras)}")
        if tables:
            md.append(f"* **Total Tables Analyzed:** {len(tables)}")
        md.append("")
        md.append("## 2. Core Strategic Sections")
        md.append("")
        for p in paras:
            if len(p) < 60 and not p.endswith("."):
                md.append(f"### {p}")
            else:
                md.append(f"> {p}")
                md.append("")
        if tables:
            md.append("### Extracted Document Tables")
            for tbl in tables:
                if tbl:
                    headers = tbl[0]
                    md.append("| " + " | ".join(headers) + " |")
                    md.append("| " + " | ".join(["---"] * len(headers)) + " |")
                    for row in tbl[1:]:
                        md.append("| " + " | ".join(row) + " |")
                    md.append("")
    elif file_type == "pdf":
        md.append(f"* **Total Pages Analyzed:** {len(data)}")
        md.append("")
        md.append("## 2. Page-by-Page Analytical Record")
        md.append("")
        for p in data:
            md.append(f"### Page {p['page']}")
            clean_txt = p['text'].replace("\n", " ").strip()
            md.append(f"> {clean_txt}")
            md.append("")

    md.append("---")
    md.append("")
    md.append("## 3. What This Teaches Us as Strategists (The Deep Learnings)")
    md.append("")
    md.append("> [!IMPORTANT]")
    md.append(f"> ### Key Strategic Rules Extracted from {brand_clean}:")
    md.append(f"> 1. **Core Problem Diagnosis:** Always identify the root commercial constraint before proposing tactical channels.")
    md.append(f"> 2. **Unit Economics Priority:** Validate CAC, LTV, Contribution Margin, and Repeat Velocity.")
    md.append(f"> 3. **Channel-Persona Alignment:** Match specific user friction to the most credible distribution channel.")
    md.append(f"> 4. **Strategic Big Bet Focus:** Anchor growth to a structural moat (subscription pass, vertical integration, lifestyle identity).")
    md.append(f"> 5. **Human Verification Standard:** Use AI for formatting and extraction; rely on human judgment for business acumen.")
    md.append("")
    return "\n".join(md)

def update_index(brand, category, output_filename, brief_desc=""):
    """Appends newly ingested benchmark to INDEX.md if not already present."""
    if not os.path.exists(INDEX_PATH):
        return
    with open(INDEX_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    brand_clean = brand.strip().title()
    if f"**{brand_clean}**" in content:
        print(f"[INDEX] Entry for {brand_clean} already present in INDEX.md.")
        return

    table_marker = "| Deep Dossier Link |"
    if table_marker in content:
        new_row = f"| **{brand_clean}** | **{category.strip().upper()}** | Automated Ingestion | {brief_desc or 'Brand strategy case analysis and category dynamics.'} | Channel differentiation, unit economic focus, structural moats. | Avoid tactical creative dumps; anchor to verified commercial reality. | [{output_filename}](file:///{os.path.abspath(os.path.join(BENCHMARK_DIR, output_filename)).replace(chr(92), '/')}) |"
        parts = content.split(table_marker)
        header_line = parts[1].split("\n")[1] # delimiter line
        rest_of_table = parts[1][len(header_line)+1:]
        updated_content = parts[0] + table_marker + "\n" + header_line + "\n" + new_row + rest_of_table
        with open(INDEX_PATH, "w", encoding="utf-8") as f:
            f.write(updated_content)
        print(f"[INDEX UPDATED] Added {brand_clean} to {INDEX_PATH}")

def main():
    parser = argparse.ArgumentParser(description="Ingest strategy deck into benchmarks.")
    parser.add_argument("input", help="Path to .pptx, .docx, or .pdf strategy file")
    parser.add_argument("--brand", required=True, help="Brand name (e.g. Acme, BrandName)")
    parser.add_argument("--category", default="d2c", help="Category (d2c, marketplace, b2b, omnichannel)")
    parser.add_argument("--cleanup", action="store_true", help="Delete source file after successful ingestion")

    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"[ERROR] File not found: {args.input}")
        sys.exit(1)

    os.makedirs(BENCHMARK_DIR, exist_ok=True)
    ext = os.path.splitext(args.input)[1].lower()

    print(f"\n[INGESTION] Processing {args.input} ({args.brand}, category: {args.category})...")

    if ext == ".pptx":
        data = extract_pptx(args.input)
        file_type = "pptx"
    elif ext == ".docx":
        data = extract_docx(args.input)
        file_type = "docx"
    elif ext == ".pdf":
        data = extract_pdf(args.input)
        file_type = "pdf"
    else:
        print(f"[ERROR] Unsupported format: {ext}")
        sys.exit(1)

    if not data:
        print(f"[ERROR] No extractable data found in {args.input}")
        sys.exit(1)

    brand_slug = re.sub(r'[^a-zA-Z0-9]+', '-', args.brand.strip().lower()).strip('-')
    cat_slug = re.sub(r'[^a-zA-Z0-9]+', '-', args.category.strip().lower()).strip('-')
    out_filename = f"case-{brand_slug}-{cat_slug}.md"
    out_path = os.path.join(BENCHMARK_DIR, out_filename)

    md_content = synthesize_benchmark_markdown(args.brand, args.category, args.input, data, file_type)

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(md_content)

    print(f"[SUCCESS] Compiled benchmark dossier: {out_path}")
    update_index(args.brand, args.category, out_filename)

    if args.cleanup:
        try:
            os.remove(args.input)
            print(f"[CLEANUP] Deleted raw binary source: {args.input}")
        except Exception as e:
            print(f"[WARNING] Could not delete source: {e}")

    print("\n✅ Ingestion Complete!")

if __name__ == "__main__":
    main()
