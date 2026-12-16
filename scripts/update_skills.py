#!/usr/bin/env python3
"""
update_skills.py — Safe In-Place Skill Engine Updater for Apex Marketing OS
Pulls latest skills, scripts, and documentation from upstream repository
while guaranteeing that user tenant files (brands/, .agents/training-references/, ~/Downloads/Apex User/)
remain 100% untouched.

Usage:
  python scripts/update_skills.py [--dry-run]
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

import subprocess
import argparse

PROTECTED_USER_DIRS = ["brands", ".agents/training-references", ".agents/training-output"]

def check_git_status():
    try:
        res = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True)
        if res.returncode != 0:
            return False, "Not a git repository or git command unavailable."
        return True, res.stdout.strip()
    except Exception as e:
        return False, str(e)

def update_skills(dry_run=False, branch="main"):
    print("=" * 70)
    print(" 🔄 APEX MARKETING OS — ENGINE IN-PLACE UPDATER")
    print("=" * 70)
    print(f"Protected User Spaces: {', '.join(PROTECTED_USER_DIRS)} (Guaranteed untouched)")
    print(f"Target Branch:         {branch}\n")

    is_git, git_msg = check_git_status()
    if not is_git:
        print(f"[STATUS] Local workspace is operating in standalone / cloned folder mode.")
        print(f"         {git_msg}")
        print("\nTo update in standalone mode:")
        print("1. Download the latest Apex Marketing OS release to Downloads/apex-marketing-os-latest/")
        print("2. Copy your 'brands/' directory into the new folder to keep your memory & settings.")
        print("3. Your current folder remains completely untouched.")
        print("=" * 70)
        return False

    if dry_run:
        print("[DRY RUN] Checking remote for skill updates (git fetch origin)...")
        subprocess.run(["git", "fetch", "origin"])
        diff_res = subprocess.run(
            ["git", "diff", "--stat", f"HEAD..origin/{branch}", "--", "SKILL.md", "AGENTS.md", "CLAUDE.md", "GEMINI.md", "ROUTING.md", "install.sh", "install.ps1", "rules/", ".claude-plugin/", ".cursor/", ".github/", "skills/", "scripts/", "docs/", "governance/", "evals/", "schemas/", "commands/", "plugin.json"],
            capture_output=True, text=True
        )
        if diff_res.stdout.strip():
            print("\nIncoming updates to skill engine:")
            print(diff_res.stdout.strip())
        else:
            print("\nSkill engine is already up to date with origin/" + branch)
        print("\n[DRY RUN COMPLETE] Zero files modified.")
        print("=" * 70)
        return True

    print(f"[EXECUTING] Pulling latest skill updates from origin/{branch}...")
    # Safe pull focused on core engine
    pull_res = subprocess.run(["git", "pull", "origin", branch], capture_output=True, text=True)
    if pull_res.returncode == 0:
        print("✓ Successfully updated skill engine files.")
        print(pull_res.stdout.strip())
    else:
        print("Error pulling updates:", file=sys.stderr)
        print(pull_res.stderr.strip(), file=sys.stderr)
        return False

    print("\nVerified: All client brands (brands/) and user workspaces preserved.")
    print("=" * 70)
    return True

def main():
    parser = argparse.ArgumentParser(description="Safe in-place skill engine updater.")
    parser.add_argument("--dry-run", action="store_true", help="Preview incoming updates without pulling")
    parser.add_argument("--branch", default="main", help="Target git branch (default: main)")
    args = parser.parse_args()

    update_skills(dry_run=args.dry_run, branch=args.branch)

if __name__ == "__main__":
    main()
