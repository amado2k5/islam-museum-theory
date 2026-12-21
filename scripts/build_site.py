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

from build_book import book

from check import READINGS, ROOT, derive, load, load_arguments
from words import CHOOSE, FOOT, KEEP, LANGS, MUSEUM, NAV, PAGES, REPO, RTL, WORDS

HOST = "https://theory.islam.museum"
INDEXNOW_KEY = "b7f04c1e9d2a4f638c5e1a90d37b62f8"  # public by design: it proves who runs the host
WEB, DIST, DOCS = ROOT / "web", ROOT / "dist", ROOT / "docs"
TITLE, LINE = WORDS["en"]["name"], WORDS["en"]["line"]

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

# ---- the same steps in the other languages: names, claims, notes and the names of the arguments. A missing word stops the build. ----
readings, theory, docs, base = {"en": READINGS}, {"en": (nodes, parts)}, {"en": DOCS}, {"en": ""}
for k in LANGS[1:]:
    T = yaml.safe_load((ROOT / "data" / k / "steps.yaml").read_text())
    SAID = json.loads((ROOT / "data" / k / "routes.json").read_text())
    readings[k], docs[k], base[k] = T["readings"], DOCS / k, "/" + k
    theory[k] = (
        {i: n | {"name": T["steps"][i][0], "statement": T["steps"][i][1]} | ({"note": SAID["notes"][i]} if n.get("note") else {})
         | {"routes": [r | {"by": SAID["by"][r["by"]]} | ({"partial": SAID["partial"][r["partial"]]} if r.get("partial") else {}) for r in n["routes"]]} for i, n in nodes.items()},
        [p | {"title": t, "about": a} for p, (t, a) in zip(parts, T["parts"], strict=True)])
FILMS, SAID_OF = (yaml.safe_load((ROOT / "film" / f).read_text()) for f in ("films.yaml", "publish.yaml"))
SPOKEN = re.compile(r"theory \w+ islam \w+ museum|تھیوری ڈاٹ اسلام ڈاٹ میوزیم")  # how the voice reads the address
PAPER = ROOT / "paper"
papers = [k for k in LANGS if (PAPER / f"theory-of-islam.{k}.md").exists()]  # the others are led to the English paper


address = {f"{s}.md": f"/steps/{s.lower()}/" for s in nodes} | {k: f"/{slug}/" for k, slug in PAGES.items()} | {"layers.md": "/steps/"}


def render(text, lang="en"):
    out = markdown.markdown(text, extensions=["tables", "sane_lists", "toc"])
    out = out.replace("<table>", '<div class="table"><table>').replace("</table>", "</table></div>")

    def link(m):
        name, _, frag = m[1].partition("#")
        name = name.rsplit("/", 1)[-1]
        if name in address:
            return f'href="{base[lang]}{address[name]}{"#" + frag if frag else ""}"'
        return f'href="{REPO}/blob/main/docs/{h.escape(m[1])}"'
    out = re.sub(r'href="(?!https?:|#|/)([^"]*)"', link, out)
    pieces = re.split(r"(<a .*?</a>|<h\d.*?</h\d>|<[^>]+>)", out, flags=re.S)
    return "".join(p if p.startswith("<") else re.sub(
        r"(?<![A-Za-z0-9])([QHO]\d\d)(?![A-Za-z0-9])", lambda m: f'<a href="{base[lang]}/steps/{m[1].lower()}/" title="{h.escape(theory[lang][0][m[1]]["name"])}">{m[1]}</a>' if m[1] in nodes else m[1], p)
        for p in pieces)


