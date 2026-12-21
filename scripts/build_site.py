#!/usr/bin/env python3
"""Build theory.islam.museum into dist/: the full-screen map, a page for every step, and what crawlers need.

    ./.venv/bin/python scripts/build_site.py
"""
import datetime
import hashlib
import html as h
import json
import pathlib
import re
import shutil
import subprocess
import sys

import markdown
import yaml

from check import READINGS, ROOT, derive, load, load_arguments

HOST = "https://theory.islam.museum"
REPO = "https://github.com/amado2k5/islam-museum-theory"
INDEXNOW_KEY = "b7f04c1e9d2a4f638c5e1a90d37b62f8"  # public by design: it proves who runs the host
WEB, DIST, DOCS = ROOT / "web", ROOT / "dist", ROOT / "docs"
TITLE = "The Theory of Islam"
LINE = "Every step of Islam and what it rests on, from the roots outward."

nodes, _ = load()
arguments = load_arguments()
parts = yaml.safe_load((ROOT / "data" / "parts.yaml").read_text())
order = [s for p in parts for s in p["steps"]]
if sorted(order) != sorted(nodes):
    sys.exit(f"parts.yaml and the steps differ: {set(order) ^ set(nodes)}")
levels = {r: derive(nodes, r) for r in READINGS}
part_of = {s: k for k, p in enumerate(parts) for s in p["steps"]}
seen = set()
for s in order:
    if nodes[s]["routes"] and not any(set(r["needs"]) <= seen for r in nodes[s]["routes"]):
        sys.exit(f"{s} would appear before anything it can rest on: fix the order in parts.yaml")
    seen.add(s)

PAGES = {  # source file: address, title, one line for search engines
    "about.md": ("about", "About", "What the Theory of Islam is, what it found, why it matters and what to be careful about."),
    "theory.md": ("theory", "The theory as a whole", "The central chapter: two trunks, one hinge, and where the schools of Islam part."),
    "challenges.md": ("questions", "Hard questions", "Is it new? Whose order is it? Does it collapse if one step goes? The strongest objections, answered."),
    "gaps.md": ("objections", "Where it can be attacked", "The joints under most strain, and the faults of the construction."),
    "prior-work.md": ("before", "What came before", "Earlier attempts to order Islam's teachings by what depends on what, from al-Halimi to today."),
    "method.md": ("method", "Method", "How the theory was made, what was checked and what was not."),
    "experiments.md": ("experiments", "Experiments", "What happens to the structure when steps, schools and arrows are changed."),
    "independent-check.md": ("independent-check", "An independent attempt", "What another AI model reached when asked the same question."),
    "data.md": ("sources", "Data and sources", "The texts and data this work read."),
}
address = {f"{s}.md": f"/steps/{s.lower()}/" for s in nodes} | {k: f"/{v[0]}/" for k, v in PAGES.items()} | {"layers.md": "/steps/"}


def render(text):
    out = markdown.markdown(text, extensions=["tables", "sane_lists", "toc"])
    out = out.replace("<table>", '<div class="table"><table>').replace("</table>", "</table></div>")

    def link(m):
        name, _, frag = m[1].partition("#")
        name = name.rsplit("/", 1)[-1]
        if name in address:
            return f'href="{address[name]}{"#" + frag if frag else ""}"'
        return f'href="{REPO}/blob/main/docs/{h.escape(m[1])}"'
    out = re.sub(r'href="(?!https?:|#|/)([^"]*)"', link, out)
    pieces = re.split(r"(<a .*?</a>|<h\d.*?</h\d>|<[^>]+>)", out, flags=re.S)
    return "".join(p if p.startswith("<") else re.sub(
        r"\b([QHO]\d\d)\b", lambda m: f'<a href="/steps/{m[1].lower()}/" title="{h.escape(nodes[m[1]]["name"])}">{m[1]}</a>' if m[1] in nodes else m[1], p)
        for p in pieces)


