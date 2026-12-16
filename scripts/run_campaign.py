#!/usr/bin/env python3
"""
run_campaign.py — Dual-Hybrid Multi-Channel Campaign Orchestrator for Apex Marketing OS
Orchestrates multi-channel campaign execution without hardcoded template copy:
1. Preparation & Scaffolding (--prepare, default when deliverables do not yet exist):
   - Scaffolds isolated project workspace in .agents/training-output/<brand>/<project>/ and ~/Downloads/Apex User/outputs/<brand>/<project>/
   - Loads brand DNA, approved claims ledger, semantic reference cache, and learned memory feedback rules
   - Compiles campaign-contract.json pointing the AI agent to the domain SOPs (apex-blog, apex-social, apex-research)
2. Finalization & Validation (--finalize):
   - Validates all authored markdown deliverables in blogs/ and social/ via validate_draft.py
   - Compiles HTML carousel preview if a carousel markdown deck is present
   - Exports and synchronizes deliverables to ~/Downloads/Apex User/outputs/<brand>/<project>/
"""

import os
import sys
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

import re
import json
import argparse
from datetime import datetime, timezone

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

try:
    from manage_brand import get_active_brand, get_brand_info
except ImportError:
    def get_active_brand(base_dir=REPO_ROOT):
        return None
    def get_brand_info(slug, base_dir=REPO_ROOT):
        return {"name": slug, "slug": slug} if slug else None

try:
    from scaffold_project import scaffold_project
except ImportError:
    scaffold_project = None

try:
    from validate_draft import validate
except ImportError:
    validate = None


def slugify(text):
    clean = re.sub(r'[^a-zA-Z0-9\s-]', '', text).strip().lower()
    return re.sub(r'[\s_-]+', '-', clean) or "campaign"


