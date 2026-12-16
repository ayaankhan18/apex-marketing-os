#!/usr/bin/env python3
"""
run_evals.py — Automated Benchmark Evaluator & Regression CI for Apex Marketing OS
Evaluates real project deliverables in ~/Downloads/Apex User/outputs/ or test cases in evals/golden_sets/
against dynamically weighted criteria in evals/rubrics/*.json.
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
import argparse

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from validate_draft import validate, check_banned_words

try:
    from validate_strategy import validate_strategy_document, REQUIRED_STEPS, TACTICAL_COPYWRITING_PATTERNS
except ImportError:
    validate_strategy_document = None
    REQUIRED_STEPS = []
    TACTICAL_COPYWRITING_PATTERNS = []


def resolve_golden_set_path(path):
    if os.path.exists(path):
        return path
    repo_rel = os.path.join(REPO_ROOT, path)
    if os.path.exists(repo_rel):
        return repo_rel
    candidate = os.path.join(REPO_ROOT, "evals", "golden_sets", path)
    if os.path.exists(candidate):
        return candidate
    return path


def resolve_rubric_path(rubric_path, golden_set_path=None, target_domain=None):
    if target_domain:
        candidate = os.path.join(REPO_ROOT, "evals", "rubrics", f"{target_domain}_rubric.json")
        if os.path.exists(candidate):
            return candidate

    if rubric_path.endswith("social_rubric.json") and golden_set_path:
        base_gs = os.path.basename(golden_set_path).lower()
        if "blog" in base_gs:
            candidate = os.path.join(REPO_ROOT, "evals", "rubrics", "blog_rubric.json")
            if os.path.exists(candidate):
                return candidate
        elif "prompt" in base_gs:
            candidate = os.path.join(REPO_ROOT, "evals", "rubrics", "prompts_rubric.json")
            if os.path.exists(candidate):
                return candidate
        elif "strat" in base_gs:
            candidate = os.path.join(REPO_ROOT, "evals", "rubrics", "strategy_rubric.json")
            if os.path.exists(candidate):
                return candidate
        elif "brand" in base_gs:
            candidate = os.path.join(REPO_ROOT, "evals", "rubrics", "brand_rubric.json")
            if os.path.exists(candidate):
                return candidate
        elif "research" in base_gs:
            candidate = os.path.join(REPO_ROOT, "evals", "rubrics", "research_rubric.json")
            if os.path.exists(candidate):
                return candidate
        elif "simulation" in base_gs:
            candidate = os.path.join(REPO_ROOT, "evals", "rubrics", "simulation_rubric.json")
            if os.path.exists(candidate):
                return candidate

    if os.path.exists(rubric_path):
        return rubric_path
    repo_rel = os.path.join(REPO_ROOT, rubric_path)
    if os.path.exists(repo_rel):
        return repo_rel
    candidate = os.path.join(REPO_ROOT, "evals", "rubrics", rubric_path)
    if os.path.exists(candidate):
        return candidate
    return rubric_path


def load_rubric_weights(rubric_path):
    """Dynamically loads rubric criteria and assigns proportional weights."""
    if not os.path.exists(rubric_path):
        return {}, {}
    with open(rubric_path, "r", encoding="utf-8") as f:
        rubric_data = json.load(f)
    weights = {}
    descriptions = {}
    for crit in rubric_data.get("criteria", []):
        dim = crit.get("dimension")
        w = crit.get("weight", 25.0)
        desc = crit.get("description", "")
        if dim:
            weights[dim] = float(w)
            descriptions[dim] = desc
    return weights, rubric_data


try:
    from manage_brand import get_active_brand
except ImportError:
    def get_active_brand(base_dir=REPO_ROOT):
        return None

def resolve_claims_ledger(ledger_path=None, base_dir=REPO_ROOT, is_golden_eval=False):
    """Dynamically resolves claims ledger from golden fixtures or active brand."""
    if ledger_path and os.path.exists(ledger_path):
        return ledger_path
    if is_golden_eval:
        golden_cand = os.path.join(base_dir, "evals", "golden_sets", "claims_ledger.json")
        if os.path.exists(golden_cand):
            return golden_cand
    active = get_active_brand(base_dir)
    if active:
        cand = os.path.join(base_dir, "brands", active, "claims_ledger.json")
        if os.path.exists(cand):
            return cand
    brands_root = os.path.join(base_dir, "brands")
    if os.path.exists(brands_root):
        for item in os.listdir(brands_root):
            cand = os.path.join(brands_root, item, "claims_ledger.json")
            if os.path.exists(cand):
                return cand
    # Fallback to golden benchmark claims ledger in evals/
    golden_cand = os.path.join(base_dir, "evals", "golden_sets", "claims_ledger.json")
    if os.path.exists(golden_cand):
        return golden_cand
    return None

def evaluate_brand_deliverable(text, rubric_weights, ledger_path):
    """Evaluates a brand.md file against the brand rubric."""
    score = 0.0
    dim_scores = {}
    lower_text = text.lower()

    # Dimension 1: icp_specificity
    w1 = rubric_weights.get("icp_specificity", 25.0)
    has_icp = ("icp" in lower_text or "target audience" in lower_text or "buyer" in lower_text) and len(text) > 150
    s1 = w1 if has_icp else 0.0
    dim_scores["icp_specificity"] = {"score": s1, "max": w1, "passed": has_icp}
    score += s1

    # Dimension 2: cta_specificity
    w2 = rubric_weights.get("cta_specificity", 25.0)
    has_cta = "cta" in lower_text or "action" in lower_text or "dm" in lower_text or "book" in lower_text or "audit" in lower_text
    s2 = w2 if has_cta else 0.0
    dim_scores["cta_specificity"] = {"score": s2, "max": w2, "passed": has_cta}
    score += s2

    # Dimension 3: cliche_absence
    w3 = rubric_weights.get("cliche_absence", 25.0)
    cliche_hits = check_banned_words(text)
    s3 = w3 if not cliche_hits else 0.0
    dim_scores["cliche_absence"] = {"score": s3, "max": w3, "passed": len(cliche_hits) == 0, "detected": cliche_hits}
    score += s3

    # Dimension 4: claims_grounding
    w4 = rubric_weights.get("claims_grounding", 25.0)
    has_proof = bool(ledger_path and os.path.exists(ledger_path)) or any(c in text for c in ["50+", "34%", "92+", "15+", "$", "%"])
    s4 = w4 if has_proof else (w4 * 0.5)
    dim_scores["claims_grounding"] = {"score": s4, "max": w4, "passed": s4 >= (w4 * 0.8)}
    score += s4

    return score, dim_scores


def evaluate_prompt_deliverable(text, weights):
    """Evaluates an engineered prompt deliverable against prompts_rubric.json."""
    score = 0.0
    dim_scores = {}
    lower = text.lower()

    # Dimension 1: system_role_and_mission_clarity (25 pts)
    w1 = weights.get("system_role_and_mission_clarity", 25.0)
    has_role = any(k in lower for k in ["role", "identity", "you are", "mission", "objective", "context"])
    has_steps = any(k in lower for k in ["step", "workflow", "instruction", "rule", "protocol", "reasoning", "execution"])
    s1 = w1 if (has_role and has_steps) else (w1 * 0.5 if (has_role or has_steps) else 0.0)
    dim_scores["system_role_and_mission_clarity"] = {"score": s1, "max": w1, "passed": s1 >= w1 * 0.8}
    score += s1

    # Dimension 2: negative_guardrails_and_cliche_absence (25 pts)
    w2 = weights.get("negative_guardrails_and_cliche_absence", 25.0)
    has_guardrails = any(k in lower for k in ["negative", "anti-pattern", "never", "do not", "banned", "avoid", "red-team"])
    s2 = w2 if has_guardrails else 0.0
    dim_scores["negative_guardrails_and_cliche_absence"] = {"score": s2, "max": w2, "passed": has_guardrails}
    score += s2

    # Dimension 3: few_shot_and_schema_enforcement (25 pts)
    w3 = weights.get("few_shot_and_schema_enforcement", 25.0)
    has_schema = any(k in lower for k in ["output", "format", "schema", "template", "agent 1", "```", "json", "markdown"])
    s3 = w3 if has_schema else 0.0
    dim_scores["few_shot_and_schema_enforcement"] = {"score": s3, "max": w3, "passed": has_schema}
    score += s3

    # Dimension 4: conciseness_and_token_efficiency (25 pts)
    w4 = weights.get("conciseness_and_token_efficiency", 25.0)
    char_len = len(text.strip())
    is_efficient = 100 <= char_len <= 12000
    s4 = w4 if is_efficient else 0.0
    dim_scores["conciseness_and_token_efficiency"] = {"score": s4, "max": w4, "passed": is_efficient}
    score += s4

    return score, dim_scores

def evaluate_research_deliverable(text, weights):
    """Evaluates a research dossier or output deliverable against research_rubric.json."""
    score = 0.0
    dim_scores = {}
    lower = text.lower()

    # Dimension 1: voc_extraction_integrity (30 pts)
    w1 = weights.get("voc_extraction_integrity", 30.0)
    has_voc = any(k in lower for k in [
        "voice-of-customer", "customer review", "friction", "dealbreaker", "1★", "5★",
        "payoff", "pain point", "pubmed", "clinical", "myth", "mechanism", "evidence level"
    ])
    has_quotes = '"' in text or '“' in text or '”' in text or '*' in text
    s1 = w1 if (has_voc and has_quotes) else (w1 * 0.5 if has_voc else 0.0)
    dim_scores["voc_extraction_integrity"] = {"score": s1, "max": w1, "passed": s1 >= w1 * 0.8}
    score += s1

    # Dimension 2: competitor_vulnerability_depth (25 pts)
    w2 = weights.get("competitor_vulnerability_depth", 25.0)
    has_comp = any(k in lower for k in [
        "competitor", "vulnerabilit", "offer", "replicate", "avoid", "exploit",
        "pricing", "commercial", "formulation implication", "consensus", "reality"
    ])
    s2 = w2 if has_comp else 0.0
    dim_scores["competitor_vulnerability_depth"] = {"score": s2, "max": w2, "passed": has_comp}
    score += s2

    # Dimension 3: awareness_stage_alignment (25 pts)
    w3 = weights.get("awareness_stage_alignment", 25.0)
    has_stages = any(k in lower for k in ["unaware", "problem-aware", "solution-aware", "product-aware", "most aware", "schwartz"])
    s3 = w3 if has_stages else 0.0
    dim_scores["awareness_stage_alignment"] = {"score": s3, "max": w3, "passed": has_stages}
    score += s3

    # Dimension 4: cliche_absence_and_grounding (20 pts)
    w4 = weights.get("cliche_absence_and_grounding", 20.0)
    banned = ["in today's fast-paced world", "delve", "game-changer", "supercharge", "unleash"]
    cliche_hits = [b for b in banned if b in lower]
    s4 = w4 if not cliche_hits else 0.0
    dim_scores["cliche_absence_and_grounding"] = {"score": s4, "max": w4, "passed": len(cliche_hits) == 0, "detected": cliche_hits}
    score += s4

    return score, dim_scores

def evaluate_simulation_deliverable(text, weights):
    """Evaluates a market simulation verdict deliverable against simulation_rubric.json."""
    score = 0.0
    dim_scores = {}
    lower = text.lower()

    # Dimension 1: executive_council_coverage (30 pts)
    w1 = weights.get("executive_council_coverage", 30.0)
    p_cmo = any(k in lower for k in ["cmo", "chief marketing officer"])
    p_mb = any(k in lower for k in ["media buyer", "head of performance", "media-buyer"])
    p_psy = any(k in lower for k in ["psychologist", "consumer psychologist"])
    p_comp = any(k in lower for k in ["compliance", "regulatory"])
    personas_found = sum([p_cmo, p_mb, p_psy, p_comp])
    s1 = w1 * (personas_found / 4.0)
    dim_scores["executive_council_coverage"] = {"score": s1, "max": w1, "passed": personas_found >= 3}
    score += s1

    # Dimension 2: skeptical_buyer_objections (25 pts)
    w2 = weights.get("skeptical_buyer_objections", 25.0)
    has_buyer = any(k in lower for k in ["skeptical", "buyer", "objection", "believability", "scroll"])
    s2 = w2 if has_buyer else 0.0
    dim_scores["skeptical_buyer_objections"] = {"score": s2, "max": w2, "passed": has_buyer}
    score += s2

    # Dimension 3: concrete_redlines_and_rewrites (25 pts)
    w3 = weights.get("concrete_redlines_and_rewrites", 25.0)
    has_redlines = any(k in lower for k in ["redline", "rewrite", "friction point", "reason for change"]) and ("|" in text or "headline" in lower)
    s3 = w3 if has_redlines else 0.0
    dim_scores["concrete_redlines_and_rewrites"] = {"score": s3, "max": w3, "passed": has_redlines}
    score += s3

    # Dimension 4: cliche_absence_and_compliance (20 pts)
    w4 = weights.get("cliche_absence_and_compliance", 20.0)
    # Exclude redlines table rows from cliche penalty if it's explicitly illustrating what to replace
    lines_outside_redline = [line for line in text.splitlines() if not ("|" in line and ("rewrite" in lower or "friction" in lower or "reason" in lower))]
    body_text_lower = "\n".join(lines_outside_redline).lower()
    banned = ["in today's fast-paced world", "delve", "game-changer", "supercharge", "unleash"]
    cliche_hits = [b for b in banned if b in body_text_lower]
    has_compliance = any(k in lower for k in ["compliance", "ftc", "asci", "risk", "defensible", "approved"])
    s4 = w4 if (not cliche_hits and has_compliance) else (w4 * 0.5 if not cliche_hits else 0.0)
    dim_scores["cliche_absence_and_compliance"] = {"score": s4, "max": w4, "passed": len(cliche_hits) == 0 and has_compliance, "detected": cliche_hits}
    score += s4

    return score, dim_scores

def evaluate_strategy_deliverable(text, file_path, rubric_weights, brand_slug=None):
    """Evaluates a strategy markdown file against the strategy rubric weights."""
    brand = brand_slug or get_active_brand()
    score = 0.0
    dim_scores = {}
    lower_text = text.lower()

    # Enforce word count floor (>=500 words for full production strategy files on disk)
    word_count = len(text.split())
    if file_path and word_count < 500:
        dim_scores["word_count_floor"] = {"score": 0.0, "max": 25.0, "passed": False, "words": word_count, "error": f"Strategy too short ({word_count} words). Minimum 500 words required."}
        return min(score, 40.0), dim_scores

    if validate_strategy_document and file_path and os.path.exists(file_path):
        strat_passed, strat_report = validate_strategy_document(file_path, brand_slug=brand)
        if not strat_report.get("claims_audit", {}).get("passed", True):
            unv = strat_report.get("claims_audit", {}).get("unverified", [])
            dim_scores["claims_integrity"] = {"score": 0.0, "max": 25.0, "passed": False, "unverified": unv}
            return min(score, 50.0), dim_scores

    # Dimension 1: nine_step_coverage
    w1 = rubric_weights.get("nine_step_coverage", 25.0)
    steps_found = 0
    if REQUIRED_STEPS:
        steps_found = sum(1 for _, keywords in REQUIRED_STEPS if any(k in lower_text for k in keywords))
    step_ratio = min(1.0, steps_found / 9.0) if REQUIRED_STEPS else 1.0
    s1 = w1 * step_ratio
    dim_scores["nine_step_coverage"] = {"score": s1, "max": w1, "passed": step_ratio >= 0.77}
    score += s1

    # Dimension 2: evidence_trail_integrity
    w2 = rubric_weights.get("evidence_trail_integrity", 25.0)
    evidence_indicators = [
        "evidence trail", "step 2", "step 3", "step 5",
        "market research shows", "competitor audit reveals", "persona media habit"
    ]
    evidence_hits = sum(1 for ind in evidence_indicators if ind in lower_text)
    s2 = w2 if evidence_hits >= 2 else (w2 * 0.5 if evidence_hits == 1 else 0.0)
    dim_scores["evidence_trail_integrity"] = {"score": s2, "max": w2, "passed": s2 >= (w2 * 0.8)}
    score += s2

    # Dimension 3: so_what_test_compliance
    w3 = rubric_weights.get("so_what_test_compliance", 25.0)
    has_so_what = "so what" in lower_text or "strategic implication" in lower_text or "implication:" in lower_text
    s3 = w3 if has_so_what else 0.0
    dim_scores["so_what_test_compliance"] = {"score": s3, "max": w3, "passed": has_so_what}
    score += s3

    # Dimension 4: strategist_authority_and_cliche_absence
    w4 = rubric_weights.get("strategist_authority_and_cliche_absence", 25.0)
    drift_detected = any(pat.search(text) for pat in TACTICAL_COPYWRITING_PATTERNS) if TACTICAL_COPYWRITING_PATTERNS else False
    
    # Check clichés & memory violations
    banned_cliches = ["in today's fast-paced world", "delve", "game-changer", "supercharge", "unleash", "elevate"]
    cliche_hits = [c for c in banned_cliches if c in lower_text]

    s4 = w4
    if drift_detected:
        s4 -= (w4 * 0.4)
    if cliche_hits:
        s4 -= (w4 * 0.4)
    s4 = max(0.0, s4)
    dim_scores["strategist_authority_and_cliche_absence"] = {
        "score": s4,
        "max": w4,
        "passed": s4 >= (w4 * 0.8),
        "cliches": cliche_hits,
        "drift": drift_detected
    }
    score += s4

    return score, dim_scores


def evaluate_copy_deliverable(text, platform, rubric_weights, ledger_path, custom_banned=None):
    """Evaluates social/blog copy against the rubric weights."""
    val_res = validate(text, platform=platform, ledger_path=ledger_path, custom_banned=custom_banned or [])
    score = 0.0
    dim_scores = {}

    # Strict Quality & Compliance Pre-Flight Gates
    if not val_res.get("content_quality", {}).get("passed", True):
        cq = val_res.get("content_quality", {})
        dim_scores["content_quality"] = {"score": 0.0, "max": 25.0, "passed": False, "error": cq.get("error", "Draft too short or empty")}
        return 0.0, dim_scores

    if not val_res.get("health_compliance", {}).get("passed", True):
        hc = val_res.get("health_compliance", {})
        dim_scores["health_compliance"] = {"score": 0.0, "max": 25.0, "passed": False, "violations": hc.get("violations", [])}
        return 0.0, dim_scores

    if not val_res.get("email_deliverability", {}).get("passed", True):
        ed = val_res.get("email_deliverability", {})
        dim_scores["email_deliverability"] = {"score": 0.0, "max": 25.0, "passed": False, "violations": ed.get("violations", [])}
        return 0.0, dim_scores

    if not val_res.get("ad_policy_compliance", {}).get("passed", True):
        ap = val_res.get("ad_policy_compliance", {})
        dim_scores["ad_policy_compliance"] = {"score": 0.0, "max": 25.0, "passed": False, "violations": ap.get("violations", [])}
        return 0.0, dim_scores

    # Dimension 1: platform_limit_compliance
    w1 = rubric_weights.get("platform_limit_compliance", 25.0)
    pv = val_res.get("platform_validation", {})
    s1 = w1 if pv.get("passed", True) else 0.0
    dim_scores["platform_limit_compliance"] = {"score": s1, "max": w1, "passed": pv.get("passed", True)}
    score += s1

    # Dimension 2: cliche_absence / cliche_and_spam_absence / ad_policy_and_cliche_absence
    w2 = rubric_weights.get(
        "cliche_absence",
        rubric_weights.get("cliche_and_spam_absence", rubric_weights.get("ad_policy_and_cliche_absence", 25.0))
    )
    ca = val_res.get("cliche_audit", {})
    s2 = w2 if ca.get("passed", True) else 0.0
    dim_scores["cliche_absence"] = {"score": s2, "max": w2, "passed": ca.get("passed", True), "detected": ca.get("banned_phrases_detected", [])}
    score += s2

    # Dimension 3: claims_integrity
    w3 = rubric_weights.get("claims_integrity", 25.0)
    cla = val_res.get("claims_audit", {})
    unverified = cla.get("unverified", [])
    s3 = w3 if not unverified else 0.0
    dim_scores["claims_integrity"] = {"score": s3, "max": w3, "passed": len(unverified) == 0, "unverified": unverified}
    score += s3

    # Dimension 4: readability_and_hook / heading_and_seo_structure / readability_and_cta_clarity
    w4 = rubric_weights.get(
        "readability_and_hook",
        rubric_weights.get("heading_and_seo_structure", rubric_weights.get("readability_and_cta_clarity", 25.0))
    )
    rd = val_res.get("readability", {})
    grade = rd.get("flesch_kincaid_grade", 8.0)
    plat_l = (platform or "").lower()
    max_grade = 16.0 if "blog" in plat_l else (14.0 if plat_l == "google_rsa_pack" else 11.5)
    s4 = w4 if 4.0 <= grade <= max_grade else (w4 * 0.6)
    dim_scores["readability_and_hook"] = {"score": s4, "max": w4, "passed": s4 >= (w4 * 0.8), "grade": grade}
    score += s4

    return score, dim_scores


def evaluate_target_path(target_path, ledger_path=None):
    """Scans and evaluates production files inside ~/Downloads/Apex User/outputs/ or test runs in .agents/training-output/ or a single file."""
    ledger = resolve_claims_ledger(ledger_path)
    if not os.path.exists(target_path):
        print(f"Error: Target path '{target_path}' does not exist.", file=sys.stderr)
        return False

    files_to_eval = []
    if os.path.isfile(target_path):
        files_to_eval.append(target_path)
    else:
        for root, _, files in os.walk(target_path):
            for f in files:
                if f.endswith(".md") and not f.startswith("status-tracker") and not f.startswith("project-brief"):
                    files_to_eval.append(os.path.join(root, f))

    if not files_to_eval:
        print(f"No evaluatable markdown files found in {target_path}", file=sys.stderr)
        return False

    print("=" * 75)
    print(f" 🦅 RUNNING APEX REGRESSION EVALUATION ON REAL DELIVERABLES ({len(files_to_eval)} files)")
    print("=" * 75)

    all_passed = True
    total_score = 0.0

    for fpath in files_to_eval:
        fname = os.path.basename(fpath).lower()
        with open(fpath, "r", encoding="utf-8", errors="ignore") as fh:
            content = fh.read()

        # Determine domain and rubric from both parent directory and filename
        parent_dir = os.path.basename(os.path.dirname(fpath)).lower()
        if "simulation" in fname or "verdict" in fname or "simulation" in parent_dir:
            domain = "simulation"
        elif "research" in fname or "voc" in fname or "research" in parent_dir:
            domain = "research"
        elif "brand-audit" in parent_dir or "brand" in parent_dir or "brand-audit" in fname:
            domain = "brand"
        elif "blog" in parent_dir or "blogs" in parent_dir or "blog" in fname or "article" in fname or "pillar" in fname:
            domain = "blog"
        elif "email" in parent_dir or "emails" in parent_dir or "email" in fname or "newsletter" in fname or "outbound" in fname:
            domain = "email"
        elif parent_dir == "ads" or any(tok in fname for tok in ("meta-", "-meta", "meta_", "_meta", "google-rsa", "rsa-", "-rsa", "pmax", "ugc", "-ad.", "-ads.", "ad-pack")):
            domain = "ads"
        elif "strategy" in parent_dir or "dossier" in fname or "deck" in fname or "strategy" in fname or "strat" in fname or "roadmap" in fname:
            domain = "strategy"
        elif "prompt" in parent_dir or "prompt" in fname:
            domain = "prompts"
        else:
            domain = "social"

        rubric_p = resolve_rubric_path("", target_domain=domain)
        weights, r_data = load_rubric_weights(rubric_p)

        if domain == "strategy":
            score, dims = evaluate_strategy_deliverable(content, fpath, weights)
        elif domain == "research":
            score, dims = evaluate_research_deliverable(content, weights)
        elif domain == "simulation":
            score, dims = evaluate_simulation_deliverable(content, weights)
        elif domain == "brand":
            score, dims = evaluate_brand_deliverable(content, weights, ledger)
        elif domain == "prompts":
            score, dims = evaluate_prompt_deliverable(content, weights)
        elif domain == "email":
            email_plat = "cold_sequence" if "cold" in fname or "outbound" in fname else ("email_sequence" if "## email " in content.lower() else "email_body")
            score, dims = evaluate_copy_deliverable(content, email_plat, weights, ledger)
        elif domain == "ads":
            ad_plat = "google_rsa_pack" if ("rsa" in fname or "google" in fname or "pmax" in fname) else ("tiktok_ad_script" if ("tiktok" in fname or "ugc" in fname) else ("linkedin_ad_pack" if "linkedin" in fname else "meta_ad_pack"))
            score, dims = evaluate_copy_deliverable(content, ad_plat, weights, ledger)
        else:
            score, dims = evaluate_copy_deliverable(content, domain, weights, ledger)

        if domain in ["strategy", "research", "simulation"]:
            passed = score >= 80.0 and all(d.get("passed", False) for d in dims.values())
        else:
            # For copy & handoff briefs, require score >= 80.0 and strict passes on claims, clichés, deliverability, ad policy, and platform limits
            passed = (
                score >= 80.0
                and dims.get("claims_integrity", {}).get("passed", True)
                and dims.get("cliche_absence", {}).get("passed", True)
                and dims.get("platform_limit_compliance", {}).get("passed", True)
                and dims.get("content_quality", {}).get("passed", True)
                and dims.get("health_compliance", {}).get("passed", True)
                and dims.get("email_deliverability", {}).get("passed", True)
                and dims.get("ad_policy_compliance", {}).get("passed", True)
            )
        if not passed:
            all_passed = False
        total_score += score

        status_str = "[PASS]" if passed else "[FAIL]"
        print(f"\nDeliverable: {os.path.basename(fpath)}")
        print(f"  Domain: {domain.upper()} | Score: {score:.1f}/100.0 | Status: {status_str}")
        for dname, dinfo in dims.items():
            dpass = "[OK]" if dinfo.get("passed") else "[MISS]"
            print(f"    • {dname:<38} {dinfo['score']:>4.1f}/{dinfo['max']:<4.1f} {dpass}")
            if "unverified" in dinfo and dinfo["unverified"]:
                print(f"      Unverified: {dinfo['unverified']}")
            if "cliches" in dinfo and dinfo["cliches"]:
                print(f"      Clichés: {dinfo['cliches']}")

    avg = total_score / max(1, len(files_to_eval))
    print("\n" + "=" * 75)
    print(f"EVALUATION SUITE RESULT: {'[PASSED]' if all_passed else '[FAILED]'}")
    print(f"Files Evaluated: {len(files_to_eval)} | Average Score: {avg:.1f}/100.0")
    print("=" * 75)
    return all_passed


def run_eval_suite(golden_set_path, rubric_path, ledger_path):
    golden_set_path = resolve_golden_set_path(golden_set_path)
    rubric_path = resolve_rubric_path(rubric_path, golden_set_path)

    if not os.path.exists(golden_set_path):
        print(f"Error: Golden set not found at {golden_set_path}", file=sys.stderr)
        return False
    if not os.path.exists(rubric_path):
        print(f"Error: Rubric not found at {rubric_path}", file=sys.stderr)
        return False

    with open(golden_set_path, "r", encoding="utf-8") as f:
        golden_data = json.load(f)
    weights, rubric_data = load_rubric_weights(rubric_path)

    test_cases = golden_data.get("test_cases", [])
    total_score = 0.0
    passed_count = 0

    print("=" * 70)
    print(f" RUNNING EVAL SUITE: {rubric_data.get('rubric_name')} ({len(test_cases)} cases)")
    print("=" * 70)

    is_prompt_eval = "prompt" in os.path.basename(golden_set_path).lower()
    for tc in test_cases:
        test_id = tc.get("test_id")
        text = tc.get("expected_output") or tc.get("gold_reference", "")
        platform = tc.get("platform")
        banned = tc.get("banned_anti_patterns", [])

        if platform == "strategy":
            score, dims = evaluate_strategy_deliverable(text, "", weights)
        elif platform == "brand" or tc.get("domain") == "brand":
            score, dims = evaluate_brand_deliverable(text, weights, ledger_path)
        elif platform == "prompt" or tc.get("domain") == "prompt" or is_prompt_eval:
            score, dims = evaluate_prompt_deliverable(text, weights)
        elif platform == "research" or tc.get("domain") == "research" or "research" in os.path.basename(golden_set_path).lower():
            score, dims = evaluate_research_deliverable(text, weights)
        elif platform == "simulation" or tc.get("domain") == "simulation" or "simulation" in os.path.basename(golden_set_path).lower():
            score, dims = evaluate_simulation_deliverable(text, weights)
        else:
            score, dims = evaluate_copy_deliverable(text, platform, weights, ledger_path, custom_banned=banned)

        status = "PASS" if score >= 80.0 else "FAIL"
        if status == "PASS":
            passed_count += 1
        total_score += score
        display_plat = platform or tc.get("domain") or "copy"
        print(f"[{test_id}] Platform: {display_plat:<10} | Score: {score:>5.1f}/100 | Status: {status}")

    avg_score = total_score / max(1, len(test_cases))
    print("-" * 70)
    print(f"EVAL SUMMARY: Passed {passed_count}/{len(test_cases)} | Average Score: {avg_score:.1f}/100")
    print("=" * 70)
    return (passed_count == len(test_cases)) and (avg_score >= 80.0)


def main():
    parser = argparse.ArgumentParser(description="Automated Benchmark Evaluator & Regression CI")
    parser.add_argument("--target-dir", help="Path to deliverables folder (e.g. ~/Downloads/Apex User/outputs/my-project or .agents/training-output/my-project)")
    parser.add_argument("--file", help="Path to single deliverable file to evaluate")
    parser.add_argument("--golden-set", default="evals/golden_sets/social_golden_set.json", help="Path to golden set json")
    parser.add_argument("--rubric", default="evals/rubrics/social_rubric.json", help="Path to rubric json")
    parser.add_argument("--all", action="store_true", help="Run all golden-set evaluation suites across every domain")
    parser.add_argument("--ledger", default=None, help="Path to claims ledger (defaults dynamically to active brand)")
    args = parser.parse_args()

    is_golden = not (args.file or args.target_dir)
    ledger = resolve_claims_ledger(args.ledger, is_golden_eval=is_golden)

    if args.file:
        success = evaluate_target_path(args.file, ledger_path=ledger)
    elif args.target_dir:
        success = evaluate_target_path(args.target_dir, ledger_path=ledger)
    elif args.all:
        golden_dir = os.path.join(REPO_ROOT, "evals", "golden_sets")
        rubric_dir = os.path.join(REPO_ROOT, "evals", "rubrics")
        all_ok = True
        suites_run = 0
        for fname in sorted(os.listdir(golden_dir)):
            if not fname.endswith("_golden_set.json"):
                continue
            domain_key = fname.replace("_golden_set.json", "")
            gs_path = os.path.join(golden_dir, fname)
            rb_path = os.path.join(rubric_dir, f"{domain_key}_rubric.json")
            if os.path.exists(rb_path):
                suites_run += 1
                if not run_eval_suite(gs_path, rb_path, ledger):
                    all_ok = False
        print(f"\nALL-DOMAIN CI SUMMARY: {suites_run} suites run -> {'ALL PASSED' if all_ok else 'FAILURES DETECTED'}")
        success = all_ok and suites_run > 0
    else:
        success = run_eval_suite(args.golden_set, args.rubric, ledger)

    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
