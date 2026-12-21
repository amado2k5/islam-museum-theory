#!/usr/bin/env python3
"""Compile the complete theory into one page, site/book.html, from docs/theory.md, docs/steps/ and docs/gaps.md. The site builder calls book() for each language.

    ./.venv/bin/python scripts/build_book.py
"""
import re
import sys

import markdown
import yaml

from check import ROOT, load
from words import RTL, WORDS

nodes, _ = load()
parts = yaml.safe_load((ROOT / "data" / "parts.yaml").read_text())
order = [s for p in parts for s in p["steps"]]
if sorted(order) != sorted(nodes):
    sys.exit(f"parts.yaml and the steps differ: {set(order) ^ set(nodes)}, repeated: {[s for s in set(order) if order.count(s) > 1]}")

CSS = """
:root { color-scheme: light dark; --accent: #0b7a63; --line: #8885; }
body { font: 1.06rem/1.65 Georgia, 'Times New Roman', serif; max-width: 44rem; margin: 0 auto; padding: 2rem 1.2rem 6rem; }
h1, h2, h3, h4, nav, .part p { font-family: system-ui, sans-serif; }
h1 { line-height: 1.2; } h2.step { margin-top: 4rem; border-top: 2px solid var(--accent); padding-top: 1rem; }
h3 { margin-top: 2rem; } a { color: var(--accent); }
.part { margin-top: 6rem; padding: 1.5rem 0; border-block: 1px solid var(--line); }
.table { overflow-x: auto; } table { border-collapse: collapse; font-size: .92rem; } th, td { border: 1px solid var(--line); padding: .35rem .6rem; text-align: start; vertical-align: top; }
nav ol { line-height: 1.5; } nav > ol > li { margin-top: 1rem; font-weight: 600; } nav ol ol { font-weight: 400; }
@media print { body { max-width: none; font-size: 10.5pt; } .part, h2.step { break-before: page; border: 0; margin-top: 0; } a { color: inherit; text-decoration: none; } }
@font-face { font-family: "Noto Naskh Arabic"; font-weight: 400; src: url(/fonts/noto-naskh-arabic-arabic-400-normal.woff2) format("woff2"); }
@font-face { font-family: "Noto Naskh Arabic"; font-weight: 600; src: url(/fonts/noto-naskh-arabic-arabic-600-normal.woff2) format("woff2"); }
:is(:lang(ar), :lang(ur)) :is(body, h1, h2, h3, h4, nav, .part p) { font-family: "Noto Naskh Arabic", Georgia, serif; } :is(:lang(ar), :lang(ur)) body { line-height: 1.95; }
"""


def html(text, shift):
    text = re.sub(r"^(#+) ", lambda m: "#" * (len(m.group(1)) + shift) + " ", text, flags=re.M)
    out = markdown.markdown(text, extensions=["tables", "sane_lists"])
    out = out.replace("<table>", '<div class="table"><table>').replace("</table>", "</table></div>")
    out = re.sub(r'href="(?:steps/)?([QHO]\d\d)\.md"', r'href="#\1"', out)
    out = re.sub(r'href="(?!https?:|#)[^"]*"', 'href="#top"', out)
    # link bare step ids in running text, but not inside links or headings
    pieces = re.split(r"(<a .*?</a>|<h\d.*?</h\d>|<[^>]+>)", out, flags=re.S)
    return "".join(p if p.startswith("<") else re.sub(r"(?<![A-Za-z0-9])([QHO]\d\d)(?![A-Za-z0-9])", lambda m: f'<a href="#{m[1]}">{m[1]}</a>' if m[1] in nodes else m[1], p)
                   for p in pieces)


def book(lang="en", extra=""):
    """The whole theory as one page, in one language."""
    w, docs = WORDS[lang], ROOT / "docs" / ("" if lang == "en" else lang)
    names, titles = {s: n["name"] for s, n in nodes.items()}, [(p["title"], p["about"]) for p in parts]
    if lang != "en":
        said = yaml.safe_load((ROOT / "data" / lang / "steps.yaml").read_text())
        names, titles = {s: n for s, (n, _) in said["steps"].items()}, said["parts"]
    toc = [f"<nav><h2>{w['contents']}</h2><ol>", f'<li><a href="#theory">{w["pages"]["theory.md"][0]}</a></li>']
    body = [f'<section id="theory">{html((docs / "theory.md").read_text(), 0)}</section>', "@@TOC@@"]
    for k, (part, (title, about)) in enumerate(zip(parts, titles, strict=True), 1):
        toc.append(f'<li><a href="#part{k}">{title}</a><ol>')
        body.append(f'<section class="part" id="part{k}"><h1>{w["part"].format(k=k, t=title)}</h1><p>{about}</p></section>')
        for s in part["steps"]:
            toc.append(f'<li><a href="#{s}">{names[s]}</a> ({s})</li>')
            body.append(f'<section id="{s}">' + html((docs / "steps" / f"{s}.md").read_text(), 1).replace("<h2>", '<h2 class="step">', 1) + "</section>")
        toc.append("</ol></li>")
    toc.append(f'<li><a href="#conclusion">{w["pages"]["gaps.md"][0]}</a></li></ol></nav>')
    body.append(f'<section class="part" id="conclusion">{html((docs / "gaps.md").read_text(), 0)}</section>')
    page = "\n".join(body).replace("@@TOC@@", "\n".join(toc))
    broken = set(re.findall(r'href="#([^"]+)"', page)) - set(re.findall(r'id="([^"]+)"', page)) - {"top"}
    if broken:
        sys.exit(f"the {lang} book has links that lead nowhere: {sorted(broken)}")
    return (f'<!doctype html>\n<html lang="{lang}"{' dir="rtl"' if lang in RTL else ""}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f"<title>{w['book']} | {w['name']}</title>{extra}<style>{CSS}</style></head><body id=\"top\">\n{page}\n</body></html>\n")


if __name__ == "__main__":
    text = book()
    (ROOT / "site" / "book.html").write_text(text)
    print(f"book.html: {len(order)} steps in {len(parts)} parts, {len(re.sub('<[^>]+>', ' ', text).split())} words")
