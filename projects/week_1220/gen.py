#!/usr/bin/env python3
"""Монтажер, неділя 20.12.2026 (agents/montazher.md §12 — щотижневий цикл заміни слабких слотів).
Покриття вже змонтоване до 22.01 (19.12), тож цього тижня:
  A. REPL — заміни найслабших уже запланованих рілсів на 27.12–03.01 (7–14 днів уперед), ≤30% рілсів бренду:
     Steam 6, Flame 6, Cozy 6, Galaxy 6 — за аналітикою 20.12 (agents/reports/<бренд>/2026-12-20.md, гілка claude/brave-dirac-slley4):
       Steam — конкретний бруд/злив, формат «список / Things I stopped scrubbing / Rate 1–10», без безликих «Oddly satisfying / Wait for it»;
       Flame — хук = конкретна дія/час, перший кадр руки (вода/олія), без 🥹/vibe/glow, без ялинки (лише f7 5–10 с і f1);
       Cozy  — лише сирі Cozy, хуки-дії як у Flame-переможців, БЕЗ довгого «Comment COZY…👇» (у кадрі CTA немає, у підписі 1 рядок);
       Galaxy — перший кадр: проєктор уже світить у темній кімнаті; спальня/movie night, без Різдва після 25.12.
  B. FLAME_REDO — перемонтаж Flame 09–15.01 (затверджено 06.12, поставлено 07.12): 14 рілсів, у яких ялинка на фоні
     (f7 0–5 / 10–15 с). Слоти 09.01 14:00 і 12.01 14:00 уже замінює Valentine-набір — не чіпаємо.
     Хук/підпис лишаються ті самі; змінено лише 3 хуки про розпаковку/плівку (той кадр із ялинкою).
Запуск: python3 gen.py plan | render"""
import json, os, random, sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../.."))
sys.path.insert(0, os.path.join(ROOT, "projects/week_0116"))
import gen as G   # функції монтажу 19.12 (take, render_post, utm, CFG, сцени без ялинки)
import texts as T
# 20.12: f1 0–~0.9 с — рекламна картка («7 Color Flame Light», мініатюри) → беремо f1 лише з 1.0 с
G.F_OPEN["T"] = ("f1", 1.0, 3.9)
G.F_FLAME = [("f1", 1.0, 3.9), ("f1", 3.9, 6.8), ("f1", 6.8, 9.9), ("f1", 1.5, 5.0)]

