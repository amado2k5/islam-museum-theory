#!/usr/bin/env python3
"""Compile the complete theory into one page, site/book.html, from docs/theory.md, docs/steps/ and docs/conclusion.md.

    ./.venv/bin/python scripts/build_book.py
"""
import re
import sys

import markdown
import yaml

from check import ROOT, load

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
"""


def html(text, shift):
    text = re.sub(r"^(#+) ", lambda m: "#" * (len(m.group(1)) + shift) + " ", text, flags=re.M)
    out = markdown.markdown(text, extensions=["tables", "sane_lists"])
    out = out.replace("<table>", '<div class="table"><table>').replace("</table>", "</table></div>")
    out = re.sub(r'href="(?:steps/)?([QHO]\d\d)\.md"', r'href="#\1"', out)
    out = re.sub(r'href="(?!https?:|#)[^"]*"', 'href="#top"', out)
    # link bare step ids in running text, but not inside links or headings
    pieces = re.split(r"(<a .*?</a>|<h\d.*?</h\d>|<[^>]+>)", out, flags=re.S)
    return "".join(p if p.startswith("<") else re.sub(r"\b([QHO]\d\d)\b", lambda m: f'<a href="#{m[1]}">{m[1]}</a>' if m[1] in nodes else m[1], p)
                   for p in pieces)


toc = ["<nav><h2>Contents</h2><ol>", '<li><a href="#theory">The theory as a whole</a></li>']
body = [f'<section id="theory">{html((ROOT / "docs" / "theory.md").read_text(), 0)}</section>', "@@TOC@@"]
for k, part in enumerate(parts, 1):
    toc.append(f'<li><a href="#part{k}">{part["title"]}</a><ol>')
    body.append(f'<section class="part" id="part{k}"><h1>Part {k}. {part["title"]}</h1><p>{part["about"]}</p></section>')
    for s in part["steps"]:
        toc.append(f'<li><a href="#{s}">{nodes[s]["name"]}</a> ({s})</li>')
        text = (ROOT / "docs" / "steps" / f"{s}.md").read_text()
        body.append(f'<section id="{s}">' + html(text, 1).replace("<h2>", '<h2 class="step">', 1) + "</section>")
    toc.append("</ol></li>")
toc.append('<li><a href="#conclusion">Where it can be attacked</a></li></ol></nav>')
body.append(f'<section class="part" id="conclusion">{html((ROOT / "docs" / "gaps.md").read_text(), 0)}</section>')
page = "\n".join(body).replace("@@TOC@@", "\n".join(toc))
(ROOT / "site" / "book.html").write_text(
    f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
    f"<title>A Theory of Islam</title><style>{CSS}</style></head><body id=\"top\">\n{page}\n</body></html>\n")
broken = set(re.findall(r'href="#([^"]+)"', page)) - set(re.findall(r'id="([^"]+)"', page)) - {"top"}
print(f"book.html: {len(order)} steps in {len(parts)} parts, {len(re.sub('<[^>]+>', ' ', page).split())} words; broken links: {sorted(broken) or 'none'}")
