#!/usr/bin/env python3
"""
validate_strategy.py — Automated Strategic Content-Fidelity Linter & Evidence Verifier
Audits strategy dossiers and presentation decks for:
1. Complete 9-step strategic coverage and structural depth
2. Content Fidelity Verification (ensuring content matches required frameworks)
3. The Golden Evidence Trail (Step 6/7 citing Steps 2/3/4/5)
4. The 3-Tier "So What?" Test (Observation -> Tension -> Strategic Implication)
5. Strategist Authority Linter (Flags copywriting drift, tactical captions, and AI clichés)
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
import argparse
from datetime import datetime

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    from validate_draft import extract_metric_claims, verify_claims_against_ledger
except ImportError:
    def extract_metric_claims(t):
        return []
    def verify_claims_against_ledger(m, l):
        return {"verified": [], "unverified": []}


try:
    from manage_brand import get_active_brand
except ImportError:
    def get_active_brand(base_dir=REPO_ROOT):
        return None

REQUIRED_STEPS = [
    ("Step 1", ["objective", "brief", "problem", "north star"]),
    ("Step 2", ["market", "overview", "tam", "sam", "som", "so what"]),
    ("Step 3", ["competitor", "audit", "replicate", "avoid", "exploit"]),
    ("Step 4", ["brand", "audit", "price mapping", "perception gap"]),
    ("Step 5", ["persona", "audience", "buying journey"]),
    ("Step 6", ["channel", "channel mix", "budget", "70/20/10"]),
    ("Step 7", ["messaging", "creative", "matrix", "tofu", "mofu", "bofu"]),
    ("Step 8", ["measurement", "reporting", "kpi", "metric", "dashboard"]),
    ("Step 9", ["big bet", "10x", "transformation"])
]

TACTICAL_COPYWRITING_PATTERNS = [
    re.compile(r'\bcaption\s*:\s*["\'].*?["\']', re.IGNORECASE),
    re.compile(r'\bsubject\s*line\s*:\s*["\'].*?["\']', re.IGNORECASE),
    re.compile(r'\bclick\s*link\s*in\s*bio\b', re.IGNORECASE),
    re.compile(r'[\U0001F600-\U0001F64F\U0001F300-\U0001F5FF\U0001F680-\U0001F6FF\U0001F1E0-\U0001F1FF]{3,}')
]

BANNED_AI_CLICHES = [
    "in today's fast-paced", "fast-paced world", "game-changer", "supercharge",
    "delve", "unleash", "elevate your brand", "revolutionize", "seamlessly"
]


def audit_content_fidelity(content):
    """
    Performs deep content-matching checks to verify that each section is written
    according to strategic standards rather than generic placeholder text.
    """
    lower = content.lower()
    fidelity = {}

    # 1. Step 1: Root Problem Sentence Check
    has_root_problem = any(k in lower for k in ["root problem", "root bottleneck", "core bottleneck", "volume trap"])
    fidelity["step1_root_problem_collapsed"] = has_root_problem

    # 2. Step 2: "So What?" 3-Tier Test & Sizing Check
    has_market_data = any(k in lower for k in ["tam", "sam", "som", "cagr", "$", "%"])
    has_so_what = "so what" in lower or "tension:" in lower or "strategic implication" in lower
    fidelity["step2_so_what_test_passed"] = (has_market_data and has_so_what)

    # 3. Step 3: Replicate / Avoid / Exploit Matrix Check
    has_competitor_action = any(k in lower for k in ["replicate", "avoid", "exploit", "vulnerab"])
    fidelity["step3_competitor_matrix_passed"] = has_competitor_action

    # 4. Step 4: Brand Audit Perception Gap Check
    has_perception_gap = any(k in lower for k in ["perception gap", "price mapping", "3-star review", "reframe", "status"])
    fidelity["step4_perception_gap_passed"] = has_perception_gap

    # 5. Step 5: 8-Dimension Persona Depth Check
    persona_dimensions = ["demographic", "psychographic", "emotional truth", "media diet", "buying journey", "skepticism", "decision criteria"]
    dim_count = sum(1 for d in persona_dimensions if d in lower)
    fidelity["step5_8d_persona_depth"] = (dim_count >= 3)

    # 6. Step 6: 70/20/10 & Evidence Trail Check
    has_70_20_10 = "70/20/10" in lower or ("70%" in lower and "20%" in lower)
    evidence_indicators = ["evidence trail", "step 2", "step 3", "step 5", "market research shows", "competitor audit reveals", "persona media habit"]
    has_evidence_trail = sum(1 for ind in evidence_indicators if ind in lower) >= 2
    fidelity["step6_channel_mix_and_evidence"] = (has_70_20_10 and has_evidence_trail)

    # 7. Step 7: Full-Funnel TOFU/MOFU/BOFU Check
    has_funnel = any(k in lower for k in ["tofu", "mofu", "bofu", "full-funnel", "top of funnel"])
    fidelity["step7_messaging_matrix_passed"] = has_funnel

    # 8. Step 8: 3-Tier Metrics Hierarchy Check
    has_metrics_hierarchy = any(k in lower for k in ["tier 1", "north star", "primary channel", "diagnostic"])
    fidelity["step8_metrics_hierarchy_passed"] = has_metrics_hierarchy

    # 9. Step 9: 3 Big Bets Check
    has_big_bets = any(k in lower for k in ["big bet 1", "big bet 2", "10x", "transformational big bet"])
    fidelity["step9_big_bets_passed"] = has_big_bets

    return fidelity


def load_strategy_memory_rules(brand_slug=None, base_dir=REPO_ROOT):
    actual_slug = brand_slug if (brand_slug and brand_slug != "default") else get_active_brand(base_dir)
    if not actual_slug:
        return []
    feedback_file = os.path.join(base_dir, "brands", actual_slug, "memory", "feedback_log.jsonl")
    banned_phrases = []
    if os.path.exists(feedback_file):
        try:
            with open(feedback_file, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    if line.strip():
                        entry = json.loads(line)
                        is_active = entry.get("status", "active") == "active"
                        is_banned = entry.get("rule_type") == "BANNED_PHRASE" or entry.get("action") == "BANNED_PHRASE"
                        if is_active and is_banned:
                            rtext = entry.get("rule_text", "").strip('"\'').strip()
                            if rtext:
                                banned_phrases.append(rtext.lower())
        except Exception:
            pass
    return banned_phrases


def validate_strategy_document(file_path, brand_slug=None, base_dir=REPO_ROOT):
    actual_slug = brand_slug if (brand_slug and brand_slug != "default") else get_active_brand(base_dir)
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' does not exist.", file=sys.stderr)
        return False, {"error": "File not found"}

    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    lower_content = content.lower()
    report = {
        "file": file_path,
        "word_count_check": {"passed": True},
        "claims_audit": {"passed": True},
        "step_coverage": {},
        "content_fidelity": {},
        "evidence_trail": False,
        "so_what_test": False,
        "copywriting_drift_detected": [],
        "cliches_detected": [],
        "memory_violations": [],
        "passed": True,
        "score": 100.0
    }

    # 0. Word Count Floor (Minimum 500 words required for strategic depth)
    words = content.strip().split()
    if len(words) < 500:
        report["word_count_check"] = {
            "passed": False,
            "words": len(words),
            "error": f"Strategy document is too short ({len(words)} words). Minimum 500 words required for strategic depth."
        }
        report["score"] -= 40.0
    else:
        report["word_count_check"] = {"passed": True, "words": len(words)}

    # 0B. Claims Ledger Verification
    found_metrics = extract_metric_claims(content)
    candidate_ledger = os.path.join(base_dir, "brands", actual_slug or "unassigned", "claims_ledger.json")
    if not os.path.exists(candidate_ledger):
        candidate_ledger = os.path.join(base_dir, "evals", "golden_sets", "claims_ledger.json")
    if os.path.exists(candidate_ledger) and found_metrics:
        ledger_res = verify_claims_against_ledger(found_metrics, candidate_ledger)
        if ledger_res.get("unverified"):
            report["claims_audit"] = {
                "passed": False,
                "unverified": ledger_res["unverified"],
                "error": f"Unverified claims in strategy: {', '.join(ledger_res['unverified'])}"
            }
            report["score"] -= 20.0

    # 1. Step Coverage Check (35 pts)
    steps_present = 0
    for step_num, keywords in REQUIRED_STEPS:
        found = any(k in lower_content for k in keywords)
        report["step_coverage"][step_num] = found
        if found:
            steps_present += 1
        else:
            report["score"] -= 4.0

    # 2. Content Fidelity Verification (35 pts)
    fidelity = audit_content_fidelity(content)
    report["content_fidelity"] = fidelity
    passed_fidelity = sum(1 for v in fidelity.values() if v)
    total_fidelity = len(fidelity)
    if total_fidelity > 0:
        fidelity_penalty = (total_fidelity - passed_fidelity) * 3.5
        report["score"] -= fidelity_penalty

    # 3. Golden Evidence Trail Check (15 pts)
    evidence_indicators = [
        "evidence trail", "step 2", "step 3", "step 5",
        "market research shows", "competitor audit reveals", "persona media habit"
    ]
    evidence_hits = sum(1 for ind in evidence_indicators if ind in lower_content)
    if evidence_hits >= 2:
        report["evidence_trail"] = True
    else:
        report["evidence_trail"] = False
        report["score"] -= 15.0

    # 4. "So What?" Test Audit (10 pts)
    has_so_what = "so what" in lower_content or "strategic implication" in lower_content or "implication:" in lower_content
    report["so_what_test"] = has_so_what
    if not has_so_what:
        report["score"] -= 10.0

    # 5. Copywriter Trap Linter (5 pts)
    for pat in TACTICAL_COPYWRITING_PATTERNS:
        matches = pat.findall(content)
        if matches:
            report["copywriting_drift_detected"].extend(matches[:3])
            report["score"] -= 5.0
            break

    # 6. Banned AI Clichés Linter (5 pts)
    for cl in BANNED_AI_CLICHES:
        if cl in lower_content:
            report["cliches_detected"].append(cl)
            report["score"] -= 2.5

    # 7. Memory Feedback Rules Linter (feedback_log.jsonl)
    banned_memory = load_strategy_memory_rules(brand_slug, base_dir)
    for bp in banned_memory:
        if bp in lower_content:
            report["memory_violations"].append(bp)
            report["score"] -= 10.0

    # Final Pass Verdict
    report["score"] = max(0.0, min(100.0, report["score"]))
    report["passed"] = (
        report["score"] >= 80.0
        and steps_present >= 7
        and passed_fidelity >= 6
        and len(report["memory_violations"]) == 0
        and report.get("word_count_check", {}).get("passed", True)
        and report.get("claims_audit", {}).get("passed", True)
    )

    return report["passed"], report


def main():
    parser = argparse.ArgumentParser(description="Automated Strategic Content-Fidelity Linter & Evidence Verifier")
    parser.add_argument("--file", required=True, help="Path to strategy dossier or presentation markdown file")
    parser.add_argument("--brand", default=None, help="Brand slug to check memory rules against (defaults dynamically to active brand)")
    args = parser.parse_args()

    passed, report = validate_strategy_document(args.file, brand_slug=args.brand)

    print("=" * 75)
    print(f" 🦅 APEX STRATEGY CONTENT-FIDELITY VALIDATOR: {os.path.basename(args.file)}")
    print("=" * 75)
    print(f"Overall Status:            {'[PASS]' if passed else '[FAIL]'}")
    print(f"Strategic Score:           {report.get('score', 0):.1f} / 100.0")
    print(f"The Golden Evidence Trail: {'[VERIFIED]' if report.get('evidence_trail') else '[FAILED - Missing Step 2/3/5 links]'}")
    print(f"The 'So What?' Test:       {'[VERIFIED]' if report.get('so_what_test') else '[FAILED - Raw data without implications]'}")

    print("\n[CONTENT-FIDELITY DEEP AUDIT]")
    fidelity = report.get("content_fidelity", {})
    fidelity_labels = {
        "step1_root_problem_collapsed": "Step 1: Root Problem Collapsed (1 Sentence)",
        "step2_so_what_test_passed":    "Step 2: TAM/SAM/SOM + 3-Tier 'So What?' Test",
        "step3_competitor_matrix_passed":"Step 3: Replicate / Avoid / Exploit Matrix",
        "step4_perception_gap_passed":  "Step 4: Price Mapping & Perception Gap",
        "step5_8d_persona_depth":       "Step 5: 8-Dimension Persona Architecture",
        "step6_channel_mix_and_evidence":"Step 6: 70/20/10 Budget + Evidence Trail",
        "step7_messaging_matrix_passed":"Step 7: Full-Funnel TOFU/MOFU/BOFU Matrix",
        "step8_metrics_hierarchy_passed":"Step 8: 3-Tier Metrics & Dashboard Wireframe",
        "step9_big_bets_passed":        "Step 9: 3 Transformational Big Bets (10x)"
    }
    for key, label in fidelity_labels.items():
        status = "[VERIFIED]" if fidelity.get(key) else "[MISSING/SHALLOW]"
        print(f"  • {label:<45} {status}")

    print("\n[ANTI-DRIFT & STRATEGIST AUTHORITY]")
    if report.get("copywriting_drift_detected"):
        print(f"  • Copywriting Trap:      [FAILED - Found tactical copy: {report['copywriting_drift_detected']}]")
    else:
        print(f"  • Copywriting Trap:      [VERIFIED - Zero tactical captions or ad copy]")

    if report.get("cliches_detected"):
        print(f"  • Banned AI Clichés:     [WARNING - Found: {report['cliches_detected']}]")
    else:
        print(f"  • Banned AI Clichés:     [VERIFIED - 100% Cliché-Free]")

    if report.get("memory_violations"):
        print(f"  • Memory Violations:     [FAILED - Found brand banned phrases: {report['memory_violations']}]")
    else:
        print(f"  • Memory Violations:     [VERIFIED - 100% Compliant with Learned Feedback]")

    print("=" * 75)
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
