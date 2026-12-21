#!/usr/bin/env python3
"""After a deploy: does the live site answer, with this build, to a browser and to crawlers?  check_live.py HOST dist"""
import hashlib
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request

host, dist = sys.argv[1].rstrip("/"), pathlib.Path(sys.argv[2])
AGENTS = {"browser": "Mozilla/5.0", "Googlebot": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)", "bingbot": "Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)",
          "GPTBot": "Mozilla/5.0 (compatible; GPTBot/1.2; +https://openai.com/gptbot)", "ClaudeBot": "Mozilla/5.0 (compatible; ClaudeBot/1.0; +claudebot@anthropic.com)", "CCBot": "CCBot/2.0 (https://commoncrawl.org/faq/)"}


def get(path, agent="Mozilla/5.0"):
    try:
        with urllib.request.urlopen(urllib.request.Request(host + path, headers={"User-Agent": agent}), timeout=20) as r:
            return r.status, r.read(), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, e.read(), dict(e.headers)
    except OSError as e:
        return 0, str(e).encode(), {}


# Cloudflare adds a script tag of its own to every page of the islam.museum zone (its bridge for AI agents). It is not part of the build.
ADDED = re.compile(rb'<script[^>]*/\.webmcp/bridge\.js[^>]*></script>')
want = hashlib.sha256((dist / "index.html").read_bytes()).hexdigest()
for _ in range(24):  # a new address can take some minutes to get its certificate
    status, body, headers = get("/")
    if status == 200 and hashlib.sha256(ADDED.sub(b"", body)).hexdigest() == want:
        break
    time.sleep(10)
else:
    sys.exit(f"the live front page is not this build (status {status})")
bad = [f"{p}: {s}" for p in ["/theory/", "/films/", "/ur/films/", "/films/long.ur.jpg", "/steps/q10/", "/robots.txt", "/sitemap.xml", "/llms.txt", "/paper/", "/ar/paper/", "/paper/theory-of-islam.en.pdf", "/paper/theory-of-islam.ar.pdf", "/data/theory.json", "/card.png"] if (s := get(p)[0]) != 200]
for lang in ("en", "ar", "ur", "fr", "es", "tr", "id"):  # the museum links to each of these; one that is not written yet leads to the English map
    status, body, _ = get(f"/{lang}/")
    here = lang if (dist / lang / "index.html").exists() else "en"
    if status != 200 or f'<html lang="{here}"'.encode() not in body:
        bad.append(f"/{lang}/ does not lead to the {here} map ({status})")
if get("/sitemap.xml")[1] != (dist / "sitemap.xml").read_bytes():
    bad.append("the live sitemap is not this build's")
if get("/no-such-page/")[0] != 404:
    bad.append("a missing page does not answer 404")
blocked = [n for n, a in AGENTS.items() if get("/steps/q10/", a)[0] != 200]
if any("noindex" in v.lower() for k, v in headers.items() if k.lower() == "x-robots-tag"):
    bad.append("the live site sends noindex")
if blocked:
    # A caller that only claims to be a crawler may be refused by a rule against impostors, so this is a warning.
    print(f"::warning::refused when calling as {', '.join(blocked)}: look at the bot settings of the zone in Cloudflare")
print("\n".join(bad) or "live: this build, and every address asked answers")
sys.exit(bool(bad))
