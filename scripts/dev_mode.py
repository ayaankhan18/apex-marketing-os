#!/usr/bin/env python3
"""
Apex Marketing OS — Developer / Maintainer Mode Bootstrapper (`scripts/dev_mode.py`)

Provides a 1-command, 100% gitignored developer workspace (`.dev/`) for maintainers
adding new skills, running internal audits, testing features, bumping SemVer versions,
and running pre-push release checks — without cluttering end-user Git repositories.

Subcommands:
    init [--feature <slug>] [--force]   Scaffold gitignored `.dev/` hub & INDEX.md
    status                              Inspect active dev files, version alignment & hygiene
    bump <X.Y.Z> [--dry-run]            Sync SemVer across plugin.json, SKILL.md & README.md
    release-check                       Run full pre-push gate (versions, .gitignore, self_heal, 9/9 evals)
    clean [--dry-run]                   1-click purge of `.dev/`, `temp/scratch/` & `__pycache__/`
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEV_DIR = os.path.join(BASE_DIR, ".dev")
DEV_SUBDIRS = ("plans", "audits", "releases", "sandbox")

SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")


def _slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
    return slug or "feature"


def _read_versions(base_dir: str = BASE_DIR) -> dict:
    versions = {
        "plugin.json": None,
        ".claude-plugin/plugin.json": None,
        ".claude-plugin/marketplace.json": None,
        "SKILL.md": None,
        "README.md (badge)": None,
        "README.md (tree)": None,
    }

    pj = os.path.join(base_dir, "plugin.json")
    if os.path.exists(pj):
        try:
            versions["plugin.json"] = json.load(open(pj, encoding="utf-8")).get("version")
        except Exception:
            pass

    cpj = os.path.join(base_dir, ".claude-plugin", "plugin.json")
    if os.path.exists(cpj):
        try:
            versions[".claude-plugin/plugin.json"] = json.load(open(cpj, encoding="utf-8")).get("version")
        except Exception:
            pass

    cmj = os.path.join(base_dir, ".claude-plugin", "marketplace.json")
    if os.path.exists(cmj):
        try:
            mdata = json.load(open(cmj, encoding="utf-8"))
            meta_v = (mdata.get("metadata") or {}).get("version")
            plug_vs = [p.get("version") for p in mdata.get("plugins", []) if isinstance(p, dict)]
            if meta_v and plug_vs and all(pv == meta_v for pv in plug_vs):
                versions[".claude-plugin/marketplace.json"] = meta_v
            elif meta_v or plug_vs:
                versions[".claude-plugin/marketplace.json"] = f"drift({meta_v}/{plug_vs})"
        except Exception:
            pass

    sk = os.path.join(base_dir, "SKILL.md")
    if os.path.exists(sk):
        m = re.search(r"(?m)^\s*version:\s*([0-9]+\.[0-9]+\.[0-9]+)\s*$", open(sk, encoding="utf-8").read())
        if m:
            versions["SKILL.md"] = m.group(1)

    rm = os.path.join(base_dir, "README.md")
    if os.path.exists(rm):
        txt = open(rm, encoding="utf-8").read()
        m_badge = re.search(r"img\.shields\.io/badge/version-([0-9]+\.[0-9]+\.[0-9]+)-", txt)
        if m_badge:
            versions["README.md (badge)"] = m_badge.group(1)
        m_tree = re.search(r"plugin\.json[^\n]*\(v([0-9]+\.[0-9]+\.[0-9]+)\)", txt)
        if m_tree:
            versions["README.md (tree)"] = m_tree.group(1)

    return versions


def _check_gitignore(base_dir: str = BASE_DIR) -> dict:
    gi_path = os.path.join(base_dir, ".gitignore")
    txt = open(gi_path, encoding="utf-8").read() if os.path.exists(gi_path) else ""
    lines = [l.strip() for l in txt.splitlines()]
    return {
        ".dev/": any(l in (".dev/", ".dev", ".dev/*") for l in lines),
        "__pycache__/": "__pycache__/" in lines,
    }


def _template_feature_plan(feature_name: str, slug: str, version: str) -> str:
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    return f"""# Feature Plan — `{feature_name}` (`{slug}`)

> **Target Release:** `v{version}` (or next minor bump) | **Created:** {today} | **Status:** Draft  
> **Location:** `.dev/plans/{slug}.md` *(100% gitignored maintainer workspace — never committed to Git)*

