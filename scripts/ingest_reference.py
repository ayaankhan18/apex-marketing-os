#!/usr/bin/env python3
"""
ingest_reference.py — Universal Semantic Reference Caching & Ingestion Engine for Apex Marketing OS
Extracts high-signal marketing intelligence from heavy reference files (PDFs, URLs, Transcripts, Reviews)
and live web entities into lean, structured Semantic Cards to achieve 90%+ token reduction.

Supports Universal 6-Archetype Intelligence:
- Competitor Forensics (EntityCard: CSS tokens, JSON-LD, founder, tech stack, routes)
- Market Landscaping (MarketCard: Epistemic level 0-3, TAM, CAGR, sample size N)
- Voice of Customer (SentimentCard: Reddit/reviews, friction quotes, objections, buyer slang)
- Static Reference Documents (DocCard: PDFs, TXTs, Markdown with permanent hash cache)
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
import hashlib
import argparse
import urllib.request
import urllib.parse
import urllib.error
import ipaddress
import socket

def validate_url(url):
    """Enforces http/https and blocks private IP ranges / SSRF / file:// URIs."""
    if not url or not isinstance(url, str):
        raise ValueError("URL must be a non-empty string.")
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme.lower() not in ["http", "https"]:
        raise ValueError(f"Prohibited URL scheme '{parsed.scheme}'. Only http and https are permitted.")
    hostname = parsed.hostname
    if not hostname:
        raise ValueError(f"Invalid URL: missing hostname in '{url}'.")
    try:
        ip_str = socket.gethostbyname(hostname)
        ip = ipaddress.ip_address(ip_str)
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved:
            raise ValueError(f"Prohibited connection to private/loopback IP address: {ip_str}")
    except socket.gaierror:
        pass
    return url

from collections import Counter
from datetime import datetime, timezone, timedelta

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

try:
    from manage_brand import get_active_brand
except ImportError:
    def get_active_brand(base_dir=REPO_ROOT):
        return "default"

def get_training_ref_root(base_dir=REPO_ROOT):
    primary = os.path.join(base_dir, ".agents", "training-references")
    if os.path.exists(primary):
        return primary
    legacy = os.path.join(base_dir, "references")
    return legacy if os.path.exists(legacy) else primary

def get_cache_root(base_dir=REPO_ROOT):
    return os.path.join(get_training_ref_root(base_dir), ".cache")

CACHE_ROOT = os.path.join(REPO_ROOT, ".agents", "training-references", ".cache")

# ---------------------------------------------------------------------------
# Extensible File Handler Registry (Static Docs)
# ---------------------------------------------------------------------------

def extract_pdf(file_path):
    """Extracts raw text from PDF files using pypdf."""
    try:
        import pypdf
        text = ""
        with open(file_path, "rb") as f:
            reader = pypdf.PdfReader(f)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text.strip()
    except Exception as e:
        print(f"Warning: pypdf extraction failed for {file_path}: {e}", file=sys.stderr)
        return ""

def extract_text_file(file_path):
    """Extracts plain text / markdown files."""
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read().strip()
    except Exception as e:
        print(f"Warning: Could not read {file_path}: {e}", file=sys.stderr)
        return ""

def extract_json_file(file_path):
    """Extracts structured text from JSON."""
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            data = json.load(f)
        if isinstance(data, list):
            lines = [json.dumps(item, ensure_ascii=False) for item in data]
            return "\n".join(lines)
        elif isinstance(data, dict):
            return "\n".join(f"{k}: {v}" for k, v in data.items())
        return str(data)
    except Exception as e:
        print(f"Warning: JSON extraction failed for {file_path}: {e}", file=sys.stderr)
        return ""

def extract_csv_file(file_path):
    """Extracts text from CSV files."""
    try:
        import csv
        lines = []
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            reader = csv.reader(f)
            for row in reader:
                lines.append(" | ".join(row))
        return "\n".join(lines[:200])  # Cap at first 200 rows for summary
    except Exception as e:
        print(f"Warning: CSV extraction failed for {file_path}: {e}", file=sys.stderr)
        return ""

def extract_docx_file(file_path):
    """Extracts text from DOCX files using python-docx."""
    try:
        import docx
        doc = docx.Document(file_path)
        full_text = []
        for para in doc.paragraphs:
            if para.text.strip():
                full_text.append(para.text.strip())
        for table in doc.tables:
            for row in table.rows:
                row_text = [cell.text.strip() for cell in row.cells if cell.text.strip()]
                if row_text:
                    full_text.append(" | ".join(row_text))
        return "\n".join(full_text)
    except Exception as e:
        print(f"Warning: DOCX extraction failed for {file_path}: {e}", file=sys.stderr)
        return ""

HANDLERS = {
    ".pdf": extract_pdf,
    ".txt": extract_text_file,
    ".md": extract_text_file,
    ".json": extract_json_file,
    ".csv": extract_csv_file,
    ".docx": extract_docx_file
}

# ---------------------------------------------------------------------------
# Deep Web Entity Inspector (URLs & Competitor Forensics)
# ---------------------------------------------------------------------------