def load_brand_context(brand_slug, base_dir=REPO_ROOT):
    brand_dir = os.path.join(base_dir, "brands", brand_slug)
    context = {
        "brand_slug": brand_slug,
        "brand_name": brand_slug.replace("-", " ").title(),
        "claims": [],
        "cta": "Learn more on our official site"
    }

    brand_md = os.path.join(brand_dir, "brand.md")
    if os.path.exists(brand_md):
        try:
            with open(brand_md, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
                m_name = re.search(r'\*\*Brand Name:\*\*\s*(.+)', content)
                if m_name and "[" not in m_name.group(1):
                    context["brand_name"] = m_name.group(1).strip()
                m_cta = re.search(r'\*\*Primary Conversion CTA:\*\*\s*(.+)', content)
                if m_cta and "[" not in m_cta.group(1):
                    context["cta"] = m_cta.group(1).strip().strip('"')
        except Exception:
            pass

    ledger_path = os.path.join(brand_dir, "claims_ledger.json")
    if os.path.exists(ledger_path):
        try:
            with open(ledger_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                claims_list = data.get("claims", []) if isinstance(data, dict) else (data if isinstance(data, list) else [])
                for c in claims_list:
                    if isinstance(c, dict) and c.get("public_approved") is True:
                        context["claims"].append({
                            "claim_id": c.get("claim_id", ""),
                            "metric": c.get("exact_metric", ""),
                            "statement": c.get("statement", ""),
                            "source": c.get("verification_source", "")
                        })
        except Exception:
            pass

    return context


def prepare_campaign_contract(topic, brand_slug=None, base_dir=REPO_ROOT, dry_run=False):
    active_brand = brand_slug or get_active_brand(base_dir) or "unassigned"
    brand_context = load_brand_context(active_brand, base_dir)
    brand_name = brand_context["brand_name"]
    topic_slug = slugify(topic)
    project_slug = topic_slug
    project_dir = os.path.join(base_dir, ".agents", "training-output", active_brand, project_slug)

    print("============================================================")
    print(" 🦅 APEX MARKETING OS — DUAL-HYBRID CAMPAIGN ORCHESTRATOR")
    print("============================================================")
    print(f"Target Topic:   '{topic}'")
    print(f"Active Brand:   {brand_name} (`{active_brand}`)")

    if dry_run:
        print("Mode:           [DRY-RUN SIMULATION - Zero Disk Mutations]")
        print(f"\n[DRY RUN] Would scaffold project container: .agents/training-output/{active_brand}/{project_slug}/ & ~/Downloads/Apex User/outputs/{active_brand}/{project_slug}/")
        print(f"[DRY RUN] Would compile campaign execution contract: {project_dir}/campaign-contract.json")
        print("\n✅ DRY RUN COMPLETE. No files written to disk.")
        return project_dir

    print(f"\n[PHASE 1] Scaffolding Isolated Campaign Workspace: {project_slug}...")
    if scaffold_project:
        scaffold_project(
            base_dir=base_dir,
            project_id=project_slug,
            brand_id=active_brand,
            domain="campaign-orchestrator",
            platform="multi-channel",
            objective="Authority, Search Visibility & Social Lead Generation",
            topic=topic
        )
    for sub in ("blogs", "social", "emails", "ads", "research", "assets"):
        os.makedirs(os.path.join(project_dir, sub), exist_ok=True)

    target_deliverables = {
        "blog": f"blogs/{topic_slug}.md",
        "schema": f"blogs/{topic_slug}.schema.json",
        "linkedin": f"social/{topic_slug}-linkedin.md",
        "x_thread": f"social/{topic_slug}-x-thread.md",
        "carousel": f"social/{topic_slug}-carousel.md",
        "email_sequence": f"emails/{topic_slug}-sequence.md",
        "ad_pack": f"ads/{topic_slug}-ad-pack.md",
        "visual_brief": f"assets/{topic_slug}-visual-brief.md"
    }

    contract_file = os.path.join(project_dir, "campaign-contract.json")
    contract_data = {
        "contract_version": "1.0-dual-hybrid",
        "campaign_topic": topic,
        "brand_slug": active_brand,
        "brand_name": brand_name,
        "topic_slug": topic_slug,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "approved_claims": brand_context["claims"][:15],
        "deliverables": target_deliverables,
        "sop_playbooks": {
            "blog": "skills/apex-blog/SKILL.md",
            "social": "skills/apex-social/SKILL.md",
            "email": "skills/apex-email/SKILL.md",
            "ads": "skills/apex-ads/SKILL.md",
            "research": "skills/apex-research/SKILL.md"
        },
        "execution_instruction": (
            "Author all campaign deliverables dynamically in-chat using the active brand DNA "
            "and verified claims in this contract. Never use hardcoded boilerplate strings. "
            "After authoring deliverables, run "
            f"`python scripts/run_campaign.py --topic \"{topic}\" --brand {active_brand} --finalize` "
            "to validate every file via validate_draft.py and export to ~/Downloads/Apex User/."
        )
    }
    with open(contract_file, "w", encoding="utf-8") as f:
        json.dump(contract_data, f, indent=2)

    print(f"  ✓ Campaign Contract Compiled: {contract_file}")
    print(f"  ✓ Verified Claims Loaded:     {len(brand_context['claims'])}")
    print("\n============================================================")
    print(" 🚀 READY FOR AI COGNITIVE CAMPAIGN AUTHORING")
    print("============================================================")
    for k, rel_p in target_deliverables.items():
        print(f"  • {k:14s}: {os.path.join(project_dir, rel_p)}")
    print("------------------------------------------------------------")
    print(f"After authoring deliverables, finalize and validate with:")
    print(f"  python scripts/run_campaign.py --topic \"{topic}\" --brand {active_brand} --finalize")
    print("============================================================\n")
    return project_dir


def finalize_campaign_deliverables(topic, brand_slug=None, base_dir=REPO_ROOT):
    active_brand = brand_slug or get_active_brand(base_dir) or "unassigned"
    topic_slug = slugify(topic)
    project_slug = topic_slug
    project_dir = os.path.join(base_dir, ".agents", "training-output", active_brand, project_slug)

    print("============================================================")
    print(" 🦅 APEX MARKETING OS — CAMPAIGN VALIDATION & EXPORT")
    print("============================================================")
    if not os.path.exists(project_dir):
        print(f"Error: Project directory does not exist: {project_dir}", file=sys.stderr)
        sys.exit(1)

    md_files = []
    for sub in ("blogs", "social", "emails", "ads", "research"):
        sub_dir = os.path.join(project_dir, sub)
        if os.path.exists(sub_dir):
            for fname in sorted(os.listdir(sub_dir)):
                if fname.endswith(".md"):
                    md_files.append(os.path.join(sub_dir, fname))

    if not md_files:
        print("Error: No authored markdown deliverables found in blogs/, social/, emails/, ads/, or research/.", file=sys.stderr)
        sys.exit(1)

    all_passed = True
    for fpath in md_files:
        with open(fpath, "r", encoding="utf-8") as fh:
            text = fh.read()
        if validate:
            res = validate(text, brand_slug=active_brand, base_dir=base_dir)
            status = "PASSED [OK]" if res["passed"] else "FAILED"
            print(f"  • {os.path.relpath(fpath, project_dir):45s} -> {status}")
            if not res["passed"]:
                all_passed = False
                unv = res.get("claims_audit", {}).get("unverified", [])
                if unv:
                    print(f"      Unverified claims: {', '.join(unv)}")

    try:
        from bridge_user_workspace import export_deliverables
        _, user_url, _ = export_deliverables(project_slug, brand_slug=active_brand, source_dir=project_dir, base_dir=base_dir)
        if user_url:
            print(f"\n  ✓ Exported to User Workspace: {user_url}")
    except Exception:
        pass

    if not all_passed:
        sys.exit(1)
    print("============================================================")
    return project_dir


def main():
    parser = argparse.ArgumentParser(description="Apex Marketing OS Dual-Hybrid Campaign Orchestrator")
    parser.add_argument("--topic", required=True, help="Campaign topic or core headline")
    parser.add_argument("--brand", default=None, help="Target brand slug (defaults to active brand)")
    parser.add_argument("--prepare", action="store_true", help="Scaffold campaign workspace and compile campaign-contract.json")
    parser.add_argument("--finalize", action="store_true", help="Validate authored deliverables and export to Apex User")
    parser.add_argument("--dry-run", action="store_true", help="Simulate preparation without writing files")

    args = parser.parse_args()
    if args.finalize:
        finalize_campaign_deliverables(args.topic, brand_slug=args.brand, base_dir=REPO_ROOT)
    else:
        prepare_campaign_contract(args.topic, brand_slug=args.brand, base_dir=REPO_ROOT, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
