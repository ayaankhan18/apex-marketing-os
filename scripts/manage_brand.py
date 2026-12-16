#!/usr/bin/env python3
"""
manage_brand.py — Active Brand Selector, Scaffolding & Diagnostic Engine for Apex Marketing OS
Manages active brand binding, multi-client switching, brand health auditing,
and external user workspace scaffolding.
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

import json
import shutil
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

import re
from datetime import datetime, timezone

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACTIVE_BRAND_FILE = os.path.join("brands", ".active_brand.json")

BANNED_CLICHES = [
    "fast-paced world",
    "delve",
    "game-changer",
    "game changer",
    "supercharge",
    "unleash",
    "elevate",
    "seamless",
    "testament",
    "synergy",
    "paradigm shift",
    "empower",
    "unlock your potential",
    "cutting-edge",
    "cutting edge",
    "revolutionize",
    "dive deep",
]

def get_active_brand(base_dir=REPO_ROOT):
    cfg = os.path.join(base_dir, ACTIVE_BRAND_FILE)
    if os.path.exists(cfg):
        try:
            with open(cfg, "r", encoding="utf-8") as f:
                data = json.load(f)
                brand = data.get("active_brand", "")
                if brand and os.path.exists(os.path.join(base_dir, "brands", brand)):
                    return brand
        except Exception:
            pass
    # Fallback dynamically to first discovered brand directory in brands/
    brands_root = os.path.join(base_dir, "brands")
    if os.path.exists(brands_root):
        for item in os.listdir(brands_root):
            p = os.path.join(brands_root, item)
            if os.path.isdir(p) and not item.startswith(".") and item != "channels.template":
                return item
    return None

def set_active_brand(brand_slug, base_dir=REPO_ROOT, force=False):
    try:
        brand_slug = validate_slug(brand_slug)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return False
    target_dir = os.path.join(base_dir, "brands", brand_slug)
    if not os.path.exists(target_dir):
        print(f"Error: Brand '{brand_slug}' does not exist at {target_dir}", file=sys.stderr)
        return False

    # F-025: Brand Onboarding Gate (Incomplete Brand Activation)
    if not force and brand_slug != "unassigned":
        brand_md = os.path.join(target_dir, "brand.md")
        if os.path.exists(brand_md):
            with open(brand_md, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
            unfilled = []
            for token in ["[Brand Name]", "[e.g. Acme Tech]", "[Offering 1]", "[What tangible result", "[What keeps them awake", "[Insert ", "[TODO"]:
                if token.lower() in content.lower():
                    unfilled.append(token)
            if unfilled:
                print(f"Error: Brand '{brand_slug}' cannot be activated because brand.md contains unpopulated template placeholders: {', '.join(unfilled)}.", file=sys.stderr)
                print("Complete brand onboarding or pass --force to bypass this gate.", file=sys.stderr)
                return False

    cfg = os.path.join(base_dir, ACTIVE_BRAND_FILE)
    now_iso = datetime.now(timezone.utc).isoformat()
    data = {
        "active_brand": brand_slug,
        "updated_at": now_iso
    }
    with open(cfg, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    print(f"Successfully switched active brand to: '{brand_slug}'")
    sync_user_workspace_shelves(base_dir)
    return True

def list_brands(base_dir=REPO_ROOT):
    brands_root = os.path.join(base_dir, "brands")
    if not os.path.exists(brands_root):
        print("No brands directory found.", file=sys.stderr)
        return []

    active = get_active_brand(base_dir)
    brands = []
    for item in os.listdir(brands_root):
        item_path = os.path.join(brands_root, item)
        if os.path.isdir(item_path) and not item.startswith(".") and item != "channels.template":
            brand_md = os.path.join(item_path, "brand.md")
            has_brand_md = os.path.exists(brand_md)
            channels_dir = os.path.join(item_path, "channels")
            channels = []
            if os.path.exists(channels_dir):
                channels = [f.replace("brand-", "").replace(".md", "") for f in os.listdir(channels_dir) if f.endswith(".md")]
            brands.append({
                "slug": item,
                "is_active": (item == active),
                "has_brand_md": has_brand_md,
                "channels": channels
            })
    return brands

def get_tool_preferences(brand_slug, base_dir=REPO_ROOT):
    """Returns the tool_preferences dictionary from settings.json."""
    settings_file = os.path.join(base_dir, "brands", brand_slug, "settings.json")
    if not os.path.exists(settings_file):
        return {}
    try:
        with open(settings_file, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data.get("tool_preferences", {})
    except Exception:
        return {}


def set_tool_preference(brand_slug, key, value, base_dir=REPO_ROOT):
    """Updates a tool preference in settings.json for the specified brand."""
    try:
        brand_slug = validate_slug(brand_slug)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return False

    brand_dir = os.path.join(base_dir, "brands", brand_slug)
    if not os.path.exists(brand_dir):
        print(f"Error: Brand container '{brand_slug}' does not exist.", file=sys.stderr)
        return False

    settings_file = os.path.join(brand_dir, "settings.json")
    data = {}
    if os.path.exists(settings_file):
        try:
            with open(settings_file, "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception as e:
            backup_path = f"{settings_file}.corrupt.{datetime.now().strftime('%Y%m%d%H%M%S')}"
            try:
                shutil.copy2(settings_file, backup_path)
            except Exception:
                pass
            print(f"Error: Failed to parse {settings_file}: {e}. Created backup at {backup_path}. Refusing destructive reset.", file=sys.stderr)
            return False

    if "tool_preferences" not in data or not isinstance(data["tool_preferences"], dict):
        data["tool_preferences"] = {}

    data["tool_preferences"][key] = value

    with open(settings_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    print(f"Updated tool preference for '{brand_slug}': {key} = '{value}'")
    return True


def get_brand_info(brand_slug, base_dir=REPO_ROOT):
    brand_dir = os.path.join(base_dir, "brands", brand_slug)
    if not os.path.exists(brand_dir):
        return None

    brand_md = os.path.join(brand_dir, "brand.md")
    name = brand_slug
    if os.path.exists(brand_md):
        with open(brand_md, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                if line.startswith("# "):
                    name = line.replace("# ", "").split("—")[0].strip()
                    break

    channels_dir = os.path.join(brand_dir, "channels")
    channels = []
    if os.path.exists(channels_dir):
        channels = [f for f in os.listdir(channels_dir) if f.endswith(".md")]

    claims_file = os.path.join(brand_dir, "claims_ledger.json")
    claims_count = 0
    if os.path.exists(claims_file):
        try:
            with open(claims_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                claims_count = len(data.get("claims", [])) if isinstance(data, dict) else len(data)
        except Exception:
            pass

    memory_dir = os.path.join(brand_dir, "memory")
    memory_counts = {}
    if os.path.exists(memory_dir):
        for f in os.listdir(memory_dir):
            if f.endswith(".jsonl"):
                p = os.path.join(memory_dir, f)
                with open(p, "r", encoding="utf-8", errors="ignore") as fh:
                    memory_counts[f] = sum(1 for line in fh if line.strip())

    # Check channel overlay, strategy, logo & dynamic skill reference harvest readiness
    user_ref_root = os.path.join(os.path.expanduser("~/Downloads/Apex User"), "reference", brand_slug)
    placeholder_tokens = ["[e.g.", "[handle]", "[hex", "[url]", "[insert ", "[todo", "[offering 1]", "[official logo url"]

    def is_file_populated(filepath):
        if not os.path.exists(filepath):
            return False
        try:
            txt = open(filepath, "r", encoding="utf-8", errors="ignore").read().lower()
            return len(txt.strip()) > 100 and not any(tok in txt for tok in placeholder_tokens)
        except Exception:
            return False

    def has_reference_files(subdir):
        for cand_sub in (subdir, f"{subdir}s"):
            target = os.path.join(user_ref_root, cand_sub)
            if os.path.exists(target):
                for _, _, files in os.walk(target):
                    for fn in files:
                        if not fn.startswith("."):
                            return True
        return False

    assets_dir = os.path.join(brand_dir, "assets")
    logo_path = None
    for cand_dir in (assets_dir, os.path.join(user_ref_root, "brand")):
        if os.path.exists(cand_dir):
            for fn in os.listdir(cand_dir):
                if fn.lower().startswith("logo.") and fn.lower().endswith((".png", ".svg", ".jpg", ".jpeg", ".webp")):
                    logo_path = os.path.join(cand_dir, fn)
                    break
        if logo_path:
            break

    brand_core_ready = is_file_populated(brand_md)
    strategy_ready = is_file_populated(os.path.join(brand_dir, "strategy.md"))

    products_dir = os.path.join(user_ref_root, "products")
    products_json_p = os.path.join(products_dir, "products.json")
    products_count = 0
    if os.path.exists(products_json_p):
        try:
            pdata = json.load(open(products_json_p, "r", encoding="utf-8"))
            products_count = len([p for p in pdata.get("products", []) if p.get("brand_slug") == brand_slug])
        except Exception:
            pass

    setup_readiness = {
        "brand_core": "READY" if brand_core_ready else "NEEDS_ONBOARDING",
        "brand_logo": f"READY ({os.path.basename(logo_path)})" if logo_path else "MISSING (Drop or extract logo to brands/<slug>/assets/logo.png)",
        "product_catalog": f"READY ({products_count} SKUs in ~/Downloads/Apex User/reference/{brand_slug}/products/)" if products_count > 0 else "EMPTY (Use --add-product to stage SKU packshots)",
        "strategy": "READY" if (strategy_ready or has_reference_files("strategy")) else "NEEDS_FIRST_TIME_HARVEST",
    }

    # Dynamically evaluate every channel overlay in channels/brand-*.md (supports all current & future skills)
    if os.path.exists(channels_dir):
        for cf in sorted(os.listdir(channels_dir)):
            if cf.startswith("brand-") and cf.endswith(".md"):
                ch_key = cf[len("brand-"):-len(".md")]
                overlay_ok = is_file_populated(os.path.join(channels_dir, cf))
                refs_ok = has_reference_files(ch_key)
                setup_readiness[f"{ch_key}_channel"] = "READY" if (overlay_ok and refs_ok) else "NEEDS_FIRST_TIME_HARVEST"

    return {
        "slug": brand_slug,
        "name": name,
        "channels": channels,
        "claims_count": claims_count,
        "memory_counts": memory_counts,
        "tool_preferences": get_tool_preferences(brand_slug, base_dir),
        "logo_path": logo_path,
        "setup_readiness": setup_readiness,
        "is_active": (brand_slug == get_active_brand(base_dir))
    }

def sync_user_workspace_shelves(base_dir=REPO_ROOT):
    """Ensures external user workspace has shelves for all registered brands."""
    bridge_script = os.path.join(base_dir, "scripts", "bridge_user_workspace.py")
    if os.path.exists(bridge_script):
        try:
            import importlib.util
            spec = importlib.util.spec_from_file_location("bridge_user_workspace", bridge_script)
            bridge = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(bridge)
            ws = bridge.get_user_workspace_dir(base_dir)
            ref_dir = os.path.join(ws, "reference")
            out_dir = os.path.join(ws, "outputs")
            os.makedirs(ref_dir, exist_ok=True)
            os.makedirs(out_dir, exist_ok=True)
            brands = list_brands(base_dir)
            for b in brands:
                slug = b["slug"]
                os.makedirs(os.path.join(ref_dir, slug), exist_ok=True)
                os.makedirs(os.path.join(out_dir, slug), exist_ok=True)
            bridge.sync_user_workspace(base_dir=base_dir, ws_dir=ws)
            return ws
        except Exception as e:
            pass
    return None

def create_brand(brand_slug, brand_name, base_dir=REPO_ROOT):
    try:
        brand_slug = validate_slug(brand_slug)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return False
    brand_dir = os.path.join(base_dir, "brands", brand_slug)
    if os.path.exists(brand_dir):
        print(f"Error: Brand directory '{brand_slug}' already exists.", file=sys.stderr)
        return False

    os.makedirs(brand_dir, exist_ok=True)
    channels_dir = os.path.join(brand_dir, "channels")
    memory_dir = os.path.join(brand_dir, "memory")
    assets_dir = os.path.join(brand_dir, "assets")
    os.makedirs(channels_dir, exist_ok=True)
    os.makedirs(memory_dir, exist_ok=True)
    os.makedirs(assets_dir, exist_ok=True)

    # 1. Copy brand.template.md to brand.md
    brand_tmpl = os.path.join(base_dir, "brands", "brand.template.md")
    if os.path.exists(brand_tmpl):
        with open(brand_tmpl, "r", encoding="utf-8") as f:
            content = f.read()
        content = content.replace("[Brand Name]", brand_name).replace("[e.g. Acme Tech]", brand_name)
        content = f"# {brand_name} — Brand Reference (Global Core)\n\n" + content[content.find("## 1."):]
        with open(os.path.join(brand_dir, "brand.md"), "w", encoding="utf-8") as f:
            f.write(content)
    else:
        with open(os.path.join(brand_dir, "brand.md"), "w", encoding="utf-8") as f:
            f.write(f"# {brand_name} — Brand Reference (Global Core)\n\nSingle source of truth for {brand_name}.\n")

    # 2. Copy channel templates to channels/
    tmpl_dir = os.path.join(base_dir, "brands", "channels.template")
    if os.path.exists(tmpl_dir):
        for item in os.listdir(tmpl_dir):
            if item.endswith(".template.md"):
                dest_name = item.replace(".template", "")
                src = os.path.join(tmpl_dir, item)
                with open(src, "r", encoding="utf-8") as f:
                    c = f.read().replace("[Brand Name]", brand_name)
                with open(os.path.join(channels_dir, dest_name), "w", encoding="utf-8") as f:
                    f.write(c)

    # 3. Initialize claims_ledger.json
    with open(os.path.join(brand_dir, "claims_ledger.json"), "w", encoding="utf-8") as f:
        json.dump({"claims": []}, f, indent=2)

    # 4. Initialize strategy.md and settings.json
    with open(os.path.join(brand_dir, "strategy.md"), "w", encoding="utf-8") as f:
        f.write(f"# {brand_name} — Commercial Strategy\n\nCommercial targets, personas, and quarterly campaign goals.\n")

    with open(os.path.join(brand_dir, "settings.json"), "w", encoding="utf-8") as f:
        json.dump({
            "brand_slug": brand_slug,
            "brand_name": brand_name,
            "default_model": "gemini-2.5-pro",
            "enforce_claims_verification": True
        }, f, indent=2)

    # 5. Initialize memory .jsonl files
    for m in ["feedback_log.jsonl", "learnings.jsonl", "experiments.jsonl", "published_posts.jsonl"]:
        open(os.path.join(memory_dir, m), "w", encoding="utf-8").close()

    print(f"Successfully created and scaffolded new brand: '{brand_slug}' ({brand_name})")
    print(f"Internal Directory: {brand_dir}")

    # 6. Scaffold External User Surface in ~/Downloads/Apex User/
    ws = sync_user_workspace_shelves(base_dir)
    if ws:
        print(f"External User Shelf: {ws}/reference/{brand_slug} & {ws}/outputs/{brand_slug}")

    return True

def audit_brand(brand_slug, base_dir=REPO_ROOT):
    brand_dir = os.path.join(base_dir, "brands", brand_slug)
    if not os.path.exists(brand_dir):
        print(f"Error: Brand '{brand_slug}' does not exist at {brand_dir}", file=sys.stderr)
        return False

    brand_md = os.path.join(brand_dir, "brand.md")
    claims_file = os.path.join(brand_dir, "claims_ledger.json")
    channels_dir = os.path.join(brand_dir, "channels")
    memory_dir = os.path.join(brand_dir, "memory")

    issues = []
    strengths = []
    score = 0

    # 1. Brand Core Identity (Max 25 pts)
    if os.path.exists(brand_md):
        score += 10
        with open(brand_md, "r", encoding="utf-8", errors="ignore") as f:
            brand_content = f.read()

        # Check ICP specificity
        icp_match = re.search(r"(##+?\s*.*(?:Target Audience|Audience|ICP|Who This Is For|Who we're talking to).*?)(?=##+|\Z)", brand_content, re.IGNORECASE | re.DOTALL)
        if icp_match and len(icp_match.group(1).strip()) > 60:
            score += 5
            strengths.append("Target Audience / ICP is explicitly defined")
        else:
            issues.append("ICP / Target Audience definition is missing or too vague in brand.md")

        # Check Core Transformation
        trans_match = re.search(r"(##+?\s*.*(?:Core Transformation|Value Proposition|Problem Solved|What we do|Brand Snapshot).*?)(?=##+|\Z)", brand_content, re.IGNORECASE | re.DOTALL)
        if trans_match and len(trans_match.group(1).strip()) > 60:
            score += 5
            strengths.append("Core Transformation / Value Proposition is documented")
        else:
            issues.append("Core Transformation / Value Proposition section is missing or too thin")

        # Check Primary Call to Action / DM Anchor
        cta_match = re.search(r"(##+?\s*.*(?:Call to Action|CTA|DM Anchor|Conversion Goal).*?)(?=##+|\Z)|(?:\*\*.*(?:Call to Action|CTA|DM Anchor).*?\*\*)", brand_content, re.IGNORECASE | re.DOTALL)
        if cta_match:
            score += 5
            strengths.append("Primary CTA / DM Anchor is specified")
        else:
            issues.append("Primary CTA / DM Anchor is missing (copy will lack conversion direction)")
    else:
        issues.append(f"CRITICAL: brand.md does not exist for {brand_slug}")
        brand_content = ""

    # 2. Anti-Cliché Scan (Max 25 pts)
    # Ignore lines that explicitly define negative constraints / banned words
    scan_lines = []
    for line in brand_content.splitlines():
        lower_l = line.lower()
        if any(neg in lower_l for neg in ["never use", "banned words", "negative constraints", "anti-patterns", "do not use"]):
            continue
        scan_lines.append(line)
    scan_text = "\n".join(scan_lines)

    cliche_pts = 25
    found_cliches = []
    for cliche in BANNED_CLICHES:
        pattern = re.compile(rf"\b{re.escape(cliche)}\b", re.IGNORECASE)
        matches = pattern.findall(scan_text)
        if matches:
            found_cliches.append((cliche, len(matches)))
            cliche_pts = max(0, cliche_pts - (5 * len(matches)))

    score += cliche_pts
    if found_cliches:
        for c, count in found_cliches:
            issues.append(f"Banned buzzword detected: '{c}' ({count}x in brand.md)")
    else:
        strengths.append("Zero AI buzzwords or marketing clichés detected in brand.md")

    # 3. Claims Ledger & Grounding (Max 20 pts)
    claims_count = 0
    if os.path.exists(claims_file):
        score += 5
        try:
            with open(claims_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                claims = data.get("claims", []) if isinstance(data, dict) else data
                claims_count = len(claims)
                if claims_count >= 3:
                    score += 15
                    strengths.append(f"Claims Ledger well-grounded ({claims_count} verified proof points)")
                elif claims_count >= 1:
                    score += 10
                    strengths.append(f"Claims Ledger active ({claims_count} verified proof points)")
                else:
                    issues.append("Claims Ledger is empty (0 verified claims). Copy must not use unverified stats.")
        except Exception:
            issues.append("claims_ledger.json exists but could not be parsed as valid JSON")
    else:
        issues.append("claims_ledger.json is missing")

    # 4. Channel Overlays (Max 15 pts)
    expected_channels = ["brand-social.md", "brand-blog.md", "brand-ads.md", "brand-email.md"]
    found_channels = []
    if os.path.exists(channels_dir):
        for ch in expected_channels:
            if os.path.exists(os.path.join(channels_dir, ch)):
                found_channels.append(ch)
        channel_score = int(round((len(found_channels) / len(expected_channels)) * 15))
        score += channel_score
        if len(found_channels) == len(expected_channels):
            strengths.append("Full channel overlay coverage (4/4 channels active)")
        else:
            strengths.append(f"Channel overlays partially active ({len(found_channels)}/{len(expected_channels)})")
    else:
        issues.append("channels/ directory missing")

    # 5. Continuous Learning & Memory (Max 15 pts)
    memory_score = 0
    if os.path.exists(memory_dir):
        memory_score += 5
        active_entries = 0
        for f in ["feedback_log.jsonl", "learnings.jsonl", "experiments.jsonl", "published_posts.jsonl"]:
            p = os.path.join(memory_dir, f)
            if os.path.exists(p):
                with open(p, "r", encoding="utf-8", errors="ignore") as fh:
                    active_entries += sum(1 for line in fh if line.strip())
        if active_entries > 0:
            memory_score += 10
            strengths.append(f"Memory learning loop active ({active_entries} recorded entries)")
        else:
            memory_score += 5
            strengths.append("Memory containers initialized (ready to record feedback)")
    else:
        issues.append("memory/ directory missing")
    score += memory_score

    # Determine Grade
    if score >= 90:
        grade = "A (Production-Ready)"
    elif score >= 75:
        grade = "B (Strong Foundation)"
    elif score >= 50:
        grade = "C (Minimum Viable)"
    else:
        grade = "D (Needs Onboarding)"

    # Print Report
    print("=" * 64)
    print(f"  APEX BRAND DIAGNOSTIC AUDIT: '{brand_slug}'")
    print(f"  Health Score: {score}/100 | Grade: {grade}")
    print("=" * 64)

    if strengths:
        print("\n[STRENGTHS]")
        for s in strengths:
            print(f"  + {s}")

    if issues:
        print("\n[AREAS FOR IMPROVEMENT]")
        for iss in issues:
            print(f"  ! {iss}")
    else:
        print("\n[AREAS FOR IMPROVEMENT]")
        print("  None! Brand container is in pristine condition.")

    print("\n[RECOMMENDATION]")
    if score >= 90:
        print(f"  Ready for high-velocity campaign generation. Use /social:post, /blog:write, etc.")
    elif score >= 75:
        print(f"  Add 1-2 verified stats into claims_ledger.json to reach Grade A perfection.")
    elif score >= 50:
        print(f"  Run /brand:audit or update brand.md to clarify ICP and Primary CTA.")
    else:
        print(f"  Run the Anti-Interrogation Onboarding Protocol to build a robust brand.md.")

    print("=" * 64)
    return True

def export_brand(brand_slug, base_dir=REPO_ROOT):
    brand_dir = os.path.join(base_dir, "brands", brand_slug)
    if not os.path.exists(brand_dir):
        print(f"Error: Brand '{brand_slug}' not found at {brand_dir}", file=sys.stderr)
        return False

    bridge_script = os.path.join(base_dir, "scripts", "bridge_user_workspace.py")
    ws_dir = os.path.join(os.path.expanduser("~"), "Downloads", "Apex User")
    if os.path.exists(bridge_script):
        try:
            import importlib.util
            spec = importlib.util.spec_from_file_location("bridge_user_workspace", bridge_script)
            bridge = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(bridge)
            ws_dir = bridge.get_user_workspace_dir(base_dir)
        except Exception:
            pass

    shared_dir = os.path.join(ws_dir, "shared-brands")
    os.makedirs(shared_dir, exist_ok=True)
    dest_brand_dir = os.path.join(shared_dir, brand_slug)
    
    # Clean previous export if any
    if os.path.exists(dest_brand_dir):
        shutil.rmtree(dest_brand_dir)
    os.makedirs(dest_brand_dir, exist_ok=True)

    # 1. Copy core files
    for f in ["brand.md", "strategy.md", "claims_ledger.json", "settings.json"]:
        src = os.path.join(brand_dir, f)
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(dest_brand_dir, f))

    # 2. Copy channels/
    src_channels = os.path.join(brand_dir, "channels")
    if os.path.exists(src_channels):
        dest_channels = os.path.join(dest_brand_dir, "channels")
        shutil.copytree(src_channels, dest_channels, dirs_exist_ok=True)

    # 3. Copy a standalone markdown file directly in shared-brands/<brand_slug>-brand.md for quick 1-file sharing
    src_brand_md = os.path.join(brand_dir, "brand.md")
    standalone_md = os.path.join(shared_dir, f"{brand_slug}-brand.md")
    if os.path.exists(src_brand_md):
        shutil.copy2(src_brand_md, standalone_md)

    # 4. Generate HOW_TO_USE_THIS_BRAND.md inside dest_brand_dir
    brand_info = get_brand_info(brand_slug, base_dir)
    brand_display_name = brand_info["name"] if brand_info else brand_slug.title()

    how_to_content = f"""# 📦 Apex Brand Package: {brand_display_name} (`{brand_slug}`)