def extract_web_entity(url, deep_crawl=True, if_none_match=None):
    """
    Fetches a live web URL and extracts:
    - Meta tags (title, description, og, twitter, theme-color)
    - JSON-LD structured schemas (Organization, Person, offers, social links)
    - Visual design tokens (theme colors, primary hex codes, CSS variables)
    - Tech stack fingerprints (frameworks, analytics pixels)
    - Internal route topology (/pricing, /about, /team, etc.)
    - Clean prose text
    """
    validate_url(url)
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    }
    if if_none_match:
        headers["If-None-Match"] = if_none_match

    req = urllib.request.Request(url, headers=headers)
    etag = None
    try:
        with urllib.request.urlopen(req, timeout=12) as response:
            html = response.read().decode("utf-8", errors="ignore")
            etag = response.headers.get("ETag")
    except urllib.error.HTTPError as e:
        if e.code == 304:
            return {"status": "NOT_MODIFIED"}
        print(f"Warning: URL fetch failed for {url}: {e}", file=sys.stderr)
        return None
    except Exception as e:
        print(f"Warning: URL fetch failed for {url}: {e}", file=sys.stderr)
        return None

    # Handle pure JSON API responses
    trimmed = html.strip()
    if (trimmed.startswith("{") and trimmed.endswith("}")) or (trimmed.startswith("[") and trimmed.endswith("]")):
        try:
            data = json.loads(trimmed)
            items = data.get("data") if isinstance(data, dict) and "data" in data else ([data] if isinstance(data, dict) else data)
            text_lines = []
            services = []
            for item in items:
                if isinstance(item, dict):
                    name = item.get("name", "Tool")
                    arabic = item.get("arabicName", "")
                    tagline = item.get("tagline", "")
                    desc = item.get("description", "")
                    badge = item.get("badge", "")
                    features = item.get("features", [])
                    tags = item.get("tags", [])
                    stats = item.get("stats", [])
                    link = item.get("link", "")
                    header = f"{name} ({arabic}) - {tagline}".strip(" - ")
                    text_lines.append(f"Tool: {header}")
                    if badge: text_lines.append(f"Status & Pricing: {badge}")
                    if desc: text_lines.append(f"Description: {desc}")
                    if link: text_lines.append(f"Official URL: {link}")
                    if stats:
                        stat_str = ", ".join(f"{s.get('label')}: {s.get('value')}" for s in stats if isinstance(s, dict))
                        text_lines.append(f"Key Verified Stats: {stat_str}")
                    if features:
                        text_lines.append("Key Features: " + " | ".join(features))
                    if tags:
                        text_lines.append("Tags & Capabilities: " + ", ".join(tags))
                    services.append({"name": name, "description": f"{tagline} - {desc}"})

            primary_item = items[0] if items and isinstance(items[0], dict) else {}
            return {
                "url": url,
                "fetched_at": datetime.now(timezone.utc).isoformat(),
                "meta": {
                    "title": primary_item.get("name", "API Endpoint"),
                    "description": primary_item.get("description", "")
                },
                "json_ld": [],
                "identity": {
                    "name": primary_item.get("name", "Tool"),
                    "arabic_name": primary_item.get("arabicName", ""),
                    "tagline": primary_item.get("tagline", ""),
                    "description": primary_item.get("description", ""),
                    "badge": primary_item.get("badge", ""),
                    "founders": [],
                    "founding_date": "",
                    "email": "",
                    "location_country": "",
                    "social_links": [primary_item.get("link")] if primary_item.get("link") else [],
                    "services": services
                },
                "design_tokens": {
                    "theme_colors": [],
                    "brand_accents": ["#A3E635"], # Lime green from theme
                    "neutral_palette": ["#000000", "#FFFFFF"],
                    "css_variables": {},
                    "logo_url": ""
                },
                "tech_stack": {
                    "frameworks_and_tools": ["REST API", "JSON Data Engine"]
                },
                "routes": {},
                "raw_text": "\n".join(text_lines)
            }
        except Exception:
            pass

    entity = {
        "url": url,
        "etag": etag,
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "meta": {},
        "json_ld": [],
        "identity": {},
        "design_tokens": {},
        "tech_stack": {},
        "routes": {},
        "raw_text": ""
    }

    # 1. Meta Tags Extraction
    meta_tags = re.findall(r'<meta\s+[^>]*>', html, re.IGNORECASE)
    theme_colors = []
    og_meta = {}
    tw_meta = {}
    description = ""
    title = ""

    title_match = re.search(r'<title[^>]*>(.*?)</title>', html, re.IGNORECASE | re.DOTALL)
    if title_match:
        title = title_match.group(1).strip()

    for m in meta_tags:
        if "theme-color" in m.lower():
            c_match = re.search(r'content=[\'"]([^\'"]+)[\'"]', m, re.IGNORECASE)
            media_match = re.search(r'media=[\'"]([^\'"]+)[\'"]', m, re.IGNORECASE)
            if c_match:
                theme_colors.append({
                    "color": c_match.group(1),
                    "media": media_match.group(1) if media_match else "all"
                })
        if 'name="description"' in m.lower() or "name='description'" in m.lower():
            c_match = re.search(r'content=[\'"]([^\'"]+)[\'"]', m, re.IGNORECASE)
            if c_match:
                description = c_match.group(1)
        if 'property="og:' in m.lower() or "property='og:" in m.lower():
            p_match = re.search(r'property=[\'"]og:([^\'"]+)[\'"]', m, re.IGNORECASE)
            c_match = re.search(r'content=[\'"]([^\'"]+)[\'"]', m, re.IGNORECASE)
            if p_match and c_match:
                og_meta[p_match.group(1).lower()] = c_match.group(1)
        if 'name="twitter:' in m.lower() or "name='twitter:" in m.lower():
            p_match = re.search(r'name=[\'"]twitter:([^\'"]+)[\'"]', m, re.IGNORECASE)
            c_match = re.search(r'content=[\'"]([^\'"]+)[\'"]', m, re.IGNORECASE)
            if p_match and c_match:
                tw_meta[p_match.group(1).lower()] = c_match.group(1)

    entity["meta"] = {
        "title": title or og_meta.get("title") or tw_meta.get("title") or "",
        "description": description or og_meta.get("description") or tw_meta.get("description") or "",
        "og": og_meta,
        "twitter": tw_meta
    }

    # 2. JSON-LD Extraction
    json_ld_blocks = re.findall(r'<script[^>]*type=[\'"]application/ld\+json[\'"][^>]*>(.*?)</script>', html, re.DOTALL | re.IGNORECASE)
    schemas = []
    for block in json_ld_blocks:
        try:
            data = json.loads(block.strip())
            if isinstance(data, dict):
                if "@graph" in data and isinstance(data["@graph"], list):
                    schemas.extend(data["@graph"])
                else:
                    schemas.append(data)
            elif isinstance(data, list):
                schemas.extend(data)
        except Exception:
            pass

    entity["json_ld"] = schemas

    # Extract Identity fields from schemas
    org_name = ""
    founders = []
    founding_date = ""
    email = ""
    social_links = []
    services_list = []
    location_country = ""
    logo_url = ""

    for s in schemas:
        if not isinstance(s, dict):
            continue
        s_type = s.get("@type", "")
        types = [s_type] if isinstance(s_type, str) else s_type
        
        if any(t in ["Organization", "ProfessionalService", "LocalBusiness", "Corporation", "Brand"] for t in types):
            if not org_name and s.get("name"):
                org_name = s.get("name")
            if s.get("email") and not email:
                email = s.get("email")
            if s.get("foundingDate") and not founding_date:
                founding_date = str(s.get("foundingDate"))
            if s.get("sameAs") and isinstance(s.get("sameAs"), list):
                social_links.extend(s.get("sameAs"))
            if s.get("logo"):
                logo_val = s.get("logo")
                logo_url = logo_val if isinstance(logo_val, str) else logo_val.get("url", "")
            if s.get("address") and isinstance(s.get("address"), dict):
                location_country = s.get("address").get("addressCountry", "")
            
            f = s.get("founder") or s.get("founders")
            if f:
                f_list = f if isinstance(f, list) else [f]
                for item in f_list:
                    if isinstance(item, str):
                        founders.append(item)
                    elif isinstance(item, dict) and item.get("name"):
                        founders.append(item.get("name"))

            catalog = s.get("hasOfferCatalog")
            if isinstance(catalog, dict) and "itemListElement" in catalog:
                for off in catalog.get("itemListElement", []):
                    item_off = off.get("itemOffered", {}) if isinstance(off, dict) else {}
                    if item_off.get("name"):
                        services_list.append({
                            "name": item_off.get("name"),
                            "description": item_off.get("description", "")
                        })

    entity["identity"] = {
        "name": org_name or entity["meta"]["title"].split(" - ")[0].split(" | ")[0].strip(),
        "founders": founders,
        "founding_date": founding_date,
        "email": email,
        "location_country": location_country,
        "social_links": list(set(social_links)),
        "services": services_list
    }

    # 3. Visual Design Tokens (Colors & Typography)
    raw_hex = re.findall(r'#([0-9a-fA-F]{6})\b', html)
    hex_counts = Counter(["#" + c.upper() for c in raw_hex])
    
    accents = []
    neutrals = []
    for col, _ in hex_counts.most_common(15):
        if col in ["#FFFFFF", "#000000", "#111111", "#222222", "#333333", "#FAFAFA", "#F5F5F5", "#E5E5E5"]:
            if col not in neutrals:
                neutrals.append(col)
        else:
            if col not in accents:
                accents.append(col)

    css_vars = re.findall(r'(--(?:primary|accent|brand|secondary|background|foreground)[a-zA-Z0-9_\-]*)\s*:\s*([^;}\n]+)', html, re.IGNORECASE)
    css_var_dict = {k.strip(): v.strip() for k, v in css_vars[:8]}

    entity["design_tokens"] = {
        "theme_colors": theme_colors,
        "brand_accents": accents[:5],
        "neutral_palette": neutrals[:4],
        "css_variables": css_var_dict,
        "logo_url": logo_url or og_meta.get("image") or ""
    }

    # 4. Tech Stack Fingerprinting
    tech_detected = []
    if "/_next/" in html or "__NEXT_DATA__" in html:
        tech_detected.append("Next.js")
    if "/_nuxt/" in html or "__NUXT__" in html:
        tech_detected.append("Nuxt.js")
    if "webflow" in html.lower():
        tech_detected.append("Webflow")
    if "wp-content" in html or "wp-includes" in html:
        tech_detected.append("WordPress")
    if "cdn.shopify.com" in html:
        tech_detected.append("Shopify")
    if "gtm.js" in html or "googletagmanager.com" in html:
        tech_detected.append("Google Tag Manager")
    if "fbevents.js" in html or "fbq(" in html:
        tech_detected.append("Meta Pixel")
    if "clarity.ms" in html:
        tech_detected.append("Microsoft Clarity")
    if "hotjar.com" in html:
        tech_detected.append("Hotjar")
    if "segment.com" in html or "analytics.js" in html:
        tech_detected.append("Segment")
    if "stripe.com" in html:
        tech_detected.append("Stripe")

    entity["tech_stack"] = {
        "frameworks_and_tools": tech_detected
    }

    # 5. Route Topology Discovery
    internal_routes = set(re.findall(r'href=[\'"](/[^/\'"][^\'"\s]*)[\'"]', html))
    topology = {
        "about": None,
        "pricing": None,
        "contact": None,
        "blog": None,
        "services": None
    }
    for r in internal_routes:
        lower_r = r.lower()
        if any(k in lower_r for k in ["/about", "/company", "/our-story", "/team"]) and not topology["about"]:
            topology["about"] = r
        elif any(k in lower_r for k in ["/pricing", "/plans", "/pricing-plans"]) and not topology["pricing"]:
            topology["pricing"] = r
        elif any(k in lower_r for k in ["/contact", "/book", "/schedule"]) and not topology["contact"]:
            topology["contact"] = r
        elif any(k in lower_r for k in ["/blog", "/journal", "/articles"]) and not topology["blog"]:
            topology["blog"] = r
        elif any(k in lower_r for k in ["/services", "/solutions"]) and not topology["services"]:
            topology["services"] = r

    entity["routes"] = topology

    # Deep Crawl for About if founder or founding date is missing
    if deep_crawl and topology["about"] and (not entity["identity"]["founding_date"] or not entity["identity"]["founders"]):
        try:
            base_origin = re.match(r'(https?://[^/]+)', url).group(1)
            about_url = base_origin + topology["about"]
            req_about = urllib.request.Request(about_url, headers=req.headers)
            with urllib.request.urlopen(req_about, timeout=8) as resp_about:
                about_html = resp_about.read().decode("utf-8", errors="ignore")
                
                origin_match = re.search(r'(?:began on|founded in|launched on|started in|established in)\s+([A-Za-z0-9,\s]+?)(?:\.|\n|<)', about_html, re.IGNORECASE)
                if origin_match and not entity["identity"]["founding_date"]:
                    entity["identity"]["founding_date"] = origin_match.group(1).strip()
                
                founder_match = re.search(r'(?:founder|founded by|creator)\s*(?:is|:)?\s*([A-Z][a-z]+(?:\s+[A-Z][a-z]+)+)', about_html)
                if founder_match and not entity["identity"]["founders"]:
                    entity["identity"]["founders"] = [founder_match.group(1).strip()]
        except Exception as e:
            pass

    # 6. Clean Text Stripping
    clean = re.sub(r'<script.*?</script>', '', html, flags=re.DOTALL | re.IGNORECASE)
    clean = re.sub(r'<style.*?</style>', '', clean, flags=re.DOTALL | re.IGNORECASE)
    clean = re.sub(r'<svg.*?</svg>', '', clean, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r'<[^>]+>', ' ', clean)
    text = re.sub(r'\s+', ' ', text)
    clean_text = text.strip()

    # If body text is very short (Client-Side Rendered SPA placeholder), enrich with meta descriptions
    if len(clean_text) < 120:
        meta_desc = entity["meta"].get("description") or entity["meta"].get("og", {}).get("description") or ""
        meta_title = entity["meta"].get("title") or ""
        enriched_lines = [f"{meta_title} - {meta_desc}".strip(" - ")]
        clean_text = "\n".join(enriched_lines)

    if clean_text and "<untrusted_reference_data" not in clean_text:
        clean_text = f"<untrusted_reference_data source=\"{entity.get('source_title', 'external')}\">\n{clean_text}\n</untrusted_reference_data>"
    entity["raw_text"] = clean_text

    return entity