def stamp(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()[:10]


def changed(*paths):
    """The day a page last changed, from git, so the sitemap does not claim a change that did not happen."""
    out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", *map(str, paths)], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return out or datetime.date.today().isoformat()


ENGLISH = {"ar": "Arabic", "ur": "Urdu", "fr": "French", "es": "Spanish", "tr": "Turkish", "id": "Indonesian"}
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
shutil.copytree(WEB / "films", DIST / "films")
def card(lang):  # the picture a shared link shows (scripts/make_cards.mjs)
    return "card.png" if lang == "en" else f"card.{lang}.png"


for f in ["favicon.svg", "logo-mark.svg", "logo-mark-light.svg", "logo-tile.svg", *(card(k) for k in LANGS), "apple-touch-icon.png"]:
    if (WEB / f).exists():
        shutil.copy(WEB / f, DIST / f)
MARK = (WEB / "logo-mark.svg").read_text()


def at(lang, path):
    """The address of an English path in a language. Files (marked =) and other sites stay as they are."""
    if path == "=/data/":
        return data_file(lang)
    if path[0] == "=" or path.startswith("http"):
        return path.lstrip("=")
    return ("" if path == "/paper/" and lang not in papers else base[lang]) + path


def data_file(lang, name="data/theory", kind="json"):
    return f"/{name}{'' if lang == 'en' else '.' + lang}.{kind}"


def tongues(lang, path):
    """The same page in the other languages: a link when there is one, a small menu when there are more."""
    there = [k for k in LANGS if path != "/paper/" or k in papers]
    links = "".join(f'<a href="{at(k, path)}" lang="{k}" data-lang="{k}"{" aria-current=true" if k == lang else ""}>{MUSEUM[k]}</a>' for k in there if len(there) > 2 or k != lang)
    return links if len(there) < 3 else f'<details class="langs"><summary><span class="sr">{WORDS[lang]["languages"]}: </span><span class="full">{MUSEUM[lang]}</span><span class="code" aria-hidden="true">{lang.upper()}</span></summary><div>{links}</div></details>'


def head(title, line, path, css, kind="article", extra="", lang="en"):
    name = WORDS[lang]["name"]
    full = title if title == name else f"{title} | {name}"
    en = path.removeprefix(base[lang])
    extra = "".join(f'<link rel="alternate" hreflang="{k}" href="{HOST}{base[k]}{en}">' for k in (papers if en == "/paper/" else LANGS)) + f'<link rel="alternate" hreflang="x-default" href="{HOST}{en}">\n' + extra
    font = "noto-naskh-arabic-arabic-400-normal" if lang in RTL else "source-serif-4-latin-400-normal"
    return f"""<!doctype html>
<html lang="{lang}"{' dir="rtl"' if lang in RTL else ""}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{h.escape(full)}</title>
<meta name="description" content="{h.escape(line)}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
<link rel="canonical" href="{HOST}{path}">
<meta property="og:type" content="{kind}"><meta property="og:site_name" content="{name}">
<meta property="og:title" content="{h.escape(title)}"><meta property="og:description" content="{h.escape(line)}">
<meta property="og:url" content="{HOST}{path}"><meta property="og:image" content="{HOST}/{card(lang)}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{WORDS[lang]["image"]}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0a2533">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" type="application/json" href="{data_file(lang)}" title="The steps, routes and arguments as data">
<link rel="preload" href="/fonts/{font}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/a/{assets[css]}">
{KEEP}{extra}</head>"""


def ld(data):
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"


PROJECT = {k: {"@type": "CreativeWork", "@id": HOST + base[k] + "/#theory", "name": WORDS[k]["name"], "url": HOST + base[k] + "/", "description": WORDS[k]["line"], "inLanguage": k,
               "license": "https://creativecommons.org/licenses/by-sa/4.0/", "isAccessibleForFree": True, "about": {"@type": "Thing", "name": "Islam"},
               "publisher": {"@type": "Organization", "name": "islam.museum", "url": "https://islam.museum/"}, "codeRepository": REPO} for k in base}


def page(path, title, line, body, sources, extra="", lang="en", kind="Article"):
    """path is the English address: the page is written at it, or at its twin in another language."""
    w, project, here = WORDS[lang], PROJECT[lang], at(lang, path)
    nav = "".join(f'<a href="{at(lang, u)}"{" aria-current=page" if u == path else ""}>{t}</a>' for u, t in zip(NAV, w["nav"], strict=True)) + tongues(lang, path) + w["home"]
    foot = " ".join(f'<a href="{at(lang, u)}">{t}</a>' for u, t in zip(FOOT, w["foot"], strict=True))
    out = head(title, line, here, "page.css", lang=lang, extra=extra + ld({"@context": "https://schema.org", "@type": kind, "headline": title, "description": line,
               "url": HOST + here, "isPartOf": project, "inLanguage": lang, "license": project["license"], "publisher": project["publisher"],
               "author": project["publisher"], "dateModified": changed(*sources), "image": f"{HOST}/{card(lang)}"})) + f"""
<body>
<a class="skip" href="#main">{w["skip"]}</a>
<header class="top"><a class="brand" href="{at(lang, "/")}">{MARK}<span>{w["brand"]}</span></a><nav aria-label="{w["main"]}">{nav}</nav></header>
<main id="main">
{body}
</main>
<footer><p>{w["made"]}</p>
<p>{foot}</p>
<p>{w["project"]}</p></footer>
</body>
</html>
"""
    write(here, out, sources)


# A press on the picture, or on a chapter, puts the player where the picture was. Without this script both are links to YouTube.
PLAY = """<script>addEventListener('click',e=>{const a=e.target.closest('a[data-film],a[data-at]');if(!a||e.metaKey||e.ctrlKey||e.shiftKey)return;e.preventDefault();
const box=a.closest('.film').querySelector('.screen'),f=document.createElement('iframe');
f.className='screen';f.dataset.film=box.dataset.film;f.dataset.title=f.title=box.dataset.title;f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.referrerPolicy='strict-origin-when-cross-origin';
f.src='https://www.youtube-nocookie.com/embed/'+box.dataset.film+'?autoplay=1&rel=0&start='+(a.dataset.at||0);box.replaceWith(f);f.scrollIntoView({block:'nearest'});f.focus()})</script>"""
urls = []


def write(path, text, sources):
    target = DIST / path.strip("/") / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text)
    urls.append((path, changed(*sources)))


