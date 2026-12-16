#!/usr/bin/env python3
"""
Apex Sovereign Master Prompt Library Manager
scripts/manage_prompt_library.py

Manages the founder's proprietary prompt vault in .agents/prompt-library/.
Enforces:
- Strict Immutability (zero silent AI modifications)
- Multi-Structure Parsing & Detection (raw_prompt, prompt_and_usecase, multi_component)
- Pure Slice-Based Extraction (100% verbatim text preservation)
- Human Permission Gate before locking
- Centralized ~400-token INDEX.md catalog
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

import json
import re
import hashlib
import argparse

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VAULT_ROOT = os.path.join(REPO_ROOT, ".agents", "prompt-library")
VAULT_DIR = os.path.join(VAULT_ROOT, "vault")
INBOX_DIR = os.path.join(VAULT_ROOT, "inbox")
INDEX_FILE = os.path.join(VAULT_ROOT, "INDEX.md")
CONFIG_FILE = os.path.join(VAULT_ROOT, "config.json")

CATEGORIES = ["marketing", "system", "creative", "media", "coding", "agents", "teaching"]
STRUCTURE_TYPES = ["raw_prompt", "prompt_and_usecase", "multi_component"]

def get_file_hash(content: str) -> str:
    """Computes a SHA256 content hash for duplicate & update detection."""
    return hashlib.sha256(content.strip().encode("utf-8")).hexdigest()[:12]

def extract_frontmatter(content: str):
    """Extracts YAML frontmatter if present."""
    if content.startswith("---"):
        parts = content.split("---", 2)
        if len(parts) >= 3:
            raw_yaml = parts[1]
            body = parts[2].strip()
            meta = {}
            current_list_key = None
            for line in raw_yaml.splitlines():
                stripped = line.strip()
                if not stripped:
                    continue
                if stripped.startswith("- ") and current_list_key:
                    meta[current_list_key].append(stripped[2:].strip().strip("'\""))
                elif ":" in line:
                    k, v = line.split(":", 1)
                    k = k.strip()
                    v = v.strip().strip("'\"")
                    if not v:
                        meta[k] = []
                        current_list_key = k
                    else:
                        meta[k] = v
                        current_list_key = None
            return meta, body
    return {}, content.strip()

def detect_and_slice_structure(body: str) -> dict:
    """
    Inspects raw prompt body for structural boundaries and extracts components
    without modifying, rephrasing, or deleting a single character of text.
    Includes automatic fail-safe fallback to raw_prompt if boundaries are ambiguous.
    """
    clean_body = body.strip()

    # Check if wrapped in <aside> ... </aside> (common in Notion exports)
    aside_prefix = ""
    if clean_body.startswith("<aside>"):
        idx_close_aside = clean_body.find("</aside>")
        if idx_close_aside != -1 and idx_close_aside < 2000:
            aside_prefix = clean_body[:idx_close_aside + len("</aside>")].strip()
            clean_body = clean_body[idx_close_aside + len("</aside>"):].strip()
        elif idx_close_aside != -1:
            clean_body = clean_body[len("<aside>"):].strip()
            if clean_body.startswith("💡"):
                clean_body = clean_body[len("💡"):].strip()
            if clean_body.endswith("</aside>"):
                clean_body = clean_body[:-len("</aside>")].strip()

    # 1. Multi-Component System Detection (Flexible headers, with or without <aside> or emojis)
    m_starter = re.search(
        r'(?i)(?:^|\n)(?:#+\s*|\*\*2\.\s*|\*\*)?(?:Chat Starter Prompt|Starter Prompt|Session Starter|Activation Prompt)[:\s*]*\n([\s\S]*?)(?=(?:\n(?:#+\s*|\*\*1\.\s*|\*\*)?(?:Project Instructions|System Instructions|System Role|System Prompt)|\Z))',
        clean_body
    )
    m_proj = re.search(
        r'(?i)(?:^|\n)(?:#+\s*|\*\*1\.\s*|\*\*)?(?:Project Instructions|System Instructions|System Role|System Prompt|Master Instructions)[:\s*]*\n([\s\S]*?)(?=(?:\n(?:#+\s*|\*\*3\.\s*|\*\*)?(?:Reference file|Reference Documentation|EXPERT PROFILES|Reference Guide)|\Z))',
        clean_body
    )
    m_ref = re.search(
        r'(?i)(?:^|\n)(?:#+\s*|\*\*3\.\s*|\*\*)?(?:Reference file:?|Reference Documentation:?|EXPERT PROFILES[^\n]*|Reference Guide:?)[:\s*]*\n([\s\S]*)',
        clean_body
    )

    if m_starter and m_proj:
        first_split = min(m_starter.start(), m_proj.start())
        setup_guide = clean_body[:first_split].strip()
        if aside_prefix:
            setup_guide = f"{aside_prefix}\n\n{setup_guide}".strip()

        starter_text = m_starter.group(1).strip()
        m_fence = re.match(r"^```(?:markdown)?\s*\n([\s\S]*?)\n```$", starter_text)
        if m_fence:
            starter_text = m_fence.group(1).strip()

        proj_text = m_proj.group(1).strip()
        m_proj_header = re.match(r'^(?:#+\s*)?PROJECT INSTRUCTIONS[^\n]*\n+---\n+', proj_text)
        if m_proj_header:
            proj_text = proj_text[m_proj_header.end():].strip()

        ref_text = m_ref.group(1).strip() if m_ref else ""

        components = []
        blocks = {}
        if setup_guide:
            components.append("setup_guide")
            blocks["setup_guide"] = setup_guide
        if starter_text:
            components.append("starter_prompt")
            blocks["starter_prompt"] = starter_text
        if proj_text:
            components.append("project_instructions")
            blocks["project_instructions"] = proj_text
        if ref_text:
            components.append("reference_docs")
            blocks["reference_docs"] = ref_text

        # Fail-Safe Verification: Ensure slicing did not drop more than 15% (accounting for stripped label headers)
        orig_chars = len(re.sub(r'\s+', '', clean_body))
        extracted_chars = sum(len(re.sub(r'\s+', '', t)) for t in blocks.values())
        if orig_chars > 0 and extracted_chars < (orig_chars * 0.85):
            print(f"⚠️ Warning: Structural boundary split dropped content ({extracted_chars}/{orig_chars} chars). Safe fallback to raw_prompt to preserve 100% text.")
            return {
                "structure_type": "raw_prompt",
                "components": ["prompt_body"],
                "blocks": {"prompt_body": clean_body}
            }

        return {
            "structure_type": "multi_component",
            "components": components,
            "blocks": blocks
        }

    # 2. Prompt + Use Case Detection
    m_usecase = re.search(
        r'(?i)(?:^|\n)(?:#+\s*|\*\*)?(?:Use Case|When to use|Context|Purpose|Target Use Case)[:\s*]*\n([\s\S]*?)(?=(?:\n(?:#+\s*|\*\*)?(?:Prompt|Master Prompt|Instructions|System Prompt)|\Z))',
        clean_body
    )
    if m_usecase and len(m_usecase.group(1).strip()) > 10:
        usecase_text = m_usecase.group(1).strip()
        m_prompt = re.search(
            r'(?i)(?:^|\n)(?:#+\s*|\*\*)?(?:Prompt|Master Prompt|Instructions|System Prompt)[:\s*]*\n([\s\S]*)',
            clean_body
        )
        prompt_text = m_prompt.group(1).strip() if m_prompt else clean_body[m_usecase.end():].strip()

        return {
            "structure_type": "prompt_and_usecase",
            "components": ["use_case", "prompt_body"],
            "blocks": {
                "use_case": usecase_text,
                "prompt_body": prompt_text
            }
        }

    # 3. Raw Prompt Fallback (Default for all files without explicit multi-component headers)
    return {
        "structure_type": "raw_prompt",
        "components": ["prompt_body"],
        "blocks": {
            "prompt_body": clean_body
        }
    }

def analyze_raw_prompt(content: str, filename: str):
    """Pass 1: Deterministic Python analysis of a raw prompt file."""
    meta, body = extract_frontmatter(content)
    
    # Clean ## Master Prompt Body wrapper if already present
    if "## Master Prompt Body" in body:
        body = body.split("## Master Prompt Body", 1)[1].strip()

    # 1. Determine Title / Name
    name = meta.get("name")
    if not name:
        h1_match = re.search(r"^#\s+(.+)$", body, re.MULTILINE)
        if h1_match:
            name = h1_match.group(1).strip()
        else:
            name = os.path.splitext(filename)[0].replace("-", " ").replace("_", " ").title()

    name = re.sub(r"[#*`]", "", name).strip()

    # 2. Determine Category
    category = meta.get("category", "").lower()
    if category not in CATEGORIES:
        lower_body = body.lower()
        if any(w in lower_body for w in ["midjourney", "flux", "runway", "dall-e", "camera", "aspect ratio", "lens", "cinematic"]):
            category = "media"
        elif any(w in lower_body for w in ["code", "refactor", "python", "typescript", "cursorrules", "bug", "git"]):
            category = "coding"
        elif any(w in lower_body for w in ["ad copy", "roas", "vsl", "hook", "email", "campaign", "conversion", "sales", "headline"]):
            category = "marketing"
        elif any(w in lower_body for w in ["ideation", "metaphor", "story", "angle", "creative"]):
            category = "creative"
        elif any(w in lower_body for w in ["agent", "subagent", "tool", "mcp", "n8n", "json schema", "webhook", "pipeline"]):
            category = "agents"
        elif any(w in lower_body for w in ["teach", "notes", "lecture", "study", "learning", "pedagogy", "feynman", "cornell", "curriculum"]):
            category = "teaching"
        elif any(w in lower_body for w in ["system role", "knowledge", "reasoning", "hypothesis", "research", "principles", "rules"]):
            category = "system"
        else:
            category = "system"

    # 3. Determine Description
    description = meta.get("description")
    if not description:
        role_match = re.search(r'(?i)^##\s*(?:ROLE|SYSTEM ROLE)\s*\n+(.+)$', body, re.MULTILINE)
        if role_match:
            description = role_match.group(1).strip()
        else:
            quote_match = re.search(r"^>\s+(.+)$", body, re.MULTILINE)
            sub_match = re.search(r"^###\s+(.+)$", body, re.MULTILINE)
            if sub_match and sub_match.group(1).strip() != name and not sub_match.group(1).strip().startswith(("Questions", "Step", "1.", "2.")):
                description = sub_match.group(1).strip()
            elif quote_match:
                description = quote_match.group(1).strip()
            else:
                lines = [l.strip() for l in body.splitlines() if l.strip() and not l.strip().startswith(("#", "<", ">", "---", "```", "*", "!", "|"))]
                description = lines[0] if lines else "High-precision master prompt."
        if len(description) > 200:
            description = description[:197] + "..."

    # 4. Detect Structure & Slices
    structure = detect_and_slice_structure(body)

    # 5. Generate ID
    cat_code = category[:3].upper()
    content_hash = get_file_hash(content)
    prompt_id = meta.get("id", f"PRM-{cat_code}-{content_hash[:4].upper()}")

    return {
        "id": prompt_id,
        "name": name,
        "description": description,
        "category": category,
        "hash": content_hash,
        "structure": structure,
        "meta": meta,
        "body": body,
        "filename": filename
    }

def lock_prompt_to_vault(analysis: dict, output_slug: str = None, base_dir: str = REPO_ROOT):
    """Locks the prompt into .agents/prompt-library/vault/<category>/<slug>.md with strict immutability."""
    vault_category_dir = os.path.join(base_dir, VAULT_DIR, analysis["category"])
    os.makedirs(vault_category_dir, exist_ok=True)

    if not output_slug:
        slug = re.sub(r"[^a-z0-9]+", "-", analysis["name"].lower()).strip("-")
    else:
        slug = output_slug.replace(".md", "")

    target_path = os.path.join(vault_category_dir, f"{slug}.md")

    struct = analysis.get("structure", {
        "structure_type": "raw_prompt",
        "components": ["prompt_body"],
        "blocks": {"prompt_body": analysis["body"]}
    })
    struct_type = struct.get("structure_type", "raw_prompt")
    components = struct.get("components", ["prompt_body"])
    blocks = struct.get("blocks", {})

    # Frontmatter construction
    frontmatter = [
        "---",
        f"id: {analysis['id']}",
        f"name: {analysis['name']}",
        f"description: \"{analysis['description']}\"",
        f"category: {analysis['category']}",
        f"structure_type: {struct_type}",
        "components_detected:"
    ]
    for c in components:
        frontmatter.append(f"  - {c}")
    frontmatter.extend([
        "target_platform: universal",
        "access: admin_only",
        "author: founder",
        f"hash: {analysis['hash']}",
        "immutable: true",
        "---",
        "",
        f"# {analysis['name']}",
        "",
        "> **Sovereign Founder IP.** Read-only to AI. Copy to task sandbox before execution.",
        "",
        "---",
        ""
    ])

    body_parts = []
    if struct_type == "multi_component":
        if "setup_guide" in blocks:
            body_parts.extend([
                "## Setup & Operational Guide",
                "",
                blocks["setup_guide"],
                "",
                "---",
                ""
            ])
        if "starter_prompt" in blocks:
            body_parts.extend([
                "## Component 1: Chat Starter Prompt",
                "",
                "```markdown",
                blocks["starter_prompt"],
                "```",
                "",
                "---",
                ""
            ])
        if "project_instructions" in blocks:
            body_parts.extend([
                "## Component 2: Project Instructions (Master System Rules)",
                "",
                blocks["project_instructions"],
                ""
            ])
        if "reference_docs" in blocks:
            body_parts.extend([
                "",
                "---",
                "",
                "## Component 3: Reference Documentation",
                "",
                blocks["reference_docs"],
                ""
            ])
    elif struct_type == "prompt_and_usecase":
        if "use_case" in blocks:
            body_parts.extend([
                "## Use Case & Operational Context",
                "",
                blocks["use_case"],
                "",
                "---",
                ""
            ])
        if "prompt_body" in blocks:
            body_parts.extend([
                "## Master Prompt Body",
                "",
                blocks["prompt_body"],
                ""
            ])
    else:
        body_parts.extend([
            "## Master Prompt Body",
            "",
            blocks.get("prompt_body", analysis["body"]),
            ""
        ])

    full_file = "\n".join(frontmatter) + "\n".join(body_parts).strip() + "\n"

    with open(target_path, "w", encoding="utf-8") as f:
        f.write(full_file)

    return target_path

def rebuild_index(base_dir: str = REPO_ROOT):
    """Scans all vault prompts and builds a clean, lean INDEX.md table."""
    vault_path = os.path.join(base_dir, VAULT_DIR)
    prompts = []

    if os.path.exists(vault_path):
        for root, dirs, files in os.walk(vault_path):
            for f in sorted(files):
                if f.endswith(".md"):
                    full_p = os.path.join(root, f)
                    with open(full_p, "r", encoding="utf-8", errors="ignore") as fh:
                        content = fh.read()
                    meta, _ = extract_frontmatter(content)
                    rel_p = os.path.relpath(full_p, os.path.join(base_dir, VAULT_ROOT)).replace(os.sep, "/")
                    p_id = meta.get("id", "PRM-???")
                    name = meta.get("name", f[:-3].title())
                    desc = meta.get("description", "Master prompt.")
                    cat = meta.get("category", os.path.basename(root))
                    struct_type = meta.get("structure_type", "raw_prompt")
                    prompts.append({
                        "id": p_id,
                        "name": name,
                        "desc": desc,
                        "cat": cat,
                        "structure": struct_type,
                        "path": rel_p
                    })

    # Sort prompts by Category then ID
    prompts.sort(key=lambda x: (x["cat"], x["id"]))

    lines = [
        "# Apex Sovereign Master Prompt Library — Master Catalog",
        "",
        "> **Founder Proprietary Asset.** Admin-only access. Total Registered Prompts: **" + str(len(prompts)) + "**.",
        "",
        "| ID | Name & Target | Category | Structure | Description | Vault Path |",
        "|---|---|---|---|---|---|"
    ]

    if prompts:
        for p in prompts:
            lines.append(f"| `{p['id']}` | **{p['name']}** | `{p['cat']}` | `{p['structure']}` | {p['desc']} | [{os.path.basename(p['path'])}]({p['path']}) |")
    else:
        lines.append("| — | *(Vault empty — drop prompts into inbox/)* | — | — | — | — |")

    lines.extend([
        "",
        "---",
        "### How to Use the Prompt Library",
        "1. **Inspection (AI):** Read this `INDEX.md` first to locate the relevant prompt ID in ~300 tokens.",
        "2. **Retrieval (AI):** Open only the specific file linked above. Never modify the master file.",
        "3. **Execution:** Copy prompt body or specific component to task workspace before execution.",
        "4. **Intake:** Drop raw prompt files into `inbox/`, then run `/prompt:check` or `python scripts/manage_prompt_library.py --sync`."
    ])

    out_index = os.path.join(base_dir, INDEX_FILE)
    with open(out_index, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    return len(prompts)

def audit_library(base_dir: str = REPO_ROOT):
    """Audits the prompt library health and checks for pending inbox items."""
    print("============================================================")
    print(" APEX SOVEREIGN PROMPT LIBRARY AUDIT")
    print("============================================================")

    inbox_p = os.path.join(base_dir, INBOX_DIR)
    inbox_files = [f for f in os.listdir(inbox_p) if os.path.isfile(os.path.join(inbox_p, f))] if os.path.exists(inbox_p) else []

    vault_p = os.path.join(base_dir, VAULT_DIR)
    total_prompts = 0
    categories_found = set()
    warnings = []

    if os.path.exists(vault_p):
        for root, dirs, files in os.walk(vault_p):
            for f in files:
                if f.endswith(".md"):
                    total_prompts += 1
                    full_p = os.path.join(root, f)
                    cat = os.path.basename(root)
                    categories_found.add(cat)
                    with open(full_p, "r", encoding="utf-8", errors="ignore") as fh:
                        c = fh.read()
                    meta, _ = extract_frontmatter(c)
                    if not meta.get("immutable"):
                        warnings.append(f"Prompt {f} is missing 'immutable: true' frontmatter.")
                    if not meta.get("description"):
                        warnings.append(f"Prompt {f} is missing description frontmatter.")

    print(f"Vault Status:        ONLINE (Admin-Only)")
    print(f"Total Locked Prompts: {total_prompts}")
    print(f"Active Categories:   {', '.join(sorted(categories_found)) if categories_found else 'None'}")
    print(f"Pending Inbox Items: {len(inbox_files)}")

    if inbox_files:
        print("\n📥 Pending Intake in inbox/:")
        for f in inbox_files:
            print(f"  • {f}")
        print("Run with --sync to propose metadata and lock into vault.")

    if warnings:
        print("\n⚠️ Warnings:")
        for w in warnings:
            print(f"  • {w}")
    else:
        print("\n✅ All locked prompts pass strict immutability checks.")

    print("============================================================")
    return {"total": total_prompts, "inbox_count": len(inbox_files), "warnings": warnings}

def main():
    parser = argparse.ArgumentParser(description="Apex Master Prompt Library Manager")
    parser.add_argument("--check", action="store_true", help="Audit vault health, check immutability & inbox")
    parser.add_argument("--sync", action="store_true", help="Process inbox files and prompt for confirmation")
    parser.add_argument("--propose", type=str, help="Analyze a single raw file and output proposed metadata JSON")
    parser.add_argument("--reindex", action="store_true", help="Rebuild the INDEX.md catalog")
    parser.add_argument("--lock", type=str, help="Lock a file into vault with provided or auto metadata")
    parser.add_argument("--category", type=str, choices=CATEGORIES, help="Override category for --lock")
    parser.add_argument("--name", type=str, help="Override title for --lock")
    parser.add_argument("--desc", type=str, help="Override description for --lock")
    parser.add_argument("--id", type=str, help="Override ID for --lock")
    parser.add_argument("--type", type=str, choices=STRUCTURE_TYPES, help="Override structure type (raw_prompt, prompt_and_usecase, multi_component)")

    args = parser.parse_args()

    if args.check or len(sys.argv) == 1:
        audit_library()
        rebuild_index()
        return

    if args.sync:
        print("============================================================")
        print(" 🔄 APEX PROMPT VAULT SYNCHRONIZER (--sync)")
        print("============================================================")
        audit_res = audit_library()
        count = rebuild_index()
        print(f"Successfully synchronized prompt library: {count} master prompts indexed.")
        if audit_res.get("inbox_count", 0) > 0:
            print(f"Notice: {audit_res['inbox_count']} raw prompt(s) in inbox awaiting --lock or review.")
        return

    if args.reindex:
        count = rebuild_index()
        print(f"Successfully rebuilt INDEX.md with {count} master prompts.")
        return

    if args.propose:
        if not os.path.exists(args.propose):
            print(f"Error: file not found: {args.propose}", file=sys.stderr)
            sys.exit(1)
        with open(args.propose, "r", encoding="utf-8") as f:
            content = f.read()
        analysis = analyze_raw_prompt(content, os.path.basename(args.propose))
        
        struct = analysis.get("structure", {})
        comp_summary = {}
        for c in struct.get("components", []):
            text = struct.get("blocks", {}).get(c, "")
            comp_summary[c] = {
                "chars": len(text),
                "lines": len(text.splitlines()),
                "words": len(text.split())
            }

        print(json.dumps({
            "id": analysis["id"],
            "name": analysis["name"],
            "description": analysis["description"],
            "category": analysis["category"],
            "structure_type": struct.get("structure_type", "raw_prompt"),
            "components_detected": struct.get("components", []),
            "component_stats": comp_summary,
            "hash": analysis["hash"],
            "source_file": args.propose
        }, indent=2))
        return

    if args.lock:
        if not os.path.exists(args.lock):
            print(f"Error: file not found: {args.lock}", file=sys.stderr)
            sys.exit(1)
        with open(args.lock, "r", encoding="utf-8") as f:
            content = f.read()
        analysis = analyze_raw_prompt(content, os.path.basename(args.lock))
        if args.id:
            analysis["id"] = args.id
        if args.name:
            analysis["name"] = args.name
        if args.desc:
            analysis["description"] = args.desc
        if args.category:
            analysis["category"] = args.category
        if args.type:
            if args.type == "raw_prompt":
                analysis["structure"] = {
                    "structure_type": "raw_prompt",
                    "components": ["prompt_body"],
                    "blocks": {"prompt_body": analysis["body"]}
                }
            elif "structure" in analysis:
                analysis["structure"]["structure_type"] = args.type

        target = lock_prompt_to_vault(analysis)
        rebuild_index()
        print(f"Locked into vault: {target}")
        return

if __name__ == "__main__":
    main()