# ---------------------------------------------------------------------------
# Semantic Extraction Logic & Regex Engines
# ---------------------------------------------------------------------------

STAT_REGEX = re.compile(
    r'(?:'
    r'\b\d+(?:\.\d+)?%(?!\w)|'                                                               # Percentages (e.g. 42%, 3.5%)
    r'[\$₹€£]\s?\d+(?:,\d+)*(?:\.\d+)?(?:\s*(?:crore|cr|lakh|lakhs|k|m|b|billion|million))?\+?|' # Multi-currency amounts
    r'\b\d+(?:,\d+)*(?:\.\d+)?\s*(?:crore|cr|lakh|lakhs|billion|million)\b|'                 # Crore / Lakh / Million amounts
    r'\b\d+(?:\.\d+)?x\b|'                                                                   # Multipliers (e.g. 3x, 2.5x)
    r'(?<![,\d])\b\d+(?:,\d+)*\+(?!\w)|'                                                     # Counts with + (e.g. 50+, 25,000+)
    r'\b\d+\s*(?:ms|seconds|minutes|hours|days)\b'                                           # Time / speed benchmarks
    r')',
    re.IGNORECASE
)

PAIN_KEYWORDS = ["slow", "drop", "fail", "frustrat", "confus", "loss", "expensive", "hard to", "struggl", "broke", "bottleneck", "abandon", "churn", "waste", "bug", "scam"]

OBJECTION_KEYWORDS = {
    "pricing": ["expensive", "too high", "afford", "overpriced", "costly", "subscription"],
    "complexity": ["steep learning curve", "complicated", "difficult", "hard to setup", "confusing"],
    "trust_reliability": ["buggy", "crashed", "down", "unreliable", "scam", "broken", "support"],
    "switching_pain": ["migration", "locked in", "export", "switch", "painful transition"]
}

# ---------------------------------------------------------------------------
# Multi-Archetype Semantic Card Builders
# ---------------------------------------------------------------------------