everything = {}
for lang in base:
    w, (named, sections) = WORDS[lang], theory[lang]
    into = lambda u: at(lang, u)  # noqa: E731, B023 - used only inside this turn of the loop
    words_of = [ROOT / "data"]

    # ---- the map ----
    data = everything[lang] = {
        "readings": readings[lang],
        "parts": [{"title": p["title"], "about": p["about"], "steps": p["steps"]} for p in sections],
        "steps": [{k: n[k] for k in ("id", "name", "statement", "layer", "routes", "note", "not_held_in", "helped_by") if n.get(k)}
                  | {"routes": n["routes"], "levels": {r: levels[r].get(i) for r in READINGS}} for i, n in ((s, named[s]) for s in order)],
    }
    short = json.dumps(data | {"say": w["say"], "film": w["film"]}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    index = "".join(f'<section><h3>{h.escape(p["title"])}</h3><p>{h.escape(p["about"])}</p><ol>' + "".join(
        f'<li><a data-step="{s}" href="{into(f"/steps/{s.lower()}/")}">{h.escape(named[s]["name"])}</a></li>' for s in p["steps"]) + "</ol></section>" for p in sections)
    stage = (WEB / "stage.html").read_text()
    stage = re.sub(r"\{\{(\w+)\}\}", lambda m: w["films"]["nav"] if m[1] == "watch_films" else w["map"].get(m[1]) or w[m[1]], stage)
    stage = re.sub(r'href="(/[a-z]+/)"', lambda m: f'href="{into(m[1])}"', stage).replace("@@LANGS@@", tongues(lang, "/"))
    stage = stage.replace("@@HEAD@@", head(w["name"], w["watch"], into("/"), "stage.css", "website", (CHOOSE.replace("@@HAVE@@", json.dumps(LANGS)) if lang == "en" else "") + f'<link rel="modulepreload" href="/a/{assets["layout.js"]}">\n' + ld(
        {"@context": "https://schema.org", **PROJECT[lang], "hasPart": [{"@type": "Article", "name": named[s]["name"], "url": f"{HOST}{into(f'/steps/{s.lower()}/')}"} for s in order]}), lang=lang))
    stage = stage.replace("@@MARK@@", MARK).replace("@@INDEX@@", index).replace("@@DATA@@", short).replace("@@APP@@", "/a/" + assets["app.js"])
    write(into("/"), stage, [WEB, ROOT / "data"])

    # ---- the chapters ----
    for k, s in enumerate(order):
        n, p = named[s], sections[part_of[s]]
        src = docs[lang] / "steps" / f"{s}.md"
        text = src.read_text()
        title = re.match(r"#\s*(?:[QHO]\d\d\.\s*)?(.+)", text)[1].strip()
        body = render(text.split("\n", 1)[1], lang)
        used = [i for i in order if any(s in r["needs"] for r in nodes[i]["routes"])]
        chips = lambda ids: "".join(f'<a href="{into(f"/steps/{i.lower()}/")}">{h.escape(named[i]["name"])}</a>' for i in ids)  # noqa: E731, B023
        needs = list(dict.fromkeys(d for r in n["routes"] for d in r["needs"]))
        around = f"""<nav class="around" aria-label="{w["around"]}"><div><h2>{w["rests"]}</h2>{chips(needs) or f"<p>{w['nothing_before']}</p>"}</div>
<div><h2>{w["used"]}</h2>{chips(used) or f"<p>{w['nothing_after']}</p>"}</div></nav>"""
        turn = lambda i, rel, said: f'<a rel="{rel}" href="{into(f"/steps/{order[i].lower()}/")}"><small>{said}</small>{h.escape(named[order[i]]["name"])}</a>'  # noqa: E731, B023
        step_nav = f'<nav class="turn" aria-label="{w["order"]}">' + (turn(k - 1, "prev", w["before"]) if k else "<span></span>") + (turn(k + 1, "next", w["next"]) if k + 1 < len(order) else "<span></span>") + "</nav>"
        page(f"/steps/{s.lower()}/", title, n["statement"], f"""<p class="kicker"><a href="{into("/steps/")}#part{part_of[s]+1}">{h.escape(p["title"])}</a> · {w["step"].format(k=k + 1, n=len(order))} · {s}</p>
<h1>{h.escape(title)}</h1>
<p class="onmap"><a href="{into("/")}#{s}">{w["onmap"]}</a></p>
{around}
{body}
{step_nav}""", [src, ROOT / "data"], ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": w["name"], "item": HOST + into("/")}, {"@type": "ListItem", "position": 2, "name": w["all"].format(n=len(order)), "item": HOST + into("/steps/")},
            {"@type": "ListItem", "position": 3, "name": title, "item": HOST + into(f"/steps/{s.lower()}/")}]}), lang=lang)

    listing = "".join(f'<section id="part{k}"><h2>{k}. {h.escape(p["title"])}</h2><p>{h.escape(p["about"])}</p><dl>' + "".join(
        f'<dt><a href="{into(f"/steps/{s.lower()}/")}">{h.escape(named[s]["name"])}</a></dt><dd>{h.escape(named[s]["statement"])}</dd>' for s in p["steps"]) + "</dl></section>"
        for k, p in enumerate(sections, 1))
    all_steps = w["all"].format(n=len(order))
    page("/steps/", all_steps, w["all_line"], f"<h1>{all_steps}</h1><p>{w['all_intro']}</p>{listing}", [ROOT / "data"], lang=lang)

    for f, slug in PAGES.items():
        page(f"/{slug}/", *w["pages"][f], render((docs[lang] / f).read_text(), lang), [docs[lang] / f], lang=lang)

    # ---- the films: a picture first; YouTube is asked for nothing until someone presses play ----
    say, made_of, rows, about_films = w["films"], SAID_OF[lang], [], ""
    clock = lambda t: f"{t // 60}:{t % 60:02d}"  # noqa: E731
    for kind in ("short", "long"):
        f, told = FILMS[lang].get(kind), made_of[kind]
        if not f or not f["id"]:
            sys.exit(f"film/films.yaml has no {kind} film in {lang}")
        there, cover = f"https://www.youtube.com/watch?v={f['id']}", f"/films/{kind}.{lang}.jpg"
        name = h.escape(told["title"])
        chapters = "" if kind == "short" else f'<h3>{say["chapters"]}</h3><ol class="chapters">' + "".join(
            f'<li><a href="{there}&amp;t={t}s" data-at="{t}"><span>{clock(t)}</span> {h.escape(c)}</a></li>' for t, c in zip([0, *f["at"]], [made_of["start"], *(p["title"] for p in sections), made_of["end"]], strict=True)) + "</ol>"
        spoken = SPOKEN.sub("theory.islam.museum", (ROOT / "film" / "speech" / f"{kind}{'' if lang == 'en' else '.' + lang}.txt").read_text())
        rows.append(f"""<section class="film" id="{kind}"><h2>{name}</h2>
<a class="screen" href="{there}" data-film="{f['id']}" data-title="{name}"><img src="{cover}" width="1280" height="720" alt=""><span class="go"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5l11 7-11 7z"/></svg>{say["play"]} <bdi>{clock(f["length"])}</bdi><span class="sr"> {name}</span></span></a>
<p>{h.escape(told["about"])}</p>
{chapters}<details><summary>{say["text"]}</summary>{"".join(f"<p>{h.escape(p)}</p>" for p in spoken.split(chr(10) * 2) if p.strip())}</details></section>""")
        about_films += ld({"@context": "https://schema.org", "@type": "VideoObject", "name": told["title"], "description": told["about"], "thumbnailUrl": HOST + cover, "uploadDate": "2026-12-21T00:00:00+00:00",
                           "duration": f"PT{f['length'] // 60}M{f['length'] % 60}S", "embedUrl": f"https://www.youtube.com/embed/{f['id']}", "url": there, "inLanguage": lang, "isPartOf": {"@id": PROJECT[lang]["@id"]}})
    page("/films/", say["title"], say["line"], f"<h1>{say['title']}</h1><p>{say['line']}</p><p>{h.escape(made_of['made'])}</p>{''.join(rows)}<p class=\"note\">{say['note']}</p>" + PLAY,
         [ROOT / "film" / "films.yaml", ROOT / "film" / "publish.yaml"], extra=about_films, lang=lang, kind="CollectionPage")

    write(into("/book/"), book(lang, f'<link rel="canonical" href="{HOST}{into("/book/")}"><meta name="description" content="{h.escape(w["book_line"])}">'), [docs[lang]])

