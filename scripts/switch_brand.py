#!/usr/bin/env python3
"""
switch_brand.py — Friendly CLI Shortcut for Switching Active Brand in Apex Marketing OS
Redirects seamlessly to manage_brand.py --switch
"""

import sys
# Windows console UTF-8 safety
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

import subprocess
import os

def main():
    if len(sys.argv) < 2:
        print("Usage: python scripts/switch_brand.py <brand_slug> [--list]")
        print("Example: python scripts/switch_brand.py acme-brand")
        sys.exit(1)

    target = sys.argv[1]
    extra_flags = [arg for arg in sys.argv[2:] if arg.startswith("--")]
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    manage_script = os.path.join(base_dir, "scripts", "manage_brand.py")

    if target in ["--list", "-l", "list"]:
        cmd = [sys.executable, manage_script, "--list"]
    else:
        cmd = [sys.executable, manage_script, "--switch", target] + extra_flags

    res = subprocess.run(cmd)
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
