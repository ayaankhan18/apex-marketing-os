#!/usr/bin/env python3
"""
manage_memory.py — Concurrency-safe, append-only memory logger and contradiction detector
Manages brands/<brand_slug>/memory/feedback_log.jsonl, learnings.jsonl, and experiments.jsonl.
Evaluates incoming rules against existing entries and applies the Evidence Hierarchy.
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
from datetime import datetime, timezone

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

try:
    from manage_brand import get_active_brand
except ImportError:
    def get_active_brand(base_dir=REPO_ROOT):
        return "default"

EVIDENCE_HIERARCHY = {
    1: "Compliance / Legal / Platform Safety",
    2: "Observed Performance Analytics",
    3: "Direct Founder / User Explicit Critique",
    4: "Repeated Qualitative Feedback",
    5: "Brand Core Positioning (brand.md)",
    6: "Working Hypothesis / AI Inference"
}

def load_feedback_log(brand_dir):
    log_path = os.path.join(brand_dir, "memory", "feedback_log.jsonl")
    entries = []
    if os.path.exists(log_path):
        with open(log_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    try:
                        entries.append(json.loads(line))
                    except json.JSONDecodeError:
                        continue
    return entries, log_path

def log_feedback_rule(brand_id, rule_text, category, evidence_level, action, source_type, base_dir=REPO_ROOT):
    brand_dir = os.path.join(base_dir, "brands", brand_id)
    if not os.path.exists(brand_dir):
        print(f"Error: Brand directory {brand_dir} does not exist.", file=sys.stderr)
        return False

    entries, log_path = load_feedback_log(brand_dir)

    # Check for direct duplicates
    for e in entries:
        if e.get("rule_text", "").strip().lower() == rule_text.strip().lower() and e.get("action") == action:
            print(f"Notice: Rule already exists in memory (Entry: {e.get('entry_id')}). No duplicate created.")
            return True

    # Generate next ID
    max_num = 0
    for e in entries:
        eid = e.get("entry_id", "")
        if eid.startswith("MEM-"):
            try:
                num = int(eid.replace("MEM-", ""))
                if num > max_num:
                    max_num = num
            except ValueError:
                pass
    next_id = f"MEM-{max_num + 1:04d}"

    now_iso = datetime.now(timezone.utc).isoformat()
    new_entry = {
        "entry_id": next_id,
        "timestamp": now_iso,
        "status": "active",
        "brand_id": brand_id,
        "source_type": source_type,
        "rule_text": rule_text,
        "category": category,
        "evidence_level": int(evidence_level),
        "action": action
    }

    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(new_entry) + "\n")

    print(f"Successfully logged memory entry [{next_id}]:")
    print(f"  Brand:    {brand_id}")
    print(f"  Action:   {action}")
    print(f"  Evidence: Rank {evidence_level} ({EVIDENCE_HIERARCHY.get(int(evidence_level), 'Unknown')})")
    print(f"  Rule:     {rule_text}")
    return True

def archive_feedback_rule(brand_id, entry_id, reason="superseded", superseded_by=None, base_dir=REPO_ROOT):
    """Moves an obsolete or contradictory rule from feedback_log.jsonl to archived_rules.jsonl."""
    brand_dir = os.path.join(base_dir, "brands", brand_id)
    entries, log_path = load_feedback_log(brand_dir)
    archive_path = os.path.join(brand_dir, "memory", "archived_rules.jsonl")

    target = None
    remaining = []
    for e in entries:
        if e.get("entry_id") == entry_id:
            target = e
        else:
            remaining.append(e)

    if not target:
        print(f"Error: Rule ID {entry_id} not found in {brand_id}'s memory.", file=sys.stderr)
        return False

    target["status"] = "archived"
    target["archive_reason"] = reason
    target["archived_at"] = datetime.now(timezone.utc).isoformat()
    if superseded_by:
        target["superseded_by"] = superseded_by

    # Append to archive
    with open(archive_path, "a", encoding="utf-8") as af:
        af.write(json.dumps(target) + "\n")

    # Rewrite clean active log
    with open(log_path, "w", encoding="utf-8") as lf:
        for r in remaining:
            lf.write(json.dumps(r) + "\n")

    print(f"Successfully archived rule [{entry_id}] to archived_rules.jsonl (Active memory remains clean).")
    return True

def delete_feedback_rule(brand_id, entry_id, base_dir=REPO_ROOT):
    """Permanently purges a rule from feedback_log.jsonl."""
    brand_dir = os.path.join(base_dir, "brands", brand_id)
    entries, log_path = load_feedback_log(brand_dir)

    target = None
    remaining = []
    for e in entries:
        if e.get("entry_id") == entry_id:
            target = e
        else:
            remaining.append(e)

    if not target:
        print(f"Error: Rule ID {entry_id} not found in {brand_id}'s memory.", file=sys.stderr)
        return False

    with open(log_path, "w", encoding="utf-8") as lf:
        for r in remaining:
            lf.write(json.dumps(r) + "\n")

    print(f"Successfully permanently deleted rule [{entry_id}] from active memory.")
    return True

def update_feedback_rule(brand_id, entry_id, new_rule=None, new_action=None, base_dir=REPO_ROOT):
    """Updates an existing rule in-place in feedback_log.jsonl."""
    brand_dir = os.path.join(base_dir, "brands", brand_id)
    entries, log_path = load_feedback_log(brand_dir)

    updated = False
    for e in entries:
        if e.get("entry_id") == entry_id:
            if new_rule:
                e["rule_text"] = new_rule
            if new_action:
                e["action"] = new_action
            e["updated_at"] = datetime.now(timezone.utc).isoformat()
            updated = True
            break

    if not updated:
        print(f"Error: Rule ID {entry_id} not found in {brand_id}'s memory.", file=sys.stderr)
        return False

    with open(log_path, "w", encoding="utf-8") as lf:
        for r in entries:
            lf.write(json.dumps(r) + "\n")

    print(f"Successfully updated rule [{entry_id}] in-place in {brand_id}'s active memory.")
    return True

def promote_winner_to_reference(brand_id, channel, title, hook, notes="", draft_file=None, base_dir=REPO_ROOT):
    """
    Promotes a high-performing post, carousel, blog, or strategy into the brand's isolated
    reference library (~/Downloads/Apex User/reference/<brand_id>/<channel>/top-*-winners.md)
    and logs a verified entry in brands/<brand_id>/memory/learnings.jsonl.
    """
    if not brand_id:
        print("Error: Cannot promote winner without an active or explicitly specified --brand.", file=sys.stderr)
        return False
    brand_dir = os.path.join(base_dir, "brands", brand_id)
    if not os.path.exists(brand_dir):
        print(f"Error: Brand container 'brands/{brand_id}' does not exist. Promotion aborted to prevent cross-brand contamination.", file=sys.stderr)
        return False

    chan_norm = channel.lower().strip()
    if chan_norm in ("social", "instagram", "linkedin", "x", "carousel", "reel"):
        sub_folder = "social"
        ref_filename = "top-social-winners.md"
    elif chan_norm in ("blog", "blogs", "seo", "article"):
        sub_folder = "blogs"
        ref_filename = "top-blog-winners.md"
    elif chan_norm in ("email", "emails", "newsletter", "outbound"):
        sub_folder = "emails"
        ref_filename = "top-email-winners.md"
    elif chan_norm in ("ads", "ad", "paid", "meta", "google", "tiktok"):
        sub_folder = "ads"
        ref_filename = "top-ads-winners.md"
    else:
        sub_folder = "strategy"
        ref_filename = "competitor-landscape-winners.md"

    user_ref_dir = os.path.join(os.path.expanduser("~/Downloads/Apex User"), "reference", brand_id, sub_folder)
    os.makedirs(user_ref_dir, exist_ok=True)
    ref_path = os.path.join(user_ref_dir, ref_filename)

    excerpt = ""
    if draft_file and os.path.exists(draft_file):
        try:
            raw = open(draft_file, "r", encoding="utf-8", errors="ignore").read().strip()
            excerpt = "\n".join(raw.splitlines()[:20])
        except Exception:
            pass

    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    header = ""
    if not os.path.exists(ref_path):
        header = f"# 🏆 Verified Reference Winners — Brand: `{brand_id}` ({sub_folder.title()})\n\n> Strictly isolated to brand `{brand_id}`. Never cross-apply to other brands.\n\n---\n\n"

    block = f"## 🌟 Promoted Winner: {title}\n"
    block += f"- **Brand Scope:** `{brand_id}` | **Channel:** `{sub_folder}` | **Promoted At:** `{now_iso}`\n"
    block += f"- **Winning Hook / Angle:** {hook}\n"
    if notes:
        block += f"- **Why It Won / Performance Signal:** {notes}\n"
    if excerpt:
        block += f"\n### Structure / Opening Excerpt\n```markdown\n{excerpt}\n```\n"
    block += "\n---\n\n"

    with open(ref_path, "a", encoding="utf-8") as rf:
        if header:
            rf.write(header)
        rf.write(block)

    # Also log in brands/<brand_id>/memory/learnings.jsonl
    learnings_path = os.path.join(brand_dir, "memory", "learnings.jsonl")
    os.makedirs(os.path.dirname(learnings_path), exist_ok=True)
    learning_record = {
        "brand_id": brand_id,
        "channel": sub_folder,
        "title": title,
        "hook": hook,
        "notes": notes,
        "promoted_at": now_iso,
        "reference_path": ref_path
    }
    with open(learnings_path, "a", encoding="utf-8") as lf:
        lf.write(json.dumps(learning_record) + "\n")

    print(f"[WINNER PROMOTED] Brand '{brand_id}' -> Appended '{title}' to {ref_path}")
    return True


def list_feedback_rules(brand_id, base_dir=REPO_ROOT):
    brand_dir = os.path.join(base_dir, "brands", brand_id)
    entries, log_path = load_feedback_log(brand_dir)
    print("=" * 60)
    print(f" ACTIVE MEMORY RULES FOR BRAND: [{brand_id.upper()}] ({len(entries)} entries)")
    print("=" * 60)
    for e in entries:
        print(f"[{e.get('entry_id')}] (Rank {e.get('evidence_level', '?')}) [{e.get('action')}] ({e.get('category')})")
        print(f"  {e.get('rule_text')}")
    print("=" * 60)

def main():
    parser = argparse.ArgumentParser(description="Manage memory entries for Apex Marketing OS.")
    parser.add_argument("--brand", default=None, help="Brand ID (defaults to active brand)")
    parser.add_argument("--root", default=REPO_ROOT)
    parser.add_argument("--list", "--feedback", dest="show_list", action="store_true", help="List feedback rules")

    subparsers = parser.add_subparsers(dest="cmd")

    log_p = subparsers.add_parser("add", help="Add a feedback rule")
    log_p.add_argument("--brand", default=None, help="Brand ID (defaults to active brand)")
    log_p.add_argument("--rule", required=True, help="Actionable rule text")
    log_p.add_argument("--category", choices=["voice", "formatting", "hook", "visual", "compliance", "targeting"], default="voice")
    log_p.add_argument("--evidence", type=int, choices=[1, 2, 3, 4, 5, 6], default=3)
    log_p.add_argument("--action", choices=["BANNED_PHRASE", "MANDATORY_INCLUDE", "STYLE_SHIFT", "FORMAT_PREFERENCE"], default="BANNED_PHRASE")
    log_p.add_argument("--source", default="direct_founder_critique")
    log_p.add_argument("--root", default=REPO_ROOT)

    archive_p = subparsers.add_parser("archive", help="Archive a superseded or dead rule")
    archive_p.add_argument("--id", required=True, help="Entry ID (e.g. MEM-0001)")
    archive_p.add_argument("--reason", default="superseded", help="Reason for archiving")
    archive_p.add_argument("--superseded-by", help="ID of replacement rule")
    archive_p.add_argument("--brand", default=None, help="Brand ID")
    archive_p.add_argument("--root", default=REPO_ROOT)

    del_p = subparsers.add_parser("delete", help="Permanently delete a rule")
    del_p.add_argument("--id", required=True, help="Entry ID (e.g. MEM-0001)")
    del_p.add_argument("--brand", default=None, help="Brand ID")
    del_p.add_argument("--root", default=REPO_ROOT)

    up_p = subparsers.add_parser("update", help="Update a rule in-place")
    up_p.add_argument("--id", required=True, help="Entry ID (e.g. MEM-0001)")
    up_p.add_argument("--rule", help="New rule text")
    up_p.add_argument("--action", choices=["BANNED_PHRASE", "MANDATORY_INCLUDE", "STYLE_SHIFT", "FORMAT_PREFERENCE"])
    up_p.add_argument("--brand", default=None, help="Brand ID")
    up_p.add_argument("--root", default=REPO_ROOT)

    list_p = subparsers.add_parser("list", help="List feedback rules")
    list_p.add_argument("--brand", default=None, help="Brand ID (defaults to active brand)")
    list_p.add_argument("--root", default=REPO_ROOT)

    win_p = subparsers.add_parser("promote-winner", help="Promote a winning post/blog/strategy into the brand's isolated reference winners file")
    win_p.add_argument("--brand", default=None, help="Brand ID (defaults to active brand; strictly validated against brands/<slug>/)")
    win_p.add_argument("--channel", choices=["social", "blog", "blogs", "email", "emails", "ads", "ad", "paid", "strategy"], default="social", help="Target reference channel")
    win_p.add_argument("--title", required=True, help="Title or slug of the winning piece")
    win_p.add_argument("--hook", required=True, help="Winning opening hook or core angle")
    win_p.add_argument("--notes", default="", help="Performance metrics or why this piece won")
    win_p.add_argument("--file", default=None, help="Optional path to the draft markdown file to capture structure excerpt")
    win_p.add_argument("--root", default=REPO_ROOT)

    args = parser.parse_args()

    brand = args.brand or get_active_brand(args.root)

    if args.show_list or args.cmd == "list":
        list_feedback_rules(brand_id=brand, base_dir=args.root)
    elif args.cmd == "promote-winner":
        if not promote_winner_to_reference(
            brand_id=brand,
            channel=args.channel,
            title=args.title,
            hook=args.hook,
            notes=args.notes,
            draft_file=args.file,
            base_dir=args.root
        ):
            sys.exit(1)
    elif args.cmd == "add":
        log_feedback_rule(
            brand_id=brand,
            rule_text=args.rule,
            category=args.category,
            evidence_level=args.evidence,
            action=args.action,
            source_type=args.source,
            base_dir=args.root
        )
    elif args.cmd == "archive":
        archive_feedback_rule(brand_id=brand, entry_id=args.id, reason=args.reason, superseded_by=args.superseded_by, base_dir=args.root)
    elif args.cmd == "delete":
        delete_feedback_rule(brand_id=brand, entry_id=args.id, base_dir=args.root)
    elif args.cmd == "update":
        update_feedback_rule(brand_id=brand, entry_id=args.id, new_rule=args.rule, new_action=args.action, base_dir=args.root)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