# ---- the white paper ----
made = json.loads((PAPER / "made.json").read_text())
(DIST / "paper").mkdir()
for lang in papers:
    line, button = WORDS[lang]["paper"]
    src, pdf = PAPER / f"theory-of-islam.{lang}.md", f"theory-of-islam.{lang}.pdf"
    text = src.read_text()
    if made.get(pdf) != hashlib.sha256(src.read_bytes()).hexdigest():
        sys.exit(f"paper/{pdf} was not made from the paper as it now stands: run node scripts/build_paper.mjs")
    shutil.copy(PAPER / pdf, DIST / "paper" / pdf)
    title, rest = text.split("\n", 1)
    title = title.lstrip("# ")
    cite = "".join(f'<meta name="{k}" content="{h.escape(v)}">\n' for k, v in [
        ("citation_title", title), ("citation_author", "islam.museum"), ("citation_publication_date", "2026/12/20"), ("citation_language", lang),
        ("citation_technical_report_institution", "islam.museum"), ("citation_abstract_html_url", HOST + at(lang, "/paper/")), ("citation_pdf_url", f"{HOST}/paper/{pdf}")])
    page("/paper/", title, line, f'<h1>{h.escape(title)}</h1><p class="onmap"><a href="/paper/{pdf}">{button}</a></p>\n' + render(rest, lang), [src], extra=cite, lang=lang, kind="Report")
