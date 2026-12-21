#!/usr/bin/env python3
"""Fail if anything in the built site closes a page to a crawler.  python scripts/check_open.py dist"""
import pathlib
import re
import sys

dist = pathlib.Path(sys.argv[1])
bad = []
robots = (dist / "robots.txt").read_text()
if re.search(r"^\s*disallow:\s*\S", robots, re.I | re.M) or not re.search(r"^User-agent: \*\nAllow: /$", robots, re.M):
    bad.append("robots.txt does not allow everyone everything")
if "Sitemap: https://theory.islam.museum/sitemap.xml" not in robots:
    bad.append("robots.txt does not name the sitemap")
listed = set(re.findall(r"<loc>https://theory\.islam\.museum(/[^<]*)</loc>", (dist / "sitemap.xml").read_text()))
for f in dist.rglob("*.html"):
    path = "/" + str(f.relative_to(dist)).removesuffix("index.html")
    if f.name == "404.html":
        continue
    if re.search(r"noindex|nofollow|noai", f.read_text(), re.I):
        bad.append(f"{path} is closed to crawlers")
    if path not in listed:
        bad.append(f"{path} is missing from the sitemap")
if re.search(r"noindex|nofollow|noai", (dist / "_headers").read_text(), re.I):
    bad.append("_headers closes pages to crawlers")
print("\n".join(bad) or f"open: {len(listed)} pages in the sitemap, nothing blocked")
sys.exit(bool(bad))