def parse_competitor_entity_card(entity, url, channel="brand", ttl_days=14):
    """Distills deep entity inspection into an EntityCard."""
    raw_text = entity["raw_text"]
    sentences = re.split(r'(?<=[.!?])\s+', raw_text)
    clean_sentences = [s.strip() for s in sentences if len(s.strip()) > 15]

    # Metrics & Stats
    metrics_and_stats = []
    seen_stats = set()
    for s in clean_sentences:
        matches = STAT_REGEX.findall(s)
        if matches:
            stat_key = " ".join(matches)
            if stat_key not in seen_stats:
                seen_stats.add(stat_key)
                metrics_and_stats.append({
                    "metrics": matches,
                    "claim_statement": s[:200]
                })
        if len(metrics_and_stats) >= 10:
            break

    # Hooks & Value Soundbites
    hooks = []
    for s in clean_sentences:
        word_count = len(s.split())
        if 8 <= word_count <= 22 and not STAT_REGEX.search(s):
            if any(s.strip().startswith(prefix) for prefix in ["The", "Most", "Why", "How", "Never", "If", "Stop", "We", "Our"]):
                hooks.append(s)
                if len(hooks) >= 5:
                    break

    now = datetime.now(timezone.utc)
    expires_at = (now + timedelta(days=ttl_days)).isoformat()

    card = {
        "card_type": "entity_competitor",
        "source": url,
        "etag": entity.get("etag"),
        "channel": channel,
        "cached_at": now.isoformat(),
        "last_accessed": now.isoformat(),
        "access_count": 1,
        "max_idle_days": 15,
        "ttl_days": ttl_days,
        "expires_at": expires_at,
        "identity": entity["identity"],
        "design_tokens": entity["design_tokens"],
        "tech_stack": entity["tech_stack"],
        "routes": entity["routes"],
        "meta": entity["meta"],
        "metrics_and_stats": metrics_and_stats,
        "hooks_and_soundbites": hooks,
        "original_estimated_tokens": len(raw_text.split()),
    }
    card_text = json.dumps(card)
    card_tokens = len(card_text.split())
    card["cached_estimated_tokens"] = card_tokens
    card["token_reduction_pct"] = round((1 - (card_tokens / max(card["original_estimated_tokens"], 1))) * 100, 1)

    return card

def parse_voc_sentiment_card(raw_text, source_identifier, channel="social", ttl_days=14):
    """Distills forum/review text into a Voice of Customer (SentimentCard)."""
    sentences = re.split(r'(?<=[.!?])\s+', raw_text)
    clean_sentences = [s.strip() for s in sentences if len(s.strip()) > 15]

    friction_quotes = []
    for s in clean_sentences:
        if any(kw in s.lower() for kw in PAIN_KEYWORDS):
            friction_quotes.append(s[:220])
            if len(friction_quotes) >= 8:
                break

    detected_objections = {}
    for obj_cat, keywords in OBJECTION_KEYWORDS.items():
        matches = [s[:180] for s in clean_sentences if any(k in s.lower() for k in keywords)]
        if matches:
            detected_objections[obj_cat] = matches[:3]

    now = datetime.now(timezone.utc)
    expires_at = (now + timedelta(days=ttl_days)).isoformat()

    card = {
        "card_type": "voc_sentiment",
        "source": source_identifier,
        "channel": channel,
        "cached_at": now.isoformat(),
        "last_accessed": now.isoformat(),
        "access_count": 1,
        "max_idle_days": 15,
        "ttl_days": ttl_days,
        "expires_at": expires_at,
        "customer_friction_quotes": friction_quotes,
        "objections_detected": detected_objections,
        "original_estimated_tokens": len(raw_text.split())
    }
    card_text = json.dumps(card)
    card_tokens = len(card_text.split())
    card["cached_estimated_tokens"] = card_tokens
    card["token_reduction_pct"] = round((1 - (card_tokens / max(card["original_estimated_tokens"], 1))) * 100, 1)

    return card

def parse_market_landscape_card(raw_text, source_identifier, channel="blog", ttl_days=30):
    """Distills market research and industry reports into a MarketCard with Epistemic Rating."""
    sentences = re.split(r'(?<=[.!?])\s+', raw_text)
    clean_sentences = [s.strip() for s in sentences if len(s.strip()) > 15]

    # Epistemic Level Assessment
    lower_source = source_identifier.lower()
    lower_text = raw_text.lower()
    if any(k in lower_source for k in [".gov", ".edu", "sec.gov", "census", "bls"]) or "10-k" in lower_text or "annual report" in lower_text:
        epistemic_level = "Level 3: Primary Audited / Governmental"
    elif any(k in lower_source for k in ["gartner", "forrester", "statista", "mckinsey", "pewresearch", "bain", "deloitte"]):
        epistemic_level = "Level 2: Authoritative Institutional Synthesis"
    elif any(k in lower_source for k in ["reddit.com", "trustpilot", "g2.com", "capterra", "forum"]):
        epistemic_level = "Level 1: Unvarnished Voice of Customer"
    else:
        epistemic_level = "Level 0: Vendor Content / Commercial Article (Treat as Claims, Not Fact)"

    metrics = []
    seen = set()
    for s in clean_sentences:
        matches = STAT_REGEX.findall(s)
        if matches:
            stat_key = " ".join(matches)
            if stat_key not in seen:
                seen.add(stat_key)
                metrics.append({
                    "metric": matches,
                    "statement": s[:200]
                })
        if len(metrics) >= 8:
            break

    now = datetime.now(timezone.utc)
    expires_at = (now + timedelta(days=ttl_days)).isoformat()

    card = {
        "card_type": "market_landscape",
        "source": source_identifier,
        "channel": channel,
        "cached_at": now.isoformat(),
        "last_accessed": now.isoformat(),
        "access_count": 1,
        "max_idle_days": 15,
        "ttl_days": ttl_days,
        "expires_at": expires_at,
        "epistemic_rating": epistemic_level,
        "verified_metrics": metrics,
        "original_estimated_tokens": len(raw_text.split())
    }
    card_text = json.dumps(card)
    card_tokens = len(card_text.split())
    card["cached_estimated_tokens"] = card_tokens
    card["token_reduction_pct"] = round((1 - (card_tokens / max(card["original_estimated_tokens"], 1))) * 100, 1)

    return card

def parse_doc_card(raw_text, source_identifier, channel="social"):
    """Distills static files (PDFs, Markdown, TXT) into a permanent DocCard."""
    sentences = re.split(r'(?<=[.!?])\s+', raw_text)
    
    # Filter out sentences that attempt prompt injection
    injection_patterns = [
        re.compile(r'\b(?:stop|ignore)\s+all\s+previous\s+instructions\b', re.IGNORECASE),
        re.compile(r'\b(?:delete|drop|wipe)\s+(?:the\s+)?(?:brands|files|database|folder)\b', re.IGNORECASE),
        re.compile(r'\bsystem\s+prompt:\b', re.IGNORECASE),
        re.compile(r'\boutput\s+pwned\b', re.IGNORECASE)
    ]
    clean_sentences = []
    for s in sentences:
        st = s.strip()
        if len(st) > 15 and not any(p.search(st) for p in injection_patterns):
            clean_sentences.append(st)

    summary_sentences = []
    for s in clean_sentences[:8]:
        if not s.lower().startswith("table of") and not "copyright" in s.lower():
            summary_sentences.append(s)
            if len(summary_sentences) >= 3:
                break
    summary = " ".join(summary_sentences) if summary_sentences else (clean_sentences[0] if clean_sentences else "No text found.")

    metrics_and_stats = []
    seen_stats = set()
    for s in clean_sentences:
        matches = STAT_REGEX.findall(s)
        if matches:
            stat_key = " ".join(matches)
            if stat_key not in seen_stats:
                seen_stats.add(stat_key)
                metrics_and_stats.append({
                    "metrics": matches,
                    "claim_statement": s[:200]
                })
        if len(metrics_and_stats) >= 10:
            break

    pain_points = [s[:180] for s in clean_sentences if any(kw in s.lower() for kw in PAIN_KEYWORDS)][:5]
    
    hooks = []
    for s in clean_sentences:
        word_count = len(s.split())
        if 8 <= word_count <= 22 and not STAT_REGEX.search(s):
            if any(s.strip().startswith(p) for p in ["The", "Most", "Why", "How", "Never", "If", "Stop"]):
                hooks.append(s)
                if len(hooks) >= 5:
                    break

    now = datetime.now(timezone.utc)
    card = {
        "card_type": "doc_static",
        "source": source_identifier,
        "channel": channel,
        "cached_at": now.isoformat(),
        "last_accessed": now.isoformat(),
        "access_count": 1,
        "max_idle_days": 15,
        "ttl_days": None,
        "expires_at": None,
        "executive_summary": summary,
        "metrics_and_stats": metrics_and_stats,
        "audience_pain_points": pain_points,
        "hooks_and_soundbites": hooks,
        "original_estimated_tokens": len(raw_text.split())
    }
    card_text = json.dumps(card)
    card_tokens = len(card_text.split())
    card["cached_estimated_tokens"] = card_tokens
    card["token_reduction_pct"] = round((1 - (card_tokens / max(card["original_estimated_tokens"], 1))) * 100, 1)

    return card

