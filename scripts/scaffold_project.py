#!/usr/bin/env python3
"""
scaffold_project.py — Per-Project Isolated Output Architecture for Apex Marketing OS
Implements Section 9 of the Master Blueprint across Dual-Plane surfaces:
.agents/training-output/<brand_id>/[project-slug]/ & ~/Downloads/Apex User/outputs/<brand_id>/[project-slug]/
        ├── status-tracker.md
        ├── project-brief.md
        ├── blogs/
        ├── social/
        ├── ads/
        ├── landing-pages/
        ├── emails/
        ├── research/
        ├── prompts/
        └── assets/
"""

import os
import sys
import re
# Windows console UTF-8 safety
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

import argparse
import shutil

def validate_slug(slug):
    """Strictly validates a slug to prevent directory traversal and injection."""
    if not slug or not isinstance(slug, str):
        raise ValueError("Slug must be a non-empty string.")
    if ".." in slug or "/" in slug or "\\" in slug:
        raise ValueError(f"Invalid slug '{slug}': Directory traversal and path separators are strictly prohibited.")
    if not re.match(r'^[a-zA-Z0-9_-]+$', slug):
        raise ValueError(f"Invalid slug '{slug}': Must contain only alphanumeric characters, dashes, and underscores.")
    return slug

from datetime import datetime, timezone

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

try:
    from manage_brand import get_active_brand
except ImportError:
    def get_active_brand(base_dir=REPO_ROOT):
        return None

SUBDIRECTORIES = [
    "blogs",
    "social",
    "ads",
    "landing-pages",
    "emails",
    "research",
    "prompts",
    "assets"
]

def find_active_project(base_dir, brand_id):
    """Finds the most recently modified campaign project container for the brand."""
    try:
        from bridge_user_workspace import get_user_workspace_dir
        user_ws = get_user_workspace_dir(base_dir)
        brand_outputs = os.path.join(user_ws, "outputs", brand_id)
        if os.path.exists(brand_outputs):
            dirs = [d for d in os.listdir(brand_outputs) if os.path.isdir(os.path.join(brand_outputs, d))]
            if dirs:
                # Sort by mtime descending
                dirs.sort(key=lambda d: os.path.getmtime(os.path.join(brand_outputs, d)), reverse=True)
                return dirs[0]
    except Exception:
        pass

    # Fallback to internal sandbox
    internal_root = os.path.join(base_dir, ".agents", "training-output", brand_id)
    if os.path.exists(internal_root):
        dirs = [d for d in os.listdir(internal_root) if os.path.isdir(os.path.join(internal_root, d))]
        if dirs:
            dirs.sort(key=lambda d: os.path.getmtime(os.path.join(internal_root, d)), reverse=True)
            return dirs[0]

    return None


