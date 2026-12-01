#!/usr/bin/env python3
"""Другий TikTok Steam (@steamcleandaily7, бренд steam_tt2), 01.12–28.12.2026 — 84 відео БЕЗ звуку.

Рішення власниці 01.12: ПОВНІСТЮ інші відео, ніж в основному Steam TikTok (media/steam/reels_dec, reels_jan):
 * власний монтаж із сирих assets/steam/raw (лише білий список projects/steam_jan/scenes_whitelist.json);
 * перший кадр — бруд крупним планом (strong-сцена), фраза в кадрі пасує до нього;
 * фраза — коротка (2–4 слова), малим шрифтом угорі, 84 різні, без великого CTA в кадрі;
 * шматки ≥ 1.5 с, кожен у межах ОДНІЄЇ сцени, пришвидшення ≤ 1.2×; 7 різних ритм-схем;
 * жодна послідовність сцен (і жодна пара «перші дві сцени») не збігається з основним акаунтом;
 * без музики (-an), H.264 yuv420p, +faststart.
Запуск: python3 gen_tt2.py [plan|render [N ...]]"""
import json, os, random, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
RAW = os.path.join(ROOT, "assets/steam/raw")
OUT = "media/steam/tiktok2"
WL = json.load(open(os.path.join(ROOT, "projects/steam_jan/scenes_whitelist.json")))
SC = {s["id"]: s for s in WL["action"]}
END = WL["end"][0]  # s1 13.413–14.96 — фінальний кадр з товаром (1.55 с)
FONT = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
SLOTS = ["10:00", "14:00", "19:00"]
START = date(2026, 12, 1)
DAYS = 28

# Фрази в кадрі: ключ — strong-сцена першого кадру (бруд крупно). Жодна не повторюється.
PHRASES = {
    "oven": ["Oven door rescue", "Baked-on be gone", "Crusty oven glass", "Bye bye oven grime", "See inside again"],
    "oven2": ["Greasy oven window", "Oven glass glow up", "Oven glass, clear again", "Clear view oven"],
    "toilet": ["Toilet ring reset", "Bowl ring, gone", "Bathroom reset mode", "No scrub toilet ring"],
    "grout": ["Grout lines revived", "Dirty grout check", "Grime in the grout", "Grout gunk out"],
    "grout2": ["Grout glow up", "Fresh grout lines", "Shower grout reset", "Satisfying grout clean", "Lines getting lighter"],
    "hood": ["Range hood rescue", "Sticky hood no more", "Greasy hood check", "Above the stove grease", "Hood grime melt"],
    "burner1": ["Gas burner gunk", "Burnt-on burner", "Burner cap reset", "Burner, but clean", "Melted-on mess"],
    "burner2": ["Stovetop grime check", "Crusty burner glow up", "Sunday stove reset", "Burner before & after"],
    "micro": ["Microwave mess check", "Splatter be gone", "Microwave glow up", "Inside the microwave"],
    "drain1": ["Sink drain gunk", "Don't look too close", "Drain ring reset", "Sink drain rescue", "What's in the drain?"],
    "drain2": ["Grimy drain check", "Drain glow up", "Kitchen sink reset", "Gross drain, fixed"],
    "fridge": ["Fridge seal gunk", "Hidden fridge grime", "Check your fridge seal", "Fridge door reset"],
    "handle1": ["Sticky handle check", "Most touched spot", "Handle grime gone", "Cabinet handle rescue", "Grimy handle reset"],
    "knob": ["Stove knob grease", "Tiny knob, big grime", "Knob gunk out", "Greasy knobs reset"],
    "seat2": ["Car seat stain", "Car seat refresh", "Messy car seat", "Car day reset"],
    "glass": ["Foggy shower glass", "Shower glass reset", "Water spot check", "Clear shower glass"],
    "faucet2": ["Faucet base grime", "Crusty faucet reset", "Faucet glow up", "Tap grime gone"],
    "cooktop": ["Cooktop reset", "Stovetop glow up", "Messy cooktop check", "Cooktop grime out", "After-dinner cooktop"],
    "door": ["Cabinet door grime", "Greasy cabinet reset", "Cabinet door rescue", "Sticky cabinet check"],
    "tile": ["Backsplash glow up", "Backsplash grease", "Tile wall reset", "Splatter wall rescue", "Behind the stove"],
}
TAGS = [
    "#steamcleaning #cleantok #oddlysatisfying #cleaninghacks",
    "#cleaningmotivation #steamcleaner #satisfyingclean #cleantok #homereset",
    "#kitchencleaning #steamclean #grimeremoval #cleantok",
    "#bathroomcleaning #steamcleaning #deepcleaning #satisfying #cleantok",
    "#cleanwithme #steamcleaner #nochemicals #cleaningtiktok",
    "#resetroutine #steamcleaning #oddlysatisfying #cleaningtok #grime",
]
BODY = "No chemicals, just steam 💨 Link in bio 👆"
# Ритм: H — хук (уся дія «брудно → чисто», ~2.6–3.2 с), L — довгий (2.2–2.8 с), S — акцент (1.5–1.8 с, результат).
RHYTHMS = [
    ["H", "S", "S", "S"],
    ["H", "L", "L"],
    ["H", "L", "S", "L", "S"],
    ["H", "S", "L"],
    ["H", "TWIN"],            # одна поверхня «глибоко»: та сама зона з іншого відео
    ["H", "S", "S", "L", "S", "S"],
    ["H", "L", "S", "S"],
]
TWINS = {"oven": "oven2", "oven2": "ovenwipe", "grout": "grout2", "grout2": "grout", "burner1": "burner2",
         "burner2": "burner1", "drain1": "drain2", "drain2": "drain1", "seat2": "seat1", "faucet2": "faucet1",
         "glass": "shower", "hood": "knob", "cooktop": "burner2", "micro": "oven", "toilet": "grout2",
         "fridge": "handle1", "handle1": "door", "knob": "cooktop", "door": "handle1", "tile": "cooktop"}


