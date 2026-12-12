#!/usr/bin/env python3
"""
scripts/bridge_user_workspace.py — Universal External User Bridge Engine for Apex Marketing OS

Establishes the sovereign user surface in the user's local operating system:
    ~/Downloads/Apex User/
        ├── index.md           <- Unified Human Dashboard & Semantic Index
        ├── reference/         <- User dropzone for raw client files (PDFs, PPTs)
        │   ├── unassigned/    <- General intake pending brand sorting
        │   └── <brand_slug>/  <- Dynamically created for each registered brand
        ├── outputs/           <- Brand-scoped client deliverables (MD, PPTX)
        │   └── <brand_slug>/  <- Finished assets per brand
        └── shared-brands/     <- Exported brand packages & teammate import dropzone
            └── <brand_slug>/  <- Portable brand pack (brand.md, strategy, claims, channels)

Usage:
    python scripts/bridge_user_workspace.py init
    python scripts/bridge_user_workspace.py get-path
    python scripts/bridge_user_workspace.py sync
    python scripts/bridge_user_workspace.py export --brand <brand> --project <project> --source <dir>
    python scripts/bridge_user_workspace.py status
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

import shutil
import argparse
from datetime import datetime, timezone

def get_base_dir():
    return os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def get_registered_brands(base_dir=None):
    """Dynamically returns all brand slugs currently registered in brands/."""
    base = base_dir or get_base_dir()
    brands_root = os.path.join(base, "brands")
    brands = []
    if os.path.exists(brands_root):
        for item in sorted(os.listdir(brands_root)):
            p = os.path.join(brands_root, item)
            if os.path.isdir(p) and not item.startswith(".") and item != "channels.template":
                brands.append(item)
    return brands

def get_active_brand(base_dir=None):
    """Resolves active brand from .active_brand.json or falls back to first registered brand."""
    base = base_dir or get_base_dir()
    cfg_path = os.path.join(base, "brands", ".active_brand.json")
    if os.path.exists(cfg_path):
        try:
            import json
            with open(cfg_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                brand = data.get("active_brand", "")
                if brand and os.path.exists(os.path.join(base, "brands", brand)):
                    return brand
        except Exception:
            pass
    # Fallback dynamically to first available brand, or None
    reg = get_registered_brands(base)
    return reg[0] if reg else None

def get_user_workspace_dir(base_dir=None):
    """
    Resolves the sovereign user workspace path in ~/Downloads/Apex User.
    Supports override via APEX_USER_WORKSPACE env var or brands/settings.json.
    """
    env_override = os.environ.get("APEX_USER_WORKSPACE")
    if env_override:
        return os.path.abspath(env_override)
        
    base = base_dir or get_base_dir()
    settings_path = os.path.join(base, "brands", "settings.json")
    if os.path.exists(settings_path):
        try:
            import json
            with open(settings_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                custom_dir = data.get("user_workspace_dir")
                if custom_dir:
                    return os.path.abspath(custom_dir)
        except Exception:
            pass
            
    # Default: ~/Downloads/Apex User
    downloads_dir = os.path.join(os.path.expanduser("~"), "Downloads")
    if not os.path.exists(downloads_dir):
        # Fallback to home directly if Downloads does not exist
        return os.path.join(os.path.expanduser("~"), "Apex User")
        
    return os.path.join(downloads_dir, "Apex User")

def init_user_workspace(base_dir=None):
    """
    Idempotently scaffolds the external user workspace in ~/Downloads/Apex User.
    Zero touch on the internal skill repository.
    """
    ws = get_user_workspace_dir(base_dir)
    ref_dir = os.path.join(ws, "reference")
    out_dir = os.path.join(ws, "outputs")
    shared_dir = os.path.join(ws, "shared-brands")
    
    os.makedirs(ws, exist_ok=True)
    os.makedirs(ref_dir, exist_ok=True)
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(shared_dir, exist_ok=True)
    
    shared_readme = os.path.join(shared_dir, "README.md")
    if not os.path.exists(shared_readme):
        with open(shared_readme, "w", encoding="utf-8") as f:
            f.write("# 🤝 Shared Brand Packages (`shared-brands/`)\n\n"
                    "This folder is your bridge for sharing and collaborating on brand files with colleagues.\n\n"
                    "### 📤 Sharing a Brand with a Colleague\n"
                    "Run `python scripts/manage_brand.py --export <brand_slug>` (or say *\"Export brand <brand_slug> for my colleague\"*).\n"
                    "This creates a complete, portable brand package containing `brand.md`, `strategy.md`,\n"
                    "`claims_ledger.json`, `settings.json`, and `channels/`, along with a ready-to-use\n"
                    "`HOW_TO_USE_THIS_BRAND.md` guide.\n\n"
                    "### 📥 Importing a Brand from a Colleague\n"
                    "Drop the colleague's brand folder or `brand.md` file here and run:\n"
                    "`python scripts/manage_brand.py --import <brand_slug>`\n")
    
    # Discover all registered brands dynamically from brands/ directory
    registered_brands = get_registered_brands(base_dir)

    # Pre-scaffold brand shelves only for registered brands
    for b in registered_brands:
        os.makedirs(os.path.join(ref_dir, b), exist_ok=True)
        os.makedirs(os.path.join(out_dir, b), exist_ok=True)
    
    # Sync initial dashboard
    sync_user_workspace(base_dir=base_dir, ws_dir=ws)
    return ws

def sync_user_workspace(base_dir=None, ws_dir=None):
    """
    Scans ~/Downloads/Apex User and generates the Human Mission Control Dashboard (index.md).
    """
    base = base_dir or get_base_dir()
    ws = ws_dir or get_user_workspace_dir(base)
    ref_dir = os.path.join(ws, "reference")
    out_dir = os.path.join(ws, "outputs")
    
    os.makedirs(ws, exist_ok=True)
    active_brand = get_active_brand(base)
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    
    # 1. Scan Projects in outputs/
    projects = []
    if os.path.exists(out_dir):
        for brand in sorted(os.listdir(out_dir)):
            brand_path = os.path.join(out_dir, brand)
            if not os.path.isdir(brand_path):
                continue
            for proj in sorted(os.listdir(brand_path)):
                proj_path = os.path.join(brand_path, proj)
                if not os.path.isdir(proj_path):
                    continue
                # Collect files
                deliverables = []
                for root, _, files in os.walk(proj_path):
                    for f in files:
                        if f.endswith((".md", ".pptx", ".json", ".html")) and not f.startswith("."):
                            deliverables.append(f)
                            
                status = "✅ Complete" if deliverables else "⏳ Scaffolding"
                file_url = f"file:///{proj_path.replace(os.sep, '/')}"
                sample_file = deliverables[0] if deliverables else "In Progress"
                projects.append({
                    "brand": brand,
                    "project": proj,
                    "status": status,
                    "count": len(deliverables),
                    "sample": sample_file,
                    "url": file_url
                })
                
    # 2. Scan References in reference/
    references = []
    if os.path.exists(ref_dir):
        # Check flat files in reference root
        for it in sorted(os.listdir(ref_dir)):
            p = os.path.join(ref_dir, it)
            if os.path.isfile(p) and not it.startswith("."):
                references.append({
                    "file": it,
                    "brand": "unassigned",
                    "channel": "intake",
                    "status": "⏳ Pending Ingestion",
                    "path": p
                })
        # Check subfolders
        for b_dir in sorted(os.listdir(ref_dir)):
            sub = os.path.join(ref_dir, b_dir)
            if os.path.isdir(sub):
                for f in sorted(os.listdir(sub)):
                    fp = os.path.join(sub, f)
                    if os.path.isfile(fp) and not f.startswith("."):
                        references.append({
                            "file": f,
                            "brand": b_dir,
                            "channel": "client-drop",
                            "status": "🧠 Ingested / Ready",
                            "path": fp
                        })

    # 3. Scan Shared Brands in shared-brands/
    shared_dir = os.path.join(ws, "shared-brands")
    os.makedirs(shared_dir, exist_ok=True)
    shared_packages = []
    if os.path.exists(shared_dir):
        for item in sorted(os.listdir(shared_dir)):
            if item.startswith(".") or item == "README.md":
                continue
            item_path = os.path.join(shared_dir, item)
            if os.path.isdir(item_path):
                has_brand_md = os.path.exists(os.path.join(item_path, "brand.md"))
                pkg_url = f"file:///{item_path.replace(os.sep, '/')}"
                shared_packages.append({
                    "name": item,
                    "type": "Full Brand Package",
                    "status": "Ready to Share / Import" if has_brand_md else "Partial",
                    "url": pkg_url
                })
            elif item.endswith(".md"):
                shared_packages.append({
                    "name": item,
                    "type": "Standalone Brand File",
                    "status": "Ready to Share",
                    "url": f"file:///{item_path.replace(os.sep, '/')}"
                })

    # Render index.md
    active_str = f"`{active_brand}`" if active_brand else "*(None — run `/brand:new` to create a brand)*"
    ws_display = ws.replace(os.path.expanduser("~"), "~").replace("\\", "/")
    lines = [
        "# ⚡ Apex Marketing OS — Mission Control Dashboard",
        "",
        f"> **Active Brand Context:** {active_str} | **Workspace:** `{ws_display}` | **Last Synced:** `{today}`",
        "",
        "---",
        "",
        "## 🚀 Client Projects & Deliverables",
        ""
    ]
    
    if not projects:
        lines.extend([
            "| Brand | Project Slug | Status | Total Assets | Quick Link |",
            "|---|---|---|---|---|",
            "| *(Clean)* | *(No projects yet)* | `Ready` | 0 | Start with: *\"Run strategy sprint for [brand_slug]\"* |",
            ""
        ])
    else:
        lines.extend([
            "| Brand | Project Slug | Status | Total Assets | Deliverable Shelf |",
            "|---|---|---|---|---|"
        ])
        for p in projects:
            lines.append(f"| `{p['brand']}` | `{p['project']}` | {p['status']} | {p['count']} files | [Open Folder]({p['url']}) |")
        lines.append("")
        
    lines.extend([
        "---",
        "",
        "## 📥 Reference Dropzone",
        "> Drop raw client documents, PDFs, pitch decks, or briefs here. The AI will extract key metrics and moats without bloating context.",
        ""
    ])
    
    if not references:
        lines.extend([
            "| File Name | Brand | Channel | Status | Actions |",
            "|---|---|---|---|---|",
            "| *(Dropzone Clean)* | — | — | `Ready` | Drop files in `reference/` to begin |",
            ""
        ])
    else:
        lines.extend([
            "| File Name | Brand | Channel | Status | Actions |",
            "|---|---|---|---|---|"
        ])
        for r in references:
            lines.append(f"| `{r['file']}` | `{r['brand']}` | `{r['channel']}` | {r['status']} | Ingest via: *\"Analyze {r['file']}\"* |")
        lines.append("")

    lines.extend([
        "---",
        "",
        "## 🤝 Shared Brand Packages (`shared-brands/`)",
        "> Exported brand packages ready to share with colleagues, or dropzone for importing a teammate's brand.",
        ""
    ])
    
    if not shared_packages:
        lines.extend([
            "| Brand Package | Type | Status | Action |",
            "|---|---|---|---|",
            "| *(No shared packages yet)* | — | `Ready` | Run `python scripts/manage_brand.py --export <brand_slug>` |",
            ""
        ])
    else:
        lines.extend([
            "| Brand Package | Type | Status | Quick Link |",
            "|---|---|---|---|"
        ])
        for sp in shared_packages:
            lines.append(f"| `{sp['name']}` | {sp['type']} | {sp['status']} | [Open Package]({sp['url']}) |")
        lines.append("")
        
    lines.extend([
        "---",
        "",
        "## 💡 Instant Commands & User Actions",
        "- **Run Boardroom Strategy Sprint:** `\"Run strategy sprint for [brand_slug]\"` $\\rightarrow$ Generates 10-slide deck & PPTX.",
        "- **Generate Viral Social Carousel:** `\"Create 7-slide carousel for [brand_slug]\"` $\\rightarrow$ Formats LinkedIn & IG slides.",
        "- **Formulate High-ROAS Ad Copy:** `\"Write 3 Meta ad variations testing contrarian hooks\"`.",
        "- **Publish Long-Form Pillar Guide:** `\"Draft 3,500-word SEO pillar guide on AI agents\"`.",
        "",
        "---",
        "*Apex Marketing OS — Dual-Plane Architecture: Sovereign Engine + Zero-Friction User Surface.*"
    ])
    
    index_path = os.path.join(ws, "index.md")
    with open(index_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
        
    return index_path

def export_deliverables(project_slug, brand_slug=None, source_dir=None, base_dir=None):
    """
    Exports compiled deliverables from internal workspace or source_dir
    directly into ~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/
    """
    base = base_dir or get_base_dir()
    ws = init_user_workspace(base)
    resolved_brand = brand_slug or get_active_brand(base) or "unassigned"
    
    dest_dir = os.path.join(ws, "outputs", resolved_brand, project_slug)
    os.makedirs(dest_dir, exist_ok=True)
    
    copied = []
    if source_dir and os.path.exists(source_dir):
        for root, _, files in os.walk(source_dir):
            for f in files:
                src_file = os.path.join(root, f)
                rel = os.path.relpath(src_file, source_dir)
                dst_file = os.path.join(dest_dir, rel)
                os.makedirs(os.path.dirname(dst_file), exist_ok=True)
                shutil.copy2(src_file, dst_file)
                copied.append(f)
                
    # Sync index after export
    sync_user_workspace(base_dir=base, ws_dir=ws)
    file_url = f"file:///{dest_dir.replace(os.sep, '/')}"
    return dest_dir, file_url, copied

def main():
    parser = argparse.ArgumentParser(description="Universal User Bridge for Apex Marketing OS")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    subparsers.add_parser("init", help="Initialize ~/Downloads/Apex User workspace")
    subparsers.add_parser("get-path", help="Get absolute path to user workspace")
    subparsers.add_parser("sync", help="Synchronize index.md mission control dashboard")
    subparsers.add_parser("status", help="Display user workspace status")
    
    export_parser = subparsers.add_parser("export", help="Export deliverables to user workspace")
    export_parser.add_argument("--brand", default=None, help="Brand slug (defaults to active brand)")
    export_parser.add_argument("--project", required=True, help="Project slug")
    export_parser.add_argument("--source", required=True, help="Source directory containing deliverables")
    
    args = parser.parse_args()
    base_dir = get_base_dir()
    
    if args.command == "init":
        ws = init_user_workspace(base_dir)
        print(f"✅ Apex User Workspace Initialized:")
        print(f"   Path:      {ws}")
        print(f"   Dashboard: {os.path.join(ws, 'index.md')}")
    elif args.command == "get-path":
        print(get_user_workspace_dir(base_dir))
    elif args.command == "sync":
        idx = sync_user_workspace(base_dir)
        print(f"✅ Dashboard Synced: {idx}")
    elif args.command == "status":
        ws = get_user_workspace_dir(base_dir)
        print(f"\n⚡ Apex User Surface Status:")
        print(f"   Path:        {ws}")
        print(f"   Exists:      {os.path.exists(ws)}")
        if os.path.exists(ws):
            idx = os.path.join(ws, "index.md")
            print(f"   Dashboard:   {'Active' if os.path.exists(idx) else 'Missing'}")
    elif args.command == "export":
        dest, url, files = export_deliverables(args.project, args.brand, args.source, base_dir)
        print(f"🎉 Deliverables Exported to User Workspace:")
        print(f"   Destination: {dest}")
        print(f"   Total Files: {len(files)}")
        print(f"   Direct Link: {url}")

if __name__ == "__main__":
    main()
