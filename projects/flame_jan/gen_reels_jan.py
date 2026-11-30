#!/usr/bin/env python3
"""Flame Fireplace: 21 рілс 02.01–08.01.2027 (3/день 10/14/19 America/Chicago). Лише монтаж, без публікації.
Правило аналітики 23–29.11 (brands.json style_rules): перший кадр — ДІЯ крупним планом, камін ще не горить
(наливають воду / капають олію / знімають плівку) + хук-цікавість. Не починати з загального плану кімнати з ялинкою.
Свята минули -> без святкових хуків; кадри з великою ялинкою (f3, f4, f5, f6, f7 10.2–12.1) не беремо.
Кожен шматок — в межах однієї сцени сирого відео (snap), жодних шматків < 1 с.
Хуки не повторюють рілси 19.12–01.01 (reels_v3_plan.json)."""
import json, os, random, re, subprocess, sys
from datetime import date, timedelta

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
HERE = os.path.dirname(os.path.abspath(__file__))
R = ROOT + "/assets/flame/raw/"; M = ROOT + "/assets/music/"; O = ROOT + "/media/flame/reels_jan/"

# Відкриваючі кадри «дія крупним планом, камін не горить» (перевірено по кадрах):
OPEN = {"W": ("f7", 5.2, 7.05),    # ллють воду в білий резервуар, макро, без ялинки
        "O": ("f7", 7.2, 9.9),     # краплі олії у воду, макро, без ялинки
        "P": ("f7", 3.2, 5.05),    # знімають захисну плівку з корпусу
        "T": ("f2", 0.0, 3.0)}     # дві руки ллють воду й олію згори, камін ще темний
# Розкриття (полум'я): f1 — полум'я без ялинки; f7 12.2–15 — запуск полум'я в темряві (лише вогники розмито)
FLAME = [("f1", 1.0, 3.9), ("f1", 3.9, 6.8), ("f1", 6.8, 10.0), ("f7", 12.2, 15.0)]

# 21 хук у порядку публікації: (тип першого кадру, хук). 02.01 сб, 03.01 нд, 04.01 пн.
HOOKS = [
    ("W", "Just water. Watch what happens next 💧👀"), ("P", "Peeling the film off my new fireplace 🥹"), ("T", "Is this water or fire? 🤔"),
    ("O", "A few drops and my room feels like a cabin 🥹"), ("W", "I poured water in… and this happened 😳"), ("T", "Nobody believes this is just water 😳"),
    ("P", "First time turning it on, I'm nervous 😅"), ("O", "The last step is my favourite 🔥"), ("W", "It all starts with a glass of water 💧"),
    ("T", "Watch the water turn into flames 🔥"), ("O", "Guess what happens after the drops 👀"), ("P", "Unboxing the thing everyone asks about 👀"),
    ("W", "Pour, press, relax 🥹"), ("T", "No wood, no matches, no smoke 💧"), ("O", "My 10 pm ritual starts like this 🌙"),
    ("W", "Wait for it… 👀🔥"), ("P", "New fireplace, who dis 🥹"), ("T", "You won't guess what this is 👀"),
    ("O", "Add your favourite oil and… 🥹"), ("W", "Water in, cabin vibes out 🪵🥹"), ("T", "Don't scroll before the flame 🔥"),
]
BEN = ["It's just mist and light, no real fire 🔥", "7 flame colors and a remote 🎛", "Cool mist, no smoke, no ash 💨",
       "Fits on a nightstand, desk or shelf 🌙", "Add a few drops of oil for a cozy scent 🌿", "Fill with water, press on, done 💧"]
CTA = "Link in bio"
TAGS = ["#fireplacediffuser #humidifier #cozyhome #winterdecor #roomdecor", "#diffuser #aromatherapy #fireplace #cozyvibes #bedroomdecor",
        "#humidifier #cozynight #fireplacevibes #homedecor #satisfying", "#diffuser #essentialoils #cozyhome #winter #relax"]
TRACKS = [("t03_rachel_rosie_home.mp3", 0), ("t05_tiktok_7318_a.mp3", 0), ("t06_tiktok_7318_b.mp3", 2.25), ("t07_tiktok_7318_c.mp3", 26),
          ("t08_tiktok_7318_d.mp3", 0), ("t13_tiktok_1293762064.mp3", 0), ("t14_tiktok_654462780.mp3", 0),
          ("t04_tiktok_992951993.mp3", 0.5), ("t09_tiktok_7318_e.mp3", 9), ("t10_anastasia_original.mp3", 0)]