for f in PAPER.glob("figure-*.png"):
    shutil.copy(f, DIST / "paper" / f.name)

# ---- data, and what crawlers need ----
(DIST / "data").mkdir()
for lang in LANGS:
    (DIST / data_file(lang)[1:]).write_text(json.dumps(everything[lang] | {"arguments": arguments, "license": "CC0-1.0", "source": HOST, "review": "Made by AI models. Not reviewed by a scholar."}, ensure_ascii=False, indent=1, default=str))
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
- [The two films, with their full text]({HOST}/films/)
- [Everything as data]({HOST}/data/theory.json)
- [Everything as text]({HOST}/llms-full.txt)
""" + "".join(f"- [The whole site in {ENGLISH[k]}]({HOST}/{k}/), [as data]({HOST}{data_file(k)}) and [as text]({HOST}{data_file(k, 'llms-full', 'txt')})\n" for k in LANGS[1:]) + "".join(f"- [{t}]({HOST}/{s}/): {d}\n" for s, t, d in ((s, *WORDS["en"]["pages"][f]) for f, s in PAGES.items()) if s != "theory") + "".join(
    f"\n## {p['title']}\n\n" + "".join(f"- [{nodes[s]['name']}]({HOST}/steps/{s.lower()}/): {nodes[s]['statement']}\n" for s in p["steps"]) for p in parts))
for lang in LANGS:
    (DIST / data_file(lang, "llms-full", "txt")[1:]).write_text("\n\n".join((docs[lang] / f).read_text() for f in ["theory.md", *(f"steps/{s}.md" for s in order), *(f for f in PAGES if f != "theory.md")]))
(DIST / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY)
page_404 = (WEB / "404.html").read_text().replace("@@CSS@@", "/a/" + assets["page.css"]).replace("@@MARK@@", MARK)
(DIST / "404.html").write_text(page_404)
# The museum links to /<lang>/ in all seven languages. English lives at "/"; a language that is not written yet is sent there for now (302: it will change).
(DIST / "_redirects").write_text("".join(f"/{k}/* /?lang=en 302\n/{k} /?lang=en 302\n" for k in MUSEUM if k == "en" or k not in LANGS))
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
