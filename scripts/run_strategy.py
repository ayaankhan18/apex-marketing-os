#!/usr/bin/env python3
"""
run_strategy.py — Dual-Hybrid Strategic Orchestrator for Apex Strategy OS
Orchestrates the 9-step strategy formulation workflow between Python and Antigravity:
1. Preparation & Scaffolding (--prepare):
   - Scaffolds isolated project container in .agents/training-output/<project_slug>/strategy/ and ~/Downloads/Apex User/outputs/
   - Loads brand DNA, claims ledger, and brand-scoped intelligence
   - Ingests active memory feedback rules (feedback_log.jsonl)
   - Compiles execution-contract.json with SOP references and benchmark targets
2. Antigravity Synthesis (In-Chat):
   - Antigravity reads execution-contract.json and markdown SOPs in skills/apex-strategy/steps/
   - Formulates 100% dynamic, category-specific strategy (Zero static string templates)
   - Generates Dossier, Boardroom Deck, Roadmap, Reference Trail, and Handoff Briefs
3. Validation & Compilation (--finalize):
   - Validates strategy deliverables via scripts/validate_strategy.py
   - Compiles native widescreen PowerPoint deck (.pptx) via scripts/generate_strategy_pptx.py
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
    from validate_strategy import validate_strategy_document
except ImportError:
    validate_strategy_document = None

try:
    from generate_strategy_pptx import parse_markdown_deck, build_presentation
except ImportError:
    parse_markdown_deck = None
    build_presentation = None


def slugify(text):
    clean = re.sub(r'[^a-zA-Z0-9\s-]', '', text).strip().lower()
    return re.sub(r'[\s_-]+', '-', clean)


def load_cached_strategy_intelligence(brand_slug, base_dir=REPO_ROOT):
    """Loads semantic reference cards strictly scoped to the active brand."""
    primary_cache = os.path.join(base_dir, ".agents", "training-references", ".cache")
    legacy_cache = os.path.join(base_dir, "references", ".cache")
    cache_root = primary_cache if os.path.exists(primary_cache) else legacy_cache
    
    insights = []
    stats = []
    pains = []
    hooks = []

    if os.path.exists(cache_root):
        # 1. Check channel-first directories: .cache/<channel>/<brand_slug>/
        for chan in os.listdir(cache_root):
            chan_brand_dir = os.path.join(cache_root, chan, brand_slug)
            if os.path.isdir(chan_brand_dir):
                for f in os.listdir(chan_brand_dir):
                    if f.endswith(".cache.json"):
                        p = os.path.join(chan_brand_dir, f)
                        try:
                            with open(p, "r", encoding="utf-8") as fh:
                                card = json.load(fh)
                                for ins in card.get("key_insights", []):
                                    insights.append(ins)
                                for stat in card.get("metrics_and_stats", []):
                                    stats.append(stat)
                                for pain in card.get("audience_pain_points", []):
                                    pains.append(pain)
                                for hk in card.get("hooks_and_soundbites", []):
                                    hooks.append(hk)
                        except Exception:
                            pass
        
        # 2. Check legacy brand-first directory: .cache/<brand_slug>/
        brand_cache_dir = os.path.join(cache_root, brand_slug)
        if os.path.isdir(brand_cache_dir):
            for root, _, files in os.walk(brand_cache_dir):
                for f in files:
                    if f.endswith(".cache.json"):
                        p = os.path.join(root, f)
                        try:
                            with open(p, "r", encoding="utf-8") as fh:
                                card = json.load(fh)
                                for ins in card.get("key_insights", []):
                                    if ins not in insights:
                                        insights.append(ins)
                                for stat in card.get("metrics_and_stats", []):
                                    if stat not in stats:
                                        stats.append(stat)
                                for pain in card.get("audience_pain_points", []):
                                    if pain not in pains:
                                        pains.append(pain)
                                for hk in card.get("hooks_and_soundbites", []):
                                    if hk not in hooks:
                                        hooks.append(hk)
                        except Exception:
                            pass

    return {
        "insights": insights,
        "stats": stats,
        "pain_points": pains,
        "hooks": hooks
    }


def load_memory_rules(brand_slug, base_dir=REPO_ROOT):
    """Loads learned feedback rules and banned phrases for the active brand."""
    feedback_file = os.path.join(base_dir, "brands", brand_slug, "memory", "feedback_log.jsonl")
    banned_phrases = []
    active_rules = []
    if os.path.exists(feedback_file):
        try:
            with open(feedback_file, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    line_s = line.strip()
                    if not line_s:
                        continue
                    try:
                        entry = json.loads(line_s)
                    except json.JSONDecodeError:
                        continue
                    if entry.get("status", "active") == "active":
                        active_rules.append(entry)
                        if entry.get("action") == "BANNED_PHRASE" or entry.get("rule_type") == "BANNED_PHRASE":
                            rtext = entry.get("rule_text", "").strip('"\'').strip()
                            if rtext:
                                banned_phrases.append(rtext.lower())
        except Exception:
            pass
    return banned_phrases, active_rules


def infer_category(topic_text, client_brief=""):
    """
    Infers strategic category archetype.
    Checked in strict hierarchical order: omnichannel first, then marketplace, b2b, services, d2c.
    """
    combined = f"{topic_text} {client_brief}".lower()
    if any(k in combined for k in ["omnichannel", "retail", "dealer", "distributor", "store network", "hybrid retail", "trade margin", "fmcg", "brick and mortar"]):
        return "omnichannel_hybrid"
    elif any(k in combined for k in ["marketplace", "two-sided", "hyperlocal", "on-demand", "delivery network", "platform liquidity", "aggregation", "merchant network"]):
        return "marketplace"
    elif any(k in combined for k in ["b2b", "enterprise", "industrial", "saas", "sales cycle", "procurement", "annual contract", "rfp"]):
        return "b2b_enterprise"
    elif any(k in combined for k in ["agency", "consulting", "services", "retainer", "billable"]):
        return "services_agency"
    return "d2c"


def resolve_category_benchmarks(category, base_dir=REPO_ROOT):
    """Resolves relevant benchmark case studies and category playbooks."""
    benchmark_map = {
        "d2c": [
            "skills/apex-strategy/benchmarks/case-boat-consumer-tech.md",
            "skills/apex-strategy/benchmarks/case-sleepy-owl-d2c.md"
        ],
        "marketplace": [
            "skills/apex-strategy/benchmarks/case-zomato-marketplace.md",
            "skills/apex-strategy/benchmarks/anti-patterns-wrong-way.md"
        ],
        "omnichannel_hybrid": [
            "skills/apex-strategy/benchmarks/case-godrej-omnichannel.md"
        ],
        "b2b_enterprise": [
            "skills/apex-strategy/benchmarks/case-tekla-b2b-industrial.md"
        ],
        "services_agency": [
            "skills/apex-strategy/benchmarks/anti-patterns-wrong-way.md"
        ]
    }
    benchmarks = benchmark_map.get(category, benchmark_map["d2c"])
    playbook = f"skills/apex-strategy/categories/{category}.md"
    return [os.path.join(base_dir, b) for b in benchmarks], os.path.join(base_dir, playbook)


def prepare_strategy_contract(topic, brand_slug=None, brief_file=None, category=None, mode="action", approve=True, base_dir=REPO_ROOT):
    """
    Mode 1: Prepares the workspace container and compiles execution-contract.json.
    Antigravity reads this contract to perform in-chat cognitive synthesis.
    """
    # 1. Resolve Brand & Context
    active_brand = brand_slug or get_active_brand(base_dir) or "unassigned"
    brand_info = get_brand_info(active_brand, base_dir)
    brand_name = brand_info.get("name", active_brand.replace("-", " ").title()) if brand_info else active_brand.title()

    brief_content = ""
    if brief_file:
        if not os.path.exists(brief_file):
            print(f"Error: Specified brief file '{brief_file}' does not exist.", file=sys.stderr)
            sys.exit(1)
        with open(brief_file, "r", encoding="utf-8", errors="ignore") as bf:
            brief_content = bf.read()
    else:
        brief_content = f"Client mandate for {brand_name} regarding initiative: '{topic}'. Objective: Accelerate profitable growth, establish durable category differentiation, and eliminate low-margin commoditization."

    chosen_category = category or infer_category(topic, brief_content)

    print("=" * 70)
    print(" 🦅 APEX MARKETING OS — DUAL-HYBRID STRATEGY PREPARATION")
    print("=" * 70)
    print(f"Strategic Initiative: '{topic}'")
    print(f"Active Brand:         {brand_name} (`{active_brand}`)")
    print(f"Strategic Category:   {chosen_category.upper()}")
    print(f"Operating Mode:       {mode.upper()}")
    print(f"Governance Gate:      {'[AUTO-APPROVED]' if approve else '[PAUSED AT PHASE 2 FOUNDER GATE]'}")

    # 2. Scaffolding Project & Workspace Container
    project_slug = f"strategy-{slugify(topic)}"
    project_dir = os.path.join(base_dir, ".agents", "training-output", active_brand, project_slug)
    strategy_dir = os.path.join(project_dir, "strategy")
    handoff_dir = os.path.join(strategy_dir, "handoff-briefs")

    print(f"\n[PHASE 1] Scaffolding Isolated Workspace: .agents/training-output/{active_brand}/{project_slug}/strategy/...")
    if scaffold_project:
        scaffold_project(
            base_dir=base_dir,
            project_id=project_slug,
            brand_id=active_brand,
            domain="strategy-orchestrator",
            platform="multi-channel",
            objective=f"Digital Marketing Strategy & Boardroom Deck for {brand_name}",
            topic=topic
        )
    os.makedirs(strategy_dir, exist_ok=True)
    os.makedirs(handoff_dir, exist_ok=True)

    # 3. Ingestion & Reference Cache Verification
    print("\n[PHASE 2] Loading Brand-Scoped Semantic Strategy Intelligence...")
    intel = load_cached_strategy_intelligence(active_brand, base_dir=base_dir)
    print(f"  Verified Brand Insights: {len(intel['insights'])} items")
    print(f"  Verified Market Stats:   {len(intel['stats'])} metrics")
    print(f"  Voice of Customer Pains: {len(intel['pain_points'])} signals")

    # 4. Memory Feedback Rules & Constraints
    banned_phrases, active_rules = load_memory_rules(active_brand, base_dir=base_dir)
    print(f"  Active Memory Rules:     {len(active_rules)} rules loaded from feedback_log.jsonl")
    if banned_phrases:
        print(f"  Banned Brand Phrases:    {banned_phrases}")

    # 5. Claims Ledger Verification
    claims_ledger_path = os.path.join(base_dir, "brands", active_brand, "claims_ledger.json")
    approved_claims = []
    if os.path.exists(claims_ledger_path):
        try:
            with open(claims_ledger_path, "r", encoding="utf-8") as cf:
                cdata = json.load(cf)
                claims_list = cdata.get("claims", []) if isinstance(cdata, dict) else (cdata if isinstance(cdata, list) else [])
                for c in claims_list:
                    if c.get("public_approved") is True:
                        approved_claims.append(c)
        except Exception:
            pass
    print(f"  Approved Claims Ledger:  {len(approved_claims)} verified claims")

    # 6. Benchmark Case Studies & Category Playbook Resolution
    benchmarks, playbook_path = resolve_category_benchmarks(chosen_category, base_dir=base_dir)

    # 7. Compile Execution Contract for Antigravity
    sop_steps = [
        os.path.join(base_dir, "skills", "apex-strategy", "steps", f"{i:02d}-{name}.md")
        for i, name in [
            (1, "objectives-brief"),
            (2, "market-overview"),
            (3, "competitor-audit"),
            (4, "brand-audit"),
            (5, "audience-personas"),
            (6, "channel-mix"),
            (7, "creative-messaging"),
            (8, "measurement-reporting"),
            (9, "big-bets")
        ]
    ]

    target_deliverables = {
        "strategy_dossier": os.path.join(strategy_dir, "strategy-dossier.md"),
        "presentation_deck": os.path.join(strategy_dir, "presentation-deck.md"),
        "execution_roadmap": os.path.join(strategy_dir, "execution-roadmap.md"),
        "reference_decision_trail": os.path.join(strategy_dir, "reference.md"),
        "handoff_social": os.path.join(handoff_dir, "handoff-social.md"),
        "handoff_blog": os.path.join(handoff_dir, "handoff-blog.md")
    }

    contract = {
        "contract_version": "1.0-dual-hybrid",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "project_slug": project_slug,
        "initiative": topic,
        "mode": mode,
        "governance_approved": approve,
        "brand": {
            "slug": active_brand,
            "name": brand_name,
            "dna_path": os.path.join(base_dir, "brands", active_brand, "brand.md"),
            "strategy_path": os.path.join(base_dir, "brands", active_brand, "strategy.md"),
            "claims_ledger_path": claims_ledger_path
        },
        "category": {
            "archetype": chosen_category,
            "playbook_path": playbook_path,
            "benchmark_cases": benchmarks
        },
        "client_brief": brief_content,
        "intelligence": {
            "cached_insights": intel["insights"][:10],
            "cached_stats": intel["stats"][:10],
            "voice_of_customer_pains": intel["pain_points"][:10],
            "approved_claims": approved_claims[:10]
        },
        "memory_constraints": {
            "banned_phrases": banned_phrases,
            "active_rules_count": len(active_rules),
            "feedback_log_path": os.path.join(base_dir, "brands", active_brand, "memory", "feedback_log.jsonl")
        },
        "sop_reference_steps": sop_steps,
        "target_deliverables": target_deliverables,
        "execution_instruction": (
            "Antigravity executes 100% of the cognitive strategy formulation in-chat by reading "
            "this contract, the brand DNA, and the SOPs in skills/apex-strategy/steps/. "
            "Never use static string templates. Apply category benchmarks and adhere strictly to "
            "learned memory feedback rules. Upon synthesizing all target deliverables, run "
            f"`python scripts/run_strategy.py --topic \"{topic}\" --brand {active_brand} --finalize` "
            "to validate content fidelity and compile boardroom PowerPoint slides."
        )
    }

    contract_path = os.path.join(strategy_dir, "execution-contract.json")
    with open(contract_path, "w", encoding="utf-8") as cf:
        json.dump(contract, cf, indent=2)

    print(f"\n[PHASE 3] Execution Contract Compiled: {contract_path}")

    # 8. Check Governance Gate
    if not approve:
        print("\n" + "=" * 70)
        print(" ⏸️  [PAUSED AT PHASE 2 FOUNDER GATE]")
        print("    The strategy execution contract has been prepared, but founder approval")
        print("    is required before initiating full production synthesis.")
        print(f"    Inspect contract: {contract_path}")
        print("=" * 70)
        return {
            "status": "paused_founder_gate",
            "project_slug": project_slug,
            "contract_path": contract_path
        }

    print("\n" + "=" * 70)
    print(" 🚀 READY FOR ANTIGRAVITY IN-CHAT COGNITIVE SYNTHESIS")
    print("=" * 70)
    print(f"Project Container: {strategy_dir}")
    print(f"Execution Contract: {contract_path}")
    print("Antigravity will now formulate the 4-part boardroom deliverable suite:")
    print(f"  1. Strategic Dossier:     {target_deliverables['strategy_dossier']}")
    print(f"  2. Boardroom Deck (.md):  {target_deliverables['presentation_deck']}")
    print(f"  3. 90-Day Roadmap:        {target_deliverables['execution_roadmap']}")
    print(f"  4. Strategic References:  {target_deliverables['reference_decision_trail']}")
    print(f"  5. Downstream Handoffs:   {handoff_dir}")
    print("-" * 70)
    print(f"After synthesis, compile & validate with:")
    print(f"  python scripts/run_strategy.py --topic \"{topic}\" --brand {active_brand} --finalize")
    print("=" * 70)

    return {
        "status": "prepared",
        "project_slug": project_slug,
        "contract_path": contract_path,
        "target_deliverables": target_deliverables
    }


def finalize_strategy_deliverables(topic, brand_slug=None, category=None, pptx=True, palette="default", base_dir=REPO_ROOT):
    """
    Mode 2: Validates synthesized strategy deliverables and compiles PowerPoint deck.
    """
    active_brand = brand_slug or get_active_brand(base_dir) or "unassigned"
    project_slug = f"strategy-{slugify(topic)}"
    training_dir = os.path.join(base_dir, ".agents", "training-output", active_brand, project_slug, "strategy")
    scoped_dir = os.path.join(base_dir, "outputs", active_brand, project_slug, "strategy")
    legacy_dir = os.path.join(base_dir, "outputs", project_slug, "strategy")
    strategy_dir = training_dir if os.path.exists(training_dir) else (scoped_dir if os.path.exists(scoped_dir) else (legacy_dir if os.path.exists(legacy_dir) else training_dir))
    dossier_path = os.path.join(strategy_dir, "strategy-dossier.md")
    deck_path = os.path.join(strategy_dir, "presentation-deck.md")
    roadmap_path = os.path.join(strategy_dir, "execution-roadmap.md")
    reference_path = os.path.join(strategy_dir, "reference.md")
    handoff_dir = os.path.join(strategy_dir, "handoff-briefs")

    print("=" * 70)
    print(" 🦅 APEX MARKETING OS — STRATEGY VALIDATION & PPTX COMPILATION")
    print("=" * 70)
    print(f"Project Container: {os.path.relpath(strategy_dir, base_dir)}")
    print(f"Active Brand:      {active_brand}")

    # Check that deliverables exist
    missing = []
    for name, p in [("Strategic Dossier", dossier_path), ("Presentation Deck", deck_path)]:
        if not os.path.exists(p):
            missing.append(f"{name} ({p})")

    if missing:
        print(f"\n[ERROR] Required strategic deliverables missing:\n  " + "\n  ".join(missing), file=sys.stderr)
        print("Antigravity must synthesize these documents from execution-contract.json first.", file=sys.stderr)
        sys.exit(1)

    # 1. Automated Strategic Validation
    print("\n[PHASE 1] Running Automated Strategic Content-Fidelity Validation...")
    validation_passed = True
    val_report = {}
    if validate_strategy_document:
        passed_dossier, report_dossier = validate_strategy_document(dossier_path, brand_slug=active_brand, base_dir=base_dir)
        passed_deck, report_deck = validate_strategy_document(deck_path, brand_slug=active_brand, base_dir=base_dir)
        validation_passed = passed_dossier and passed_deck
        val_report = {
            "dossier_score": report_dossier.get("score", 0),
            "deck_score": report_deck.get("score", 0),
            "evidence_trail": report_dossier.get("evidence_trail", False),
            "so_what_test": report_dossier.get("so_what_test", False),
            "content_fidelity": report_dossier.get("content_fidelity", {}),
            "memory_violations": report_dossier.get("memory_violations", []) + report_deck.get("memory_violations", [])
        }
        print(f"  Dossier Strategic Score:  {val_report['dossier_score']:.1f} / 100.0 {'[PASS]' if passed_dossier else '[FAIL]'}")
        print(f"  Presentation Deck Score:  {val_report['deck_score']:.1f} / 100.0 {'[PASS]' if passed_deck else '[FAIL]'}")
        print(f"  Evidence Trail Integrity: {'[VERIFIED]' if val_report['evidence_trail'] else '[FAILED]'}")
        print(f"  The 'So What?' Test:      {'[VERIFIED]' if val_report['so_what_test'] else '[FAILED]'}")

        cf = val_report.get("content_fidelity", {})
        passed_cf = sum(1 for v in cf.values() if v)
        print(f"  Content-Fidelity Audit:   {passed_cf}/{len(cf)} Steps Verified In-Depth")

        if val_report["memory_violations"]:
            print(f"  [MEMORY VIOLATIONS]:      {val_report['memory_violations']}")
    else:
        print("  [WARNING] validate_strategy script not found. Skipping linting.")

    # 2. Compile PowerPoint Presentation (.pptx)
    pptx_path = os.path.join(strategy_dir, "presentation-deck.pptx")
    if pptx and parse_markdown_deck and build_presentation:
        print(f"\n[PHASE 2] Compiling Adaptive 16:9 PowerPoint Presentation (.pptx)...")
        try:
            slides = parse_markdown_deck(deck_path)
            palette_map = {
                "d2c": "d2c",
                "b2b_enterprise": "b2b",
                "marketplace": "marketplace",
                "omnichannel_hybrid": "omnichannel_hybrid",
                "services_agency": "services_agency"
            }
            chosen_cat = category or infer_category(topic)
            palette_choice = palette_map.get(chosen_cat, palette or "default")
            
            tpl_dir = os.path.join(base_dir, "skills", "apex-strategy", "templates", "ppt-templates")
            tpl_path = os.path.join(tpl_dir, "DM Strategy PPT Template.pptx")
            if not os.path.exists(tpl_path):
                legacy_tpl = os.path.join(base_dir, "skills", "apex-strategy", "templates", "DM Strategy PPT Template.pptx")
                if os.path.exists(legacy_tpl):
                    tpl_path = legacy_tpl
                elif os.path.exists(tpl_dir):
                    pptx_files = [os.path.join(tpl_dir, f) for f in os.listdir(tpl_dir) if f.endswith(".pptx")]
                    if pptx_files:
                        tpl_path = pptx_files[0]

            build_presentation(
                slides,
                pptx_path,
                palette_name=palette_choice,
                template_pptx=tpl_path if os.path.exists(tpl_path) else None
            )
            print(f"  [SAVED] Editable PowerPoint: {pptx_path} ({len(slides)} slides)")
        except Exception as e:
            print(f"  [WARNING] PPTX compilation error: {e}")
    elif not pptx:
        print("\n[PHASE 2] Skipping PPTX compilation (--no-pptx flag passed).")

    # 3. Output Summary
    print("\n" + "=" * 70)
    print(" 🚀 APEX STRATEGY SPRINT FINALIZED!")
    print("=" * 70)
    print(" ⚠️  HUMAN VERIFICATION NOTICE:")
    print("    'It is better you recheck it once, it will take a small amount of time to do.'")
    print(f"    Inspect research references, thinking rationale & rejected trade-offs:")
    # Export deliverables to User Surface (~/Downloads/Apex User)
    user_url = None
    try:
        from bridge_user_workspace import export_deliverables
        _, user_url, exported_files = export_deliverables(project_slug, brand_slug=active_brand, source_dir=strategy_dir, base_dir=base_dir)
    except Exception:
        pass

    print(f"    👉 Reference & Thinking Trail: {reference_path}")
    print("-" * 70)
    print(f"Internal Sandbox:  {strategy_dir}")
    if user_url:
        print(f"User Workspace:    {user_url}")
    print(f"1. Strategic Dossier:     {dossier_path}")
    print(f"2. Boardroom Deck (MD):   {deck_path}")
    if pptx and os.path.exists(pptx_path):
        print(f"3. Boardroom Deck (PPTX): {pptx_path}")
    if os.path.exists(roadmap_path):
        print(f"4. 90-Day Roadmap:        {roadmap_path}")
    if os.path.exists(handoff_dir):
        print(f"5. Downstream Handoffs:   {handoff_dir}")
    if os.path.exists(reference_path):
        print(f"6. Reference & Trail:     {reference_path}")
    print("=" * 70)

    if not validation_passed:
        print("\n[WARNING] Strategy documents did not pass all content-fidelity checks. Review errors above.", file=sys.stderr)
        sys.exit(1)

    return {
        "status": "success",
        "project_slug": project_slug,
        "dossier_path": dossier_path,
        "deck_path": deck_path,
        "pptx_path": pptx_path if os.path.exists(pptx_path) else None,
        "validation_report": val_report
    }


def main():
    parser = argparse.ArgumentParser(description="Dual-Hybrid Strategic Orchestrator for Apex Strategy OS")
    parser.add_argument("--topic", required=True, help="Strategic topic, market focus, or client problem statement")
    parser.add_argument("--brand", default=None, help="Brand slug (defaults to active brand)")
    parser.add_argument("--brief", default=None, help="Path to raw client brief file")
    parser.add_argument("--category", choices=["d2c", "b2b_enterprise", "marketplace", "omnichannel_hybrid", "services_agency"], default=None, help="Strategic category model")
    parser.add_argument("--mode", choices=["clarity", "practice", "action"], default="action", help="Operating mode")
    parser.add_argument("--no-approve", action="store_true", help="Pause at Phase 2 Founder Gate without auto-approving execution contract")
    parser.add_argument("--no-pptx", action="store_true", help="Skip native PowerPoint generation")
    parser.add_argument("--palette", default="default", help="PowerPoint corporate palette")
    parser.add_argument("--prepare", action="store_true", help="Force Mode 1: Prepare workspace and compile execution contract")
    parser.add_argument("--finalize", action="store_true", help="Force Mode 2: Validate deliverables and compile PPTX")
    parser.add_argument("--base-dir", default=REPO_ROOT, help="Base workspace directory")

    args = parser.parse_args()

    project_slug = f"strategy-{slugify(args.topic)}"
    resolved_brand = args.brand or get_active_brand(args.base_dir) or "unassigned"
    training_dossier = os.path.join(args.base_dir, ".agents", "training-output", resolved_brand, project_slug, "strategy", "strategy-dossier.md")
    training_deck = os.path.join(args.base_dir, ".agents", "training-output", resolved_brand, project_slug, "strategy", "presentation-deck.md")
    legacy_dossier = os.path.join(args.base_dir, "outputs", project_slug, "strategy", "strategy-dossier.md")
    dossier_path = training_dossier if os.path.exists(training_dossier) else legacy_dossier

    if args.finalize:
        finalize_strategy_deliverables(
            topic=args.topic,
            brand_slug=args.brand,
            category=args.category,
            pptx=not args.no_pptx,
            palette=args.palette,
            base_dir=args.base_dir
        )
    elif args.prepare or not (os.path.exists(dossier_path) and os.path.exists(training_deck)):
        prepare_strategy_contract(
            topic=args.topic,
            brand_slug=args.brand,
            brief_file=args.brief,
            category=args.category,
            mode=args.mode,
            approve=not args.no_approve,
            base_dir=args.base_dir
        )
    else:
        # Deliverables exist and neither flag was explicitly forced: finalize them
        finalize_strategy_deliverables(
            topic=args.topic,
            brand_slug=args.brand,
            category=args.category,
            pptx=not args.no_pptx,
            palette=args.palette,
            base_dir=args.base_dir
        )


if __name__ == "__main__":
    main()
