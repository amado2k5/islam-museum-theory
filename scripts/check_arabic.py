#!/usr/bin/env python3
"""Does each Arabic page say as much as its English one? Compares numbers, step references, links, headings, lists and tables, and refuses what
is never typed (scripture marks, honorifics).   python scripts/check_arabic.py [docs/ar/steps/Q10.md ...]"""
import collections
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
files = [pathlib.Path(a).resolve() for a in sys.argv[1:]] or sorted((ROOT / "docs/ar").rglob("*.md"))
HONORIFIC = re.compile("ﷺ|ﷻ|صلى الله عليه|عليه السلام|عليهم السلام|رضي الله عن|رحمه الله|سبحانه وتعالى|عز وجل|[﴿﴾]")
DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")


def count(rx, s):
    return collections.Counter(re.findall(rx, s))


bad = 0
for f in files:
    en = ROOT / "docs" / f.relative_to(ROOT / "docs/ar")
    a, e = f.read_text(), en.read_text()
    said = []
    if m := HONORIFIC.search(a):
        said.append(f"has {m[0]!r}, which is never typed")
    if re.search("[٠-٩۰-۹]", a):
        said.append("write numbers as 0-9")
    for what, rx in [("step reference", r"(?<![A-Za-z0-9])[QHO]\d\d(?![A-Za-z0-9])"), ("link", r"\]\(([^)\s]+)\)"), ("number", r"(?<![QHO\d])\d+")]:
        x, y = count(rx, e), count(rx, a.translate(DIGITS))
        if x != y:
            said.append(f"{what}: missing {dict(x - y)}, extra {dict(y - x)}")
    for what, rx in [("heading", r"(?m)^#+ "), ("list item", r"(?m)^\s*(?:[-*]|\d+\.) "), ("table row", r"(?m)^\|"), ("paragraph", r"\n\s*\n")]:
        x, y = len(re.findall(rx, e)), len(re.findall(rx, a))
        if abs(x - y) > (2 if what == "paragraph" else 0):
            said.append(f"{what}s: {x} in English, {y} in Arabic")
    ratio = len(a.split()) / len(e.split())
    if ratio < .66:
        said.append(f"only {ratio:.0%} of the English length: something may be missing")
    if said:
        bad += 1
        print(f"{f.relative_to(ROOT)}\n  " + "\n  ".join(said))
print(f"{len(files)} Arabic pages, {bad} to look at")
sys.exit(bool(bad))