def nest_asset_in_project(base_dir, asset_slug, brand_id=None, project_id=None, channel="social", title="Creative Asset", deliverable_format="carousel"):
    """
    Implements the Expert Container vs Asset Architecture:
    Nests a daily creative asset into an existing active campaign container without recreating
    project-brief.md or spinning up duplicate project paperwork.
    """
    if not brand_id or brand_id == "default":
        brand_id = get_active_brand(base_dir) or "unassigned"

    if not project_id:
        project_id = find_active_project(base_dir, brand_id)
        if not project_id:
            project_id = f"{datetime.now().strftime('%Y-%m')}-core-campaign"
            scaffold_project(base_dir, project_id, brand_id=brand_id, topic="Core Brand Marketing")

    # Paths in internal and user workspaces
    internal_proj_dir = os.path.join(base_dir, ".agents", "training-output", brand_id, project_id)
    os.makedirs(internal_proj_dir, exist_ok=True)

    user_proj_dir = None
    try:
        from bridge_user_workspace import get_user_workspace_dir
        user_proj_dir = os.path.join(get_user_workspace_dir(base_dir), "outputs", brand_id, project_id)
        os.makedirs(user_proj_dir, exist_ok=True)
    except Exception:
        pass

    # Target asset subdirectories
    internal_asset_dir = os.path.join(internal_proj_dir, channel, asset_slug)
    os.makedirs(internal_asset_dir, exist_ok=True)

    if user_proj_dir:
        user_asset_dir = os.path.join(user_proj_dir, channel, asset_slug)
        os.makedirs(user_asset_dir, exist_ok=True)
    else:
        user_asset_dir = internal_asset_dir

    # Update status-tracker.md in internal and user workspaces
    status_file = os.path.join(internal_proj_dir, "status-tracker.md")
    next_id = 1
    existing_content = ""
    if os.path.exists(status_file):
        with open(status_file, "r", encoding="utf-8", errors="ignore") as f:
            existing_content = f.read()
        import re
        ids = [int(m) for m in re.findall(r'AST-(\d+)', existing_content)]
        if ids:
            next_id = max(ids) + 1

    ast_id = f"AST-{next_id:03d}"
    now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    new_row = f"| {ast_id} | `{channel}/` | {title} ({deliverable_format}) | `Ready` | Verified | [Folder]({channel}/{asset_slug}/) |\n"

    if os.path.exists(status_file):
        with open(status_file, "a", encoding="utf-8") as f:
            f.write(new_row)
    else:
        with open(status_file, "w", encoding="utf-8") as f:
            f.write(f"# Status Tracker — {project_id}\n\n")
            f.write(f"**Last Updated:** {now_str} | **Status:** `In Progress`\n\n")
            f.write("| Asset ID | Channel / Folder | Deliverable | Status | QA / Claim Score | Link |\n")
            f.write("|---|---|---|---|---|---|\n")
            f.write(new_row)

    if user_proj_dir:
        try:
            import shutil
            from bridge_user_workspace import sync_user_workspace
            shutil.copy2(status_file, os.path.join(user_proj_dir, "status-tracker.md"))
            sync_user_workspace(base_dir=base_dir)
        except Exception:
            pass

    print("=" * 64)
    print(f"  ASSET NESTED SUCCESSFULLY (Expert Container Architecture)")
    print("=" * 64)
    print(f"  Parent Campaign: {project_id}")
    print(f"  Asset ID:        {ast_id}")
    print(f"  Channel Folder:  {channel}/{asset_slug}/")
    print(f"  User Surface:    {user_asset_dir}")
    print(f"  Direct Link:     file:///{user_asset_dir.replace(os.sep, '/')}")
    print("=" * 64)
    return user_asset_dir