def stamp(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()[:10]


def changed(*paths):
    """The day a page last changed, from git, so the sitemap does not claim a change that did not happen."""
    out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", *map(str, paths)], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return out or datetime.date.today().isoformat()


assets = {}
if DIST.exists():
    shutil.rmtree(DIST)
(DIST / "a").mkdir(parents=True)
for f in ["layout.js", "app.js", "stage.css", "page.css"]:
    src = (WEB / f).read_text()
    if f == "app.js":
        src = src.replace("./layout.js", "/a/" + assets["layout.js"])
    name = f"{f.rsplit('.', 1)[0]}.{hashlib.sha256(src.encode()).hexdigest()[:10]}.{f.rsplit('.', 1)[1]}"
    (DIST / "a" / name).write_text(src)
    assets[f] = name
shutil.copytree(WEB / "fonts", DIST / "fonts")
for f in ["favicon.svg", "logo-mark.svg", "logo-mark-light.svg", "logo-tile.svg", "card.png", "apple-touch-icon.png"]:
    if (WEB / f).exists():
        shutil.copy(WEB / f, DIST / f)
MARK = (WEB / "logo-mark.svg").read_text()


WORDS = {  # what the pages themselves say, in each language
    "en": {"name": TITLE, "brand": "The Theory of <b>Islam</b>", "skip": "Skip to the text", "main": "Main",
           "home": '<a class="home" href="https://islam.museum/en/"><span aria-hidden="true">←</span> Back to islam.museum</a>',
           "image": "The Theory of Islam: a tree of ideas with two trunks that meet at one hinge",
           "nav": [("/", "The map"), ("/theory/", "The theory"), ("/steps/", "All steps"), ("/questions/", "Hard questions"), ("/paper/", "Paper"), ("/about/", "About")],
           "foot": f'''<p>Made by AI models from the sources. <b>No scholar has reviewed it.</b> It gives no religious rulings.</p>
<p><a href="/before/">What came before</a> <a href="/method/">Method</a> <a href="/objections/">Where it can be attacked</a> <a href="/experiments/">Experiments</a> <a href="/sources/">Data and sources</a> <a href="/independent-check/">An independent attempt</a> <a href="/paper/">White paper</a> <a href="/book/">The whole book on one page</a> <a href="/data/theory.json">Data (JSON)</a> <a href="{REPO}">Source and corrections</a></p>
<p>A project of <a href="https://islam.museum/en/">islam.museum</a>. Text CC BY-SA 4.0, data CC0, code MIT.</p>'''},
    "ar": {"name": "نظرية الإسلام", "brand": "نظرية <b>الإسلام</b>", "skip": "انتقل إلى النص", "main": "القائمة الرئيسة",
           "home": '<a class="home" href="https://islam.museum/ar/"><span aria-hidden="true">→</span> العودة إلى islam.museum</a>',
           "image": "نظرية الإسلام: شجرة من الأفكار لها جذعان يلتقيان عند مفصل واحد",
           "nav": [("/ar/paper/", "الورقة البيضاء")],
           "foot": f'''<p>أعدّته نماذج الذكاء الاصطناعي من المصادر. <b>لم يراجعه عالم.</b> ولا يصدر أحكامًا شرعية.</p>
<p><a href="/data/theory.json">البيانات (JSON)</a> <a href="{REPO}">المصدر والتصحيحات</a></p>
<p>مشروع من <a href="https://islam.museum/ar/">islam.museum</a>. النص برخصة CC BY-SA 4.0، والبيانات CC0، والبرامج MIT.</p>'''},
}
OTHER = {}  # the same page in the other language: address -> address


def head(title, line, path, css, kind="article", extra="", lang="en"):
    name = WORDS[lang]["name"]
    full = title if title == name else f"{title} | {name}"
    if path in OTHER:
        pair = {lang: path, "ar" if lang == "en" else "en": OTHER[path]}
        extra += "".join(f'<link rel="alternate" hreflang="{k}" href="{HOST}{u}">' for k, u in pair.items()) + f'<link rel="alternate" hreflang="x-default" href="{HOST}{pair["en"]}">\n'
    font = "source-serif-4-latin-400-normal" if lang == "en" else "noto-naskh-arabic-arabic-400-normal"
    return f"""<!doctype html>
<html lang="{lang}"{' dir="rtl"' if lang == "ar" else ""}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{h.escape(full)}</title>
<meta name="description" content="{h.escape(line)}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
<link rel="canonical" href="{HOST}{path}">
<meta property="og:type" content="{kind}"><meta property="og:site_name" content="{name}">
<meta property="og:title" content="{h.escape(title)}"><meta property="og:description" content="{h.escape(line)}">
<meta property="og:url" content="{HOST}{path}"><meta property="og:image" content="{HOST}/card.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{WORDS[lang]["image"]}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0a2533">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" type="application/json" href="/data/theory.json" title="The steps, routes and arguments as data">
<link rel="preload" href="/fonts/{font}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/a/{assets[css]}">
{extra}</head>"""


def ld(data):
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"


PROJECT = {"@type": "CreativeWork", "@id": HOST + "/#theory", "name": TITLE, "url": HOST + "/", "description": LINE, "inLanguage": "en",
           "license": "https://creativecommons.org/licenses/by-sa/4.0/", "isAccessibleForFree": True, "about": {"@type": "Thing", "name": "Islam"},
           "publisher": {"@type": "Organization", "name": "islam.museum", "url": "https://islam.museum/"}, "codeRepository": REPO}


def page(path, title, line, body, sources, extra="", lang="en", kind="Article"):
    w = WORDS[lang]
    nav = "".join(f'<a href="{u}"{" aria-current=page" if u == path else ""}>{t}</a>' for u, t in w["nav"]) + (f'<a href="{OTHER[path]}" lang="{"ar" if lang == "en" else "en"}">{"العربية" if lang == "en" else "English"}</a>' if path in OTHER else "") + w["home"]
    out = head(title, line, path, "page.css", lang=lang, extra=extra + ld({"@context": "https://schema.org", "@type": kind, "headline": title, "description": line,
               "url": HOST + path, "isPartOf": PROJECT, "inLanguage": lang, "license": PROJECT["license"], "publisher": PROJECT["publisher"],
               "author": PROJECT["publisher"], "dateModified": changed(*sources), "image": HOST + "/card.png"})) + f"""
<body>
<a class="skip" href="#main">{w["skip"]}</a>
<header class="top"><a class="brand" href="{w["nav"][0][0]}">{MARK}<span>{w["brand"]}</span></a><nav aria-label="{w["main"]}">{nav}</nav></header>
<main id="main">
{body}
</main>
<footer>{w["foot"]}</footer>
</body>
</html>
"""
    write(path, out, sources)


urls = []


def write(path, text, sources):
    target = DIST / path.strip("/") / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text)
    urls.append((path, changed(*sources)))


