#!/usr/bin/env python3
"""Turn a film's script into its speech list, and measure when each stretch of speech begins and ends.

    python film/voice.py short|long[.<lang>] text            # the text to give to the speech service, one paragraph a stretch
    python film/voice.py short|long[.<lang>] draft           # a rough reading by the Mac's own voice, only to time the picture
    python film/voice.py short|long[.<lang>] take a.mp3 b.mp3 ...   # the real reading, in one file or several in order: hears where each stretch begins,
                                                                   # cuts there, sets the silences between stretches and says where the reading strays
"""
import concurrent.futures
import difflib
import json
import pathlib
import re
import subprocess
import sys
import unicodedata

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
    sys.exit()

RATE = 16000


def bare(word):
    word = "".join(c for c in unicodedata.normalize("NFKD", word.lower()) if c.isalnum())
    return re.sub("[إأآٱ]", "ا", word).replace("ى", "ي").replace("ة", "ه")


def hear(files):
    """One recording, and every word heard in it with its time."""
    import numpy as np
    from faster_whisper import BatchedInferencePipeline, WhisperModel  # pip install faster-whisper: only the maker of the films needs it
    pcm = lambda f, hz: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(hz), "-f", "s16le", "-"], capture_output=True, check=True).stdout, np.int16)  # noqa: E731
    low = np.concatenate([np.concatenate([pcm(f, RATE), np.zeros(RATE, np.int16)]) for f in files])
    high = np.concatenate([np.concatenate([pcm(f, 48000), np.zeros(48000, np.int16)]) for f in files])
    kept = pathlib.Path(files[0]).with_suffix(".heard.json")  # hearing is the slow part: once for each recording
    if not kept.exists():
        model = BatchedInferencePipeline(WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=10))
        found, _ = model.transcribe(low.astype(np.float32) / 32768, language=lang, word_timestamps=True, batch_size=8)
        kept.write_text(json.dumps([(w.word, float(w.start), float(w.end)) for s in found for w in s.words]))
    return low, high, [(bare(w), a, b) for w, a, b in json.loads(kept.read_text()) if bare(w)]



def cut(files):
    """Write each stretch to its own file and give the lengths."""
    import wave

    import numpy as np
    low, high, heard = hear(files)
    said = [(bare(w), k) for k, r in enumerate(rows) for w in r["say"].split() if bare(w)]
    blocks = difflib.SequenceMatcher(None, [w for w, _ in said], [w for w, _, _ in heard], autojunk=False).get_matching_blocks()
    when = {a + i: heard[b + i] for a, b, n in blocks for i in range(n)}
    first = [next(i for i, (_, k) in enumerate(said) if k == j) for j in range(len(rows))] + [len(said)]
    step = RATE // 50
    loud = np.array([np.abs(low[i:i + step].astype(np.int32)).mean() for i in range(0, len(low) - step, step)])
    quiet = loud < max(60, np.percentile(loud, 60) * .15)  # a warm voice leaves breath in its pauses
    marks, strays = [0.0], []
    for j in range(1, len(rows)):  # the pause between the last word heard before the join and the first heard after it
        before = max((when[i][2] for i in range(first[j - 1], first[j]) if i in when), default=marks[-1])
        after = min((when[i][1] for i in range(first[j], first[j + 1]) if i in when), default=before + 2)
        a, b = int(max(marks[-1] + .3, before - .6) * 50), int((after + .4) * 50)
        best, run = (0, (a + b) // 2), 0
        for i in range(a, min(b, len(quiet))):
            run = run + 1 if quiet[i] else 0
            best = max(best, (run, i - run // 2))
        marks.append(best[1] / 50)
        if best[0] < 8:
            strays.append(f"{rows[j]['key']}: no clear pause before it, near {marks[-1]:.1f} s")
    marks.append(len(low) / RATE)
    lengths = []
    for k in range(len(rows)):
        known = sum(i in when for i in range(first[k], first[k + 1])) / (first[k + 1] - first[k])
        if known < .7:
            strays.append(f"{rows[k]['key']}: only {known:.0%} of its words were heard as written, near {marks[k]:.1f} s")
        a, b = int(marks[k] * 50), int(marks[k + 1] * 50)
        on = [i for i in range(a, min(b, len(quiet))) if not quiet[i]]
        a, b = max(a, on[0] - 4), min(b, on[-1] + 10)
        piece = high[a * 960:b * 960].astype(np.float32)
        piece[:480] *= np.linspace(0, 1, 480)
        piece[-1920:] *= np.linspace(1, 0, 1920)
        with wave.open(str(out / f"{k:03}.wav"), "wb") as f:
            f.setnchannels(1), f.setsampwidth(2), f.setframerate(48000), f.writeframes(piece.astype(np.int16).tobytes())
        lengths.append(len(piece) / 48000)
    print(f"heard {len(when)} of {len(said)} words as written")
    print("\n".join(["listen to these:", *strays]) if strays else "nothing strays")
    return lengths, "wav"


def speak(k):
    f = out / f"{k:03}.aiff"
    subprocess.run(["say", "-v", VOICE[lang], "-r", "150", "-o", str(f), rows[k]["say"]], check=True)
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True, check=True).stdout)

if mode == "take":
    lengths, kind = cut(sys.argv[3:])
else:
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        lengths, kind = list(pool.map(speak, range(len(rows)))), "aiff"
clock, parts = 1.0, []
for k, (r, n) in enumerate(zip(rows, lengths)):
    r["from"], r["to"] = round(clock, 3), round(clock + n, 3)
    parts.append(f"[{k}]aresample=48000,adelay={int(clock * 1000)}:all=1[a{k}]")
    clock += n + (gap(r["key"], rows[k + 1]["key"]) if k + 1 < len(rows) else 4)
(out / "timing.json").write_text(json.dumps({"length": round(clock, 2), "rows": rows}, indent=1))
(out / "mix.txt").write_text(";".join(parts) + ";" + "".join(f"[a{k}]" for k in range(len(rows))) + f"amix=inputs={len(rows)}:normalize=0,apad=whole_dur={clock}[out]")
subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", *sum((["-i", str(out / f"{k:03}.{kind}")] for k in range(len(rows))), []), "-/filter_complex", str(out / "mix.txt"), "-map", "[out]", str(out / "voice.wav")], check=True)
print(len(rows), "stretches,", round(clock / 60, 1), "minutes")