def scaffold_project(base_dir, project_id, brand_id=None, domain=None, platform=None, deliverable_format=None, objective="growth", topic="Marketing Campaign", force=False):
    project_id = validate_slug(project_id)
    if not brand_id or brand_id == "default":
        brand_id = get_active_brand(base_dir) or "unassigned"
    brand_id = validate_slug(brand_id)

    # 1. Internal training-output sandbox
    projects_root = os.path.join(base_dir, ".agents", "training-output", brand_id)
    os.makedirs(projects_root, exist_ok=True)

    project_dir = os.path.join(projects_root, project_id)
    os.makedirs(project_dir, exist_ok=True)

    # 2. Bridge to External User Workspace (~/Downloads/Apex User)
    user_project_dir = None
    try:
        from bridge_user_workspace import init_user_workspace, sync_user_workspace, get_user_workspace_dir
        user_ws = init_user_workspace(base_dir)
        user_project_dir = os.path.join(user_ws, "outputs", brand_id, project_id)
        os.makedirs(user_project_dir, exist_ok=True)
    except Exception:
        pass

    # Note: Channel subdirectories (blogs, social, etc.) are created on-demand only when deliverables are generated.
    # Zero empty ghost directories are pre-scaffolded.

    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    # 2. Initialize project-brief.md
    brief_file = os.path.join(project_dir, "project-brief.md")
    should_write_brief = True
    if os.path.exists(brief_file):
        if force:
            bak_path = f"{brief_file}.bak.{datetime.now().strftime('%Y%m%d%H%M%S')}"
            shutil.copy2(brief_file, bak_path)
            print(f"  [BACKUP] Existing project-brief.md backed up to {bak_path}")
        else:
            should_write_brief = False
            print(f"  [SKIP] Existing project-brief.md preserved at {brief_file}")
    if should_write_brief:
        with open(brief_file, "w", encoding="utf-8") as f:
            f.write(f"# Project Brief: {project_id}\n\n")
            f.write(f"- **Brand ID:** `{brand_id}`\n")
            f.write(f"- **Created:** {now_iso}\n")
            f.write(f"- **Primary Objective:** {objective}\n")
            f.write(f"- **Topic / Core Offer:** {topic}\n")
            if domain:
                f.write(f"- **Lead Skill Domain:** `{domain}`\n")
            if platform:
                f.write(f"- **Target Platform:** `{platform}`\n")
            if deliverable_format:
                f.write(f"- **Deliverable Format:** `{deliverable_format}`\n")
            f.write("\n---\n\n## Strategic Requirements & Context\n")
            f.write("*(Intake details, target audience JTBD, key differentiators, and mandatory claims)*\n")

    # 3. Initialize status-tracker.md
    status_file = os.path.join(project_dir, "status-tracker.md")
    should_write_status = True
    if os.path.exists(status_file):
        if force:
            bak_path = f"{status_file}.bak.{datetime.now().strftime('%Y%m%d%H%M%S')}"
            shutil.copy2(status_file, bak_path)
            print(f"  [BACKUP] Existing status-tracker.md backed up to {bak_path}")
        else:
            should_write_status = False
            print(f"  [SKIP] Existing status-tracker.md preserved at {status_file}")
    if should_write_status:
        with open(status_file, "w", encoding="utf-8") as f:
            f.write(f"# Status Tracker — {project_id}\n\n")
            f.write(f"**Last Updated:** {now_iso} | **Status:** `In Progress`\n\n")
            f.write("| Asset ID | Channel / Folder | Deliverable | Status | QA / Claim Score | Link |\n")
            f.write("|---|---|---|---|---|---|\n")
            if domain == "apex-social" or (platform and platform in ["instagram", "linkedin", "x", "threads", "tiktok", "youtube_shorts"]):
                f.write(f"| AST-001 | `social/` | {topic} ({deliverable_format or 'post'}) | `Draft` | Pending | [File](social/{project_id}.md) |\n")
            elif domain == "apex-blog" or (platform and "blog" in platform):
                f.write(f"| AST-001 | `blogs/` | {topic} (Article) | `Draft` | Pending | [File](blogs/{project_id}.md) |\n")
            else:
                f.write(f"| AST-001 | `social/` | {topic} Initial Asset | `Draft` | Pending | [File](social/) |\n")

    # 4. Optional starter deliverable template (creates channel folder on-demand)
    if domain == "apex-social" or (platform and platform in ["instagram", "linkedin", "x", "threads", "tiktok", "youtube_shorts"]):
        chan_dir = os.path.join(project_dir, "social")
        os.makedirs(chan_dir, exist_ok=True)
        starter_file = os.path.join(chan_dir, f"{project_id}.md")
        if not os.path.exists(starter_file):
            with open(starter_file, "w", encoding="utf-8") as f:
                f.write(f"# Social Deliverable: {topic}\n\n")
                f.write(f"**Platform:** `{platform or 'Instagram'}` | **Format:** `{deliverable_format or 'Carousel'}`\n\n---\n\n*(Draft content generated by apex-social)*\n")
    elif domain == "apex-blog" or (platform and "blog" in platform):
        chan_dir = os.path.join(project_dir, "blogs")
        os.makedirs(chan_dir, exist_ok=True)
        starter_file = os.path.join(chan_dir, f"{project_id}.md")
        if not os.path.exists(starter_file):
            with open(starter_file, "w", encoding="utf-8") as f:
                f.write(f"# Blog Deliverable: {topic}\n\n---\n\n*(Draft content generated by apex-blog)*\n")

    # Mirror to User Workspace if available
    if user_project_dir:
        try:
            user_brief = os.path.join(user_project_dir, "project-brief.md")
            user_status = os.path.join(user_project_dir, "status-tracker.md")
            if os.path.exists(user_brief):
                if force:
                    shutil.copy2(user_brief, f"{user_brief}.bak.{datetime.now().strftime('%Y%m%d%H%M%S')}")
                    shutil.copy2(brief_file, user_brief)
                else:
                    print(f"  [SKIP] Existing user workspace brief preserved at {user_brief}")
            else:
                shutil.copy2(brief_file, user_brief)

            if os.path.exists(user_status):
                if force:
                    shutil.copy2(user_status, f"{user_status}.bak.{datetime.now().strftime('%Y%m%d%H%M%S')}")
                    shutil.copy2(status_file, user_status)
                else:
                    print(f"  [SKIP] Existing user workspace tracker preserved at {user_status}")
            else:
                shutil.copy2(status_file, user_status)

            sync_user_workspace(base_dir=base_dir)
        except Exception:
            pass

    print(f"Successfully scaffolded project container matching Dual-Plane Architecture:")
    print(f"  Training Sandbox: {project_dir}")
    if user_project_dir:
        print(f"  User Surface:     {user_project_dir}")
        print(f"  Direct Link:      file:///{user_project_dir.replace(os.sep, '/')}")
    print(f"  Project Brief:    {brief_file}")
    print(f"  Status Tracker:   {status_file}")
    print(f"  Subdirectories:   Created on demand (zero empty ghost folders)")
    return True