# ---------- A. заміни 27.12–03.01 ----------
REPL = {
 "steam": [  # (date, hour, replaces_hook, scene_key, hook, benefit)
  ("2026-12-28", "14:00", "Oddly satisfying, right? 😌", "drain1", "Sink drain check: would you clean this? 😳", "Steam gets into the drain ring, no chemicals 💧"),
  ("2026-12-29", "10:00", "Wait for it… 😮", "oven", "Things I stopped scrubbing: oven glass ✋", "Hot steam softens baked-on grime, you just wipe 🧻"),
  ("2026-12-30", "10:00", "This is your sign to try steam cleaning ✨", "drain2", "Drain gunk, round two 😮", "Plain tap water, heated to steam 💨"),
  ("2026-12-31", "14:00", "Clean like a pro at home 🧽", "hood", "Before-the-party list: greasy hood ✅", "Brush heads for hood, grout and burners 🧽"),
  ("2027-01-01", "19:00", "Reset your home without chemicals 🌿", "burner1", "Rate this burner 1–10 👇", "Handheld, no chemical smell in the kitchen 🌿"),
  ("2027-01-03", "19:00", "I could watch this all day 😍", "grout", "Things I stopped scrubbing: grout lines ✋", "Steam lifts grime from grout in one pass 💨"),
 ],
 "flame": [  # key: W вода, O олія, T полум'я (f1)
  ("2026-12-27", "10:00", "The coziest week of the year 🥹", "W", "Pour water, press one button. Done 💧", "Water in, button on 💧"),
  ("2026-12-27", "19:00", "Every home needs this 🥹❤️", "O", "Three drops of oil, then this 👀", "Drop in any essential oil 🌿"),
  ("2026-12-29", "10:00", "Cold outside, cozy inside ❄️🥹", "W", "Setup time: under a minute ⏱", "No heat, no smoke, just glowing mist 💨"),
  ("2026-12-29", "14:00", "I'm obsessed 😭🔥", "O", "Peppermint drops before bed 🌿", "Quiet enough for bedtime 😴"),
  ("2026-12-30", "19:00", "Tag someone who needs this 🥹❤️", "W", "Water to the line, lid on, flames on 🔥", "Small enough for a nightstand or desk 🌙"),
  ("2027-01-01", "19:00", "New year, same cozy 🥹", "T", "Lights off. That flame is just mist 🔥", "Flame-effect mist, no real fire 🔥"),
 ],
 "cozy": [  # Cozy: слоти 10/14/18; сирі Cozy (assets/fireplace/raw), C_OPEN-індекс
  ("2026-12-27", "14:00", "Cold outside, cozy inside ❄️🥹", 0, "Set up in under a minute ⏱", "Just water, no logs, no smoke 💧"),
  ("2026-12-28", "10:00", "My new bedtime routine 🌙🥹", 3, "Tap water in. Then this happened 😳", "Flame-effect mist, no real fire 🔥"),
  ("2026-12-29", "10:00", "Tag someone who needs this 🥹❤️", 6, "Watch it switch flame colors 🎛", "Change flame colors with the remote 🎛"),
  ("2026-12-30", "14:00", "Best gift I got this year 🥹", 9, "Two drops of oil, whole room smells like a spa 🌿", "A few drops of oil for scent 🌿"),
  ("2026-12-30", "18:00", "Still obsessed after Christmas 🥹", 1, "Lights off and the mist turns into flames 🔥", "Fits a nightstand or shelf 🌙"),
  ("2026-12-31", "18:00", "Lights off after Christmas 🌙🥹", 4, "One button from dark room to firelight 🔥", "Soft glow for winding down ✨"),
 ],
 "galaxy": [
  ("2026-12-27", "14:00", "Space vibes for any room 🪐", 0, "Movie night, but the ceiling is the screen 🎬", "Movie-night mood, no overhead light 🎬"),
  ("2026-12-28", "10:00", "Ceiling goals ✨", 2, "Lights off at 9 pm: our ceiling 🌌", "Projects moving stars and nebula on the ceiling 🌌"),
  ("2026-12-29", "14:00", "Stars every single night 🌙", 4, "Bedroom tour, but you have to look up 👀", "Great for dorms and small rooms 🎓"),
  ("2026-12-30", "10:00", "Your room, but in outer space 🪐", 6, "Stayed in tonight. Zero regrets 🌙", "Calm light that helps you wind down 😴"),
  ("2026-12-31", "10:00", "Tiny lamp, huge galaxy 🌌", 8, "New Year's Eve plan: lights off, stars on ✨", "Instant space room for kids and teens 🚀"),
  ("2027-01-01", "14:00", "Softest light for the darkest nights 🌙", 10, "Teen room makeover with one lamp 🚀", "Projects moving stars and nebula on the ceiling 🌌"),
 ],
}
COZY_CAP_CTA = "Comment COZY for the link"          # 1 короткий рядок замість довгого CTA (аналітика 20.12)
COZY_END = ["Just water and light", "No fire, no smoke", "Remote, pick a color", "Mist + LED glow", "Fits any shelf", "Quiet, soft, warm light"]
STEAM_END = ["Comment STEAM for this one", "Type STEAM for the link", "Want the link? STEAM", "Drop STEAM, get the link",
             "STEAM below and I'll send it", "Comment STEAM to see it"]
FLAME_END = ["Find it in my bio", "Bio link, top of page", "Tap my bio link", "Shop via bio link", "Grab yours: link in bio", "It's linked in bio"]
GALAXY_END = ["Bio link has this", "Find it in the bio", "Tap my bio link", "Link up in my bio", "Shop via my bio", "See bio for it"]
ENDS = {"steam": STEAM_END, "flame": FLAME_END, "cozy": COZY_END, "galaxy": GALAXY_END}
TAGS = {"steam": T.STEAM_TAGS, "flame": [t for t in T.FLAME_TAGS if t not in ("#winterdecor",)], "cozy": T.COZY_TAGS, "galaxy": T.GALAXY_TAGS}
CTA = {"steam": T.STEAM_CTA, "flame": T.FLAME_CTA, "cozy": COZY_CAP_CTA, "galaxy": T.GALAXY_CTA}
OUT = {b: f"media/{b}/r1220" for b in REPL}

