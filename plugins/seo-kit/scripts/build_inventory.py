#!/usr/bin/env python3
"""Build a site inventory from a domain's sitemaps.

Usage:
    python3 build_inventory.py example.com [--out context/site-inventory.csv]
                               [--titles N] [--max-urls 50000] [--sitemap URL ...]

Reads robots.txt for Sitemap: lines (falls back to /sitemap.xml and
/sitemap_index.xml), follows sitemap indexes and .gz files, and writes a CSV:
url, path, section, lastmod, source_sitemap [, title, status]

Standard library only. Makes polite, rate-limited requests. Sends no credentials.
"""
import argparse
import csv
import gzip
import io
import re
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from urllib.parse import urlparse

UA = "seo-agent-pipeline/0.1 (+site inventory; polite crawler)"
DELAY = 0.5


def fetch(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = r.read()
        status = r.status
    if url.endswith(".gz") or data[:2] == b"\x1f\x8b":
        data = gzip.GzipFile(fileobj=io.BytesIO(data)).read()
    return status, data


def local(tag):
    return tag.rsplit("}", 1)[-1]


def parse_sitemap(data):
    """Return ('index'|'urlset', [(loc, lastmod)])."""
    root = ET.fromstring(data)
    kind = "index" if local(root.tag) == "sitemapindex" else "urlset"
    rows = []
    for node in root:
        loc = lastmod = None
        for child in node:
            name = local(child.tag)
            if name == "loc":
                loc = (child.text or "").strip()
            elif name == "lastmod":
                lastmod = (child.text or "").strip()
        if loc:
            rows.append((loc, lastmod))
    return kind, rows


def discover_sitemaps(base):
    found = []
    try:
        _, data = fetch(base + "/robots.txt")
        for line in data.decode("utf-8", "replace").splitlines():
            m = re.match(r"\s*sitemap:\s*(\S+)", line, re.I)
            if m:
                found.append(m.group(1))
    except Exception as e:
        print(f"note: could not read robots.txt ({e})", file=sys.stderr)
    if not found:
        found = [base + "/sitemap.xml", base + "/sitemap_index.xml"]
    return list(dict.fromkeys(found))


def section_of(url):
    parts = [p for p in urlparse(url).path.split("/") if p]
    return parts[0] if len(parts) > 1 else ("(root)" if not parts else "(top-level)")


def page_title(url):
    try:
        _, data = fetch(url, timeout=20)
        html = data[:200_000].decode("utf-8", "replace")
        m = re.search(r"<title[^>]*>(.*?)</title>", html, re.I | re.S)
        return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
    except Exception:
        return ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("domain")
    ap.add_argument("--out", default="context/site-inventory.csv")
    ap.add_argument("--titles", type=int, default=0,
                    help="fetch <title> for the first N URLs (slow; 0 = skip)")
    ap.add_argument("--max-urls", type=int, default=50000)
    ap.add_argument("--sitemap", action="append", default=[],
                    help="sitemap URL to use instead of discovery (repeatable)")
    a = ap.parse_args()

    host = re.sub(r"^https?://", "", a.domain.strip()).strip("/")
    base = "https://" + host
    queue = list(a.sitemap) or discover_sitemaps(base)
    seen, rows, errors = set(), {}, []

    while queue and len(rows) < a.max_urls:
        sm = queue.pop(0)
        if sm in seen:
            continue
        seen.add(sm)
        try:
            _, data = fetch(sm)
            kind, entries = parse_sitemap(data)
        except Exception as e:
            errors.append((sm, str(e)))
            continue
        time.sleep(DELAY)
        if kind == "index":
            queue.extend(loc for loc, _ in entries)
        else:
            for loc, lastmod in entries:
                if urlparse(loc).netloc.replace("www.", "") != host.replace("www.", ""):
                    continue  # skip other domains
                rows.setdefault(loc, (lastmod or "", sm))

    if not rows:
        print("No URLs found.", file=sys.stderr)
        for sm, err in errors:
            print(f"  {sm}: {err}", file=sys.stderr)
        print("Ask the user for a sitemap URL, a URL list, or a crawl export.", file=sys.stderr)
        sys.exit(2)

    out = []
    for i, (url, (lastmod, sm)) in enumerate(sorted(rows.items())):
        title = page_title(url) if i < a.titles else ""
        if i < a.titles:
            time.sleep(DELAY)
        out.append([url, urlparse(url).path or "/", section_of(url), lastmod, sm, title])

    import os
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["url", "path", "section", "lastmod", "source_sitemap", "title"])
        w.writerows(out)

    secs = Counter(r[2] for r in out)
    with_lm = sum(1 for r in out if r[3])
    print(f"Wrote {len(out)} URLs to {a.out}")
    print(f"Sitemaps read: {len(seen) - len(errors)} ok, {len(errors)} failed")
    print(f"URLs with lastmod: {with_lm} ({with_lm * 100 // len(out)}%)")
    print("Sections:")
    for s, n in secs.most_common(15):
        print(f"  {s}: {n}")
    for sm, err in errors:
        print(f"warning: {sm}: {err}", file=sys.stderr)


if __name__ == "__main__":
    main()
