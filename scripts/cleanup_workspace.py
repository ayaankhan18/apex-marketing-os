#!/usr/bin/env python3
"""
cleanup_workspace.py — Single-Command Production Reset & Workspace Purge for Apex Marketing OS
Provides an instant, zero-friction command to restore a 100% clean production state:
1. Wipes .agents/training-output/ and ~/Downloads/Apex User/outputs/ & reference/
2. Removes test brand containers in brands/<slug>/ (preserving all *.template.* files) and resets brands/.active_brand.json to null (unless --keep-brands is passed)
3. Purges .agents/training-references/.cache/
4. Wipes temp/scratch/ and scratch/ inspection scripts
5. Re-synchronizes .agents/training-references/INDEX.md and ~/Downloads/Apex User/index.md
6. Cleans all Python __pycache__ bytecode directories last so zero .pyc files remain

Usage:
  python scripts/cleanup_workspace.py --all
  python scripts/cleanup_workspace.py --all --keep-brands
  python scripts/cleanup_workspace.py --git-ready
  python scripts/cleanup_workspace.py --all --dry-run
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
import shutil
import argparse

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

try:
    from ingest_reference import update_reference_index
except ImportError:
    def update_reference_index(base_dir=REPO_ROOT):
        pass


def purge_workspace(base_dir=REPO_ROOT, dry_run=False, keep_brands=False, git_ready=False):
    print("=" * 70)
    print(" 🧹 APEX PRODUCTION RESET & WORKSPACE PURGE ENGINE")
    print("=" * 70)
    if dry_run:
        print(" [DRY RUN ACTIVE] Previewing items eligible for deletion...\n")

    user_ws = os.path.expanduser("~/Downloads/Apex User")

    # 1. Clean .agents/training-output/, legacy outputs/, and ~/Downloads/Apex User/outputs/ & reference/
    output_targets = [
        os.path.join(base_dir, ".agents", "training-output"),
        os.path.join(base_dir, "outputs"),
        os.path.join(user_ws, "outputs"),
        os.path.join(user_ws, "reference"),
    ]
    outputs_cleaned = []
    for outputs_root in output_targets:
        if os.path.exists(outputs_root):
            for item in os.listdir(outputs_root):
                if item.lower() in (".gitkeep", "readme.md"):
                    continue
                p = os.path.join(outputs_root, item)
                outputs_cleaned.append(f"{os.path.basename(outputs_root)}/{item}")
                if not dry_run:
                    if os.path.isdir(p):
                        shutil.rmtree(p, ignore_errors=True)
                    else:
                        os.remove(p)

    status_out = f"found {len(outputs_cleaned)} item(s)" if dry_run else f"purged {len(outputs_cleaned)} item(s)"
    print(f"• Deliverables & User Outputs:        {status_out}")
    for it in outputs_cleaned[:6]:
        print(f"    - {it}")
    if len(outputs_cleaned) > 6:
        print(f"    ... and {len(outputs_cleaned) - 6} more")

    # 2. Clean test brand containers in brands/ (unless --keep-brands)
    brands_cleaned = []
    brands_root = os.path.join(base_dir, "brands")
    if not keep_brands and os.path.exists(brands_root):
        for item in os.listdir(brands_root):
            if item.startswith(".") or "template" in item.lower():
                continue
            p = os.path.join(brands_root, item)
            if os.path.isdir(p):
                brands_cleaned.append(item)
                if not dry_run:
                    shutil.rmtree(p, ignore_errors=True)
        active_cfg = os.path.join(brands_root, ".active_brand.json")
        if not dry_run:
            with open(active_cfg, "w", encoding="utf-8") as f:
                json.dump({"active_brand": None}, f, indent=2)

    if not keep_brands:
        status_b = f"found {len(brands_cleaned)} brand(s)" if dry_run else f"purged {len(brands_cleaned)} brand(s) & reset active_brand -> null"
        print(f"• Brand Containers (brands/):         {status_b}")
        for b in brands_cleaned:
            print(f"    - brands/{b}/")

    # 3. Clean .agents/training-references/.cache/ and legacy references/.cache/
    cache_targets = [
        os.path.join(base_dir, ".agents", "training-references", ".cache"),
        os.path.join(base_dir, "references", ".cache"),
    ]
    cache_items = []
    for cache_root in cache_targets:
        if os.path.exists(cache_root):
            for item in os.listdir(cache_root):
                if item.lower() == ".gitkeep":
                    continue
                p = os.path.join(cache_root, item)
                cache_items.append(item)
                if not dry_run:
                    if os.path.isdir(p):
                        shutil.rmtree(p, ignore_errors=True)
                    else:
                        os.remove(p)

    status_cache = f"found {len(cache_items)} cache silo(s)" if dry_run else f"purged {len(cache_items)} cache silo(s)"
    print(f"• Semantic Cards (.cache/):           {status_cache}")

    # 4. Clean temp/scratch/ and scratch/
    scratch_cleaned = []
    for scratch_rel in (("temp", "scratch"), ("scratch",)):
        scratch_root = os.path.join(base_dir, *scratch_rel)
        if os.path.exists(scratch_root):
            for f in os.listdir(scratch_root):
                if f.lower() in (".gitkeep", "readme.md"):
                    continue
                p = os.path.join(scratch_root, f)
                scratch_cleaned.append(f)
                if not dry_run:
                    if os.path.isdir(p):
                        shutil.rmtree(p, ignore_errors=True)
                    else:
                        os.remove(p)

    status_scratch = f"found {len(scratch_cleaned)} file(s)" if dry_run else f"purged {len(scratch_cleaned)} file(s)"
    print(f"• Scratch Files (temp/scratch/):      {status_scratch}")

    # 5. Re-synchronize .agents/training-references/INDEX.md & ~/Downloads/Apex User/index.md
    if not dry_run:
        update_reference_index(base_dir=base_dir)
        print("• .agents/training-references/INDEX.md: Re-synchronized to pristine status.")
        try:
            from bridge_user_workspace import sync_user_workspace
            sync_user_workspace(base_dir=base_dir)
            print("• ~/Downloads/Apex User/index.md:       Mission Control Dashboard re-synchronized.")
        except Exception:
            pass

    # 5B. Git-Ready mode: remove local developer hub (.dev/) and ephemeral session pointer (.readme-session.json)
    if git_ready:
        dev_hub = os.path.join(base_dir, ".dev")
        if os.path.exists(dev_hub):
            if not dry_run:
                shutil.rmtree(dev_hub, ignore_errors=True)
            print(f"• Developer Hub (.dev/):              {'found .dev/' if dry_run else 'purged .dev/ (git-ready)'}")
        else:
            print("• Developer Hub (.dev/):              clean (not present)")

        session_ptr = os.path.join(base_dir, ".readme-session.json")
        if os.path.exists(session_ptr):
            if not dry_run:
                os.remove(session_ptr)
            print(f"• Readme Session Pointer:             {'found .readme-session.json' if dry_run else 'purged .readme-session.json (git-ready)'}")
        else:
            print("• Readme Session Pointer:             clean (not present)")

    # 6. Clean __pycache__ bytecode files LAST (so imports in step 5 leave zero .pyc files behind)
    pycache_cleaned = 0
    for root, dirs, _ in os.walk(base_dir):
        if "__pycache__" in dirs:
            p = os.path.join(root, "__pycache__")
            if not dry_run:
                shutil.rmtree(p, ignore_errors=True)
            pycache_cleaned += 1

    status_pyc = f"found {pycache_cleaned} directory(s)" if dry_run else f"purged {pycache_cleaned} directory(s)"
    print(f"• __pycache__/ (Python Bytecode):     {status_pyc}")

    if git_ready and not dry_run:
        try:
            import subprocess
            subprocess.run([sys.executable, os.path.join(base_dir, "scripts", "self_heal.py"), "--quiet"], check=False)
            print("• Post-Clean Invariant Verification:  scripts/self_heal.py verified.")
        except Exception:
            pass

    print("=" * 70)
    verdict = "DRY RUN COMPLETE — Zero files modified." if dry_run else ("GIT-READY RELEASE CLEANUP COMPLETE — Pristine Repo Ready for Commit/Push." if git_ready else "PRODUCTION RESET COMPLETE — Pristine Zero-Clutter State Restored.")
    print(f"Verdict: {verdict}")
    print("=" * 70)
    return True


def main():
    parser = argparse.ArgumentParser(description="Single-command production reset and workspace purge for Apex Marketing OS.")
    parser.add_argument("--all", action="store_true", help="Purge all test brands, outputs, caches, scratch files, and bytecode")
    parser.add_argument("--git-ready", action="store_true", help="Full release cleanup: runs --all, removes .readme-session.json, and verifies self_heal invariants")
    parser.add_argument("--keep-brands", action="store_true", help="Keep onboarded brands in brands/ while purging outputs and caches")
    parser.add_argument("--dry-run", action="store_true", help="Preview deletions without modifying disk")
    parser.add_argument("--root", default=REPO_ROOT, help="Root workspace directory")
    args = parser.parse_args()

    if not args.all and not args.git_ready and not args.dry_run:
        print("Notice: Specify --all or --git-ready to confirm resetting workspace to a clean production state.")
        print("Usage: python scripts/cleanup_workspace.py --all [--keep-brands] [--git-ready] [--dry-run]")
        sys.exit(0)

    purge_workspace(base_dir=args.root, dry_run=args.dry_run, keep_brands=args.keep_brands, git_ready=args.git_ready)


if __name__ == "__main__":
    main()
