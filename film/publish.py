#!/usr/bin/env python3
"""The title and description a film is published with:  python film/publish.py short|long[.<lang>]"""
import json, pathlib, sys
import yaml
ROOT = pathlib.Path(__file__).resolve().parent.parent
name = sys.argv[1]; kind, lang = (name.split(".") + ["en"])[:2]
SITE = "https://theory.islam.museum"
T = yaml.safe_load((ROOT / "film" / "publish.yaml").read_text())[lang]
title = f"{T[kind]['title']} | {SITE}"
assert len(title) <= 100, (len(title), title)
text = [SITE, "", T[kind]["about"].strip(), "", T["made"].strip()]
timing = ROOT / "film" / "build" / name / "timing.json"
if kind == "long" and timing.exists():  # chapters: where each part begins
    rows = json.loads(timing.read_text())["rows"]; clock = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
    parts = [p["title"] for p in yaml.safe_load((ROOT / "data" / "parts.yaml").read_text())] if lang == "en" else [t for t, _ in yaml.safe_load((ROOT / "data" / lang / "steps.yaml").read_text())["parts"]]
    at = {r["key"]: r["from"] for r in rows}
    text += ["", f"0:00 {T['start']}"] + [f"{clock(at[f'part-{k}'])} {p}" for k, p in enumerate(parts)] + [f"{clock(at['close-0'])} {T['end']}"]
text += ["", f"{T['more']} {SITE}", "https://islam.museum"]
print(json.dumps({"title": title, "text": "\n".join(text)}, ensure_ascii=False) if "--json" in sys.argv else title + "\n\n" + "\n".join(text))