This is a complete, self-contained brand package created with **Apex Marketing OS**.
You can use this brand package on any computer running Apex Marketing OS to immediately produce on-brand social media, SEO blogs, ad campaigns, and pitch decks.

---

## 🚀 How to Install This Brand (1 Step)

### Option 1: Via Apex Command Line (Fastest)
If you have Apex Marketing OS installed, simply copy this folder into your `~/Downloads/Apex User/shared-brands/` and run:
```bash
python scripts/manage_brand.py --import "{brand_slug}"
```
Or specify the exact path to this folder:
```bash
python scripts/manage_brand.py --import "path/to/{brand_slug}"
```

### Option 2: Manual Drag & Drop
Copy this entire `{brand_slug}` folder into your Apex repository under:
```
apex-marketing-os/brands/{brand_slug}/
```
Then switch to it:
```bash
python scripts/manage_brand.py --switch {brand_slug}
```
Or tell the AI in chat:
> *"Switch to brand {brand_slug} and write our next LinkedIn post."*

---

## 📂 Package Contents
| File / Directory | What It Controls |
|---|---|
| `brand.md` | Core Brand Identity, Tone, Target Audience (ICP), and Voice Constraints |
| `strategy.md` | Commercial Positioning, Buyer Personas, and Messaging Pillars |
| `claims_ledger.json` | Verified Statistics, Case Studies, and Numerical Proof Points |
| `settings.json` | Execution Parameters (Model choice, character limits, verification rules) |
| `channels/` | Channel Overlays (`brand-social.md`, `brand-blog.md`, `brand-ads.md`, `brand-email.md`) |