# ---- the map ----
data = {
    "readings": READINGS,
    "parts": [{"title": p["title"], "about": p["about"], "steps": p["steps"]} for p in parts],
    "steps": [{k: n[k] for k in ("id", "name", "statement", "layer", "routes", "note", "not_held_in", "helped_by") if n.get(k)}
              | {"routes": n["routes"], "levels": {r: levels[r].get(i) for r in READINGS}} for i, n in ((s, nodes[s]) for s in order)],
}
short = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
index = "".join(f'<section><h3>{h.escape(p["title"])}</h3><p>{h.escape(p["about"])}</p><ol>' + "".join(
    f'<li><a data-step="{s}" href="/steps/{s.lower()}/">{h.escape(nodes[s]["name"])}</a></li>' for s in p["steps"]) + "</ol></section>" for p in parts)
stage = (WEB / "stage.html").read_text()
stage = stage.replace("@@HEAD@@", head(TITLE, "Watch Islam unfold as 81 connected steps, from the roots outward. Stop anywhere, zoom in, and see what each belief rests on and what rests on it.",
                                       "/", "stage.css", "website", f'<link rel="modulepreload" href="/a/{assets["layout.js"]}">\n' + ld({"@context": "https://schema.org", **PROJECT, "hasPart": [
                                           {"@type": "Article", "name": nodes[s]["name"], "url": f"{HOST}/steps/{s.lower()}/"} for s in order]})))
stage = stage.replace("@@MARK@@", MARK).replace("@@INDEX@@", index).replace("@@DATA@@", short).replace("@@APP@@", "/a/" + assets["app.js"]).replace("@@REPO@@", REPO)
write("/", stage, [WEB, ROOT / "data"])