def main_combos():
    """Послідовності сцен основного Steam (reels_dec + reels_jan) -> id з білого списку."""
    def to_id(src, a, b):
        best, ov = None, 0
        for s in WL["action"]:
            if s["src"] != src:
                continue
            o = min(b, s["b"]) - max(a, s["a"])
            if o > ov:
                best, ov = s["id"], o
        return best
    seqs = []
    for f in ["projects/steam_dec/reels_plan.json", "projects/steam_jan/reels_plan.json"]:
        for r in json.load(open(os.path.join(ROOT, f))):
            seqs.append(tuple(to_id(*sc) for sc in r["scenes"]))
    hooks = set()
    for f in ["projects/steam_dec/reels_plan.json", "projects/steam_jan/reels_plan.json"]:
        for r in json.load(open(os.path.join(ROOT, f))):
            hooks.add(r["hook"].lower())
    return seqs, hooks


def piece(sid, kind, rnd):
    s = SC[sid]
    n = s["b"] - s["a"]
    if kind == "H":
        d = min(3.2, max(2.4, n / 1.1)); sp = min(1.2, max(1.0, n / d)); a = s["a"]
    elif kind in ("L", "TWIN"):
        d = round(rnd.uniform(2.2, 2.8), 2); sp = min(1.2, max(1.0, n / d))
        d = min(d, n / sp); a = s["a"] + max(0.0, n - d * sp) * rnd.choice([0.0, 0.5])
    else:  # S — кінець дії (видно результат)
        d = round(rnd.uniform(1.5, 1.8), 2); sp = rnd.choice([1.0, 1.1, 1.2])
        if d * sp > n:
            sp = max(1.0, n / d); d = min(d, n / sp)
        d = int(d * 100) / 100
        a = s["b"] - d * sp
    d = max(1.5, int(d * 100) / 100)
    assert a >= s["a"] - 1e-6 and a + d * sp <= s["b"] + 1e-3, (sid, kind)
    return {"src": s["src"], "a": round(a, 3), "speed": round(sp, 3), "dur": d, "scene": sid}