---
*Created with Apex Marketing OS. High-Performance, Multi-Brand Digital Marketing Automation.*
"""
    with open(os.path.join(dest_brand_dir, "HOW_TO_USE_THIS_BRAND.md"), "w", encoding="utf-8") as f:
        f.write(how_to_content)

    # Sync workspace
    sync_user_workspace_shelves(base_dir)

    print("=" * 64)
    print(f"  EXPORT COMPLETE: Brand Package for '{brand_slug}'")
    print("=" * 64)
    print(f"  📁 Full Brand Package:  {dest_brand_dir}")
    print(f"  📄 Standalone Brand MD: {standalone_md}")
    print(f"  📖 Instructions Guide:  {os.path.join(dest_brand_dir, 'HOW_TO_USE_THIS_BRAND.md')}")
    print("\n[HOW TO SHARE WITH A COLLEAGUE]")
    print(f"  • Share the folder '{brand_slug}' or zip it and send via Slack/Email/Drive.")
    print(f"  • Or share '{brand_slug}-brand.md' if they only need the raw voice rules.")
    print(f"  • Your colleague can install it in 1 step using:")
    print(f"    python scripts/manage_brand.py --import {brand_slug}")
    print("=" * 64)
    return True

def export_all_brands(base_dir=REPO_ROOT):
    brands = list_brands(base_dir)
    if not brands:
        print("No registered brands found to export.", file=sys.stderr)
        return False
    print(f"Exporting {len(brands)} registered brand(s)...")
    for b in brands:
        export_brand(b["slug"], base_dir)
    return True

def import_brand(source_path_or_slug, base_dir=REPO_ROOT):
    bridge_script = os.path.join(base_dir, "scripts", "bridge_user_workspace.py")
    ws_dir = os.path.join(os.path.expanduser("~"), "Downloads", "Apex User")
    if os.path.exists(bridge_script):
        try:
            import importlib.util
            spec = importlib.util.spec_from_file_location("bridge_user_workspace", bridge_script)
            bridge = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(bridge)
            ws_dir = bridge.get_user_workspace_dir(base_dir)
        except Exception:
            pass

    shared_dir = os.path.join(ws_dir, "shared-brands")
    
    candidate_dir = os.path.join(shared_dir, source_path_or_slug)
    candidate_file = os.path.join(shared_dir, f"{source_path_or_slug}-brand.md")
    candidate_file_raw = os.path.join(shared_dir, source_path_or_slug)

    source_is_file = False
    resolved_source = None
    brand_slug = None

    if os.path.isdir(candidate_dir):
        resolved_source = candidate_dir
        brand_slug = source_path_or_slug
    elif os.path.isdir(source_path_or_slug):
        resolved_source = os.path.abspath(source_path_or_slug)
        brand_slug = os.path.basename(resolved_source)
    elif os.path.isfile(source_path_or_slug):
        resolved_source = os.path.abspath(source_path_or_slug)
        source_is_file = True
        brand_slug = os.path.basename(resolved_source).replace("-brand.md", "").replace(".md", "")
    elif os.path.isfile(candidate_file):
        resolved_source = candidate_file
        source_is_file = True
        brand_slug = source_path_or_slug
    elif os.path.isfile(candidate_file_raw):
        resolved_source = candidate_file_raw
        source_is_file = True
        brand_slug = os.path.basename(candidate_file_raw).replace("-brand.md", "").replace(".md", "")
    else:
        print(f"Error: Brand package '{source_path_or_slug}' not found in {shared_dir} or local filesystem.", file=sys.stderr)
        return False

    dest_brand_dir = os.path.join(base_dir, "brands", brand_slug)
    os.makedirs(dest_brand_dir, exist_ok=True)

    if source_is_file:
        print(f"Importing standalone brand file: {resolved_source}")
        shutil.copy2(resolved_source, os.path.join(dest_brand_dir, "brand.md"))
        if not os.path.exists(os.path.join(dest_brand_dir, "claims_ledger.json")):
            with open(os.path.join(dest_brand_dir, "claims_ledger.json"), "w", encoding="utf-8") as f:
                json.dump({"claims": []}, f, indent=2)
        if not os.path.exists(os.path.join(dest_brand_dir, "strategy.md")):
            with open(os.path.join(dest_brand_dir, "strategy.md"), "w", encoding="utf-8") as f:
                f.write(f"# {brand_slug.title()} — Commercial Strategy\n\nImported brand strategy.\n")
        if not os.path.exists(os.path.join(dest_brand_dir, "settings.json")):
            with open(os.path.join(dest_brand_dir, "settings.json"), "w", encoding="utf-8") as f:
                json.dump({"brand_slug": brand_slug, "brand_name": brand_slug.title(), "default_model": "gemini-2.5-pro", "enforce_claims_verification": True}, f, indent=2)
    else:
        print(f"Importing full brand package from: {resolved_source}")
        for item in os.listdir(resolved_source):
            if item.startswith(".") or item == "HOW_TO_USE_THIS_BRAND.md":
                continue
            s = os.path.join(resolved_source, item)
            d = os.path.join(dest_brand_dir, item)
            if os.path.isdir(s):
                shutil.copytree(s, d, dirs_exist_ok=True)
            else:
                shutil.copy2(s, d)

    memory_dir = os.path.join(dest_brand_dir, "memory")
    os.makedirs(memory_dir, exist_ok=True)
    for m in ["feedback_log.jsonl", "learnings.jsonl", "experiments.jsonl", "published_posts.jsonl"]:
        p = os.path.join(memory_dir, m)
        if not os.path.exists(p):
            open(p, "w", encoding="utf-8").close()

    sync_user_workspace_shelves(base_dir)

    print("=" * 64)
    print(f"  IMPORT SUCCESSFUL: Brand '{brand_slug}' is now installed!")
    print("=" * 64)
    print(f"  Internal Container: {dest_brand_dir}")
    print(f"  External Shelves:   {ws_dir}/reference/{brand_slug} & {ws_dir}/outputs/{brand_slug}")
    print(f"\nTo activate this brand, run:")
    print(f"  python scripts/manage_brand.py --switch {brand_slug}")
    print(f"Or in chat, say: 'Switch to brand {brand_slug}'")
    print("=" * 64)
    return True

def main():
    parser = argparse.ArgumentParser(description="Apex Marketing OS Active Brand Selector & Manager")
    parser.add_argument("--current", action="store_true", help="Display the currently active brand")
    parser.add_argument("--status", type=str, nargs="?", const="CURRENT", help="Display active brand status and health profile")
    parser.add_argument("--list", action="store_true", help="List all registered brands")
    parser.add_argument("--switch", type=str, help="Switch the active brand to the specified slug")
    parser.add_argument("--force", action="store_true", help="Force brand activation even if template placeholders are unfilled")
    parser.add_argument("--info", type=str, nargs="?", const="CURRENT", help="Display detailed info for brand (defaults to active)")
    parser.add_argument("--create", type=str, help="Scaffold a new brand container with the given slug")
    parser.add_argument("--name", type=str, help="Full brand display name (used with --create)")
    parser.add_argument("--audit", type=str, nargs="?", const="CURRENT", help="Audit brand container health and compliance (defaults to active)")
    parser.add_argument("--export", type=str, nargs="?", const="CURRENT", help="Export a brand package to ~/Downloads/Apex User/shared-brands/ (defaults to active brand)")
    parser.add_argument("--export-all", action="store_true", help="Export all registered brands to ~/Downloads/Apex User/shared-brands/")
    parser.add_argument("--import-brand", "--import", dest="import_brand", type=str, help="Import a brand package or brand.md from ~/Downloads/Apex User/shared-brands/ or custom path")
    parser.add_argument("--sync-workspace", action="store_true", help="Sync all registered brands with the external user workspace (~/Downloads/Apex User/)")
    parser.add_argument("--set-tool-preference", nargs=2, metavar=("KEY", "VALUE"), help="Set a persistent tool preference for a brand (e.g. carousel_engine canva)")
    parser.add_argument("--get-tool-preferences", action="store_true", help="Display all tool preferences for a brand")
    parser.add_argument("--update-colors", nargs="+", metavar="HEX", help="Cascade new brand hex colors (primary [secondary] [accent]) across brand.md, settings.json, and all channels/brand-*.md")
    parser.add_argument("--update-logo", type=str, metavar="PATH_OR_URL", help="Save or update the brand logo in brands/<slug>/assets/logo.png and mirror to ~/Downloads/Apex User/reference/<slug>/brand/")
    parser.add_argument("--update-tagline", type=str, metavar="TAGLINE", help="Cascade a new brand footer tagline across brand.md, settings.json, and channels/")
    parser.add_argument("--add-product", type=str, metavar="PRODUCT_NAME", help="Add or update a brand-isolated SKU in ~/Downloads/Apex User/reference/<brand>/products/products.json")
    parser.add_argument("--price", type=str, default="", help="Product price (used with --add-product)")
    parser.add_argument("--image", type=str, default="", help="Product packshot URL or local file path (used with --add-product)")
    parser.add_argument("--features", type=str, default="", help="Key product features/ingredients (used with --add-product)")
    parser.add_argument("--url", type=str, default="", help="Official product page URL (used with --add-product)")
    parser.add_argument("--list-products", action="store_true", help="List all registered products for the active/specified brand")
    parser.add_argument("--brand", type=str, help="Target brand slug (defaults to active brand)")
    args = parser.parse_args()

    base_dir = REPO_ROOT

    if args.add_product or args.list_products:
        target_brand = args.brand or get_active_brand(base_dir)
        if not target_brand:
            print("Error: No active brand found. Use --brand <slug> to specify target brand.", file=sys.stderr)
            sys.exit(1)
        target_brand = validate_slug(target_brand)
        b_dir = os.path.join(base_dir, "brands", target_brand)
        if not os.path.exists(b_dir):
            print(f"Error: Brand '{target_brand}' does not exist in brands/.", file=sys.stderr)
            sys.exit(1)

        prod_dir = os.path.join(os.path.expanduser("~/Downloads/Apex User"), "reference", target_brand, "products")
        os.makedirs(prod_dir, exist_ok=True)
        prod_json_path = os.path.join(prod_dir, "products.json")
        catalog = {"brand_slug": target_brand, "products": []}
        if os.path.exists(prod_json_path):
            try:
                loaded = json.load(open(prod_json_path, "r", encoding="utf-8"))
                if loaded.get("brand_slug") == target_brand:
                    catalog = loaded
            except Exception:
                pass

        if args.list_products:
            prods = [p for p in catalog.get("products", []) if p.get("brand_slug") == target_brand]
            print(f"Registered Products for Brand '{target_brand}' ({len(prods)} SKUs):")
            for p in prods:
                print(f"  • [{p.get('product_slug')}] {p.get('name')} | Price: {p.get('price') or 'N/A'} | Packshot: {p.get('packshot_file') or 'None'}")
            return

        prod_name = args.add_product.strip()
        prod_slug = re.sub(r'[^a-z0-9]+', '-', prod_name.lower()).strip('-') or "sku"
        packshot_rel = ""
        if args.image:
            src_img = args.image.strip()
            ext = os.path.splitext(src_img.split("?")[0])[1].lower() or ".png"
            if ext not in (".png", ".webp", ".jpg", ".jpeg", ".svg"):
                ext = ".png"
            dest_img = os.path.join(prod_dir, f"{prod_slug}{ext}")
            if src_img.startswith(("http://", "https://")):
                try:
                    import urllib.request
                    req = urllib.request.Request(src_img, headers={"User-Agent": "Mozilla/5.0"})
                    with urllib.request.urlopen(req, timeout=15) as resp:
                        open(dest_img, "wb").write(resp.read())
                    packshot_rel = f"{prod_slug}{ext}"
                except Exception as e:
                    print(f"Error downloading packshot from {src_img}: {e}", file=sys.stderr)
                    sys.exit(1)
            elif os.path.exists(src_img):
                shutil.copy2(src_img, dest_img)
                packshot_rel = f"{prod_slug}{ext}"
            else:
                print(f"Error: Product image not found: {src_img}", file=sys.stderr)
                sys.exit(1)

        existing = [p for p in catalog.get("products", []) if p.get("product_slug") != prod_slug and p.get("brand_slug") == target_brand]
        entry = {
            "brand_slug": target_brand,
            "product_slug": prod_slug,
            "name": prod_name,
            "price": args.price.strip(),
            "key_features": args.features.strip(),
            "product_url": args.url.strip(),
            "packshot_file": packshot_rel
        }
        existing.append(entry)
        catalog["products"] = existing
        with open(prod_json_path, "w", encoding="utf-8") as pf:
            json.dump(catalog, pf, indent=2)
        print(f"[SKU REGISTERED] Brand '{target_brand}' -> '{prod_name}' (`{prod_slug}`) saved in {prod_dir}")
        return

    if args.update_colors or args.update_logo or args.update_tagline:
        target_brand = args.brand or get_active_brand(base_dir)
        if not target_brand:
            print("Error: No active brand found. Use --brand <slug> to specify target brand.", file=sys.stderr)
            sys.exit(1)
        b_dir = os.path.join(base_dir, "brands", target_brand)
        if not os.path.exists(b_dir):
            print(f"Error: Brand '{target_brand}' does not exist.", file=sys.stderr)
            sys.exit(1)

        settings_p = os.path.join(b_dir, "settings.json")
        sdata = {}
        if os.path.exists(settings_p):
            try:
                sdata = json.load(open(settings_p, "r", encoding="utf-8"))
            except Exception:
                sdata = {}
        dtokens = sdata.setdefault("design_tokens", {})

        if args.update_colors:
            cols = [c if c.startswith("#") else f"#{c}" for c in args.update_colors]
            dtokens["primary"] = cols[0]
            if len(cols) > 1:
                dtokens["secondary"] = cols[1]
            if len(cols) > 2:
                dtokens["accent"] = cols[2]
            # Cascade into brand.md and channels/brand-social.md
            b_md = os.path.join(b_dir, "brand.md")
            if os.path.exists(b_md):
                txt = open(b_md, "r", encoding="utf-8").read()
                txt = re.sub(r'(\|\s*Primary Accent Color\s*\|\s*)`?[^|\n]+`?', rf'\1`{cols[0]}`', txt)
                if len(cols) > 1:
                    txt = re.sub(r'(\|\s*Secondary Accent\s*\|\s*)`?[^|\n]+`?', rf'\1`{cols[1]}`', txt)
                open(b_md, "w", encoding="utf-8").write(txt)
            soc_md = os.path.join(b_dir, "channels", "brand-social.md")
            if os.path.exists(soc_md):
                stxt = open(soc_md, "r", encoding="utf-8").read()
                color_line = f"- **Brand Hex Colors:** Primary: `{cols[0]}`"
                if len(cols) > 1:
                    color_line += f", Secondary: `{cols[1]}`"
                if len(cols) > 2:
                    color_line += f", Accent: `{cols[2]}`"
                stxt = re.sub(r'-\s*\*\*Brand Hex Colors:\*\*[^\n]+', color_line, stxt)
                open(soc_md, "w", encoding="utf-8").write(stxt)
            print(f"[CASCADED COLORS] Updated '{target_brand}' design tokens -> {cols} across brand.md, settings.json, and channels/")

        if args.update_logo:
            src_logo = args.update_logo
            assets_d = os.path.join(b_dir, "assets")
            os.makedirs(assets_d, exist_ok=True)
            ext = os.path.splitext(src_logo.split("?")[0])[1].lower() or ".png"
            if ext not in (".png", ".svg", ".jpg", ".jpeg", ".webp"):
                ext = ".png"
            dest_logo = os.path.join(assets_d, f"logo{ext}")
            user_logo_dir = os.path.join(os.path.expanduser("~/Downloads/Apex User"), "reference", target_brand, "brand")
            os.makedirs(user_logo_dir, exist_ok=True)
            user_logo = os.path.join(user_logo_dir, f"logo{ext}")
            if src_logo.startswith(("http://", "https://")):
                try:
                    import urllib.request
                    req = urllib.request.Request(src_logo, headers={"User-Agent": "Mozilla/5.0"})
                    with urllib.request.urlopen(req, timeout=15) as resp:
                        raw = resp.read()
                    open(dest_logo, "wb").write(raw)
                    open(user_logo, "wb").write(raw)
                except Exception as e:
                    print(f"Error downloading logo from {src_logo}: {e}", file=sys.stderr)
                    sys.exit(1)
            elif os.path.exists(src_logo):
                shutil.copy2(src_logo, dest_logo)
                shutil.copy2(src_logo, user_logo)
            else:
                print(f"Error: Logo source not found: {src_logo}", file=sys.stderr)
                sys.exit(1)
            dtokens["logo_path"] = f"brands/{target_brand}/assets/logo{ext}"
            print(f"[CASCADED LOGO] Saved official logo to {dest_logo} and mirrored to {user_logo}")

        if args.update_tagline:
            dtokens["tagline"] = args.update_tagline.strip()
            b_md = os.path.join(b_dir, "brand.md")
            if os.path.exists(b_md):
                txt = open(b_md, "r", encoding="utf-8").read()
                txt = re.sub(r'(\|\s*Brand Footer Tagline\s*\|\s*)`?[^|\n]+`?', rf'\1`{args.update_tagline.strip()}`', txt)
                open(b_md, "w", encoding="utf-8").write(txt)
            print(f"[CASCADED TAGLINE] Updated '{target_brand}' tagline -> '{args.update_tagline.strip()}'")

        with open(settings_p, "w", encoding="utf-8") as sf:
            json.dump(sdata, sf, indent=2)
        return

    if args.set_tool_preference:
        key, value = args.set_tool_preference
        target_brand = args.brand or get_active_brand(base_dir)
        if not target_brand:
            print("Error: No active brand found. Use --brand <slug> to specify target brand.", file=sys.stderr)
            sys.exit(1)
        set_tool_preference(target_brand, key, value, base_dir)
        return

    if args.get_tool_preferences:
        target_brand = args.brand or get_active_brand(base_dir)
        if not target_brand:
            print("Error: No active brand found. Use --brand <slug> to specify target brand.", file=sys.stderr)
            sys.exit(1)
        prefs = get_tool_preferences(target_brand, base_dir)
        print(f"Tool Preferences for '{target_brand}':")
        if not prefs:
            print("  (No tool preferences configured yet)")
        for k, v in prefs.items():
            print(f"  • {k}: {v}")
        return

    if args.switch:
        if not set_active_brand(args.switch, base_dir, force=args.force):
            sys.exit(1)
        return

    if args.list:
        brands = list_brands(base_dir)
        print("Registered Apex Brands:")
        for b in brands:
            active_marker = " [ACTIVE]" if b["is_active"] else ""
            channels_str = ", ".join(b["channels"]) if b["channels"] else "none"
            print(f"  • {b['slug']}{active_marker} (Channels: {channels_str})")
        return

    if args.export_all:
        export_all_brands(base_dir)
        return

    if args.export:
        slug = get_active_brand(base_dir) if args.export == "CURRENT" else args.export
        export_brand(slug, base_dir)
        return

    if args.import_brand:
        import_brand(args.import_brand, base_dir)
        return

    if args.status:
        slug = get_active_brand(base_dir) if args.status == "CURRENT" else args.status
        if not slug:
            print("Current Active Brand: None (No brand is currently active. Use /brand:new or --create to onboard one).")
            return
        info = get_brand_info(slug, base_dir)
        if not info:
            print(f"Brand '{slug}' not found.", file=sys.stderr)
            return
        status = "ACTIVE" if info["is_active"] else "INACTIVE"
        print(f"Brand Status: {info['name']} (`{info['slug']}`) [{status}]")
        print(f"  Channels: {', '.join(info['channels']) if info['channels'] else 'None'}")
        print(f"  Verified Claims: {info['claims_count']}")
        print(f"  Memory Records: {sum(info['memory_counts'].values())} entries")
        if info.get("setup_readiness"):
            sr = info["setup_readiness"]
            print("  Setup & Reference Readiness (All Active & Future Channels):")
            for rk, rv in sr.items():
                label = rk.replace("_", " ").title()
                print(f"    - {label:<36} {rv}")
        if info.get("tool_preferences"):
            print("  Tool Preferences:")
            for pk, pv in info["tool_preferences"].items():
                print(f"    - {pk}: {pv}")
        return

    if args.info:
        slug = get_active_brand(base_dir) if args.info == "CURRENT" else args.info
        if not slug:
            print("Error: No active brand found. Use --list to see registered brands.", file=sys.stderr)
            sys.exit(1)
        info = get_brand_info(slug, base_dir)
        if not info:
            print(f"Brand '{slug}' not found.", file=sys.stderr)
            sys.exit(1)
        status = "ACTIVE" if info["is_active"] else "INACTIVE"
        print(f"Brand Profile: {info['name']} (`{info['slug']}`) [{status}]")
        print(f"  Channels: {', '.join(info['channels']) if info['channels'] else 'None'}")
        print(f"  Verified Claims: {info['claims_count']}")
        print(f"  Memory Records:")
        for k, v in info['memory_counts'].items():
            print(f"    - {k}: {v} entries")
        if info.get("tool_preferences"):
            print("  Tool Preferences:")
            for pk, pv in info["tool_preferences"].items():
                print(f"    - {pk}: {pv}")
        return

    if args.create:
        name = args.name or args.create.replace("-", " ").title()
        if not create_brand(args.create, name, base_dir):
            sys.exit(1)
        return

    if args.audit:
        slug = get_active_brand(base_dir) if args.audit == "CURRENT" else args.audit
        if not slug:
            print("Error: No active brand found to audit. Use --create <brand_slug> to create one first.", file=sys.stderr)
            sys.exit(1)
        audit_brand(slug, base_dir)
        return

    if args.sync_workspace:
        ws = sync_user_workspace_shelves(base_dir)
        if ws:
            print(f"Successfully synced external user workspace at: {ws}")
        else:
            print("External user workspace sync completed.")
        return

    # Default action: show current
    current = get_active_brand(base_dir)
    if current:
        print(f"Current Active Brand: '{current}'")
        print("Use --switch <brand_slug> to change, --list to see all brands, or --audit to inspect health.")
    else:
        print("No active brand currently set.")
        print("Use --create <brand_slug> or /brand:new to onboard your first brand.")

if __name__ == "__main__":
    main()