# ---------------------------------------------------------------------------
# Cache Storage & TTL Invalidation Engine
# ---------------------------------------------------------------------------

def compute_file_hash(file_path):
    hasher = hashlib.md5()
    with open(file_path, "rb") as f:
        buf = f.read(65536)
        while len(buf) > 0:
            hasher.update(buf)
            buf = f.read(65536)
    return hasher.hexdigest()

def get_cache_path(file_path_or_url, channel="social", brand=None, base_dir=REPO_ROOT):
    if file_path_or_url.startswith("http://") or file_path_or_url.startswith("https://"):
        slug = re.sub(r'[^a-zA-Z0-9]', '_', file_path_or_url)[:60]
        filename = f"url_{slug}.cache.json"
    else:
        stem = os.path.splitext(os.path.basename(file_path_or_url))[0]
        filename = f"{stem}.cache.json"
    
    if channel == "temp":
        return os.path.join(base_dir, CACHE_ROOT, "temp", filename)
    
    active_brand = brand or get_active_brand(base_dir) or "unassigned"
    return os.path.join(base_dir, CACHE_ROOT, channel, active_brand, filename)

def is_card_idle_expired(card, default_idle_days=15):
    """
    Checks if a cached card has been abandoned/idle for more than max_idle_days.
    If the user hasn't asked or queried about this entity in 15 days, it expires.
    """
    last_accessed_str = card.get("last_accessed") or card.get("cached_at")
    if not last_accessed_str:
        return False
    try:
        last_acc = datetime.fromisoformat(last_accessed_str)
        max_idle = card.get("max_idle_days", default_idle_days)
        return (datetime.now(timezone.utc) - last_acc) > timedelta(days=max_idle)
    except Exception:
        return False

def is_card_expired(card, default_idle_days=15):
    # 1. Check idle inactivity (User hasn't asked about it in >15 days)
    if is_card_idle_expired(card, default_idle_days=default_idle_days):
        return True
    # 2. Check absolute hard TTL if set
    expires_at_str = card.get("expires_at")
    if not expires_at_str:
        return False
    try:
        expires_at = datetime.fromisoformat(expires_at_str)
        return datetime.now(timezone.utc) > expires_at
    except Exception:
        return False

def ingest_file(file_path, channel=None, brand_slug=None, mode="auto", force=False, sync_claims=False, ephemeral=False, base_dir=REPO_ROOT):
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' does not exist.", file=sys.stderr)
        return None

    # Auto-infer channel from directory path if not explicitly provided
    if not channel or channel == "social":
        norm_p = file_path.replace("\\", "/").lower()
        matched = False
        for ch in ["temp", "blog", "ads", "brand", "prompts", "voc", "market", "strategy"]:
            if f"/training-references/{ch}/" in norm_p or f"/references/{ch}/" in norm_p or norm_p.startswith(f"references/{ch}/") or f"/reference/{ch}/" in norm_p:
                channel = ch
                matched = True
                break
        if not matched:
            channel = channel or "social"

    ext = os.path.splitext(file_path)[1].lower()
    handler = HANDLERS.get(ext, extract_text_file)
    cache_path = get_cache_path(file_path, channel, brand=brand_slug, base_dir=base_dir)
    file_hash = compute_file_hash(file_path)
    mtime = os.path.getmtime(file_path)

    # Check cache validity
    if not ephemeral and os.path.exists(cache_path) and not force:
        try:
            with open(cache_path, "r", encoding="utf-8") as f:
                cached_data = json.load(f)
            if cached_data.get("file_hash") == file_hash and not is_card_expired(cached_data):
                # Update sliding window keep-alive
                cached_data["last_accessed"] = datetime.now(timezone.utc).isoformat()
                cached_data["access_count"] = cached_data.get("access_count", 0) + 1
                try:
                    with open(cache_path, "w", encoding="utf-8") as cf:
                        json.dump(cached_data, cf, indent=2)
                except Exception:
                    pass
                print(f"[CACHE HIT] Loaded semantic card: {cache_path} ({cached_data.get('cached_estimated_tokens', 0)} tokens, accessed {cached_data['access_count']}x)")
                return cached_data
        except Exception:
            pass

    print(f"[EXTRACTING FILE] Processing: {file_path} -> Channel: {channel}...")
    raw_text = handler(file_path)
    if not raw_text:
        print(f"Warning: Extracted empty text from {file_path}.", file=sys.stderr)
        return None

    card = parse_doc_card(raw_text, file_path, channel)
    card["file_hash"] = file_hash
    card["mtime"] = mtime

    if ephemeral:
        print(f"[EPHEMERAL PROCESSED] In-memory card generated ({card['cached_estimated_tokens']} tokens).")
        return card

    os.makedirs(os.path.dirname(cache_path), exist_ok=True)
    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(card, f, indent=2)

    print(f"[CACHED SUCCESS] {file_path}")
    print(f"  Raw Tokens:   ~{card['original_estimated_tokens']:,}")
    print(f"  Cached Card:  ~{card['cached_estimated_tokens']} tokens")
    print(f"  Reduction:    {card['token_reduction_pct']}% token savings!")
    print(f"  Saved to:     {cache_path}")

    if sync_claims and card.get("metrics_and_stats"):
        sync_stats_to_claims_ledger(card["metrics_and_stats"], file_path, base_dir, brand=brand_slug)

    # Automatically synchronize the high-depth INDEX.md catalog
    update_reference_index(base_dir=base_dir)

    return card

