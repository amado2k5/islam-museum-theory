#!/usr/bin/env python3
"""Arabic pages paraphrase scripture and never type it. This finds runs of words that stand in the Qur'an or in a hadith.

    python scripts/check_quotes.py --museum ../islam-museum --hadith <folder of hadith data> [docs/ar/steps/Q10.md ...]

A run counts when four words in a row stand in the Qur'an, or six in a hadith collection. Three words count when the paragraph cites the verse
and follows it in two places or more: then it is the verse with a word changed here and there. Last, five words count when the paragraph cites
the verse and three of its telling words, or any four, stand in their own places among them: that is the verse with one word swapped.
"""
import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MARKS = re.compile("[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u0640\u200c-\u200f\u2066-\u2069]")
WORD = re.compile("[\u0621-\u064a]+")


def plain(text):
    # the Uthmani spelling leaves out many a long a, so every one inside a word is left out on both sides
    text = MARKS.sub("", text.replace("\u0670", ""))
    for a, b in ((r"[أإآٱ]", "ا"), ("ى", "ي"), ("ؤ", "و"), ("ئ", "ي"), ("ة", "ه"), ("ء", "")):
        text = re.sub(a, b, text)
    return text


COMMON = """الله من في على ما لا إن أن هو هم الذي الذين إلا كل قال كان ولا وما ومن أو ثم إلى عن هذا ذلك لم لو إذا بل قد كما به له لهم فيه منه عليه وإن
لكن أنه بعد قبل غير هل بها فيها لها منها وهو كانوا التي"""


def key(word):
    return word[:1] + word[1:].replace("ا", "")


def words(text):
    return [key(w) for w in WORD.findall(plain(text))]


def swapped(row, i, verse, common):
    """Do five words of the page follow five of the verse, with one or two of them changed?"""
    for j in range(len(verse) - 4):
        same = [k for k in range(5) if row[i + k] == verse[j + k]]
        if len(same) >= 4 or len({row[i + k] for k in same} - common) >= 3:
            return True


def runs(row, n):
    return {tuple(row[i:i + n]) for i in range(len(row) - n + 1)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--museum", type=pathlib.Path, required=True)
    ap.add_argument("--hadith", type=pathlib.Path)
    ap.add_argument("files", nargs="*", type=pathlib.Path)
    args = ap.parse_args()
    verse = {}
    for p in (args.museum / "data" / "passage").glob("quran-*-*.yaml"):
        m = re.search(r'(?m)^\s*(?:text|original|ar_text|text_ar|simple|uthmani)[^:\n]*:\s*(.+)$', p.read_text())
        if m:
            verse[tuple(map(int, p.stem.split("-")[1:]))] = words(m[1])
    if len(verse) != 6236:
        sys.exit(f"read {len(verse)} verses, not 6236")
    quran = {g for v in verse.values() for g in runs(v, 4)}
    hadith = {g for f in args.hadith.glob("ara-*.json") for r in json.loads(f.read_text())["hadiths"] for g in runs(words(r["text"]), 6)} if args.hadith else set()
    files = [f.resolve() for f in args.files] or sorted((ROOT / "docs" / "ar").rglob("*.md")) + [ROOT / "paper" / "theory-of-islam.ar.md", *(ROOT / "film").glob("*.ar.yaml"), ROOT / "data" / "ar" / "steps.yaml", ROOT / "data" / "ar" / "routes.json"]
    common = set(words(COMMON))
    found = 0
    for f in files:
        for no, line in enumerate(f.read_text().split("\n"), 1):
            cited, whole = set(), set()
            for s, a, b in re.findall(r"(?<![\d/:.])(\d{1,3}):(\d{1,3})(?:-(\d{1,3}))?(?![\d:])", line):
                these = [verse.get((int(s), v), []) for v in range(int(a), int(b or a) + 1)]
                cited |= {g for v in these for g in runs(v, 3)}
                whole |= {tuple(v) for v in these}
            spots = list(WORD.finditer(plain(line)))
            row = [key(m[0]) for m in spots]
            hit = {}
            for n, known, where in ((3, cited, "the verse cited"), (4, quran, "the Qur'an"), (6, hadith, "a hadith")):
                for i in range(len(row) - n + 1):
                    if tuple(row[i:i + n]) in known:
                        for k in range(i, i + n):
                            hit.setdefault(k, where)
            near = [i for i, w in hit.items() if w == "the verse cited" and i - 1 not in hit]
            if len(near) < 2:
                hit = {i: w for i, w in hit.items() if w != "the verse cited"}
            for i in range(len(row) - 4):
                if any(swapped(row, i, v, common) for v in whole):
                    for k in range(i, i + 5):
                        hit.setdefault(k, "the verse cited, a word or two changed")
            i = 0
            while i < len(row):
                if i in hit:
                    j = i
                    while j + 1 in hit:
                        j += 1
                    found += 1
                    print(f"{f.relative_to(ROOT)}:{no}: {hit[i]}: {plain(line)[spots[i].start():spots[j].end()]}")
                    i = j
                i += 1
    print(f"{len(files)} files, {found} runs of scripture to reword")
    return bool(found)


if __name__ == "__main__":
    sys.exit(main())
