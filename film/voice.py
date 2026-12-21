#!/usr/bin/env python3
"""Turn a film's script into its speech list, and measure when each stretch of speech begins and ends.

    python film/voice.py short|long[.<lang>] text            # the text to give to the speech service, one paragraph a stretch
    python film/voice.py short|long[.<lang>] draft           # a rough reading by the Mac's own voice, only to time the picture
"""
import concurrent.futures
import json
import pathlib
import subprocess
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from check import falls_with, load  # noqa: E402

name, mode = sys.argv[1], sys.argv[2]
is_short, lang = name.startswith("short"), (name.split(".") + ["en"])[1]
VOICE = {"en": "Daniel", "ar": "Majed", "fr": "Thomas", "es": "Mónica", "tr": "Yelda", "id": "Damayanti", "ur": "Majed"}  # of the Mac, for a draft only
out = ROOT / "film" / "build" / name
out.mkdir(parents=True, exist_ok=True)
nodes = load()[0]
count = {i: str(len(falls_with(nodes, "argument", i))) for i in ("Q10", "Q08")}
if lang == "ar":  # a voice reads a figure in the wrong case or gender, so the number is written out: two-digit numbers of steps
    units, tens = "- إحدى اثنتان ثلاث أربع خمس ست سبع ثمانٍ تسع".split(), "- - عشرون ثلاثون أربعون خمسون ستون سبعون ثمانون تسعون".split()
    count = {i: f"{units[int(n[1])]} و{tens[int(n[0])]}" for i, n in count.items()}


def clean(text):
    text = " ".join(text.split())
    for i, n in count.items():
        text = text.replace("{" + i + "}", n)
    return text


def stretches():
    s = yaml.safe_load((ROOT / "film" / f"{name}.yaml").read_text())
    if is_short:
        return [{"key": x["see"], "say": clean(x["say"]), **({"show": x["show"]} if x.get("show") else {})} for x in s]
    rows = [{"key": f"open-{k}", "say": clean(p)} for k, p in enumerate(s["open"].strip().split("\n"))]
    for k, part in enumerate(yaml.safe_load((ROOT / "data" / "parts.yaml").read_text())):
        rows.append({"key": f"part-{k}", "say": clean(s["parts"][k])})
        rows += [{"key": i, "say": clean(s["steps"][i])} for i in part["steps"]]
    return rows + [{"key": f"close-{k}", "say": clean(p)} for k, p in enumerate(s["close"])]


def gap(a, b):  # the silence after a stretch: longer where a part ends
    if is_short:
        return .75
    return 2.2 if b.startswith(("part", "close")) or a.startswith("part") else 1.5


rows = stretches()
if mode == "text":
    (out / "speech.txt").write_text("\n\n".join(r["say"] for r in rows) + "\n")
    print(len(rows), "stretches,", sum(len(r["say"]) for r in rows), "characters:", out / "speech.txt")
else:
    def speak(k):
        f = out / f"{k:03}.aiff"
        subprocess.run(["say", "-v", VOICE[lang], "-r", "150", "-o", str(f), rows[k]["say"]], check=True)
        return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True, check=True).stdout)

    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        lengths = list(pool.map(speak, range(len(rows))))
    clock, parts = 1.0, []
    for k, (r, n) in enumerate(zip(rows, lengths)):
        r["from"], r["to"] = round(clock, 3), round(clock + n, 3)
        parts.append(f"[{k}]aresample=48000,adelay={int(clock * 1000)}:all=1[a{k}]")
        clock += n + (gap(r["key"], rows[k + 1]["key"]) if k + 1 < len(rows) else 4)
    (out / "timing.json").write_text(json.dumps({"length": round(clock, 2), "rows": rows}, indent=1))
    (out / "mix.txt").write_text(";".join(parts) + ";" + "".join(f"[a{k}]" for k in range(len(rows))) + f"amix=inputs={len(rows)}:normalize=0,apad=whole_dur={clock}[out]")
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", *sum((["-i", str(out / f"{k:03}.aiff")] for k in range(len(rows))), []), "-/filter_complex", str(out / "mix.txt"), "-map", "[out]", str(out / "voice.wav")], check=True)
    print(len(rows), "stretches,", round(clock / 60, 1), "minutes")
