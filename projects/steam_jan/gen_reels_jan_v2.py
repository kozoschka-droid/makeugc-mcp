#!/usr/bin/env python3
"""Steam Cleaner, 02.01–08.01.2027 — ПЕРЕРОБКА 01.12 за ❌ власниці.
Що змінено проти v1 (gen_reels_jan.py):
 * лише сцени з білого списку scenes_whitelist.json (кадр за кадром перевірено); ВИКЛЮЧЕНО s4 11.3–15 (чоловік за кермом),
   розпаковку, ялинку, вікно без бруду;
 * кожен шматок — повна дія «брудно → чисто» однієї поверхні, підпис зони (OVEN GLASS, SINK DRAIN...);
 * склейки рівно в удари треку (assets/music/beats.json), без шматків < 1.2 с;
 * формат з аналітики конкурентів (agents/reports/steam/2026-12-01_konkurenty.md): хук = перший кадр (найбрудніший),
   3–5 зон однієї кімнати, фінал — товар + «Comment STEAM».
Хуки/підписи — ті самі, що у v1 (вже перевірені на повтори)."""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../.."))
sys.path.insert(0, os.path.join(ROOT, "editor")); import beatcut as BC
RAW = os.path.join(ROOT, "assets/steam/raw/"); MUS = os.path.join(ROOT, "assets/music/")
OUT = os.path.join(ROOT, "media/steam/reels_jan/")
WL = json.load(open(os.path.join(HERE, "scenes_whitelist.json"))); A = {x["id"]: x for x in WL["action"]}
BEATS = json.load(open(os.path.join(MUS, "beats.json")))
END = WL["end"][0]
CTA = 'Comment STEAM for the link'
# (енергійні треки; mstart — щоб музика стартувала з повною гучністю)
TR = [("t07_tiktok_7318_c.mp3", 0.0), ("t13_tiktok_1293762064.mp3", 2.0), ("t09_tiktok_7318_e.mp3", 0.0),
      ("t04_tiktok_992951993.mp3", 4.9), ("t14_tiktok_654462780.mp3", 0.0), ("t07_tiktok_7318_c.mp3", 30.0)]
# 21 рілс: (хук для вшивання без емодзі, перша сцена = те, про що хук, далі зони)
R = [
 ("Weekend reset in 10 minutes",            ["cooktop", "micro", "drain2", "tile", "knob"]),
 ("Your oven door can look like this",      ["oven", "oven2", "ovenwipe", "hood"]),
 ("Hot steam > scrubbing",                  ["grout2", "grout", "glass", "toilet"]),
 ("Gross to fresh in seconds",              ["drain1", "hood", "fridge", "tile"]),
 ("Car seat stain? Not anymore",            ["seat2", "seat1", "glass", "faucet2"]),
 ("I could watch this all day",             ["tile", "cooktop", "grout2", "drain2"]),
 ("New week, clean home",                   ["hood", "door", "toilet", "glass", "faucet2"]),
 ("Microwave mess, meet hot steam",         ["micro", "knob", "handle1", "cooktop"]),
 ("Steam does the hard part",               ["burner2", "burner1", "oven2", "drain1"]),
 ("Chemical-free cleaning that actually works", ["toilet", "fridge", "grout", "shower"]),
 ("Sink drain glow up",                     ["drain2", "drain1", "faucet2", "tile"]),
 ("Rate this transformation 1-10",          ["oven", "cooktop", "grout2", "door"]),
 ("Kitchen reset, no chemicals",            ["hood", "micro", "burner1", "handle1", "knob"]),
 ("Cleaning hack you need to see",          ["glass", "grout", "faucet1", "toilet"]),
 ("Burners look brand new again",           ["burner1", "burner2", "cooktop", "knob"]),
 ("Pet-safe, kid-safe, just steam",         ["fridge", "seat2", "drain2", "tile"]),
 ("Cabinet handles were gross",             ["handle1", "door", "knob", "micro"]),
 ("POV: cleaning is satisfying now",        ["grout2", "oven2", "drain1", "glass"]),
 ("My favorite cleaning tool, hands down",  ["cooktop", "seat2", "toilet", "hood", "tile"]),
 ("Things I stopped scrubbing by hand",     ["oven", "grout", "burner2", "drain2", "door"]),
 ("This is so satisfying to watch",         ["tile", "hood", "grout2", "fridge"]),
]
assert len(R) == 21 and all(i in A for _, ids in R for i in ids)
for k in range(1, 21): assert R[k][1][0] != R[k-1][1][0], k   # різні перші кадри поспіль


def spec(n, fn):
    hook, ids = R[n - 1]; tr, ms = TR[(n - 1) % len(TR)]
    P = lambda i: {"src": RAW + A[i]["src"] + ".mp4", "a": A[i]["a"], "b": A[i]["b"], "label": A[i]["label"]}
    return {"pieces": [P(i) for i in ids], "end": {"src": RAW + END["src"] + ".mp4", "a": END["a"], "b": END["b"]},
            "hook": hook, "cta": CTA, "track": tr, "music": MUS + tr, "mstart": ms, "out": OUT + fn}


if __name__ == "__main__":
    plan = json.load(open(os.path.join(HERE, "plan.json")))
    reels = [p for p in plan["posts"] if p["type"] == "reel"]
    only = [int(x) for x in sys.argv[1:]]
    jobs = [(i + 1, os.path.basename(p["file"])) for i, p in enumerate(reels) if not only or i + 1 in only]
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda j: BC.render(spec(*j), BEATS), jobs): print("OK", r, flush=True)