## 1. Objective & Problem Statement
- **What we are building:** Describe the new skill, workflow, or script upgrade.
- **Why it matters:** What gap does it solve for Apex Marketing OS users?

## 2. Two-Tier & Multi-Brand Compliance Checklist
- [ ] Respects Two-Tier Skill Boundary (`skills/` = Tier A domain skills; `.agents/skills/` = Tier B engine skills)
- [ ] Zero hardcoded client names, domains, or unverified claims
- [ ] Wired into `ROUTING.md`, `commands/COMMANDS.md`, `skills/README.md`, and `governance/<skill>/`
- [ ] Deterministic validation added to `scripts/validate_draft.py` (if copy-producing)
- [ ] Eval golden set + rubric added in `evals/` and passing via `python -B scripts/run_evals.py --all`

## 3. Proposed File Map
- `skills/<skill>/SKILL.md`
- `skills/<skill>/workflows/...`
- `docs/<skill>.md`

## 4. Verification & Harsh Audit Plan
1. Place throwaway / adversarial test scripts in `.dev/sandbox/{slug}/`.
2. Save harsh-editor or Readme Studio audit notes in `.dev/audits/{slug}-audit.md`.
3. Run `python -B scripts/dev_mode.py release-check` before tagging & pushing.
"""


def _template_release_checklist(version: str) -> str:
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    return f"""# Release Checklist — `v{version}`

> **Created:** {today} | **Status:** Pre-Flight  
> **Location:** `.dev/releases/` *(100% gitignored)*

## Pre-Release Gates
- [ ] Bump version consistently: `python -B scripts/dev_mode.py bump <X.Y.Z>`
- [ ] Update `governance/<skill>/CHANGELOG.md` and `governance/README.md`
- [ ] Update `docs/` manuals if CLI flags, script count, or skill roster changed
- [ ] Run full automated gate: `python -B scripts/dev_mode.py release-check`
- [ ] Confirm `brands/.active_brand.json` is `{{"active_brand": null}}` and zero client brands exist in `brands/`
- [ ] Purge temporary dev workspace when done: `python -B scripts/dev_mode.py clean` (or keep `.dev/` locally — it is gitignored)