def build_plan():
    rnd = random.Random(20261201)
    main_seqs, main_hooks = main_combos()
    main_pairs = {s[:2] for s in main_seqs}
    used_seqs = set()
    # перші кадри: усі фрази, розкладені так, щоб одна зона не йшла двічі поспіль і не двічі на день
    pool = [(sid, p) for sid, ps in PHRASES.items() for p in ps]
    assert len({p.lower() for _, p in pool}) == len(pool)
    assert not ({p.lower() for _, p in pool} & main_hooks)
    label = lambda sid: SC[sid]["label"]
    for _ in range(2000):
        rnd.shuffle(pool)
        order = []
        rest = pool[:]
        ok = True
        for i in range(DAYS * 3):
            day_labels = {label(o[0]) for o in order[i - i % 3:i]}
            prev = label(order[-1][0]) if order else None
            cand = [x for x in rest if label(x[0]) not in day_labels and label(x[0]) != prev]
            if not cand:
                ok = False; break
            x = cand[0]; order.append(x); rest.remove(x)
        if ok:
            break
    posts = []
    action_ids = [s["id"] for s in WL["action"]]
    for i, (hid, phrase) in enumerate(order):
        day = START + timedelta(days=i // 3)
        rh = RHYTHMS[(i * 3 + i // 3) % len(RHYTHMS)]  # ритм міняється і всередині дня, і між днями
        for _ in range(500):
            seq = [hid]
            for k in rh[1:]:
                if k == "TWIN":
                    seq.append(TWINS[hid]); continue
                c = [x for x in action_ids if label(x) not in {label(y) for y in seq}]
                seq.append(rnd.choice(c))
            t = tuple(seq)
            if t not in used_seqs and t not in main_seqs and t[:2] not in main_pairs:
                break
        used_seqs.add(t)
        pieces = [piece(sid, k if k != "TWIN" else "TWIN", rnd) for sid, k in zip(seq, rh)]
        if i % 5 in (1, 3):  # частина роликів закінчується кадром із товаром
            pieces.append({"src": END["src"], "a": END["a"], "speed": 1.0, "dur": round(END["b"] - END["a"], 2), "scene": "end"})
        hh = SLOTS[i % 3]
        fn = f"{OUT}/tt2_{i + 1:02d}_{day:%m-%d}_{hh[:2]}.mp4"
        posts.append({
            "n": i + 1, "date": day.isoformat(), "time_chicago": hh, "file": fn,
            "phrase": phrase,
            "caption": f"{phrase}\n{BODY}\n{TAGS[(i * 5 + i // 3) % len(TAGS)]}",
            "rhythm": "".join(k[0] for k in rh), "pieces": pieces,
            "audio": "none",
        })
    assert len({p["caption"] for p in posts}) == len(posts)
    return posts


def esc(t):
    return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace(",", "\\,")


def render(p):
    out = os.path.join(ROOT, p["file"])
    ins, fl = [], []
    for j, pc in enumerate(p["pieces"]):
        ins += ["-ss", str(pc["a"]), "-t", str(round(pc["dur"] * pc["speed"] + 0.1, 3)), "-i", os.path.join(RAW, pc["src"] + ".mp4")]
        fl.append(f"[{j}:v]setpts=(PTS-STARTPTS)/{pc['speed']},trim=duration={pc['dur']},setpts=PTS-STARTPTS,"
                  f"scale=720:1280,fps=30,format=yuv420p[v{j}]")
    n = len(p["pieces"])
    fl.append("".join(f"[v{j}]" for j in range(n)) + f"concat=n={n}:v=1:a=0[c]")
    fl.append(f"[c]drawtext=fontfile={FONT}:text='{esc(p['phrase'])}':fontsize=40:fontcolor=white:"
              f"borderw=2:bordercolor=black@0.55:shadowx=0:shadowy=2:shadowcolor=black@0.4:"
              f"x=(w-text_w)/2:y=168[o]")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fl), "-map", "[o]", "-an",
           "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p", "-profile:v", "high",
           "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out]))
    return p["file"], round(d, 2)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "plan"
    full = os.path.join(HERE, "plan_full.json")
    if mode == "plan":
        posts = build_plan()
        json.dump(posts, open(full, "w"), ensure_ascii=False, indent=1)
        json.dump([{k: p[k] for k in ("date", "time_chicago", "file", "caption")} for p in posts],
                  open(os.path.join(HERE, "plan.json"), "w"), ensure_ascii=False, indent=1)
        print(len(posts), "posts")
    else:
        posts = json.load(open(full))
        only = {int(x) for x in sys.argv[2:]}
        todo = [p for p in posts if not only or p["n"] in only]
        os.makedirs(os.path.join(ROOT, OUT), exist_ok=True)
        with ThreadPoolExecutor(4) as ex:
            for f, d in ex.map(render, todo):
                print("OK", f, d, flush=True)