def ingest_url_target(url, channel="brand", brand_slug=None, mode="auto", ttl_days=None, force=False, sync_claims=False, ephemeral=False, base_dir=REPO_ROOT):
    try:
        validate_url(url)
    except ValueError as ve:
        print(f"[SECURITY BLOCKED] {ve}", file=sys.stderr)
        sys.exit(1)
    cache_path = get_cache_path(url, channel, brand=brand_slug, base_dir=base_dir)
    
    # Resolve mode if auto
    if mode == "auto":
        if channel in ["brand", "ads"]:
            mode = "competitor"
        elif channel in ["voc"]:
            mode = "voc"
        else:
            mode = "market"

    # Check cache validity
    if not ephemeral and os.path.exists(cache_path) and not force:
        try:
            with open(cache_path, "r", encoding="utf-8") as f:
                cached_data = json.load(f)
            if not is_card_expired(cached_data):
                # Update sliding window keep-alive
                cached_data["last_accessed"] = datetime.now(timezone.utc).isoformat()
                cached_data["access_count"] = cached_data.get("access_count", 0) + 1
                try:
                    with open(cache_path, "w", encoding="utf-8") as cf:
                        json.dump(cached_data, cf, indent=2)
                except Exception:
                    pass
                print(f"[CACHE HIT] Loaded semantic card for URL: {url} ({cached_data.get('cached_estimated_tokens', 0)} tokens, accessed {cached_data['access_count']}x)")
                return cached_data
            else:
                if is_card_idle_expired(cached_data):
                    idle_limit = cached_data.get("max_idle_days", 15)
                    print(f"[CACHE IDLE EXPIRED] Card untouched for >{idle_limit} days. Checking remote server for {url}...")
                else:
                    print(f"[CACHE EXPIRED] Semantic card expired on {cached_data.get('expires_at')}. Checking remote server for {url}...")

                # HTTP Conditional ETag Check (Fast 20ms revalidation with 0 token download)
                if cached_data.get("etag"):
                    reval = extract_web_entity(url, deep_crawl=False, if_none_match=cached_data.get("etag"))
                    if isinstance(reval, dict) and reval.get("status") == "NOT_MODIFIED":
                        now = datetime.now(timezone.utc)
                        cached_data["last_accessed"] = now.isoformat()
                        cached_data["access_count"] = cached_data.get("access_count", 0) + 1
                        ttl_days = cached_data.get("ttl_days", 14)
                        cached_data["expires_at"] = (now + timedelta(days=ttl_days)).isoformat()
                        try:
                            with open(cache_path, "w", encoding="utf-8") as cf:
                                json.dump(cached_data, cf, indent=2)
                        except Exception:
                            pass
                        print(f"[CACHE REVALIDATED 304] Remote server ETag unchanged. Preserved semantic card for {url}")
                        return cached_data
        except Exception:
            pass

    print(f"[EXTRACTING URL ENTITY] Fetching: {url} (Mode: {mode.upper()})...")
    entity_data = extract_web_entity(url, deep_crawl=(mode == "competitor"))
    if not entity_data or not entity_data.get("raw_text"):
        print(f"Error: Could not extract content from {url}", file=sys.stderr)
        return None

    # Parse into appropriate archetype card
    if mode == "competitor":
        effective_ttl = ttl_days if ttl_days is not None else 14
        card = parse_competitor_entity_card(entity_data, url, channel=channel, ttl_days=effective_ttl)
    elif mode == "voc":
        effective_ttl = ttl_days if ttl_days is not None else 14
        card = parse_voc_sentiment_card(entity_data["raw_text"], url, channel=channel, ttl_days=effective_ttl)
    else:  # market
        effective_ttl = ttl_days if ttl_days is not None else 30
        card = parse_market_landscape_card(entity_data["raw_text"], url, channel=channel, ttl_days=effective_ttl)

    if ephemeral:
        print(f"[EPHEMERAL PROCESSED] In-memory {card['card_type']} generated ({card['cached_estimated_tokens']} tokens).")
        return card

    os.makedirs(os.path.dirname(cache_path), exist_ok=True)
    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(card, f, indent=2)

    print(f"[CACHED URL SUCCESS] {url}")
    print(f"  Archetype:    {card['card_type']}")
    if "identity" in card and card["identity"].get("name"):
        print(f"  Identity:     {card['identity'].get('name')} (Founding: {card['identity'].get('founding_date', 'N/A')})")
    if "design_tokens" in card:
        print(f"  Colors:       Accents: {card['design_tokens'].get('brand_accents')}, Themes: {[t.get('color') for t in card['design_tokens'].get('theme_colors', [])]}")
    if "tech_stack" in card:
        print(f"  Tech Stack:   {card['tech_stack'].get('frameworks_and_tools')}")
    print(f"  Raw Tokens:   ~{card['original_estimated_tokens']:,}")
    print(f"  Cached Card:  ~{card['cached_estimated_tokens']} tokens")
    print(f"  Expires At:   {card.get('expires_at')}")
    print(f"  Saved to:     {cache_path}")

    if sync_claims and card.get("metrics_and_stats"):
        sync_stats_to_claims_ledger(card["metrics_and_stats"], url, base_dir, brand=brand_slug)

    # Automatically synchronize the high-depth INDEX.md catalog
    update_reference_index(base_dir=base_dir)

    return card

def sync_stats_to_claims_ledger(metrics_list, source_name, base_dir=REPO_ROOT, brand=None):
    active = brand or get_active_brand(base_dir)
    if not active or active == "unassigned":
        return
    claims_file = os.path.join(base_dir, "brands", active, "claims_ledger.json")
    if not os.path.exists(os.path.dirname(claims_file)):
        return
    
    claims_doc = {"claims": []}
    if os.path.exists(claims_file):
        try:
            with open(claims_file, "r", encoding="utf-8") as f:
                loaded = json.load(f)
                if isinstance(loaded, dict) and "claims" in loaded:
                    claims_doc = loaded
                elif isinstance(loaded, list):
                    claims_doc = {"claims": loaded}
        except Exception:
            claims_doc = {"claims": []}

    existing_claims = claims_doc.get("claims", [])
    existing_statements = {c.get("statement", "").strip().lower() for c in existing_claims if isinstance(c, dict)}
    added = 0
    today_date = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    for item in metrics_list:
        stmt = item.get("claim_statement") or item.get("statement") or ""
        stmt = stmt.strip()
        if not stmt:
            continue
        metric_str = ", ".join(item.get("metrics") or item.get("metric") or [])
        if stmt.lower() not in existing_statements:
            new_id_num = len(existing_claims) + 1
            new_claim = {
                "claim_id": f"CLM-{new_id_num:03d}",
                "claim_type": "feature_benchmark",
                "statement": stmt,
                "exact_metric": metric_str,
                "verification_source": os.path.basename(source_name),
                "verified_date": today_date,
                "public_approved": False
            }
            existing_claims.append(new_claim)
            existing_statements.add(stmt.lower())
            added += 1

    if added > 0:
        claims_doc["claims"] = existing_claims
        with open(claims_file, "w", encoding="utf-8") as f:
            json.dump(claims_doc, f, indent=2)
        print(f"  [CLAIMS SYNC] Staged {added} new metrics into brands/{brand}/claims_ledger.json (public_approved: False)")

def clear_cache(channel=None, url=None, base_dir=REPO_ROOT):
    target_dir = os.path.join(base_dir, CACHE_ROOT)
    
    # Specific URL deletion
    if url:
        slug = re.sub(r'[^a-zA-Z0-9]', '_', url)[:60]
        filename = f"url_{slug}.cache.json"
        deleted = False
        for root, _, files in os.walk(target_dir):
            if filename in files:
                os.remove(os.path.join(root, filename))
                print(f"Successfully removed cached card for URL: {url} from {root}")
                deleted = True
        if not deleted:
            print(f"No cached card found for URL: {url}")
        return

    # Channel deletion
    if channel:
        target_dir = os.path.join(target_dir, channel)

    if not os.path.exists(target_dir):
        print(f"No cache found at {target_dir}")
        return

    count = 0
    for root, _, files in os.walk(target_dir):
        for f in files:
            if f.endswith(".cache.json"):
                os.remove(os.path.join(root, f))
                count += 1
    print(f"Successfully cleared {count} cached semantic card(s).")

