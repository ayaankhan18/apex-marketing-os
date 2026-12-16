#!/usr/bin/env python3
"""
cleanup_temp.py — 1-Click Temporary Artifacts & Cache Purge for Apex Marketing OS
Safely removes temporary scratch scripts, session uploads, bytecode, and expired cache
without touching permanent brand DNA, skill engines, prompt vaults, or documentation.
"""

import os
import sys
import shutil
import argparse

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Windows console UTF-8 safety
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

def purge_directory_contents(dir_path, dry_run=False):
    """Removes all files and subdirectories inside dir_path, leaving the root intact."""
    if not os.path.exists(dir_path):
        return 0, 0
    file_count = 0
    dir_count = 0
    for item in os.listdir(dir_path):
        if item.lower() in [".gitkeep", "readme.md"]:
            continue
        p = os.path.join(dir_path, item)
        try:
            if os.path.isfile(p) or os.path.islink(p):
                file_count += 1
                if not dry_run:
                    os.remove(p)
            elif os.path.isdir(p):
                dir_count += 1
                if not dry_run:
                    shutil.rmtree(p)
        except Exception as e:
            print(f"Warning: Could not remove {p}: {e}", file=sys.stderr)
    return file_count, dir_count

def purge_pycache(base_dir=REPO_ROOT, dry_run=False):
    """Removes all __pycache__ directories in the workspace."""
    count = 0
    for root, dirs, _ in os.walk(base_dir):
        if "__pycache__" in dirs:
            p = os.path.join(root, "__pycache__")
            count += 1
            if not dry_run:
                try:
                    shutil.rmtree(p)
                except Exception:
                    pass
    return count

def main():
    parser = argparse.ArgumentParser(description="1-Click Temporary Artifacts & Cache Purge for Apex Marketing OS")
    parser.add_argument("--all", action="store_true", help="Purge all temporary locations (temp/, .agents/training-references/temp/, .cache/temp/, __pycache__)")
    parser.add_argument("--outputs", action="store_true", help="Also purge test deliverable folders in .agents/training-output/")
    parser.add_argument("--dry-run", action="store_true", help="Preview files and folders that would be deleted without deleting")
    args = parser.parse_args()

    print("=" * 70)
    print(" 🧹 APEX MARKETING OS — 1-CLICK TEMPORARY CLEANUP ENGINE")
    print("=" * 70)
    if not (args.all or args.outputs or args.dry_run):
        print("[!] No cleanup scope specified. Please specify --all to purge temporary cache/scratch, or --outputs to purge test project workspaces, or use --dry-run to preview.")
        print("    Example: python scripts/cleanup_temp.py --all")
        print("    Example: python scripts/cleanup_temp.py --all --outputs")
        return

    if args.dry_run:
        print("[DRY RUN ACTIVE] No files will be modified or deleted.\n")

    total_files = 0
    total_dirs = 0

    # 1. Unified temp/scratch/ and root scratch/ directories
    scratch_dir = os.path.join(REPO_ROOT, "temp", "scratch")
    if not os.path.exists(scratch_dir):
        os.makedirs(scratch_dir, exist_ok=True)
    f, d = purge_directory_contents(scratch_dir, dry_run=args.dry_run)
    print(f"• temp/scratch/ (Scratch Scripts):         {f} file(s), {d} subfolder(s) {'found' if args.dry_run else 'purged'}")
    total_files += f
    total_dirs += d

    root_scratch_dir = os.path.join(REPO_ROOT, "scratch")
    if os.path.exists(root_scratch_dir):
        f_root, d_root = purge_directory_contents(root_scratch_dir, dry_run=args.dry_run)
        print(f"• scratch/ (Root Scratch Sandbox):         {f_root} file(s), {d_root} subfolder(s) {'found' if args.dry_run else 'purged'}")
        total_files += f_root
        total_dirs += d_root

    # 2. .agents/training-references/temp/ (Temporary session uploads)
    ref_temp_primary = os.path.join(REPO_ROOT, ".agents", "training-references", "temp")
    ref_temp = ref_temp_primary if os.path.exists(ref_temp_primary) else os.path.join(REPO_ROOT, "references", "temp")
    f, d = purge_directory_contents(ref_temp, dry_run=args.dry_run)
    print(f"• training-references/temp/ (Session Uploads): {f} file(s), {d} subfolder(s) {'found' if args.dry_run else 'purged'}")
    total_files += f
    total_dirs += d

    # 3. .agents/training-references/.cache/temp/ (Temporary cache cards)
    cache_temp_primary = os.path.join(REPO_ROOT, ".agents", "training-references", ".cache", "temp")
    cache_temp = cache_temp_primary if os.path.exists(cache_temp_primary) else os.path.join(REPO_ROOT, "references", ".cache", "temp")
    f, d = purge_directory_contents(cache_temp, dry_run=args.dry_run)
    print(f"• training-references/.cache/temp/ (Temp Cards): {f} file(s), {d} subfolder(s) {'found' if args.dry_run else 'purged'}")
    total_files += f
    total_dirs += d

    # 4. __pycache__/ directories
    pyc_count = purge_pycache(REPO_ROOT, dry_run=args.dry_run)
    print(f"• Python Bytecode (__pycache__):               {pyc_count} folder(s) {'found' if args.dry_run else 'purged'}")

    # 5. Optional: Test outputs (.agents/training-output)
    if args.outputs:
        out_dir = os.path.join(REPO_ROOT, ".agents", "training-output")
        if not os.path.exists(out_dir):
            out_dir = os.path.join(REPO_ROOT, "outputs")
        f, d = purge_directory_contents(out_dir, dry_run=args.dry_run)
        print(f"• training-output/ (Test Project Workspaces): {f} file(s), {d} subfolder(s) {'found' if args.dry_run else 'purged'}")
        total_files += f
        total_dirs += d

    print("-" * 70)
    action_str = "Previewed" if args.dry_run else "Successfully purged"
    print(f"{action_str} {total_files} file(s), {total_dirs} subfolder(s), and {pyc_count} __pycache__ directory(ies).")
    print("=" * 70)
    print("Permanent Core Status: skills/, brands/, vault/, docs/, and governance/ are 100% safe.")
    print("=" * 70)

if __name__ == "__main__":
    main()