def pieces(brand, key, rng, n):
    P = []
    if brand == "steam":  # формула переможців: 3 довгі кадри ≥3 с, перший — бруд крупно
        ids = [key]; pool = [x for x in G.SA if x not in ("track", "faucet1", "seat1")]
        while len(ids) < 3:
            x = rng.choice(pool)
            if G.SA[x]["label"] not in {G.SA[i]["label"] for i in ids}: ids.append(x)
        for i in ids:
            s = G.SA[i]; nn = s["b"] - s["a"]; dur = min(3.6, max(3.0, nn))
            P.append({"src": G.gpath("steam", s["src"] + ".mp4"), "a": s["a"], "dur": round(dur, 3), "speed": round(nn / dur, 3), "flip": False})
    elif brand == "flame":
        seq = [G.F_OPEN[key], G.F_FLAME[n % 4], G.F_FLAME[(n + 2) % 4]]
        if key == "T": seq = [G.F_FLAME[0], G.F_FLAME[2], G.F_OPEN["W"]]
        for j, (f, a, b) in enumerate(seq):
            p = G.take(G.gpath("flame", f), a, b, 2.6 if j == 0 else 3.0, "start" if j == 0 else "rand", rng, speed_min=0.85)
            p["flip"] = j > 0 and rng.random() < 0.4; P.append(p)
    elif brand == "cozy":
        for j, (f, a, b) in enumerate([G.C_OPEN[key], G.C_BODY[(key * 3 + 2) % len(G.C_BODY)], G.C_OPEN[(key + 5) % len(G.C_OPEN)]]):
            p = G.take(G.gpath("cozy", f), a, b, 3.0 if j == 0 else 2.5, "start" if j == 0 else "rand", rng)
            p["flip"] = j == 1 and n % 2 == 1; P.append(p)
    else:
        room = [x for x in G.G["open"] if x not in G.G["open_bath"]]
        op = room[key % len(room)]
        p = G.take(G.gpath("galaxy", op[0]), op[1], op[2], 2.8, "start", rng); p["flip"] = False; P.append(p)
        for b in rng.sample(G.G["body"], 2):
            p = G.take(G.gpath("galaxy", b[0]), b[1], b[2], 2.3, "rand", rng); p["flip"] = rng.random() < 0.3; P.append(p)
    assert all(P) and all(x["dur"] >= 1.5 for x in P), (brand, key)
    return P

def build_repl(brand):
    c = G.CFG[brand]; rng = random.Random("r1220-" + brand); posts = []; prev = []
    for n, (ds, hh, old, key, hook, ben) in enumerate(REPL[brand]):
        d = date.fromisoformat(ds)
        tg = G.tagset(rng, TAGS[brand], prev); prev.append(tg)
        texts = {net: f"{hook}\n{ben}\n👉 {G.utm(c['url'], net, brand, d)}\n{' '.join(tg)}" for net in ("facebook", "youtube", "threads") if net in c["nets"]}
        fn = f"{OUT[brand]}/r{n + 1:02d}_{d:%m-%d}_{hh[:2]}.mp4"
        post = dict(date=ds, hour=hh, type="reel", media_kind="video", replaces_hook=old,
                    replace_rule="planuvalnyk.md §7: прибрати з існуючого поста слабку мережу (IG/FB/TT/YT…), новий рілс на той самий час",
                    file=fn, hook=hook, text=f"{hook}\n{ben}\n{CTA[brand]}\n{' '.join(tg)}", texts_by_network=texts,
                    networks=c["nets"], end_text=ENDS[brand][n], track=c["tracks"][(n + 1) % len(c["tracks"])], pieces=pieces(brand, key, rng, n))
        if c["board"]:
            post["pinterest"] = {"boardId": c["board"], "pinTitle": f"{G.clean(hook)} | {c['name']}", "pinLink": G.utm(c["url"], "pinterest", brand, d)}
        posts.append(post)
    return posts