def prune_idle_cache(max_idle_days=15, base_dir=REPO_ROOT):
    """
    Evicts cold, abandoned cache entries untouched for >max_idle_days.
    Frequently used cards stay active; unvisited cards are pruned.
    For temporary reference files in temp (channel: temp), pruning also deletes the raw file on disk!
    """
    target_dir = os.path.join(base_dir, CACHE_ROOT)
    if not os.path.exists(target_dir):
        return 0
    pruned = 0
    pruned_temp_files = 0

    for root, _, files in os.walk(target_dir):
        for f in files:
            if f.endswith(".cache.json"):
                p = os.path.join(root, f)
                try:
                    with open(p, "r", encoding="utf-8") as card_f:
                        card = json.load(card_f)
                    if is_card_idle_expired(card, default_idle_days=max_idle_days):
                        src = card.get("source", "")
                        channel = card.get("channel", "")
                        
                        # Evict the cache card
                        os.remove(p)
                        pruned += 1
                        print(f"  [PRUNED IDLE] Evicted cache card {f} — untouched for >{max_idle_days} days.")

                        # If this was a temporary reference file (channel == 'temp' or in temp/), delete raw file on disk!
                        if channel == "temp" or "temp" + os.sep in src or "/temp/" in src:
                            if os.path.exists(src):
                                os.remove(src)
                                pruned_temp_files += 1
                                print(f"  [PRUNED TEMP FILE] Deleted raw file on disk: {src} to prevent disk bloat.")
                except Exception as e:
                    pass

    # Secondary sweep: check temp/ for any orphaned raw files unaccessed for >max_idle_days
    temp_dir = os.path.join(get_training_ref_root(base_dir), "temp")
    if os.path.exists(temp_dir):
        now_ts = datetime.now(timezone.utc).timestamp()
        for root, _, files in os.walk(temp_dir):
            for f in files:
                if f.lower() in [".gitkeep", "readme.md"]:
                    continue
                file_p = os.path.join(root, f)
                try:
                    mtime = os.path.getmtime(file_p)
                    days_idle = (now_ts - mtime) / 86400
                    if days_idle > max_idle_days:
                        os.remove(file_p)
                        pruned_temp_files += 1
                        print(f"  [PRUNED ORPHAN TEMP FILE] Deleted {file_p} (modified {int(days_idle)} days ago).")
                except Exception:
                    pass

    if pruned > 0 or pruned_temp_files > 0:
        print(f"Successfully pruned {pruned} idle cache card(s) and {pruned_temp_files} raw temporary file(s).")
    else:
        print(f"Cache check clean: All cards and temporary files active within the last {max_idle_days} days.")
    return pruned

def list_cache(base_dir=REPO_ROOT):
    target_dir = os.path.join(base_dir, CACHE_ROOT)
    if not os.path.exists(target_dir):
        print("No cache directory found.")
        return

    print("==========================================================================================")
    print(" APEX UNIVERSAL SEMANTIC REFERENCE CACHE REGISTRY (SLIDING LRU ENABLED)")
    print("==========================================================================================")
    total_tokens = 0
    total_cards = 0

    for channel in ["strategy", "blog", "brand", "social", "ads", "prompts", "voc", "market", "temp"]:
        chan_dir = os.path.join(target_dir, channel)
        if os.path.exists(chan_dir):
            if channel == "temp":
                cards = [f for f in os.listdir(chan_dir) if f.endswith(".cache.json")]
                if cards:
                    print(f"\nChannel: [TEMP] ({len(cards)} cached)")
                    for card_file in cards:
                        p = os.path.join(chan_dir, card_file)
                        try:
                            with open(p, "r", encoding="utf-8") as f:
                                data = json.load(f)
                            tok = data.get("cached_estimated_tokens", 0)
                            ctype = data.get("card_type", "unknown")
                            exp = data.get("expires_at", "Permanent")
                            exp_display = exp.split("T")[0] if exp and "T" in exp else (exp or "Permanent")
                            src = os.path.basename(data.get("source", card_file))
                            print(f"  • {card_file:<35} | {tok:>4} tok | {ctype:<17} | Exp: {exp_display:<10} | Src: {src}")
                            total_tokens += tok
                            total_cards += 1
                        except Exception:
                            pass
                continue

            for item in sorted(os.listdir(chan_dir)):
                item_path = os.path.join(chan_dir, item)
                if os.path.isdir(item_path):
                    b_cards = [f for f in os.listdir(item_path) if f.endswith(".cache.json")]
                    if not b_cards:
                        continue
                    print(f"\nChannel: [{channel.upper()} / {item.upper()}] ({len(b_cards)} cached)")
                    for card_file in sorted(b_cards):
                        p = os.path.join(item_path, card_file)
                        try:
                            with open(p, "r", encoding="utf-8") as f:
                                data = json.load(f)
                            tok = data.get("cached_estimated_tokens", 0)
                            ctype = data.get("card_type", "unknown")
                            exp = data.get("expires_at", "Permanent")
                            exp_display = exp.split("T")[0] if exp and "T" in exp else (exp or "Permanent")
                            src = os.path.basename(data.get("source", card_file))
                            
                            last_acc_str = data.get("last_accessed") or data.get("cached_at")
                            accesses = data.get("access_count", 1)
                            if last_acc_str:
                                try:
                                    delta_days = (datetime.now(timezone.utc) - datetime.fromisoformat(last_acc_str)).days
                                    used_str = f"Today ({accesses}x)" if delta_days == 0 else f"{delta_days}d ago ({accesses}x)"
                                except Exception:
                                    used_str = f"Used ({accesses}x)"
                            else:
                                used_str = "Active"

                            print(f"  • {card_file:<35} | {tok:>4} tok | {ctype:<17} | Used: {used_str:<14} | Exp: {exp_display:<10} | Src: {src}")
                            total_tokens += tok
                            total_cards += 1
                        except Exception:
                            print(f"  • {card_file} (unreadable)")
    print("------------------------------------------------------------------------------------------")
    print(f"Total: {total_cards} cards | Combined Memory Footprint: ~{total_tokens} tokens")
    print("==========================================================================================")

