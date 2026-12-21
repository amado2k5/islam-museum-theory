#!/usr/bin/env python3
"""Tell IndexNow which pages are new or changed since the sitemap that was live before this deploy."""
import argparse
import datetime
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

HOST = "theory.islam.museum"
KEY = re.search(r'INDEXNOW_KEY = "(\w+)"', (pathlib.Path(__file__).parent / "build_site.py").read_text())[1]
ap = argparse.ArgumentParser()
ap.add_argument("--now", required=True)
ap.add_argument("--before")
ap.add_argument("--announce", choices=["changed", "all"], default="changed")
ap.add_argument("--dry-run", action="store_true")
args = ap.parse_args()


def read(path):
    p = pathlib.Path(path or "")
    return dict(re.findall(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", p.read_text())) if p.is_file() else {}


now, before, today = read(args.now), read(args.before), datetime.date.today().isoformat()
urls = [u for u, d in now.items() if args.announce == "all" or before.get(u) != d or d == today]
if not urls:
    sys.exit("no page changed since the last deploy: nothing to announce" and 0)
print(f"{len(urls)} of {len(now)} pages are new or changed")
if args.dry_run:
    sys.exit(0)
body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt", "urlList": urls}).encode()
try:
    with urllib.request.urlopen(urllib.request.Request("https://api.indexnow.org/indexnow", body, {"Content-Type": "application/json; charset=utf-8"}), timeout=30) as r:
        print("IndexNow answered", r.status)
except (urllib.error.HTTPError, OSError) as e:
    print(f"::warning::IndexNow was not told: {e}. The site is live and is not affected.")