# ---------- B. Flame 09–15.01 без ялинки ----------
NEW_HOOK = {("2027-01-10", "10:00"): ("W", "Filled it at the sink, flames in seconds 💧"),
            ("2027-01-13", "14:00"): ("O", "Orange oil drops, then the glow 🍊"),
            ("2027-01-15", "10:00"): ("W", "First fill of the day, first flame 🔥")}
SKIP = {("2027-01-09", "14:00"), ("2027-01-12", "14:00")}  # уже замінює Valentine-набір

def key_for(h):
    h = h.lower()
    if any(w in h for w in ("oil", "drop", "lavender", "eucalyptus", "vanilla", "scent")): return "O"
    if any(w in h for w in ("water", "pour", "fill", "tap")): return "W"
    return "T"

def build_redo():
    old = json.load(open(os.path.join(ROOT, "projects/week_0109/draft_flame.json"))); rng = random.Random("w0109r-flame"); posts = []
    def tree(x):
        f = os.path.basename(x["src"]).split(".")[0]; a = x["a"]; b = a + x["dur"] * x["speed"]
        return f in ("f2", "f3", "f4", "f5", "f6") or (f == "f7" and (a < 5 or b > 10))
    for n, p in enumerate([q for q in old if q["type"] == "reel"]):
        if (p["date"], p["hour"]) in SKIP or not any(tree(x) for x in p["pieces"]): continue
        key, hook = NEW_HOOK.get((p["date"], p["hour"]), (key_for(p["hook"]), p["hook"]))
        q = {k: v for k, v in p.items() if k not in ("pieces", "file")}
        if hook != p["hook"]:
            q["text"] = p["text"].replace(p["hook"], hook)
            q["texts_by_network"] = {k: v.replace(p["hook"], hook) for k, v in p["texts_by_network"].items()}
            if "pinterest" in q: q["pinterest"] = dict(q["pinterest"], pinTitle=f"{G.clean(hook)} | {G.CFG['flame']['name']}")
            q["old_hook"] = p["hook"]; q["hook"] = hook
        q["replaces"] = "той самий слот у flame_w0109 (затверджено 06.12, поставлено 07.12): ялинка на фоні → нове відео"
        q["file"] = f"media/flame/w0109r/r{n + 1:02d}_{p['date'][5:]}_{p['hour'][:2]}.mp4"
        q["pieces"] = pieces("flame", key, rng, n)
        posts.append(q)
    return posts

def check(all_posts):
    used = set(json.load(open(os.path.join(ROOT, "projects/week_0116/used_hooks_before.json"))))
    for f in ("draft_steam", "draft_flame", "draft_cozy", "draft_galaxy", "val_flame", "val_cozy", "val_galaxy"):
        used |= {p["hook"] for p in json.load(open(os.path.join(ROOT, f"projects/week_0116/{f}.json"))) if p.get("hook")}
    used_l = {G.clean(h).lower() for h in used}
    for b, posts in all_posts.items():
        for p in posts:
            if "old_hook" in p or b in REPL:
                assert G.clean(p["hook"]).lower() not in used_l, (b, p["hook"])
            for x in p["pieces"]: assert x["dur"] >= 1.5
    hooks = [G.clean(p["hook"]).lower() for ps in all_posts.values() for p in ps]
    assert len(hooks) == len(set(hooks)), "повтор хука"
    return True

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "plan"
    allp = {b: build_repl(b) for b in REPL}; allp["flame_redo"] = build_redo(); check(allp)
    for k, v in allp.items():
        json.dump(v, open(os.path.join(HERE, f"draft_{k}.json"), "w"), indent=1, ensure_ascii=False); print(k, len(v), flush=True)
    if mode == "render":
        jobs = [("flame" if k == "flame_redo" else k, p) for k, v in allp.items() for p in v]
        with ThreadPoolExecutor(4) as ex:
            for f in ex.map(lambda j: G.render_post(*j), jobs): print("OK", f, flush=True)