_CUTS = {}
def shot_bounds(v):
    if v not in _CUTS:
        r = subprocess.run(["ffmpeg", "-hide_banner", "-i", R + v + ".mp4", "-vf", "select='gt(scene,0.3)',showinfo", "-f", "null", "-"],
                           capture_output=True, text=True).stderr
        c = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", r)]
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", R + v + ".mp4"],
                                 capture_output=True, text=True).stdout)
        _CUTS[v] = [0.0] + c + [d]
    return _CUTS[v]

def snap(v, s, e):
    b = shot_bounds(v); best = None
    for a, z in zip(b, b[1:]):
        ov = min(e, z) - max(s, a)
        if best is None or ov > best[0]: best = (ov, a, z)
    _, a, z = best
    s, e = max(s, a + 0.05), min(e, z - 0.05)
    assert e - s >= 1.0, (v, s, e)
    return round(s, 2), round(e, 2)

def used_hooks():
    v3 = json.load(open(ROOT + "/projects/flame_dec/reels_v3_plan.json"))
    return {p["hook"] for p in v3 if "2026-12-19" <= p["date"] <= "2027-01-01"}

def build_plan():
    assert len(HOOKS) == 21 and len({h for _, h in HOOKS}) == 21
    rep = used_hooks() & {h for _, h in HOOKS}; assert not rep, rep
    rng = random.Random(2701); plan = []; n = 0
    for d in [date(2027, 1, 2) + timedelta(i) for i in range(7)]:
        for hh in (10, 14, 19):
            kind, hook = HOOKS[n]; n += 1
            scenes = [OPEN[kind] + (1.0,)]
            if kind == "P": scenes.append(OPEN["W"] + (1.0,))          # плівка -> вода -> полум'я
            elif kind == "O" and rng.random() < 0.5: scenes.append(OPEN["W"] + (1.0,))
            f1 = FLAME[rng.randrange(len(FLAME))]
            scenes.append(f1 + (rng.choice([0.8, 0.9, 1.0]),))
            if rng.random() < 0.6:
                f2 = rng.choice([f for f in FLAME if f != f1]); scenes.append(f2 + (0.8,))
            sc = []
            for i, (v, s, e, sp) in enumerate(scenes):
                s, e = snap(v, s, e)
                sc.append({"v": v, "s": s, "e": e, "sp": sp, "mirror": i > 0 and rng.random() < 0.4,
                           "zoom": 1.0 if i == 0 else round(rng.uniform(1.0, 1.1), 2)})
            if plan: assert (sc[0]["v"], sc[0]["s"]) != (plan[-1]["scenes"][0]["v"], plan[-1]["scenes"][0]["s"]), n
            tr, ms = TRACKS[(n + 3) % len(TRACKS)]
            body = BEN[n % len(BEN)]; tags = TAGS[n % len(TAGS)]
            plan.append({"n": n, "date": d.isoformat(), "hour": hh, "kind": kind, "hook": hook, "body": body,
                         "caption": f"{hook}\n{body}\n{CTA} 🔗\n{tags}", "scenes": sc, "track": tr, "ms": ms})
    return plan

def render(p):
    out = f"{O}f{p['n']:02d}_{p['date'][5:]}_{p['hour']:02d}.mp4"
    clips = [{"src": R + c["v"] + ".mp4", "start": c["s"], "end": c["e"], "speed": c["sp"], "mirror": c["mirror"], "zoom": c["zoom"]}
             for c in p["scenes"]]
    t = sum((c["e"] - c["s"]) / c["sp"] for c in p["scenes"])
    proj = {"out": out, "clips": clips, "audio": "music", "music": M + p["track"], "music_start": p["ms"],
            "texts": [{"text": p["hook"], "start": 0, "end": 99, "pos": "top"},
                      {"text": CTA, "start": max(3.0, t - 3), "end": 99, "pos": "bottom"}]}
    os.makedirs(O, exist_ok=True); os.makedirs("/tmp/claude-0", exist_ok=True)
    jp = f"/tmp/claude-0/flamejan_{p['n']}.json"; json.dump(proj, open(jp, "w"))
    subprocess.run(["python3", ROOT + "/editor/reel.py", jp], check=True, capture_output=True); return out

if __name__ == "__main__":
    plan = build_plan()
    json.dump(plan, open(HERE + "/reels_plan.json", "w"), indent=1, ensure_ascii=False)
    only = [int(x) for x in sys.argv[1:]]
    for p in plan:
        if not only or p["n"] in only: print("OK", render(p), flush=True)