# ---- the chapters ----
for k, s in enumerate(order):
    n, p = nodes[s], parts[part_of[s]]
    src = DOCS / "steps" / f"{s}.md"
    text = src.read_text()
    title = re.match(r"#\s*(?:[QHO]\d\d\.\s*)?(.+)", text)[1].strip()
    body = render(text.split("\n", 1)[1])
    used = [i for i in order if any(s in r["needs"] for r in nodes[i]["routes"])]
    chips = lambda ids: "".join(f'<a href="/steps/{i.lower()}/">{h.escape(nodes[i]["name"])}</a>' for i in ids)
    needs = list(dict.fromkeys(d for r in n["routes"] for d in r["needs"]))
    around = f"""<nav class="around" aria-label="Steps around this one"><div><h2>Rests on</h2>{chips(needs) or "<p>Nothing before it.</p>"}</div>
<div><h2>Used directly by</h2>{chips(used) or "<p>Nothing after it.</p>"}</div></nav>"""
    step_nav = '<nav class="turn" aria-label="Reading order">' + (f'<a rel="prev" href="/steps/{order[k-1].lower()}/"><small>Before</small>{h.escape(nodes[order[k-1]]["name"])}</a>' if k else "<span></span>") + (
        f'<a rel="next" href="/steps/{order[k+1].lower()}/"><small>Next</small>{h.escape(nodes[order[k+1]]["name"])}</a>' if k + 1 < len(order) else "<span></span>") + "</nav>"
    page(f"/steps/{s.lower()}/", title, n["statement"], f"""<p class="kicker"><a href="/steps/#part{part_of[s]+1}">{h.escape(p["title"])}</a> · Step {k+1} of {len(order)} · {s}</p>
<h1>{h.escape(title)}</h1>
<p class="onmap"><a href="/#{s}">See it on the map</a></p>
{around}
{body}
{step_nav}""", [src, ROOT / "data"], ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": TITLE, "item": HOST + "/"}, {"@type": "ListItem", "position": 2, "name": "All steps", "item": HOST + "/steps/"},
        {"@type": "ListItem", "position": 3, "name": title, "item": f"{HOST}/steps/{s.lower()}/"}]}))

listing = "".join(f'<section id="part{k}"><h2>{k}. {h.escape(p["title"])}</h2><p>{h.escape(p["about"])}</p><dl>' + "".join(
    f'<dt><a href="/steps/{s.lower()}/">{h.escape(nodes[s]["name"])}</a></dt><dd>{h.escape(nodes[s]["statement"])}</dd>' for s in p["steps"]) + "</dl></section>"
    for k, p in enumerate(parts, 1))
page("/steps/", f"All {len(order)} steps", "Every step of the theory in reading order, each with its claim in one sentence.",
     f"<h1>All {len(order)} steps</h1><p>In reading order. Each has a chapter: what it means, what it rests on, its evidence in the Qur'an and hadith, how scholars argued it, where Muslims differ, and the strongest objections.</p>{listing}",
     [ROOT / "data"])

for f, (slug, title, line) in PAGES.items():
    page(f"/{slug}/", title, line, render((DOCS / f).read_text()), [DOCS / f])

book = ROOT / "site" / "book.html"
if book.exists():
    b = book.read_text().replace("<title>A Theory of Islam</title>", f'<title>The whole book | {TITLE}</title><link rel="canonical" href="{HOST}/book/"><meta name="description" content="The complete Theory of Islam on one page, to read or print.">')
    write("/book/", b, [DOCS])

# ---- the white paper, in English and in Arabic ----
OTHER |= {"/paper/": "/ar/paper/", "/ar/paper/": "/paper/"}
PAPER = ROOT / "paper"
made = json.loads((PAPER / "made.json").read_text())
(DIST / "paper").mkdir()
for lang, path, line, button in [
        ("en", "/paper/", "A white paper: how Islam looks as a graph of 81 claims, what each rests on, and why there are two trunks and not one root.", "Download the paper (PDF)"),
        ("ar", "/ar/paper/", "ورقة بيضاء: الإسلام شبكةً من 81 دعوى، وعلامَ تقوم كل واحدة، ولماذا هما جذعان لا أصل واحد.", "تنزيل الورقة (PDF)")]:
    src, pdf = PAPER / f"theory-of-islam.{lang}.md", f"theory-of-islam.{lang}.pdf"
    text = src.read_text()
    if made.get(pdf) != hashlib.sha256(src.read_bytes()).hexdigest():
        sys.exit(f"paper/{pdf} was not made from the paper as it now stands: run node scripts/build_paper.mjs")
    shutil.copy(PAPER / pdf, DIST / "paper" / pdf)
    title, rest = text.split("\n", 1)
    title = title.lstrip("# ")
    cite = "".join(f'<meta name="{k}" content="{h.escape(v)}">\n' for k, v in [
        ("citation_title", title), ("citation_author", "islam.museum"), ("citation_publication_date", "2026/12/20"), ("citation_language", lang),
        ("citation_technical_report_institution", "islam.museum"), ("citation_abstract_html_url", HOST + path), ("citation_pdf_url", f"{HOST}/paper/{pdf}")])
    page(path, title, line, f'<h1>{h.escape(title)}</h1><p class="onmap"><a href="/paper/{pdf}">{button}</a></p>\n' + render(rest), [src], extra=cite, lang=lang, kind="Report")
