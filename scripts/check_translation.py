#!/usr/bin/env python3
"""Does each translated page say as much as its English one? Compares numbers, step references, links, headings, lists and tables, and refuses what
is never typed (scripture marks, honorifics).   python scripts/check_translation.py [fr | docs/fr/steps/Q10.md ...]"""
import collections
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LANGS = ("ar", "ur", "fr", "es", "tr", "id")
asked = sys.argv[1:] or [k for k in LANGS if (ROOT / "docs" / k).exists()]
files = [f for a in asked for f in (sorted((ROOT / "docs" / a).rglob("*.md")) if a in LANGS else [pathlib.Path(a).resolve()])]
LEAST = {"ar": .66, "ur": .9, "fr": .9, "es": .85, "tr": .62, "id": .8}  # words a translation needs for each English word, at the least
HONORIFIC = re.compile("ﷺ|ﷻ|صلى الله عليه|عليه السلام|عليهم السلام|رضي الله عن|رحمه الله|رحمہ اللہ|صلی اللہ علیہ|علیہ السلام|علیہم السلام|رضی اللہ عن|سبحانه وتعالى|عز وجل|عزوجل|[﴿﴾]|\\b(?:saw\\b|swt\\b|s\\.a\\.w|a\\.s\\.|r\\.a\\.|sallallahu|shallallahu|aleyhisselam|aleyhisselâm|hazretleri|que la paix soit|la paz sea con|paix et bénédiction|paz y bendici)", re.I)
DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")


def centuries(text):
    """The numbers of the centuries written as IX in French and Spanish, where English has "9th" or "ninth"."""
    for numeral in re.findall(r"\b[Ss]iglos? ([IVX]+)\b|\b([IVX]+)er? siècle", text):
        value = [{"I": 1, "V": 5, "X": 10}[c] for c in "".join(numeral)]
        yield str(sum(-v if v < max(value[i:]) else v for i, v in enumerate(value)))


def count(rx, s):
    return collections.Counter(re.findall(rx, s))


bad = 0
for f in files:
    lang, *rest = f.relative_to(ROOT / "docs").parts
    en = ROOT.joinpath("docs", *rest)
    a, e = f.read_text(), en.read_text()
    said = []
    if m := HONORIFIC.search(a):
        said.append(f"has {m[0]!r}, which is never typed")
    if re.search("[٠-٩۰-۹]", a):
        said.append("write numbers as 0-9")
    for what, rx in [("step reference", r"(?<![A-Za-z0-9])[QHO]\d\d(?![A-Za-z0-9])"), ("link", r"\]\(([^)\s]+)\)"), ("number", r"(?<![QHO\d])\d+")]:
        # 6,236 in English is 6 236 in French, 6.236 in Turkish and 6236 in Spanish
        x, y = (count(rx, re.sub(r"(?<=\d)[,.\u00a0\u202f](?=\d{3}(?!\d))", "", t) if what == "number" else t) for t in (e, a.translate(DIGITS)))
        if what == "number":
            x -= collections.Counter(centuries(a)) & (x - y)
        if x != y:
            said.append(f"{what}: missing {dict(x - y)}, extra {dict(y - x)}")
    for what, rx in [("heading", r"(?m)^#+ "), ("list item", r"(?m)^\s*(?:[-*]|\d+\.) "), ("table row", r"(?m)^\|"), ("paragraph", r"\n\s*\n")]:
        x, y = len(re.findall(rx, e)), len(re.findall(rx, a))
        if abs(x - y) > (2 if what == "paragraph" else 0):
            said.append(f"{what}s: {x} in English, {y} here")
    ratio = len(a.split()) / len(e.split())
    if ratio < LEAST[lang]:
        said.append(f"only {ratio:.0%} of the English length: something may be missing")
    if said:
        bad += 1
        print(f"{f.relative_to(ROOT)}\n  " + "\n  ".join(said))
print(f"{len(files)} translated pages, {bad} to look at")
sys.exit(bool(bad))
