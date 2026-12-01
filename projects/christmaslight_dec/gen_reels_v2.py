#!/usr/bin/env python3
"""Christmas Wall Lights, 02–24.12 — ПЕРЕРОБКА 01.12 за ❌ власниці («кадри не про товар, незрозуміло, під музику»).
* лише кадри з білого списку scenes_whitelist.json (у кожному кадрі видно саму стіну-гірлянду);
* хук -> тип першого кадру: reveal (вмикання), people (реакція біля стіни), cozy (затишок), setup (монтаж/розпаковка);
* 3–4 шматки, склейки рівно в удари (editor/beatcut.py), фінал — світна стіна + «Link in bio»;
* формат з аналітики конкурентів: agents/reports/christmaslight/2026-12-01_konkurenty.md. Хуки/тексти — з plan.json (без змін)."""
import json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../.."))
sys.path.insert(0, os.path.join(ROOT, "editor")); import beatcut as BC
RAW = ROOT + "/assets/christmaslight/raw/"; MUS = ROOT + "/assets/music/"; OUT = ROOT + "/media/christmaslight_dec/reels/"
WL = json.load(open(os.path.join(HERE, "scenes_whitelist.json"))); BEATS = json.load(open(MUS + "beats.json"))
TR = [("t05_tiktok_7318_a.mp3", 7.0), ("t13_tiktok_1293762064.mp3", 2.0), ("t06_tiktok_7318_b.mp3", 2.25),
      ("t04_tiktok_992951993.mp3", 4.9), ("t03_rachel_rosie_home.mp3", 0.0), ("t09_tiktok_7318_e.mp3", 0.0)]
KIND = [("reveal", r"wait|watch|ready|blink|moment|lights off|blank|plain|before|keep watching|magic part|scroll|comes alive|sound|happens"),
        ("people", r"stops everyone|guest|faces|kids|gasp|asks|prettiest|staring|rate|main character|goals"),
        ("setup", r"space|apartment|tree|easy|does the work|upgrade|empty wall|story|glow-up|begging|pick one|in one wall|too early"),
        ("cozy", r".")]


def kind(h): return next(k for k, rx in KIND if re.search(rx, h, re.I))


def strip_emoji(t): return re.sub(r"[^\w\s\.\,\!\?\'\-\:\;\&\+\=\/\(\)]", "", t.replace("→", "to").replace("–", "-")).strip()


def build(reels):
    used = {k: 0 for k in WL["open"]}; out = []; prev_open = None; bi = 0
    for n, p in enumerate(reels, 1):
        k = kind(p["hook"]); pool = WL["open"][k]
        op = pool[used[k] % len(pool)]; used[k] += 1
        if prev_open and op["src"] == prev_open["src"]: op = pool[used[k] % len(pool)]; used[k] += 1
        body = []
        while len(body) < (2 if n % 3 else 3):
            c = WL["body"][bi % len(WL["body"])]; bi += 1
            if c["src"] != op["src"] and all(c["src"] != b["src"] for b in body): body.append(c)
        end = WL["end"][n % len(WL["end"])]
        if any(end["src"] == b["src"] for b in body + [op]): end = WL["end"][(n + 1) % len(WL["end"])]
        tr, ms = TR[n % len(TR)]
        out.append({"n": n, "pieces": [dict(x, src=RAW + x["src"] + ".mp4", label=None) for x in [op] + body],
                    "end": dict(end, src=RAW + end["src"] + ".mp4"), "hook": strip_emoji(p["hook"]), "cta": "Link in bio",
                    "track": tr, "music": MUS + tr, "mstart": ms, "pace": 1.15, "end_len": 2.0,
                    "out": OUT + os.path.basename(p["file"])})
        prev_open = op
    return out


if __name__ == "__main__":
    plan = json.load(open(os.path.join(HERE, "plan.json")))
    reels = [p for p in plan["posts"] if p["type"] == "reel"]
    specs = build(reels); only = [int(x) for x in sys.argv[1:]]
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda s: BC.render(s, BEATS), [s for s in specs if not only or s["n"] in only]): print("OK", r["out"][-20:], r["dur"], flush=True)