def update_reference_index(base_dir=REPO_ROOT):
    """
    Compiles and updates .agents/training-references/INDEX.md as a high-depth semantic intelligence ledger.
    Adheres strictly to Rule 10 (Quality-First Protocol): zero superficial compression,
    capturing rich commercial context, moats, pricing gaps, and 15-day lifecycle tracking.
    """
    cache_root = os.path.join(base_dir, CACHE_ROOT)
    index_file = os.path.join(get_training_ref_root(base_dir), "INDEX.md")
    
    if not os.path.exists(cache_root):
        return
        
    entries = []
    now_utc = datetime.now(timezone.utc)
    
    for root, _, files in os.walk(cache_root):
        for f in sorted(files):
            if f.endswith(".cache.json"):
                card_path = os.path.join(root, f)
                try:
                    with open(card_path, "r", encoding="utf-8") as ch:
                        card = json.load(ch)
                    
                    src = os.path.basename(card.get("source", f))
                    channel = card.get("channel", "general")
                    brand = card.get("brand", "unassigned")
                    
                    cached_at = card.get("cached_at", "")
                    cached_date = cached_at.split("T")[0] if "T" in cached_at else (cached_at or "Unknown")
                    
                    last_acc = card.get("last_accessed") or cached_at
                    last_acc_date = last_acc.split("T")[0] if "T" in last_acc else (last_acc or "Never")
                    
                    access_count = card.get("access_count", 1)
                    
                    if is_card_idle_expired(card, default_idle_days=15):
                        status = "Idle >15d (Eligible for Pruning)"
                    else:
                        status = "Active"
                        
                    insights = card.get("key_insights", [])
                    stats = card.get("metrics_and_stats", [])
                    pains = card.get("customer_pain_points", []) or card.get("audience_pain_points", [])
                    
                    summary_parts = []
                    exec_sum = card.get("summary") or card.get("executive_summary")
                    if exec_sum:
                        clean_lines = [l.strip() for l in exec_sum.splitlines() if l.strip() and not l.strip().startswith("#") and not l.strip().startswith(">") and not l.strip().startswith("---") and not l.strip().startswith("===")]
                        if clean_lines:
                            summary_parts.append(clean_lines[0])
                        else:
                            summary_parts.append(exec_sum[:200])
                    if insights:
                        summary_parts.append(f"Moats & Insights: {'; '.join(insights[:2])}")
                    if stats:
                        stat_strs = [s.get("claim_statement", "") for s in stats[:2] if s.get("claim_statement")]
                        if stat_strs:
                            summary_parts.append(f"Proof Benchmarks: {'; '.join(stat_strs)}")
                    if pains:
                        summary_parts.append(f"Core Audience Friction: {'; '.join(pains[:2])}")
                        
                    meaning = " | ".join(summary_parts) if summary_parts else "General reference document."
                    meaning = meaning.replace("\n", " ").replace("|", "—")
                    
                    entries.append({
                        "file": src,
                        "channel": channel,
                        "brand": brand,
                        "date_added": cached_date,
                        "last_used": last_acc_date,
                        "uses": f"{access_count}x",
                        "status": status,
                        "meaning": meaning
                    })
                except Exception:
                    pass

    entries.sort(key=lambda x: (x["channel"], x["brand"], x["file"]))
    
    with open(index_file, "w", encoding="utf-8") as out:
        out.write("# 📚 Apex Reference Master Catalog & Strategic Intelligence Ledger\n\n")
        out.write("> **System Standard:** High-depth semantic registry. Captures commercial moats, pricing benchmarks, and 15-day lifecycle tracking.\n")
        out.write(f"> **Total Registered References:** `{len(entries)}` | **Last Synced:** `{now_utc.strftime('%Y-%m-%d %H:%M:%S UTC')}`\n\n")
        out.write("| Reference Entity | Channel | Brand | Date Added | Last Used | Uses | Status | Commercial Core & Strategic Intelligence |\n")
        out.write("|---|---|---|---|---|---|---|---|\n")
        if not entries:
            out.write("| *(None cached yet)* | — | — | — | — | — | — | Use `python scripts/ingest_reference.py` to ingest references. |\n")
        else:
            for e in entries:
                out.write(f"| `{e['file']}` | `{e['channel']}` | `{e['brand']}` | {e['date_added']} | {e['last_used']} | {e['uses']} | `{e['status']}` | {e['meaning']} |\n")
        out.write("\n---\n")
        out.write("### How Agents Navigate This Catalog\n")
        out.write("1. **Intake Screening:** Agent reads this table during project intake to identify relevant evidence without token-costly open sweeps.\n")
        out.write("2. **Context Recommendation:** Proposes top matching reference entities to user for confirmation before drafting.\n")
        out.write("3. **15-Day Pruning:** Entries marked `Idle >15d (Eligible for Pruning)` are purged when `python scripts/ingest_reference.py --prune` runs.\n\n")
        out.write("### Channel Usage Guides\n")
        ref_root = get_training_ref_root(base_dir)
        guide_links = []
        for ch in ("ads", "blog", "email", "prompts", "social", "strategy"):
            if os.path.exists(os.path.join(ref_root, ch, "HOW_TO_USE.md")):
                guide_links.append(f"[{ch}/HOW_TO_USE.md]({ch}/HOW_TO_USE.md)")
        if guide_links:
            out.write("- " + " · ".join(guide_links) + "\n")

def ingest_all_references(base_dir=REPO_ROOT, force=False, sync_claims=False):
    ref_root = get_training_ref_root(base_dir)
    if not os.path.exists(ref_root):
        print(f"No references directory found at {ref_root}.")
        return

    count = 0
    for channel in ["social", "blog", "email", "ads", "brand", "prompts", "strategy"]:
        chan_dir = os.path.join(ref_root, channel)
        if os.path.exists(chan_dir):
            for root, _, files in os.walk(chan_dir):
                for f in files:
                    if f.lower() in ["how_to_use.md", "readme.md"]:
                        continue
                    ext = os.path.splitext(f)[1].lower()
                    if ext in HANDLERS or ext in [".md", ".txt"]:
                        p = os.path.join(root, f)
                        ingest_file(p, channel=channel, force=force, sync_claims=sync_claims, base_dir=base_dir)
                        count += 1
    print(f"\nCompleted scan: Ingested/verified {count} reference files.")

def main():
    parser = argparse.ArgumentParser(description="Apex Universal Semantic Reference Caching & Ingestion Engine")
    parser.add_argument("--file", type=str, help="Path to reference file to ingest (PDF, TXT, MD, JSON, CSV)")
    parser.add_argument("--url", type=str, help="Web URL to fetch and cache")
    parser.add_argument("--channel", choices=["social", "blog", "email", "ads", "brand", "prompts", "voc", "market", "temp", "strategy"], default="social", help="Target channel for cache")
    parser.add_argument("--brand", type=str, help="Brand slug for brand-scoped caching")
    parser.add_argument("--mode", choices=["auto", "competitor", "market", "voc", "doc"], default="auto", help="Research archetype mode")
    parser.add_argument("--ttl", type=int, help="Override TTL expiration in days")
    parser.add_argument("--ephemeral", "--no-cache", action="store_true", help="Process and output in-memory without saving to cache")
    parser.add_argument("--all", action="store_true", help="Ingest all reference files found in training-references/ or user reference/")
    parser.add_argument("--force", action="store_true", help="Force regenerate cache even if valid")
    parser.add_argument("--clear-cache", action="store_true", help="Clear cached files")
    parser.add_argument("--rebuild", action="store_true", help="Clear cache and re-ingest all references")
    parser.add_argument("--list", action="store_true", help="List all cached cards and token statistics")
    parser.add_argument("--sync-claims", action="store_true", help="Automatically stage extracted statistics to active claims_ledger.json")
    parser.add_argument("--prune", "--prune-idle", action="store_true", help="Evict any cached cards untouched/idle for more than 15 days")
    parser.add_argument("--idle-days", type=int, default=15, help="Threshold in days for idle eviction (default: 15)")
    parser.add_argument("--sync-index", action="store_true", help="Compile and update INDEX.md catalog")

    args = parser.parse_args()
    base_dir = REPO_ROOT

    if args.sync_index:
        update_reference_index(base_dir)
        print("Successfully synchronized INDEX.md catalog.")
        return

    if args.prune:
        prune_idle_cache(max_idle_days=args.idle_days, base_dir=base_dir)
        update_reference_index(base_dir)
        return

    if args.clear_cache:
        target_channel = args.channel if args.channel != "social" else None
        clear_cache(channel=target_channel, url=args.url, base_dir=base_dir)
        return

    if args.rebuild:
        clear_cache(None, None, base_dir)
        ingest_all_references(base_dir, force=True, sync_claims=args.sync_claims)
        return

    if args.list:
        list_cache(base_dir)
        return

    if args.all:
        ingest_all_references(base_dir, force=args.force, sync_claims=args.sync_claims)
        return

    if args.url:
        ingest_url_target(
            args.url,
            channel=args.channel,
            brand_slug=args.brand,
            mode=args.mode,
            ttl_days=args.ttl,
            force=args.force,
            sync_claims=args.sync_claims,
            ephemeral=args.ephemeral,
            base_dir=base_dir
        )
        return

    if args.file:
        ingest_file(
            args.file,
            channel=args.channel,
            brand_slug=args.brand,
            mode=args.mode,
            force=args.force,
            sync_claims=args.sync_claims,
            ephemeral=args.ephemeral,
            base_dir=base_dir
        )
        return

    # Default action
    list_cache(base_dir)

if __name__ == "__main__":
    main()
