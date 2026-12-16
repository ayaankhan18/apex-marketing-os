#!/usr/bin/env python3
"""
validate_draft.py — Deterministic Validation Engine for Apex Marketing OS
Validates marketing drafts against:
1. Hard platform character / word constraints
2. Banned cliché / marketing buzzword dictionary
3. Context-aware Claims Ledger verification (flags unsubstantiated commercial/ROI claims while exempting markdown headers, biological timeframes, standard active concentrations, retail SKU prices, and negated myth-debunking)
4. Readability metrics (Flesch Reading Ease & Grade Level)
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
    from manage_brand import get_active_brand
except ImportError:
    def get_active_brand(base_dir=REPO_ROOT):
        return None

PLATFORM_LIMITS = {
    "x": {"max_chars": 280, "name": "X / Twitter Post"},
    "x_thread": {"max_chars": 3500, "per_tweet_max": 280, "name": "X / Twitter Thread"},
    "instagram": {"max_chars": 2200, "optimal_chars": 1500, "name": "Instagram Caption"},
    "linkedin": {"max_chars": 3000, "optimal_chars": 1300, "name": "LinkedIn Post"},
    "meta_primary": {"max_chars": 125, "hard_max": 250, "name": "Meta Ad Primary Text"},
    "meta_headline": {"max_chars": 40, "name": "Meta Ad Headline"},
    "meta_ad_pack": {"max_chars": 12000, "name": "Meta (FB/IG) Multi-Variant Ad Copy Deck"},
    "google_headline": {"max_chars": 30, "name": "Google RSA Headline"},
    "google_description": {"max_chars": 90, "name": "Google RSA Description"},
    "google_rsa_pack": {"max_chars": 12000, "name": "Google Search RSA / PMax Asset Sheet"},
    "tiktok_ad_script": {"max_chars": 8000, "name": "TikTok / Reels UGC Paid Ad Script"},
    "linkedin_ad_pack": {"max_chars": 10000, "name": "LinkedIn B2B Sponsored Content Deck"},
    "email_subject": {"max_chars": 60, "name": "Email Subject Line"},
    "email_preview": {"max_chars": 90, "name": "Email Preview / Preheader Text"},
    "email_body": {"max_chars": 2500, "optimal_chars": 1200, "name": "Marketing Email Body"},
    "email_sequence": {"max_chars": 18000, "per_email_max": 2500, "name": "Multi-Email Lifecycle / Launch Sequence"},
    "cold_email": {"max_chars": 900, "optimal_chars": 650, "name": "B2B Cold Outbound Email"},
    "cold_sequence": {"max_chars": 4500, "per_email_max": 900, "name": "Multi-Touch B2B Cold Outbound Sequence"},
    "carousel_slide": {"max_chars": 300, "name": "Single Carousel Slide"}
}

SHORT_FORM_PLATFORMS = {"email_subject", "email_preview", "meta_headline", "google_headline", "google_description"}
EMAIL_PLATFORMS = {"email_subject", "email_preview", "email_body", "email_sequence", "cold_email", "cold_sequence"}
AD_PLATFORMS = {"meta_primary", "meta_headline", "meta_ad_pack", "google_headline", "google_description", "google_rsa_pack", "tiktok_ad_script", "linkedin_ad_pack"}

META_PERSONAL_ATTRIBUTES_PATTERNS = [
    r"\bare you (?:overweight|broke|depressed|lonely|struggling with debt|diabetic|bald)\b",
    r"\bstruggling with (?:debt|depression|anxiety|acne|weight loss|infertility|credit)\b",
    r"\bdo you suffer from\b",
    r"\bother singles in your area\b",
    r"\bmeet (?:christian|muslim|jewish|hindu|black|asian|latino) singles\b",
]

AD_PROHIBITED_CLAIMS = [
    "100% guaranteed",
    "guaranteed results",
    "get rich quick",
    "miracle cure",
    "risk-free money",
    "lose 20 lbs in 7 days",
    "click here now",
]

EMAIL_SPAM_TRIGGERS = [
    "free!!!",
    "act now",
    "urgent response",
    "100% guaranteed",
    "click here now",
    "make money fast",
    "congratulations you won",
    "risk-free trial!!!",
    "buy now!!!"
]

URL_SHORTENER_RE = re.compile(r'\b(?:https?://)?(?:bit\.ly|tinyurl\.com|goo\.gl|ow\.ly|t\.co|rb\.gy)/\S*', re.IGNORECASE)

GLOBAL_BANNED_WORDS = [
    "in today's fast-paced",
    "fast-paced world",
    "delve",
    "delving",
    "game-changer",
    "game changer",
    "supercharge",
    "unleash",
    "skyrocket",
    "revolutionary",
    "seamlessly",
    "cutting-edge",
    "paradigm shift",
    "testament to",
    "beacon of",
    "bustling",
    "tapestry",
    "dive deep",
    "look no further",
    "at the end of the day"
]

NEGATION_OR_CONTEXT_RE = re.compile(
    r"\b(?:no|not|never|cannot|can't|doesn't|don't|isn't|aren't|won't|without|myth|false|"
    r"incorrect|unsupported|misleading|avoid|banned|prohibited|removed|expecting|unlike|"
    r"rather\s+than|instead\s+of|review|forum|quote)\b",
    re.IGNORECASE
)


def count_syllables(word):
    word = word.lower().strip(".:;?!,'\"")
    if not word:
        return 0
    if len(word) <= 3:
        return 1
    word = re.sub(r'(?:[^laeiouy]|ed|es|e)$', '', word)
    word = re.sub(r'^y', '', word)
    matches = re.findall(r'[aeiouy]{1,2}', word)
    return max(1, len(matches))


def calculate_readability(text):
    sentences = [s for s in re.split(r'[.!?]+', text) if s.strip()]
    num_sentences = max(1, len(sentences))
    words = [w for w in re.findall(r'\b[A-Za-z0-9\'-]+\b', text) if w.strip()]
    num_words = max(1, len(words))
    num_syllables = sum(count_syllables(w) for w in words)

    reading_ease = 206.835 - 1.015 * (num_words / num_sentences) - 84.6 * (num_syllables / num_words)
    reading_ease = max(0.0, min(100.0, reading_ease))

    fk_grade = 0.39 * (num_words / num_sentences) + 11.8 * (num_syllables / num_words) - 15.59
    fk_grade = max(1.0, fk_grade)

    return {
        "sentences": num_sentences,
        "words": num_words,
        "characters": len(text),
        "flesch_reading_ease": round(reading_ease, 1),
        "flesch_kincaid_grade": round(fk_grade, 1)
    }


def check_banned_words(text, custom_banned=None):
    banned_list = list(GLOBAL_BANNED_WORDS)
    if custom_banned:
        banned_list.extend(custom_banned)

    clean_lines = []
    in_banned_section = False
    for line in text.split("\n"):
        if re.match(r'^\s*#+\s+', line):
            in_banned_section = bool(re.search(r'\b(banned|forbidden|negative\s+constraints?|anti-patterns?|prohibited)\b', line, re.IGNORECASE))
            if in_banned_section:
                continue
        if in_banned_section:
            continue
        if re.search(r'\b(banned\s+(?:phrases|words|clich[eé]s?)|zero\s+ai\s+clich[eé]s?|anti-patterns?|never\s+use|what\s+it\s+never\s+says|forbidden|negative\s+constraints?)\b', line, re.IGNORECASE):
            continue
        clean_lines.append(line)
    clean_text = "\n".join(clean_lines).lower()

    found = []
    for phrase in banned_list:
        pattern = r'\b' + re.escape(phrase.lower()) + r'\b'
        if re.search(pattern, clean_text):
            found.append(phrase)
    return sorted(list(set(found)))


def check_health_compliance(draft_text):
    """Flags unverified medical/cure claims while exempting negated statements, myth-debunking, and compliance notes."""
    health_patterns = [
        r'\bcur(?:e|ed|es|ing)\b',
        r'\b100%\s+cure\b',
        r'\bmiracle\s+cure\b',
        r'\bpermanently\s+eliminates\b',
        r'\bclinically\s+proven\s+to\s+cure\b',
    ]
    detected_health = []
    for raw_line in draft_text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith(">"):
            continue
        if NEGATION_OR_CONTEXT_RE.search(line):
            continue
        # Check sentence-by-sentence inside the line
        for sentence in re.split(r'(?<=[.!?])\s+', line):
            if NEGATION_OR_CONTEXT_RE.search(sentence):
                continue
            lower_sent = sentence.lower()
            for pat in health_patterns:
                m = re.search(pat, lower_sent)
                if m:
                    detected_health.append(m.group(0))
    detected_health = sorted(list(set(detected_health)))
    if detected_health:
        return {
            "passed": False,
            "violations": detected_health,
            "error": f"Prohibited unverified medical claims detected: {', '.join(detected_health)}"
        }
    return {"passed": True}


def normalize_metric_key(metric_str):
    """Normalizes currency symbols, commas, and crore/cr variants for semantic ledger matching."""
    s = metric_str.lower().strip()
    s = re.sub(r'^[\$₹€£]\s*', '', s)
    s = s.replace(',', '')
    s = re.sub(r'\bcrores?\b', 'cr', s)
    s = re.sub(r'\blakhs?\b', 'lakh', s)
    s = re.sub(r'\s+', ' ', s)
    return s


def extract_metric_claims(text):
    """
    Extracts commercial quantitative claims while masking:
    - Markdown headings (e.g. '# 1. Executive Summary')
    - Routine application frequencies ('1-2x Weekly') and publication years ('2025')
    - Biological / dermatological cycles ('12 hours', '24 hours', '36 hours', '48 hours', '72 hours', '10 days', '14 days', '28 days')
    - Standard cosmetic active concentrations ('0%', '0.01%', '1%', '2%', '5%', '10%')
    - Standard retail SKU price tags (₹100 - ₹5,000 without Crore/Lakh suffix)
    """
    # Strip markdown headings at line start so '# 1. Section' never matches '#1'
    masked_lines = []
    for line in text.splitlines():
        line_clean = re.sub(r'^\s*#+\s+\d+\.?\s*', ' ', line)
        masked_lines.append(line_clean)
    masked_text = "\n".join(masked_lines)

    # Mask Markdown anchor links like [Title](#1-section-slug) and CSS hex colors like #1E2421
    masked_text = re.sub(r'\]\(#[^)]+\)', '](ANCHOR)', masked_text)
    masked_text = re.sub(r'#[0-9a-fA-F]{3,8}\b', ' [HEX_COLOR] ', masked_text)

    # Mask frequencies like "1-2x Weekly", "2x daily", "3x per week"
    masked_text = re.sub(
        r'\b\d+(?:-\d+)?x\s+(?:weekly|daily|monthly|annually|per\s+week|per\s+day)\b',
        ' [FREQUENCY] ',
        masked_text,
        flags=re.IGNORECASE
    )
    # Mask years (1900-2099)
    masked_text = re.sub(r'\b(?:19|20)\d{2}\b', ' [YEAR] ', masked_text)

    # Mask biological / clinical observation timeframes (12-72 hours, 4-28 days)
    masked_text = re.sub(
        r'\b(?:12|24|36|48|72)\s*hours\b|\b(?:3|4|5|7|10|14|21|28|30|45|60|90)\s*days\b',
        ' [BIO_TIMEFRAME] ',
        masked_text,
        flags=re.IGNORECASE
    )

    # Mask word-count metadata (e.g. "2,800+ words", "2,500+ words")
    masked_text = re.sub(r'\b\d+(?:,\d+)*\+?\s*words\b', ' [WORD_COUNT] ', masked_text, flags=re.IGNORECASE)

    # Mask retail SKU price points (₹100 to ₹5,000 when NOT followed by decimal + Cr/Crore/Lakh/M/B)
    masked_text = re.sub(
        r'₹\s?\d{2,4}(?:,\d{3})?\+?(?!(?:\.\d+)?\s*(?:crore|cr|lakh|lakhs|m|b|billion|million))\b',
        ' [SKU_PRICE] ',
        masked_text,
        flags=re.IGNORECASE
    )

    claims = []
    occupied_spans = []

    def add_matches(pat):
        for match in re.finditer(pat, masked_text, re.IGNORECASE):
            start, end = match.span()
            if any(not (end <= s or start >= e) for s, e in occupied_spans):
                continue
            occupied_spans.append((start, end))
            claims.append(match.group(0).strip())

    # Order from most specific (currency + unit) to general so substrings aren't double-extracted
    add_matches(r'[\$₹€£]\s?\d+(?:,\d+)*(?:\.\d+)?(?:\s*(?:crore|cr|lakh|lakhs|k|m|b|billion|million))\+?')
    add_matches(r'[\$€£]\s?\d+(?:,\d+)*(?:\.\d+)?\+?')
    add_matches(r'\b\d+(?:,\d+)*(?:\.\d+)?\s*(?:crore|cr|lakh|lakhs|billion|million)\b')
    add_matches(r'\b\d+(?:\.\d+)?%')
    add_matches(r'\b\d+(?:\.\d+)?x\b')
    add_matches(r'(?<![,\d])\b\d+(?:,\d+)*\+(?!\w)')
    add_matches(r'(?:(?<!#)#1\b|\bno\.\s?1\b|\b(?:india|world|industry|asia)\'s\s+#1\b)')
    add_matches(r'\b(?:\d+|one|two|three|four|five)\s+out\s+of\s+(?:\d+|five|ten)\b')

    return sorted(list(set(claims)))


def load_memory_feedback_rules(brand_slug=None, base_dir=REPO_ROOT):
    """Loads active BANNED_PHRASE and MANDATORY_INCLUDE rules from feedback_log.jsonl."""
    actual_slug = brand_slug if (brand_slug and brand_slug != "default") else get_active_brand(base_dir)
    if not actual_slug:
        return [], []
    feedback_file = os.path.join(base_dir, "brands", actual_slug, "memory", "feedback_log.jsonl")
    banned_phrases = []
    mandatory_includes = []
    if os.path.exists(feedback_file):
        with open(feedback_file, "r", encoding="utf-8", errors="ignore") as f:
            for line_idx, line in enumerate(f, 1):
                line_str = line.strip()
                if not line_str:
                    continue
                try:
                    entry = json.loads(line_str)
                except json.JSONDecodeError:
                    print(f"Warning: Corrupt JSON line {line_idx} in {feedback_file} skipped.", file=sys.stderr)
                    continue
                if entry.get("status", "active") == "active":
                    rtype = entry.get("rule_type") or entry.get("action")
                    rtext = entry.get("rule_text", "").strip()
                    if rtype == "BANNED_PHRASE" and rtext:
                        banned_phrases.append(rtext.strip('"\''))
                    elif rtype == "MANDATORY_INCLUDE" and rtext:
                        mandatory_includes.append(rtext.strip('"\''))
    return banned_phrases, mandatory_includes


def verify_claims_against_ledger(found_metrics, ledger_path):
    if not os.path.exists(ledger_path):
        return {
            "verified": [],
            "unverified": found_metrics,
            "error": f"Claims ledger not found at {ledger_path}"
        }

    try:
        with open(ledger_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        raw_claims = data.get("claims", []) if isinstance(data, dict) else (data if isinstance(data, list) else [])

        approved_claims = []
        now_iso = datetime.now(timezone.utc).isoformat()
        for c in raw_claims:
            if not isinstance(c, dict):
                continue
            if c.get("public_approved") is not True:
                continue
            expires_at = c.get("expires_at")
            if expires_at and expires_at < now_iso:
                continue
            approved_claims.append(c)

        approved_exact = {}
        approved_norm = {}
        for c in approved_claims:
            em = c.get("exact_metric", "").strip()
            if em:
                approved_exact[em.lower()] = c
                approved_norm[normalize_metric_key(em)] = c
    except Exception as e:
        return {
            "verified": [],
            "unverified": found_metrics,
            "error": f"Failed to parse claims ledger: {str(e)}"
        }

    verified = []
    unverified = []
    for metric in found_metrics:
        m_clean = metric.lower().strip()
        m_norm = normalize_metric_key(metric)
        matched_claim = approved_exact.get(m_clean) or approved_norm.get(m_norm)
        if matched_claim:
            verified.append({
                "metric": metric,
                "claim_id": matched_claim.get("claim_id"),
                "statement": matched_claim.get("statement")
            })
        else:
            unverified.append(metric)

    return {
        "verified": verified,
        "unverified": unverified,
        "ledger_verified_count": len(verified)
    }


def check_email_deliverability(draft_text, platform):
    """Checks email-specific deliverability, embedded subject/preview caps, URL shorteners, and spam-trigger rules."""
    if not platform or platform.lower() not in EMAIL_PLATFORMS:
        return {"passed": True, "violations": []}

    plat = platform.lower()
    violations = []

    # Strip documentation-only banned/negative-constraint sections so examples aren't false-flagged
    clean_lines = []
    in_banned_section = False
    for line in draft_text.splitlines():
        if re.match(r'^\s*#+\s+', line):
            in_banned_section = bool(re.search(r'\b(banned|forbidden|negative\s+constraints?|anti-patterns?|prohibited)\b', line, re.IGNORECASE))
            if in_banned_section:
                continue
        if not in_banned_section:
            clean_lines.append(line)
    clean_text = "\n".join(clean_lines)
    lower_text = clean_text.lower()

    for trig in EMAIL_SPAM_TRIGGERS:
        if trig in lower_text:
            violations.append(f"Spam trigger phrase detected: '{trig}'")

    if "!!!" in clean_text or "$$$" in clean_text:
        violations.append("Excessive punctuation ('!!!' or '$$$') triggers spam filters.")

    if URL_SHORTENER_RE.search(clean_text):
        violations.append("URL shortener detected (e.g. bit.ly / tinyurl.com) — use clean branded domain URLs.")

    allowed_acronyms = {"HTTPS", "DMARC", "CAN-SPAM", "SHOPIFY", "KLAVIYO", "HUBSPOT", "OPENAI", "BENCHMARK", "GUIDE"}

    def _audit_subject_line(subj, label="Subject"):
        s = subj.strip().strip("*_`\"'")
        if not s:
            return
        if len(s) > 60:
            violations.append(f"{label} exceeds 60 chars ({len(s)} chars): '{s[:55]}...'")
        all_caps = [w for w in re.findall(r'\b[A-Z]{5,}\b', s) if w not in allowed_acronyms]
        if all_caps:
            violations.append(f"ALL-CAPS hype in {label}: {', '.join(all_caps)}")
        if re.match(r'^(?:re:|fwd:)\s+', s, re.IGNORECASE):
            violations.append(f"Deceptive 'Re:' / 'Fwd:' prefix detected in {label}: '{s}'")

    if plat == "email_subject":
        _audit_subject_line(clean_text.strip().splitlines()[0] if clean_text.strip() else "", "Subject")
    else:
        # Inspect embedded Subject / Subject A/B/C and Preview Text lines inside single or multi-email specs
        subj_re = re.compile(r'^\s*(?:[-*]\s*)?(?:\*\*)?Subject(?:\s+[A-E])?(?:\s*\([^)]*\))?(?::\s*\*\*|\*\*\s*:|:)\s*(.+)$', re.IGNORECASE)
        prev_re = re.compile(r'^\s*(?:[-*]\s*)?(?:\*\*)?(?:Preview(?:\s+Text)?|Preheader)(?::\s*\*\*|\*\*\s*:|:)\s*(.+)$', re.IGNORECASE)
        for line in clean_lines:
            m_s = subj_re.match(line)
            if m_s:
                _audit_subject_line(m_s.group(1), "Embedded Subject")
            m_p = prev_re.match(line)
            if m_p:
                pv_txt = m_p.group(1).strip().strip("*_`\"'")
                if len(pv_txt) > 90:
                    violations.append(f"Embedded Preview Text exceeds 90 chars ({len(pv_txt)} chars).")

    if plat in ("cold_email", "cold_sequence"):
        first_line = clean_text.strip().splitlines()[0].strip() if clean_text.strip() else ""
        if re.match(r'^(?:re:|fwd:)\s+', first_line, re.IGNORECASE):
            violations.append("Deceptive 'Re:' / 'Fwd:' prefix detected on cold outbound email.")

    return {
        "passed": len(violations) == 0,
        "violations": violations
    }


def check_ad_policy_compliance(draft_text, platform):
    """Checks Meta/Google/TikTok/LinkedIn ad policy compliance, embedded character limits, URL shorteners, and prohibited claims."""
    if not platform or platform.lower() not in AD_PLATFORMS:
        return {"passed": True, "violations": []}

    plat = platform.lower()
    violations = []

    clean_lines = []
    in_banned_section = False
    for line in draft_text.splitlines():
        if re.match(r'^\s*#+\s+', line):
            in_banned_section = bool(re.search(r'\b(banned|forbidden|negative\s+constraints?|anti-patterns?|prohibited)\b', line, re.IGNORECASE))
            if in_banned_section:
                continue
        if not in_banned_section:
            clean_lines.append(line)
    clean_text = "\n".join(clean_lines)
    lower_text = clean_text.lower()

    # 1. URL shorteners & excessive punctuation
    if URL_SHORTENER_RE.search(clean_text):
        violations.append("URL shortener detected (e.g. bit.ly / tinyurl.com) — prohibited by ad platforms.")
    if "!!!" in clean_text or "$$$" in clean_text:
        violations.append("Excessive punctuation ('!!!' or '$$$') violates ad editorial policy.")

    # 2. Prohibited guaranteed/income/cure claims
    for phrase in AD_PROHIBITED_CLAIMS:
        if phrase in lower_text:
            violations.append(f"Prohibited ad claim detected: '{phrase}'")

    # 3. Meta Personal Attributes policy check
    for pat in META_PERSONAL_ATTRIBUTES_PATTERNS:
        m = re.search(pat, clean_text, re.IGNORECASE)
        if m:
            violations.append(f"Meta Personal Attributes policy violation: '{m.group(0)}' (reframe in third-person/situation language).")

    # 4. Platform-specific embedded character & editorial enforcement (bold-colon safe)
    allowed_ad_acronyms = {"HTTPS", "SHOPIFY", "KLAVIYO", "HUBSPOT", "OPENAI", "GOOGLE", "LINKEDIN", "TIKTOK", "DMARC", "GDPR", "ROAS", "CAC", "LTV", "CRO", "SEO", "AEO", "B2B", "D2C", "SAAS", "PMAX", "UGC"}

    def _check_all_caps_hype(val, label):
        all_caps = [w for w in re.findall(r'\b[A-Z]{4,}\b', val) if w not in allowed_ad_acronyms]
        if all_caps:
            violations.append(f"ALL-CAPS editorial hype in {label}: {', '.join(all_caps)}")

    if plat == "google_headline":
        if "!" in clean_text:
            violations.append("Google Search RSA Headlines cannot contain exclamation marks ('!').")
        _check_all_caps_hype(clean_text, "Google RSA Headline")
    elif plat == "meta_headline":
        _check_all_caps_hype(clean_text, "Meta Headline")

    hl_re = re.compile(r'^\s*(?:[-*]\s*)?(?:\*\*)?Headline(?:\s+\d+)?(?:\s*\([^)]*\))?(?::\s*\*\*|\*\*\s*:|:)\s*(.+)$', re.IGNORECASE)
    lhl_re = re.compile(r'^\s*(?:[-*]\s*)?(?:\*\*)?Long\s+Headline(?:\s+\d+)?(?:\s*\([^)]*\))?(?::\s*\*\*|\*\*\s*:|:)\s*(.+)$', re.IGNORECASE)
    desc_re = re.compile(r'^\s*(?:[-*]\s*)?(?:\*\*)?(?:Link\s+)?Description(?:\s+\d+)?(?:\s*\([^)]*\))?(?::\s*\*\*|\*\*\s*:|:)\s*(.+)$', re.IGNORECASE)
    prim_re = re.compile(r'^\s*(?:[-*]\s*)?(?:\*\*)?Primary\s+Text(?:\s+\d+)?(?:\s*\([^)]*\))?(?::\s*\*\*|\*\*\s*:|:)\s*(.+)$', re.IGNORECASE)
    intro_re = re.compile(r'^\s*(?:[-*]\s*)?(?:\*\*)?Introductory\s+Text(?:\s+\d+)?(?:\s*\([^)]*\))?(?::\s*\*\*|\*\*\s*:|:)\s*(.+)$', re.IGNORECASE)

    if plat == "google_rsa_pack":
        for line in clean_lines:
            mlh = lhl_re.match(line)
            if mlh:
                val = mlh.group(1).strip().strip("*_`\"'")
                if len(val) > 90:
                    violations.append(f"Google PMax Long Headline exceeds 90 chars ({len(val)} chars): '{val[:60]}...'")
                if "!" in val:
                    violations.append(f"Google PMax Long Headline contains prohibited '!': '{val}'")
                _check_all_caps_hype(val, "Google PMax Long Headline")
                continue
            mh = hl_re.match(line)
            if mh:
                val = mh.group(1).strip().strip("*_`\"'")
                if len(val) > 30:
                    violations.append(f"Google RSA Headline exceeds 30 chars ({len(val)} chars): '{val}'")
                if "!" in val:
                    violations.append(f"Google RSA Headline contains prohibited '!': '{val}'")
                _check_all_caps_hype(val, "Google RSA Headline")
            md = desc_re.match(line)
            if md:
                val = md.group(1).strip().strip("*_`\"'")
                if len(val) > 90:
                    violations.append(f"Google RSA Description exceeds 90 chars ({len(val)} chars): '{val[:60]}...'")
    elif plat == "meta_ad_pack":
        for line in clean_lines:
            mp = prim_re.match(line)
            if mp:
                val = mp.group(1).strip().strip("*_`\"'")
                if len(val) > 500:
                    violations.append(f"Meta Primary Text exceeds 500 chars ({len(val)} chars) — trim for mobile scannability.")
            mh = hl_re.match(line)
            if mh:
                val = mh.group(1).strip().strip("*_`\"'")
                if len(val) > 40:
                    violations.append(f"Meta Headline exceeds 40 chars ({len(val)} chars): '{val}'")
                _check_all_caps_hype(val, "Meta Headline")
            md = desc_re.match(line)
            if md:
                val = md.group(1).strip().strip("*_`\"'")
                if len(val) > 30:
                    violations.append(f"Meta Link Description exceeds 30 chars ({len(val)} chars): '{val}'")
    elif plat == "linkedin_ad_pack":
        for line in clean_lines:
            mh = hl_re.match(line)
            if mh:
                val = mh.group(1).strip().strip("*_`\"'")
                if len(val) > 70:
                    violations.append(f"LinkedIn Headline exceeds 70 chars ({len(val)} chars): '{val}'")
                _check_all_caps_hype(val, "LinkedIn Headline")
            mi = intro_re.match(line)
            if mi:
                val = mi.group(1).strip().strip("*_`\"'")
                if len(val) > 600:
                    violations.append(f"LinkedIn Introductory Text exceeds 600 chars ({len(val)} chars).")
    elif plat == "tiktok_ad_script":
        if not re.search(r'(?:hook|0\s*[-–]\s*3\s*s|0:00)', lower_text):
            violations.append("TikTok/Reels UGC script is missing an explicit 0-3s / Hook section.")

    return {
        "passed": len(violations) == 0,
        "violations": violations
    }


def validate(draft_text, platform=None, ledger_path=None, custom_banned=None, brand_slug=None, base_dir=REPO_ROOT):
    results = {
        "passed": True,
        "content_quality": {"passed": True},
        "health_compliance": {"passed": True},
        "email_deliverability": {"passed": True, "violations": []},
        "ad_policy_compliance": {"passed": True, "violations": []},
        "platform_validation": {},
        "cliche_audit": {},
        "memory_audit": {},
        "claims_audit": {},
        "readability": {}
    }

    # 0A. Content Quality & Minimum Length Floor (short single-line platforms exempt from 20-word floor)
    words = draft_text.strip().split()
    min_words = 2 if (platform and platform.lower() in SHORT_FORM_PLATFORMS) else 20
    if len(words) < min_words:
        results["content_quality"] = {
            "passed": False,
            "error": f"Draft is empty or too short ({len(words)} words). Minimum {min_words} words required."
        }
        results["passed"] = False
    else:
        results["content_quality"] = {"passed": True, "words": len(words)}

    # 0B. Context-Aware Medical / Health Claims Check
    hc = check_health_compliance(draft_text)
    results["health_compliance"] = hc
    if not hc.get("passed", True):
        results["passed"] = False

    # 0B2. Email Deliverability & Spam-Trigger Check (hard fail for email_* / cold_email)
    ed = check_email_deliverability(draft_text, platform)
    results["email_deliverability"] = ed
    if not ed.get("passed", True):
        results["passed"] = False

    # 0B3. Paid Ad Policy & Embedded Character Cap Check (hard fail for AD_PLATFORMS)
    ap = check_ad_policy_compliance(draft_text, platform)
    results["ad_policy_compliance"] = ap
    if not ap.get("passed", True):
        results["passed"] = False

    # 0C. Load brand-scoped memory rules if brand is available
    active_banned = list(custom_banned) if custom_banned else []
    mandatory_includes = []
    resolved_ledger = ledger_path
    actual_brand = brand_slug or get_active_brand(base_dir)
    if actual_brand and actual_brand != "default":
        mem_banned, mem_includes = load_memory_feedback_rules(actual_brand, base_dir=base_dir)
        active_banned.extend(mem_banned)
        mandatory_includes.extend(mem_includes)
        if not resolved_ledger:
            candidate_ledger = os.path.join(base_dir, "brands", actual_brand, "claims_ledger.json")
            if os.path.exists(candidate_ledger):
                resolved_ledger = candidate_ledger

    # 1. Readability
    results["readability"] = calculate_readability(draft_text)

    # 2. Platform Limit Check
    if platform and platform.lower() in PLATFORM_LIMITS:
        rule = PLATFORM_LIMITS[platform.lower()]
        max_chars = rule["max_chars"]
        char_count = len(draft_text)
        passed_chars = char_count <= max_chars

        tweet_violations = []
        if platform.lower() == "x_thread":
            tweets = re.split(r'\n(?=\d+/\d+)', draft_text)
            for idx, tweet in enumerate(tweets):
                clean_tweet = tweet.strip()
                if len(clean_tweet) > 280:
                    tweet_violations.append(f"Tweet {idx+1} has {len(clean_tweet)} chars (limit 280)")
            if tweet_violations:
                passed_chars = False
        elif platform.lower() in ("email_sequence", "cold_sequence"):
            per_max = rule.get("per_email_max", 2500)
            sections = re.split(r'(?m)^##\s+(?:Email|Touch)\s+\d+.*$', draft_text)
            for idx, sec in enumerate(sections[1:], 1):
                clean_sec = sec.strip()
                if len(clean_sec) > per_max:
                    tweet_violations.append(f"Email/Touch {idx} has {len(clean_sec)} chars (per-email limit {per_max})")
            if tweet_violations:
                passed_chars = False

        results["platform_validation"] = {
            "platform": rule["name"],
            "character_count": char_count,
            "max_allowed": max_chars,
            "passed": passed_chars,
            "violations": tweet_violations
        }
        if not passed_chars:
            results["passed"] = False

    # 3. Banned Cliché & Feedback Memory Check
    banned_found = check_banned_words(draft_text, active_banned)
    results["cliche_audit"] = {
        "banned_phrases_detected": banned_found,
        "passed": len(banned_found) == 0
    }
    if banned_found:
        results["passed"] = False

    # 3B. Mandatory Includes from Memory Check
    missing_mandatory = []
    draft_lower = draft_text.lower()
    for req in mandatory_includes:
        if req.lower() not in draft_lower:
            missing_mandatory.append(req)
    results["memory_audit"] = {
        "missing_mandatory_phrases": missing_mandatory,
        "passed": len(missing_mandatory) == 0
    }
    if missing_mandatory:
        results["passed"] = False

    # 4. Claims Audit
    found_metrics = extract_metric_claims(draft_text)
    if resolved_ledger:
        ledger_res = verify_claims_against_ledger(found_metrics, resolved_ledger)
        results["claims_audit"] = ledger_res
        if ledger_res.get("unverified"):
            results["passed"] = False
    else:
        if found_metrics:
            results["claims_audit"] = {
                "extracted_metrics": found_metrics,
                "unverified": found_metrics,
                "status": "FAIL: Quantitative metrics detected but no verified claims ledger was provided."
            }
            results["passed"] = False
        else:
            results["claims_audit"] = {
                "extracted_metrics": [],
                "status": "No metrics detected in draft."
            }

    return results


def main():
    parser = argparse.ArgumentParser(description="Validate marketing copy drafts against platform rules, clichés, and claims.")
    parser.add_argument("--file", help="Path to markdown/text file containing draft")
    parser.add_argument("--text", help="Direct draft text string")
    parser.add_argument("--platform", choices=list(PLATFORM_LIMITS.keys()), help="Target platform constraint")
    parser.add_argument("--brand", help="Target brand slug to load ledger and memory feedback rules")
    parser.add_argument("--ledger", help="Path to claims_ledger.json")
    parser.add_argument("--banned", nargs="*", help="Optional extra banned words")
    parser.add_argument("--json", action="store_true", help="Output results in raw JSON format")
    args = parser.parse_args()

    content = ""
    if args.file:
        if not os.path.exists(args.file):
            print(f"Error: File not found: {args.file}", file=sys.stderr)
            sys.exit(2)
        with open(args.file, "r", encoding="utf-8") as f:
            content = f.read()
    elif args.text:
        content = args.text
    else:
        print("Error: Must provide either --file or --text", file=sys.stderr)
        sys.exit(2)

    res = validate(content, platform=args.platform, ledger_path=args.ledger, custom_banned=args.banned, brand_slug=args.brand)

    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print("=" * 60)
        print(" APEX MARKETING OS — DRAFT VALIDATION REPORT")
        print("=" * 60)
        print(f"Overall Status: {'PASSED [OK]' if res['passed'] else 'FAILED [VIOLATIONS FOUND]'}")
        print("-" * 60)
        cq = res.get("content_quality", {})
        if not cq.get("passed", True):
            print(f"Content Quality Violation: {cq.get('error')}")

        hc = res.get("health_compliance", {})
        if not hc.get("passed", True):
            print(f"Health & Compliance Violation: {hc.get('error')}")

        ed = res.get("email_deliverability", {})
        if not ed.get("passed", True):
            print("Email Deliverability Violations:")
            for v in ed.get("violations", []):
                print(f"  • {v}")

        ap = res.get("ad_policy_compliance", {})
        if not ap.get("passed", True):
            print("Paid Ad Policy Violations:")
            for v in ap.get("violations", []):
                print(f"  • {v}")

        if res.get("platform_validation"):
            pv = res["platform_validation"]
            status = "PASS" if pv["passed"] else "FAIL (Exceeded limit)"
            print(f"Platform: {pv['platform']}")
            print(f"Length:   {pv['character_count']} / {pv['max_allowed']} chars -> {status}")
            if pv.get("violations"):
                for v in pv["violations"]:
                    print(f"  • {v}")

        ca = res.get("cliche_audit", {})
        if ca.get("banned_phrases_detected"):
            print(f"Banned Clichés / Rules Found ({len(ca['banned_phrases_detected'])}): {', '.join(ca['banned_phrases_detected'])}")
        else:
            print("Banned Clichés: None detected [Clean]")

        ma = res.get("memory_audit", {})
        if ma.get("missing_mandatory_phrases"):
            print(f"Missing Mandatory Rules/Phrases: {', '.join(ma['missing_mandatory_phrases'])}")

        cla = res.get("claims_audit", {})
        if cla.get("unverified"):
            print(f"Unverified Claims Flagged: {', '.join(cla['unverified'])} (Not approved in claims ledger!)")
        elif cla.get("verified"):
            print(f"Verified Claims ({len(cla['verified'])}): {', '.join([c['metric'] for c in cla['verified']])}")

        rd = res.get("readability", {})
        print(f"Readability: Grade {rd.get('flesch_kincaid_grade')} (Ease score: {rd.get('flesch_reading_ease')}/100, Words: {rd.get('words')})")
        print("=" * 60)

    sys.exit(0 if res["passed"] else 1)


if __name__ == "__main__":
    main()
