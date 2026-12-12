#!/usr/bin/env python3
"""
download_assets.py — Universal High-Res Asset & Media Downloader for Apex Marketing OS
Part of .agents/skills/apex-asset-engine

Reliably downloads single or batch media assets from cloud sources:
- Canva MCP signed S3 export URLs
- Product packshot and hero imagery from brand CDNs
- Cloudflare, Shopify, AWS S3, and web store media

Features:
- Windows console UTF-8 & complex URL query string safety
- Realistic browser headers to bypass CDN 403 blocks
- Automatic Content-Type extension detection (.png, .jpg, .webp, .svg)
- Exponential backoff retry logic (up to 3 attempts)
- Streaming chunks to handle large 4K / 1080x1350 assets with low memory
- Flexible input: CLI flags, JSON files, or Python module imports
"""

import os
import sys
import re
import json
import time
import argparse
import urllib.request
import urllib.parse
import urllib.error
import ipaddress
import socket

def validate_url(url, max_size=25*1024*1024):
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


# Console UTF-8 safety for Windows
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept": "image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}

CONTENT_TYPE_EXTENSIONS = {
    "image/png": ".png",
    "image/jpeg": ".jpg",
    "image/jpg": ".jpg",
    "image/webp": ".webp",
    "image/svg+xml": ".svg",
    "image/gif": ".gif",
    "application/pdf": ".pdf",
    "video/mp4": ".mp4"
}


def sanitize_filename(name):
    """Removes filesystem-incompatible characters from filename."""
    name = re.sub(r'[\\/*?:"<>|]', "_", name)
    return name.strip()


def deduce_extension_from_url(url, default=".png"):
    """Extracts extension from URL path, ignoring query parameters."""
    parsed = urllib.parse.urlparse(url)
    clean_path = parsed.path
    ext = os.path.splitext(clean_path)[1].lower()
    if ext in [".png", ".jpg", ".jpeg", ".webp", ".svg", ".gif", ".pdf", ".mp4"]:
        return ext
    return default


def download_file(url, output_path, headers=None, max_retries=3, timeout=30, max_size=25*1024*1024):
    """
    Downloads a single file from URL with retry logic and streaming chunks.
    Returns (True, output_path, bytes_downloaded) or (False, error_msg, 0).
    """
    try:
        validate_url(url, max_size=max_size)
    except ValueError as ve:
        return False, str(ve), 0

    req_headers = DEFAULT_HEADERS.copy()
    if headers:
        req_headers.update(headers)

    req = urllib.request.Request(url, headers=req_headers)

    for attempt in range(1, max_retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as response:
                content_type = response.headers.get("Content-Type", "").split(";")[0].strip().lower()

                # If output path has no extension or a generic one, use Content-Type
                base, ext = os.path.splitext(output_path)
                if not ext and content_type in CONTENT_TYPE_EXTENSIONS:
                    output_path = base + CONTENT_TYPE_EXTENSIONS[content_type]

                os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)

                total_bytes = 0
                chunk_size = 64 * 1024  # 64 KB chunks
                with open(output_path, "wb") as out_f:
                    while True:
                        chunk = response.read(chunk_size)
                        if not chunk:
                            break
                        total_bytes += len(chunk)
                        if total_bytes > max_size:
                            raise IOError(f"Download size exceeded maximum limit of {max_size} bytes.")
                        out_f.write(chunk)

                return True, output_path, total_bytes

        except urllib.error.HTTPError as e:
            if attempt == max_retries:
                return False, f"HTTP {e.code}: {e.reason}", 0
            time.sleep(attempt * 1.5)
        except urllib.error.URLError as e:
            if attempt == max_retries:
                return False, f"URL Error: {e.reason}", 0
            time.sleep(attempt * 1.5)
        except Exception as e:
            if attempt == max_retries:
                return False, str(e), 0
            time.sleep(attempt * 1.5)

    return False, "Max retries exceeded", 0


def download_batch(urls, dest_dir, prefix="asset", naming_template=None, max_retries=3):
    """
    Downloads a list or dict of URLs into dest_dir.
    urls: list of URL strings, OR dict of {filename: url}
    Returns list of saved filepaths.
    """
    os.makedirs(dest_dir, exist_ok=True)
    saved_paths = []
    failed_items = []

    print("=" * 64)
    print("  APEX ASSET DOWNLOADER: BATCH DOWNLOAD INITIATED")
    print("=" * 64)
    print(f"  Destination: {dest_dir}")
    print(f"  Items Count: {len(urls)}")
    print("-" * 64)

    if isinstance(urls, dict):
        items = list(urls.items())
    else:
        items = []
        for idx, u in enumerate(urls, 1):
            if naming_template:
                fname = naming_template.format(index=idx)
            else:
                ext = deduce_extension_from_url(u, default=".png")
                fname = f"{prefix}_{idx:02d}{ext}"
            items.append((fname, u))

    for idx, (filename, url) in enumerate(items, 1):
        target_path = os.path.join(dest_dir, sanitize_filename(filename))
        print(f"[{idx}/{len(items)}] Downloading: {filename} ...", end=" ", flush=True)

        success, final_path, size_bytes = download_file(url, target_path, max_retries=max_retries)
        if success:
            mb = size_bytes / (1024 * 1024)
            print(f"DONE ({mb:.2f} MB)")
            saved_paths.append(final_path)
        else:
            print(f"FAILED ({final_path})")
            failed_items.append((filename, url, final_path))

    print("-" * 64)
    print(f"  Summary: {len(saved_paths)} successful, {len(failed_items)} failed")
    print("=" * 64)
    return saved_paths


def main():
    parser = argparse.ArgumentParser(description="Universal High-Res Asset Downloader for Apex Marketing OS")
    parser.add_argument("--url", help="Single asset URL to download")
    parser.add_argument("--output", "-o", help="Target output file path for single URL")
    parser.add_argument("--urls-file", help="JSON or text file containing list or dict of URLs")
    parser.add_argument("--dest-dir", "-d", default=".", help="Target directory for batch downloads")
    parser.add_argument("--prefix", default="asset", help="Filename prefix for batch downloads (default: asset)")
    parser.add_argument("--naming", help="Naming template for batch downloads (e.g., 'slide_{index:02d}.png')")
    parser.add_argument("--retries", type=int, default=3, help="Max retry attempts per URL")
    args = parser.parse_args()

    if args.url:
        target = args.output or os.path.join(args.dest_dir, f"{args.prefix}{deduce_extension_from_url(args.url)}")
        print(f"Downloading single asset to: {target}")
        success, final_path, size = download_file(args.url, target, max_retries=args.retries)
        if success:
            print(f"Download successful: {final_path} ({size / 1024:.1f} KB)")
            print(f"Direct link: file:///{os.path.abspath(final_path).replace(os.sep, '/')}")
            sys.exit(0)
        else:
            print(f"Download failed: {final_path}", file=sys.stderr)
            sys.exit(1)

    elif args.urls_file:
        if not os.path.exists(args.urls_file):
            print(f"Error: URLs file not found: {args.urls_file}", file=sys.stderr)
            sys.exit(1)

        with open(args.urls_file, "r", encoding="utf-8") as f:
            content = f.read().strip()

        try:
            urls_data = json.loads(content)
        except json.JSONDecodeError:
            urls_data = [line.strip() for line in content.splitlines() if line.strip() and not line.startswith("#")]

        results = download_batch(
            urls_data,
            dest_dir=args.dest_dir,
            prefix=args.prefix,
            naming_template=args.naming,
            max_retries=args.retries
        )
        if not results:
            sys.exit(1)
        sys.exit(0)

    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