for f in PAPER.glob("figure-*.png"):
    shutil.copy(f, DIST / "paper" / f.name)

# ---- data, and what crawlers need ----
(DIST / "data").mkdir()
(DIST / "data" / "theory.json").write_text(json.dumps(data | {"arguments": arguments, "license": "CC0-1.0", "source": HOST, "review": "Made by AI models. Not reviewed by a scholar."}, ensure_ascii=False, indent=1, default=str))
(DIST / "robots.txt").write_text(f"""# Everyone is welcome here: search engines, AI crawlers, archives, researchers and any other robot.
# Nothing is blocked. The whole theory is also one file: {HOST}/data/theory.json and {HOST}/llms-full.txt
User-agent: *
Allow: /
Content-Signal: search=yes, ai-input=yes, ai-train=yes

Sitemap: {HOST}/sitemap.xml
""")
(DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"<url><loc>{HOST}{u}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls) + "</urlset>\n")
(DIST / "llms.txt").write_text(f"""# {TITLE}

> {LINE} {len(order)} steps in {len(parts)} parts, six readings, {len(arguments)} recorded arguments. Made by AI models from the sources; no scholar has reviewed it. A project of islam.museum. Text CC BY-SA 4.0, data CC0.

You are welcome to read, index, quote with attribution, and train on everything here.

- [The theory as a whole]({HOST}/theory/)
- [White paper]({HOST}/paper/) ([PDF]({HOST}/paper/theory-of-islam.en.pdf)), and [in Arabic]({HOST}/ar/paper/) ([PDF]({HOST}/paper/theory-of-islam.ar.pdf))
- [Everything as data]({HOST}/data/theory.json)
- [Everything as text]({HOST}/llms-full.txt)
""" + "".join(f"- [{t}]({HOST}/{s}/): {d}\n" for s, t, d in PAGES.values() if s != "theory") + "".join(
    f"\n## {p['title']}\n\n" + "".join(f"- [{nodes[s]['name']}]({HOST}/steps/{s.lower()}/): {nodes[s]['statement']}\n" for s in p["steps"]) for p in parts))
(DIST / "llms-full.txt").write_text("\n\n".join([(DOCS / "theory.md").read_text()] + [(DOCS / "steps" / f"{s}.md").read_text() for s in order] + [(DOCS / f).read_text() for f in PAGES if f != "theory.md"]))
(DIST / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY)
page_404 = (WEB / "404.html").read_text().replace("@@CSS@@", "/a/" + assets["page.css"]).replace("@@MARK@@", MARK)
(DIST / "404.html").write_text(page_404)
(DIST / "_headers").write_text("""/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Strict-Transport-Security: max-age=31536000
  X-Robots-Tag: all
/a/*
  Cache-Control: public, max-age=31536000, immutable
/fonts/*
  Cache-Control: public, max-age=31536000, immutable
/data/*
  Access-Control-Allow-Origin: *
""")

# ---- every inside link must lead somewhere ----
known = {u for u, _ in urls} | {"/" + str(p.relative_to(DIST)) for p in DIST.rglob("*") if p.is_file()}
broken = set()
for f in DIST.rglob("*.html"):
    for u in re.findall(r'(?:href|src)="(/[^"#]*)', f.read_text()):
        if u not in known:
            broken.add((str(f.relative_to(DIST)), u))
if broken:
    sys.exit("broken links:\n" + "\n".join(map(str, sorted(broken)[:40])))
size = sum(p.stat().st_size for p in DIST.rglob("*") if p.is_file())
print(f"dist: {len(urls)} pages, {size // 1024} KB, no broken link")