def main():
    parser = argparse.ArgumentParser(description="Scaffold an isolated task project or nest creative assets matching the Master Blueprint.")
    parser.add_argument("--project", default=None, help="Project slug (e.g. 2026-11-saas-launch). Required if not using --asset.")
    parser.add_argument("--asset", default=None, help="Creative asset slug to nest into active campaign (e.g. q3-launch-carousel)")
    parser.add_argument("--channel", default="social", help="Channel subfolder (social, blogs, ads, landing-pages, emails)")
    parser.add_argument("--title", default=None, help="Asset or project title")
    parser.add_argument("--brand", default=None, help="Brand ID (defaults dynamically to active brand)")
    parser.add_argument("--domain", help="Lead skill domain (apex-social, apex-blog, etc.)")
    parser.add_argument("--platform", help="Target platform (instagram, linkedin, blog_wordpress, etc.)")
    parser.add_argument("--format", help="Deliverable format (carousel, long_form_article, etc.)")
    parser.add_argument("--objective", default="education", help="Primary objective")
    parser.add_argument("--topic", default="Marketing Campaign", help="Topic or core offer")
    parser.add_argument("--root", default=REPO_ROOT, help="Root directory of workspace")
    parser.add_argument("--force", action="store_true", help="Force overwrite existing brief and tracker (creates .bak first)")
    args = parser.parse_args()

    # Asset Nesting Flow (Expert Container vs Asset Architecture)
    if args.asset:
        nest_asset_in_project(
            base_dir=args.root,
            asset_slug=args.asset,
            brand_id=args.brand,
            project_id=args.project,
            channel=args.channel,
            title=args.title or args.topic or args.asset.replace("-", " ").title(),
            deliverable_format=args.format or "carousel"
        )
        return

    # Project Container Scaffolding Flow
    if not args.project:
        parser.error("the following arguments are required: --project (or provide --asset to nest into active campaign)")

    scaffold_project(
        base_dir=args.root,
        project_id=args.project,
        brand_id=args.brand,
        domain=args.domain,
        platform=args.platform,
        deliverable_format=args.format,
        objective=args.objective,
        topic=args.title or args.topic,
        force=args.force
    )

if __name__ == "__main__":
    main()
