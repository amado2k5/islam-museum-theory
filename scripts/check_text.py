#!/usr/bin/env python3
"""Check every citation in the written steps against the sources.

    python3 scripts/check_text.py --museum ../islam-museum --hadith /Volumes/exmicroSD/hadithapi

Checks that each step has its chapter with the expected parts, that every verse and hadith number exists, that every
step id is known, and that no scripture or honorific is typed. It cannot check that a source is read rightly.
"""
import argparse
import json
import pathlib
import re
import sys

from check import ROOT, load

PARTS = ["**Claim.**", "## What it means", "## What it rests on", "## Objections and answers", "## What rests on it", "## Sources"]
BOOKS = {"Bukhari": "bukhari", "Muslim": "muslim", "Abu Dawud": "abudawud", "Tirmidhi": "tirmidhi", "Nasa'i": "nasai",
         "Ibn Majah": "ibnmajah", "Malik": "malik"}
HONORIFIC = re.compile(r"\u00a7?\ufdfa|\(pbuh\)|peace be upon him|\(saw\)|صلى الله عليه|رضي الله عن|عليه السلام", re.I)


def hadith_numbers(folder):
    known = {}
    for name, file in BOOKS.items():
        rows = json.loads((folder / f"ara-{file}.json").read_text())["hadiths"]
        field = "arabicnumber" if file == "muslim" else "hadithnumber"
        known[name] = {int(float(r[field])) for r in rows if r.get(field)}
    return known


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--museum", type=pathlib.Path, required=True)
    ap.add_argument("--hadith", type=pathlib.Path, required=True)
    ap.add_argument("--steps", type=pathlib.Path, default=ROOT / "docs" / "steps")
    args = ap.parse_args()
    nodes, errors = load()
    known = hadith_numbers(args.hadith)
    verses = {tuple(map(int, p.stem.split("-")[1:])) for p in (args.museum / "data" / "passage").glob("quran-*-*.yaml")}
    counts = {"verses": 0, "hadith": 0, "words": 0}
    for nid in nodes:
        path = args.steps / f"{nid}.md"
        if not path.exists():
            errors.append(f"{nid}: no chapter")
            continue
        text = path.read_text()
        counts["words"] += len(text.split())
        errors += [f"{nid}: missing part {p}" for p in PARTS if p not in text]
        if HONORIFIC.search(text) or "﴿" in text:
            errors.append(f"{nid}: typed scripture or honorific")
        # verse references: 2:21, 2:21-24, 7:172; volume/page is written with a slash and never matches
        for s, a, b in re.findall(r"(?<![\d/:.])(\d{1,3}):(\d{1,3})(?:[-–](\d{1,3}))?(?![\d:])", text):
            for v in {int(a), int(b or a)}:
                counts["verses"] += 1
                if (int(s), v) not in verses:
                    errors.append(f"{nid}: no verse {s}:{v}")
        for name in BOOKS:
            for run in re.findall(rf"(?<![\w-]){re.escape(name)} (\d+(?:(?:, | and |[-–])\d+)*)", text):
                for n in re.findall(r"\d+", run):
                    counts["hadith"] += 1
                    if int(n) not in known[name]:
                        errors.append(f"{nid}: no {name} {n}")
        for ref in set(re.findall(r"\b([QHO]\d\d)\b", text)) - set(nodes):
            errors.append(f"{nid}: refers to unknown step {ref}")
    if errors:
        print("\n".join(errors))
        print(f"{len(errors)} errors")
    print("checked:", counts)
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