## Git Tag & Push Commands
```bash
git status
git add .
git commit -m "Release v<X.Y.Z>: <summary>"
git tag -a v<X.Y.Z> -m "Apex Marketing OS v<X.Y.Z>"
git push origin main --tags
```
"""


def rebuild_dev_index(base_dir: str = BASE_DIR) -> str:
    dev_dir = os.path.join(base_dir, ".dev")
    versions = _read_versions(base_dir)
    cur_ver = versions.get("plugin.json") or "unknown"
    now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    lines = [
        "# Apex Marketing OS — Maintainer & Developer Hub (`.dev/INDEX.md`)",
        "",
        f"> **Current Repo Version:** `v{cur_ver}` | **Updated:** {now_str} | **Git Status:** 100% Gitignored (Local Developer Workspace Only)",
        "",
        "This folder is strictly for **repo maintainers and developers**. End users cloning Apex Marketing OS never see `.dev/` on GitHub, and Git will never stage or commit files inside it.",
        "",
        "> **Recommended Companion — Readme Studio (Free):** Connect **[Readme Studio (`https://readme.scribenovo.com`)](https://readme.scribenovo.com)** while developing skills for live visual routing graphs, link/token health audits, and two-way Highlight-to-Comment review. Tell your AI agent **\"connect Readme Studio\"** to launch a live synced workspace seamlessly.",
        "",
        "## Quick Commands",
        "```bash",
        "# Scaffold a new feature plan + sandbox folder",
        "python -B scripts/dev_mode.py init --feature <feature-slug>",
        "",
        "# Inspect active dev files, version alignment & gitignore protection",
        "python -B scripts/dev_mode.py status",
        "",
        "# Bump SemVer cleanly across plugin.json, SKILL.md & README.md",
        "python -B scripts/dev_mode.py bump 1.1.0 --dry-run",
        "",
        "# Run full pre-push release gate (versions + self_heal + 9/9 CI evals)",
        "python -B scripts/dev_mode.py release-check",
        "",
        "# 1-click wipe of .dev/, temp/scratch/ & __pycache__/",
        "python -B scripts/dev_mode.py clean",
        "```",
        "",
        "## Directory Map & Active Files",
        "",
    ]

    descriptions = {
        "plans": "Feature specifications, skill architecture blueprints & upgrade plans",
        "audits": "Readme Studio diagnostics, harsh-editor audits & link reports",
        "releases": "Version bump checklists & draft GitHub release notes",
        "sandbox": "Temporary test scripts, adversarial tests & throwaway fixtures",
    }

    for sub in DEV_SUBDIRS:
        sub_path = os.path.join(dev_dir, sub)
        lines.append(f"### `.dev/{sub}/` — {descriptions[sub]}")
        entries = []
        if os.path.exists(sub_path):
            for dp, dn, fn in os.walk(sub_path):
                dn.sort()
                for f in sorted(fn):
                    rel = os.path.relpath(os.path.join(dp, f), dev_dir).replace("\\", "/")
                    entries.append(rel)
        if entries:
            for rel in entries:
                lines.append(f"- [{rel}]({rel})")
        else:
            lines.append("- *(empty)*")
        lines.append("")

    index_path = os.path.join(dev_dir, "INDEX.md")
    with open(index_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines).rstrip() + "\n")
    return index_path


def cmd_init(args) -> int:
    os.makedirs(DEV_DIR, exist_ok=True)
    for sub in DEV_SUBDIRS:
        os.makedirs(os.path.join(DEV_DIR, sub), exist_ok=True)
    os.makedirs(os.path.join(BASE_DIR, "temp", "scratch"), exist_ok=True)

    cur_ver = _read_versions().get("plugin.json") or "1.0.0"

    # Starter templates (idempotent unless --force)
    plan_tpl = os.path.join(DEV_DIR, "plans", "_TEMPLATE_FEATURE_PLAN.md")
    if args.force or not os.path.exists(plan_tpl):
        with open(plan_tpl, "w", encoding="utf-8") as f:
            f.write(_template_feature_plan("New Feature", "new-feature", cur_ver))

    rel_tpl = os.path.join(DEV_DIR, "releases", "_TEMPLATE_RELEASE_CHECKLIST.md")
    if args.force or not os.path.exists(rel_tpl):
        with open(rel_tpl, "w", encoding="utf-8") as f:
            f.write(_template_release_checklist(cur_ver))

    created_feature = None
    if args.feature:
        slug = _slugify(args.feature)
        feat_plan = os.path.join(DEV_DIR, "plans", f"{slug}.md")
        feat_sandbox = os.path.join(DEV_DIR, "sandbox", slug)
        os.makedirs(feat_sandbox, exist_ok=True)
        if args.force or not os.path.exists(feat_plan):
            with open(feat_plan, "w", encoding="utf-8") as f:
                f.write(_template_feature_plan(args.feature, slug, cur_ver))
            created_feature = f".dev/plans/{slug}.md"
        else:
            created_feature = f".dev/plans/{slug}.md (already exists; preserved)"

    idx = rebuild_dev_index()
    gi = _check_gitignore()

    print("=" * 68)
    print("  APEX MARKETING OS — DEVELOPER / MAINTAINER WORKSPACE READY")
    print("=" * 68)
    print(f"• Navigation Hub : {os.path.relpath(idx, BASE_DIR).replace(os.sep, '/')}")
    print("• Subfolders     : .dev/plans/ | .dev/audits/ | .dev/releases/ | .dev/sandbox/")
    print("• Temp Sandbox   : temp/scratch/")
    if created_feature:
        print(f"• Feature Plan   : {created_feature}")
        print(f"• Feature Sandbox: .dev/sandbox/{_slugify(args.feature)}/")
    print(f"• Gitignore Guard: .dev/={'OK' if gi['.dev/'] else 'MISSING!'} | __pycache__/={'OK' if gi['__pycache__/'] else 'MISSING!'}")
    session_connected = os.path.exists(os.path.join(BASE_DIR, ".readme-session.json"))
    if session_connected:
        print("• Readme Studio  : Connected (.readme-session.json active — seamless live sync ready)")
    else:
        print("• Recommended    : Connect Readme Studio (https://readme.scribenovo.com — Free) to work")
        print("                   seamlessly with live routing graphs, health audits & side-by-side review.")
        print("                   Tell your AI agent: \"connect Readme Studio\"")
    print("=" * 68)
    return 0


def cmd_status(_args) -> int:
    versions = _read_versions()
    unique_v = {v for v in versions.values() if v}
    aligned = len(unique_v) == 1 and None not in versions.values()
    gi = _check_gitignore()

    active_brand = None
    ab_path = os.path.join(BASE_DIR, "brands", ".active_brand.json")
    if os.path.exists(ab_path):
        try:
            active_brand = json.load(open(ab_path, encoding="utf-8")).get("active_brand")
        except Exception:
            pass

    print("=" * 68)
    print("  APEX MARKETING OS — DEVELOPER STATUS REPORT")
    print("=" * 68)
    print("Version Alignment:")
    for k, v in versions.items():
        print(f"  - {k:<20}: {v or 'NOT FOUND'}")
    print(f"  -> Alignment Status   : {'PASS (Unified)' if aligned else 'DRIFT DETECTED — run dev_mode.py bump <X.Y.Z>'}")
    print("")
    print(f"Active Brand Binding    : {active_brand if active_brand else 'null (Clean Git-Ready)'}")
    print(f"Gitignore Guards        : .dev/={'OK' if gi['.dev/'] else 'MISSING'} | __pycache__/={'OK' if gi['__pycache__/'] else 'MISSING'}")
    if os.path.exists(os.path.join(BASE_DIR, ".readme-session.json")):
        print("Readme Studio Live Sync : Connected (.readme-session.json active)")
    else:
        print("Readme Studio Live Sync : Not connected — recommended to connect https://readme.scribenovo.com (Free) for seamless live review (ask your agent: \"connect Readme Studio\")")
    print("")
    if not os.path.exists(DEV_DIR):
        print("Developer Sandbox (.dev/): Not initialized (run `python -B scripts/dev_mode.py init`)")
    else:
        print("Developer Sandbox (.dev/): ACTIVE (gitignored)")
        for sub in DEV_SUBDIRS:
            sub_path = os.path.join(DEV_DIR, sub)
            files = []
            if os.path.exists(sub_path):
                for dp, _, fn in os.walk(sub_path):
                    for f in sorted(fn):
                        files.append(os.path.relpath(os.path.join(dp, f), DEV_DIR).replace("\\", "/"))
            print(f"  - .dev/{sub + '/':<10}: {len(files)} file(s)" + (f" -> {', '.join(files[:4])}" if files else ""))
    print("=" * 68)
    return 0


def cmd_bump(args) -> int:
    new_ver = args.version.lstrip("v").strip()
    if not SEMVER_RE.match(new_ver):
        print(f"[ERROR] Invalid SemVer '{args.version}'. Expected format: X.Y.Z (e.g. 1.0.1 or 1.1.0)")
        return 1

    old_versions = _read_versions()
    print("=" * 68)
    print(f"  APEX MARKETING OS — VERSION BUMP {'[DRY RUN]' if args.dry_run else ''} -> v{new_ver}")
    print("=" * 68)

    # 1. plugin.json + .claude-plugin/ manifests
    pj_path = os.path.join(BASE_DIR, "plugin.json")
    pj_data = json.load(open(pj_path, encoding="utf-8"))
    pj_old = pj_data.get("version")
    pj_data["version"] = new_ver
    print(f"• plugin.json       : {pj_old} -> {new_ver}")
    if not args.dry_run:
        with open(pj_path, "w", encoding="utf-8") as f:
            json.dump(pj_data, f, indent=2)
            f.write("\n")

    cpj_path = os.path.join(BASE_DIR, ".claude-plugin", "plugin.json")
    if os.path.exists(cpj_path):
        cpj_data = json.load(open(cpj_path, encoding="utf-8"))
        cpj_old = cpj_data.get("version")
        cpj_data["version"] = new_ver
        print(f"• .claude-plugin/plugin.json : {cpj_old} -> {new_ver}")
        if not args.dry_run:
            with open(cpj_path, "w", encoding="utf-8") as f:
                json.dump(cpj_data, f, indent=2)
                f.write("\n")

    cmj_path = os.path.join(BASE_DIR, ".claude-plugin", "marketplace.json")
    if os.path.exists(cmj_path):
        cmj_data = json.load(open(cmj_path, encoding="utf-8"))
        cmj_old = (cmj_data.get("metadata") or {}).get("version")
        if isinstance(cmj_data.get("metadata"), dict):
            cmj_data["metadata"]["version"] = new_ver
        for plug in cmj_data.get("plugins", []):
            if isinstance(plug, dict):
                plug["version"] = new_ver
        print(f"• .claude-plugin/marketplace.json : {cmj_old} -> {new_ver}")
        if not args.dry_run:
            with open(cmj_path, "w", encoding="utf-8") as f:
                json.dump(cmj_data, f, indent=2)
                f.write("\n")

    # 2. SKILL.md
    sk_path = os.path.join(BASE_DIR, "SKILL.md")
    sk_txt = open(sk_path, encoding="utf-8").read()
    sk_new, sk_n = re.subn(r"(?m)^(\s*version:\s*)[0-9]+\.[0-9]+\.[0-9]+(\s*)$", rf"\g<1>{new_ver}\g<2>", sk_txt, count=1)
    print(f"• SKILL.md          : {old_versions.get('SKILL.md')} -> {new_ver} ({sk_n} update)")
    if not args.dry_run and sk_n:
        with open(sk_path, "w", encoding="utf-8") as f:
            f.write(sk_new)

    # 3. README.md
    rm_path = os.path.join(BASE_DIR, "README.md")
    rm_txt = open(rm_path, encoding="utf-8").read()
    rm_new, n1 = re.subn(r"(img\.shields\.io/badge/version-)[0-9]+\.[0-9]+\.[0-9]+(-)", rf"\g<1>{new_ver}\g<2>", rm_txt)
    rm_new, n2 = re.subn(r"(alt=\"Version )[0-9]+\.[0-9]+\.[0-9]+(\")", rf"\g<1>{new_ver}\g<2>", rm_new)
    rm_new, n3 = re.subn(r"(plugin\.json[^\n]*\(v)[0-9]+\.[0-9]+\.[0-9]+(\))", rf"\g<1>{new_ver}\g<2>", rm_new)
    print(f"• README.md         : badge={n1}, alt={n2}, tree={n3} -> {new_ver}")
    if not args.dry_run and (n1 or n2 or n3):
        with open(rm_path, "w", encoding="utf-8") as f:
            f.write(rm_new)

    if not args.dry_run and os.path.exists(DEV_DIR):
        rebuild_dev_index()
        print("• .dev/INDEX.md     : Re-synchronized with new version")

    print("=" * 68)
    if args.dry_run:
        print("Dry run complete — zero files modified.")
    else:
        print(f"Version synchronized to v{new_ver}. Next: run `python -B scripts/dev_mode.py release-check`.")
    return 0


def cmd_release_check(_args) -> int:
    failures = []
    print("=" * 68)
    print("  APEX MARKETING OS — PRE-PUSH RELEASE GATE")
    print("=" * 68)

    # 1. Version alignment
    versions = _read_versions()
    unique_v = {v for v in versions.values() if v}
    if len(unique_v) == 1 and None not in versions.values():
        print(f"[PASS] 1/4 Version Alignment : Unified at v{next(iter(unique_v))}")
    else:
        print(f"[FAIL] 1/4 Version Alignment : Mismatch detected -> {versions}")
        failures.append("Version drift across plugin.json / .claude-plugin / SKILL.md / README.md")

    # 2. Gitignore + clean brand check
    gi = _check_gitignore()
    missing_gi = [k for k, ok in gi.items() if not ok]
    brands_root = os.path.join(BASE_DIR, "brands")
    client_brands = [
        d for d in os.listdir(brands_root)
        if os.path.isdir(os.path.join(brands_root, d)) and not d.startswith(".") and "template" not in d.lower()
    ]
    ab_val = json.load(open(os.path.join(brands_root, ".active_brand.json"), encoding="utf-8")).get("active_brand")
    if not missing_gi and not client_brands and ab_val is None:
        print("[PASS] 2/4 Git Hygiene Gate  : .gitignore guards OK, 0 client brands, active_brand=null")
    else:
        issues = []
        if missing_gi:
            issues.append(f"missing .gitignore entries {missing_gi}")
        if client_brands:
            issues.append(f"client brands present {client_brands}")
        if ab_val is not None:
            issues.append(f"active_brand={ab_val} (should be null)")
        print(f"[FAIL] 2/4 Git Hygiene Gate  : {'; '.join(issues)}")
        failures.append("Git hygiene check failed")

    # 3. self_heal.py
    sh = subprocess.run([sys.executable, "-B", os.path.join(BASE_DIR, "scripts", "self_heal.py")], capture_output=True, text=True)
    if sh.returncode == 0:
        print("[PASS] 3/4 Self-Heal & AST   : All invariants & Python scripts passed (Exit 0)")
    else:
        print("[FAIL] 3/4 Self-Heal & AST   : self_heal.py exited non-zero")
        print(sh.stdout[-600:])
        failures.append("self_heal.py failed")

    # 4. run_evals.py --all
    ev = subprocess.run([sys.executable, "-B", os.path.join(BASE_DIR, "scripts", "run_evals.py"), "--all"], capture_output=True, text=True)
    if ev.returncode == 0:
        summary_line = [l for l in ev.stdout.splitlines() if "ALL-DOMAIN CI SUMMARY" in l]
        msg = summary_line[-1].strip() if summary_line else "ALL PASSED"
        print(f"[PASS] 4/4 All-Domain Evals  : {msg}")
    else:
        print("[FAIL] 4/4 All-Domain Evals  : run_evals.py --all failed")
        print(ev.stdout[-600:])
        failures.append("run_evals.py --all failed")

    print("=" * 68)
    if failures:
        print(f"VERDICT: BLOCKED ({len(failures)} gate(s) failed)")
        return 1
    print("VERDICT: READY TO TAG & PUSH")
    return 0


def cmd_clean(args) -> int:
    print("=" * 68)
    print(f"  APEX MARKETING OS — DEVELOPER WORKSPACE CLEANUP {'[DRY RUN]' if args.dry_run else ''}")
    print("=" * 68)

    # 1. Remove .dev/
    if os.path.exists(DEV_DIR):
        if not args.dry_run:
            shutil.rmtree(DEV_DIR, ignore_errors=True)
        print(f"• Developer Hub (.dev/)   : {'would remove .dev/' if args.dry_run else 'removed .dev/'}")
    else:
        print("• Developer Hub (.dev/)   : already clean")

    # 2. Clean temp/scratch/
    scratch_dir = os.path.join(BASE_DIR, "temp", "scratch")
    scratch_items = []
    if os.path.exists(scratch_dir):
        for item in os.listdir(scratch_dir):
            if item.lower() == ".gitkeep":
                continue
            p = os.path.join(scratch_dir, item)
            scratch_items.append(item)
            if not args.dry_run:
                if os.path.isdir(p):
                    shutil.rmtree(p, ignore_errors=True)
                else:
                    os.remove(p)
    print(f"• Temp Scratch            : {'found' if args.dry_run else 'purged'} {len(scratch_items)} item(s)")

    # 3. Clean __pycache__/
    pycaches = 0
    for dp, dn, _ in os.walk(BASE_DIR):
        if "__pycache__" in dn:
            p = os.path.join(dp, "__pycache__")
            if not args.dry_run:
                shutil.rmtree(p, ignore_errors=True)
            pycaches += 1
    print(f"• Python Bytecode         : {'found' if args.dry_run else 'purged'} {pycaches} __pycache__ dir(s)")
    print("=" * 68)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Apex Marketing OS — Developer / Maintainer Mode Bootstrapper (.dev/)"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="Scaffold gitignored .dev/ developer hub & INDEX.md")
    p_init.add_argument("--feature", help="Optional feature name/slug to scaffold a plan & sandbox folder")
    p_init.add_argument("--force", action="store_true", help="Overwrite existing templates/plan if present")
    p_init.set_defaults(func=cmd_init)

    p_status = sub.add_parser("status", help="Show version alignment, gitignore guards & active .dev/ files")
    p_status.set_defaults(func=cmd_status)

    p_bump = sub.add_parser("bump", help="Synchronize SemVer across plugin.json, SKILL.md & README.md")
    p_bump.add_argument("version", help="Target semantic version (e.g. 1.0.1 or 1.1.0)")
    p_bump.add_argument("--dry-run", action="store_true", help="Preview version changes without writing files")
    p_bump.set_defaults(func=cmd_bump)

    p_check = sub.add_parser("release-check", help="Run full pre-push release gate (versions, hygiene, self_heal, evals)")
    p_check.set_defaults(func=cmd_release_check)

    p_clean = sub.add_parser("clean", help="1-click wipe of .dev/, temp/scratch/ & __pycache__/")
    p_clean.add_argument("--dry-run", action="store_true", help="Preview what would be cleaned")
    p_clean.set_defaults(func=cmd_clean)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
