#!/usr/bin/env python3
"""
scripts/manage_benchmarks.py - Sovereign Creator Benchmark Review Queue Manager

Enforces the Creator Benchmark Review Gate (Rule 14).
Candidate benchmarks and training exemplars MUST be staged in .agents/review-queue/
and explicitly approved by the creator before entering the permanent skills/*/benchmarks/ suite.

Usage:
    python scripts/manage_benchmarks.py list
    python scripts/manage_benchmarks.py stage --domain <domain> --file <path> --purpose "<purpose>"
    python scripts/manage_benchmarks.py approve --id <REV-XXXX>
    python scripts/manage_benchmarks.py reject --id <REV-XXXX>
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
import shutil
import argparse
from datetime import datetime, timezone

DOMAINS = ["strategy", "social", "blog", "prompts", "research"]

def get_base_dir():
    return os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def get_review_index_path(base_dir):
    return os.path.join(base_dir, ".agents", "review-queue", "INDEX.md")

def parse_review_index(base_dir):
    index_path = get_review_index_path(base_dir)
    if not os.path.exists(index_path):
        return []
    
    with open(index_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
        
    candidates = []
    for line in lines:
        line_clean = line.strip()
        if not line_clean.startswith("|"):
            continue
        parts = [p.strip() for p in line_clean.split("|")[1:-1]]
        if len(parts) >= 6:
            c_id, f_name, dom, dt, status, purp = parts[0], parts[1], parts[2], parts[3], parts[4], parts[5]
            if c_id.startswith("REV-"):
                candidates.append({
                    "id": c_id,
                    "filename": f_name.strip("`"),
                    "domain": dom.strip("`"),
                    "date": dt,
                    "status": status.strip("`"),
                    "purpose": purp
                })
    return candidates

def write_review_index(base_dir, candidates):
    index_path = get_review_index_path(base_dir)
    os.makedirs(os.path.dirname(index_path), exist_ok=True)
    
    content = [
        "# 🔍 Creator Staging & Benchmark Review Queue",
        "",
        "> **Creator Production Gate.** Staging area for candidate benchmarks, exemplar teardowns, and training files.",
        "> Files staged here are **NOT** active in the skill engine until explicitly reviewed and approved by the creator.",
        "",
        "| Staging ID | File Name | Domain | Date Staged | Status | Proposed Purpose & Commercial Takeaway |",
        "|---|---|---|---|---|---|"
    ]
    
    if not candidates:
        content.append("| *(Queue Clean)* | *(No files currently under review)* | — | — | `Clean` | New candidate benchmarks are placed here for your audit. |")
    else:
        for c in candidates:
            content.append(f"| `{c['id']}` | `{c['filename']}` | `{c['domain']}` | {c['date']} | `{c['status']}` | {c['purpose']} |")
            
    content.extend([
        "",
        "---",
        "",
        "### Creator Review Actions",
        "- **View Pending Files:** Tell the AI: *\"show me which files are under review\"*, or run `python scripts/manage_benchmarks.py list`.",
        "- **Approve File:** Tell the AI: *\"approve [Staging ID / File Name]\"* $\\rightarrow$ Promotes file to permanent `skills/<domain>/benchmarks/`.",
        "- **Reject File:** Tell the AI: *\"reject [Staging ID / File Name]\"* $\\rightarrow$ Permanently deletes the file from staging."
    ])
    
    with open(index_path, "w", encoding="utf-8") as f:
        f.write("\n".join(content) + "\n")

def list_candidates(base_dir):
    candidates = parse_review_index(base_dir)
    print("\n" + "=" * 70)
    print("🔍 APEX CREATOR BENCHMARK REVIEW QUEUE")
    print("=" * 70)
    if not candidates:
        print("  [Queue Clean] No candidate benchmark files currently under review.")
        print("=" * 70 + "\n")
        return
        
    print(f"  Pending Files Under Review: {len(candidates)}\n")
    for c in candidates:
        print(f"  ID:       {c['id']}")
        print(f"  File:     {c['filename']}")
        print(f"  Domain:   {c['domain']}")
        print(f"  Date:     {c['date']}")
        print(f"  Status:   {c['status']}")
        print(f"  Purpose:  {c['purpose']}")
        print("  " + "-" * 60)
    print("=" * 70 + "\n")

def stage_candidate(base_dir, domain, file_path, purpose):
    if domain not in DOMAINS:
        print(f"❌ Error: Invalid domain '{domain}'. Must be one of: {', '.join(DOMAINS)}")
        sys.exit(1)
        
    if not os.path.exists(file_path):
        print(f"❌ Error: Candidate file not found: {file_path}")
        sys.exit(1)
        
    filename = os.path.basename(file_path)
    staging_dir = os.path.join(base_dir, ".agents", "review-queue", "benchmarks", domain)
    os.makedirs(staging_dir, exist_ok=True)
    target_path = os.path.join(staging_dir, filename)
    shutil.copy2(file_path, target_path)
    
    candidates = parse_review_index(base_dir)
    existing_nums = []
    for c in candidates:
        m = re.match(r"REV-(\d+)", c["id"])
        if m:
            existing_nums.append(int(m.group(1)))
    next_num = max(existing_nums, default=0) + 1
    new_id = f"REV-{next_num:04d}"
    
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    candidates.append({
        "id": new_id,
        "filename": filename,
        "domain": domain,
        "date": today,
        "status": "Under Review",
        "purpose": purpose or "Candidate training benchmark"
    })
    
    write_review_index(base_dir, candidates)
    print(f"✅ Staged candidate benchmark successfully:")
    print(f"   Staging ID:   {new_id}")
    print(f"   Destination:  .agents/review-queue/benchmarks/{domain}/{filename}")
    print(f"   Status:       Under Review (Awaiting Creator Approval)")

def approve_candidate(base_dir, rev_id=None, filename=None):
    candidates = parse_review_index(base_dir)
    target = None
    target_idx = -1
    
    for idx, c in enumerate(candidates):
        if rev_id and c["id"].lower() == rev_id.lower():
            target = c
            target_idx = idx
            break
        if filename and c["filename"].lower() == filename.lower():
            target = c
            target_idx = idx
            break
            
    if not target:
        print(f"❌ Error: Candidate '{rev_id or filename}' not found in review queue.")
        sys.exit(1)
        
    domain = target["domain"]
    fn = target["filename"]
    staged_file = os.path.join(base_dir, ".agents", "review-queue", "benchmarks", domain, fn)
    
    if not os.path.exists(staged_file):
        print(f"❌ Error: Staged file not found on disk: {staged_file}")
        sys.exit(1)
        
    perm_dir = os.path.join(base_dir, "skills", f"apex-{domain}", "benchmarks")
    os.makedirs(perm_dir, exist_ok=True)
    perm_dest = os.path.join(perm_dir, fn)
    
    shutil.move(staged_file, perm_dest)
    
    # Update target benchmark index
    target_index_file = os.path.join(perm_dir, "INDEX.md")
    if os.path.exists(target_index_file):
        with open(target_index_file, "r", encoding="utf-8") as f:
            idx_content = f.read()
        row = f"| `{fn}` | Approved | Production Benchmark | High | Active | {target['purpose']} |\n"
        if "| `(Pending)`" in idx_content:
            idx_content = idx_content.replace(
                "| `(Pending)` | Pending | Case study under creator review | — | Pending | Benchmark under staging review. |\n",
                row
            )
        else:
            idx_content += row
        with open(target_index_file, "w", encoding="utf-8") as f:
            f.write(idx_content)
            
    # Remove from review queue
    candidates.pop(target_idx)
    write_review_index(base_dir, candidates)
    
    print(f"🎉 Approved candidate benchmark:")
    print(f"   Promoted To: skills/apex-{domain}/benchmarks/{fn}")
    print(f"   Indexed In:  skills/apex-{domain}/benchmarks/INDEX.md")
    print(f"   Removed from review queue.")

def reject_candidate(base_dir, rev_id=None, filename=None):
    candidates = parse_review_index(base_dir)
    target = None
    target_idx = -1
    
    for idx, c in enumerate(candidates):
        if rev_id and c["id"].lower() == rev_id.lower():
            target = c
            target_idx = idx
            break
        if filename and c["filename"].lower() == filename.lower():
            target = c
            target_idx = idx
            break
            
    if not target:
        print(f"❌ Error: Candidate '{rev_id or filename}' not found in review queue.")
        sys.exit(1)
        
    domain = target["domain"]
    fn = target["filename"]
    staged_file = os.path.join(base_dir, ".agents", "review-queue", "benchmarks", domain, fn)
    
    if os.path.exists(staged_file):
        os.remove(staged_file)
        
    candidates.pop(target_idx)
    write_review_index(base_dir, candidates)
    
    print(f"🗑️  Rejected and permanently deleted candidate benchmark:")
    print(f"   Candidate: {fn} ({target['id']})")
    print(f"   Removed from review queue.")

def main():
    parser = argparse.ArgumentParser(description="Apex Sovereign Benchmark Review Queue Manager")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # list
    subparsers.add_parser("list", help="List all benchmark candidates currently under review")
    
    # stage
    stage_parser = subparsers.add_parser("stage", help="Stage a candidate benchmark into the review queue")
    stage_parser.add_argument("--domain", required=True, choices=DOMAINS, help="Domain: strategy, social, blog, prompts, research")
    stage_parser.add_argument("--file", required=True, help="Path to the candidate benchmark file")
    stage_parser.add_argument("--purpose", required=True, help="Purpose and strategic value of this benchmark")
    
    # approve
    app_parser = subparsers.add_parser("approve", help="Approve candidate benchmark into permanent skills suite")
    app_parser.add_argument("--id", help="Staging ID (e.g. REV-0001)")
    app_parser.add_argument("--file", help="Filename of the staged candidate")
    
    # reject
    rej_parser = subparsers.add_parser("reject", help="Reject and delete candidate benchmark")
    rej_parser.add_argument("--id", help="Staging ID (e.g. REV-0001)")
    rej_parser.add_argument("--file", help="Filename of the staged candidate")
    
    args = parser.parse_args()
    base_dir = get_base_dir()
    
    if args.command == "list":
        list_candidates(base_dir)
    elif args.command == "stage":
        stage_candidate(base_dir, args.domain, args.file, args.purpose)
    elif args.command == "approve":
        if not args.id and not args.file:
            print("❌ Error: Must provide --id or --file to approve.")
            sys.exit(1)
        approve_candidate(base_dir, rev_id=args.id, filename=args.file)
    elif args.command == "reject":
        if not args.id and not args.file:
            print("❌ Error: Must provide --id or --file to reject.")
            sys.exit(1)
        reject_candidate(base_dir, rev_id=args.id, filename=args.file)

if __name__ == "__main__":
    main()
