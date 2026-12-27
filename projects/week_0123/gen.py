#!/usr/bin/env python3
"""Монтажер, неділя 27.12.2026 (на основі week_0116/gen.py; функції рендера ті самі).
  A. week   — нові дні 23–29.01.2027: Steam / Flame / Cozy (21 рілс + 21 історія; Steam/Flame ще 21 пін).
  B. repl   — заміна слабких рілсів 04–08.01 (по 6 на бренд, ≤30 % тижня).
  C. redo   — 6 рілсів + 1 історія Cozy/Flame w0116 з montazher.redoItems (хук = кадр).
  Santa / Christmas Lights / Galaxy — status=rework (власниця 23.12): не монтуємо.
Аналітика 27.12 + підписи рілсів IG 13–27.12 (Metricool IGRE03/23/30):
  Flame: залітає пояснення/дія («It's actually mist, not fire» 1384, «Took 1 minute to set up» 1383, «Just water and a few seconds» 1290);
  Cozy: розпаковка/доказ («Worth every penny» 1327, «Finally got it» 1305); vibe-хуки 6–130;
  Steam: ситуація + бруд крупно («Weekend reset» 12.6k, «Things I stopped scrubbing» 11.8k, «sink drain» 9.4k).
Кожен хук, історія й пін прив'язані до КОНКРЕТНОЇ сцени (ключ), щоб текст відповідав кадру.
Запуск: python3 gen.py plan | render"""
import json, os, random, sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../.."))
sys.path.insert(0, os.path.join(ROOT, "projects/week_0116"))
import gen as G
import texts as T
sys.path.insert(0, HERE)
import texts_0123 as X

START = date(2027, 1, 23)
# ---------- сцени: ключ -> (файл, від, до, crop|None) ----------
# Flame: crop прибирає ялинку з кадру (перевірено очима 27.12); f1 до 1.0 с — рекламна картка, не беремо
FL = {"W": ("f7", 5.2, 7.05, None), "O": ("f7", 7.6, 10.1, None), "T": ("f1", 1.0, 4.4, None), "T2": ("f1", 4.0, 7.2, None), "T3": ("f1", 6.8, 9.95, None),
      "W2": ("f2", 0.05, 2.95, "400:711:220:393"), "FILM": ("f7", 3.2, 5.05, "432:768:200:500"), "PLACE": ("f7", 1.55, 3.05, "460:818:100:462"),
      "REM": ("f7", 10.25, 12.05, "354:630:235:650"), "LIT": ("f7", 12.2, 14.98, "460:818:60:300")}
CZ = {"U1": ("v8", 0.05, 1.75), "U2": ("v9", 2.35, 4.4), "U3": ("v8", 1.86, 3.95), "U4": ("v10", 0.5, 2.85), "A1": ("v9", 4.56, 8.7),
      "H1": ("v9", 8.85, 11.2), "H3": ("v9", 0.05, 2.2), "W1": ("v10", 3.93, 7.8), "W2": ("v8", 10.29, 12.14), "W3": ("v4", 2.33, 6.1),
      "O1": ("v2", 3.2, 6.8), "R1": ("v10", 9.3, 12.5), "R2": ("v5", 8.33, 11.5), "C1": ("v5", 14.0, 20.0), "C2": ("v6", 10.6, 13.6),
      "C3": ("v8", 26.5, 35.0), "C4": ("v6", 6.3, 10.45), "C5": ("v3", 12.9, 14.89), "BL": ("v8", 21.73, 23.9), "BQ": ("v6", 8.1, 9.8), "GR": ("v8", 29.9, 33.0),
      "D1": ("v1", 1.3, 4.5), "D2": ("v4", 14.86, 18.64), "D3": ("v7", 4.83, 8.4), "D4": ("v9", 13.2, 16.5), "P1": ("v12", 5.6, 8.6), "P2": ("v12", 9.2, 13.4)}
SETUP = {"flame": ["W", "O", "W2", "FILM", "PLACE", "REM"], "cozy": ["U1", "U2", "U3", "U4", "W1", "W2", "W3", "O1", "R1"]}
GLOW = {"flame": ["LIT", "T", "T2", "T3"], "cozy": ["C1", "D2", "C4", "P2", "D4", "C3", "D3", "GR", "D1", "C2", "BL", "R2"]}

_vc = G.vchain
def vchain(brand, i, p):
    s = _vc(brand, i, p)
    return s.replace(f"[{i}:v]", f"[{i}:v]crop={p['crop']},", 1) if p.get("crop") else s
G.vchain = vchain

def scene(brand, key):
    if brand == "steam":
        s = G.SA[key]; return G.gpath("steam", s["src"] + ".mp4"), s["a"], s["b"], None
    if brand == "flame":
        f, a, b, c = FL[key]; return G.gpath("flame", f), a, b, c
    f, a, b = CZ[key]; return G.gpath("cozy", f), a, b, None

def piece(brand, key, dur, where, rng, flip=False):
    src, a, b, crop = scene(brand, key)
    if brand == "steam":
        n = b - a; d = min(3.6, max(3.0, n)); p = {"src": src, "a": a, "dur": round(d, 3), "speed": round(n / d, 3)}
    else:
        p = G.take(src, a, b, dur, where, rng, speed_min=0.85)
    assert p and p["dur"] >= 1.5, (brand, key, p)
    p.update(flip=flip, scene=key)
    if crop: p["crop"] = crop
    return p

SEEN = {b: {} for b in ("steam", "flame", "cozy")}
def cut(brand, key, rng):
    """3 сцени, без повтору тієї самої трійки; Flame/Cozy завжди закінчується полум'ям."""
    lab = lambda k: G.SA[k]["label"] if brand == "steam" else scene(brand, k)[0]
    best = None
    for _ in range(300):
        if brand == "steam":
            pool = [x for x in G.SA if x not in ("track", "faucet1", "seat1")]; seq = [key] + rng.sample(pool, 2)
        else:
            glow = [k for k in GLOW[brand] if k != key]; setup = [k for k in SETUP[brand] if k != key]
            seq = [key, rng.choice(glow if key in SETUP[brand] else setup), rng.choice(glow)]
        if len(set(seq)) < 3: continue
        if brand == "steam" and len({lab(k) for k in seq}) < 3: continue
        if brand == "cozy" and len({lab(k) for k in seq}) < 3: continue
        if brand == "flame" and seq[1][0] == "T" and seq[2][0] == "T": continue
        score = SEEN[brand].get(tuple(seq), 0) * 100 + sum(SEEN[brand].get(k, 0) for k in seq[1:])
        if best is None or score < best[0]: best = (score, seq)
    seq = best[1]
    SEEN[brand][tuple(seq)] = SEEN[brand].get(tuple(seq), 0) + 1
    for k in seq[1:]: SEEN[brand][k] = SEEN[brand].get(k, 0) + 1
    durs = [3.0, 2.6, 3.0]
    return [piece(brand, k, durs[j], "start" if j == 0 else ("end" if k == "LIT" else "rand"), rng) for j, k in enumerate(seq)]

def reel(brand, n, d, hh, key, hook, ben, end, track, fn, rng, prev, **extra):
    c = G.CFG[brand]; tg = G.tagset(rng, X.TAGS[brand], prev); prev.append(tg)
    texts = {net: f"{hook}\n{ben}\n👉 {G.utm(c['url'], net, brand, d)}\n{' '.join(tg)}" for net in ("facebook", "youtube", "threads") if net in c["nets"]}
    p = dict(date=d.isoformat(), hour=hh, type="reel", media_kind="video", file=fn, hook=hook, text=f"{hook}\n{ben}\n{X.CTA[brand]}\n{' '.join(tg)}",
             texts_by_network=texts, networks=c["nets"], end_text=end, track=track, first_scene=key, pieces=cut(brand, key, rng), **extra)
    if c["board"]:
        p["pinterest"] = {"boardId": c["board"], "pinTitle": f"{G.clean(hook)} | {c['name']}", "pinLink": G.utm(c["url"], "pinterest", brand, d)}
    return p

def frame(brand, key):
    if key.startswith("photo:"): return {"src": os.path.join(ROOT, key[6:]), "t": 0}
    src, a, b, crop = scene(brand, key); f = {"src": src, "t": round(a + (b - a) * (0.8 if key in ("LIT", "O") else 0.5), 2)}
    if crop: f["crop"] = crop
    return f

def week(brand):
    c = G.CFG[brand]; rng = random.Random("w0123-" + brand); posts = []; prev = []; out = f"media/{brand}/w0123"
    for di in range(7):
        d = START + timedelta(di); prev = prev[-3:]
        for si, hh in enumerate(G.SLOTS_R):
            n = di * 3 + si; key, hook = X.REELS[brand][n]
            posts.append(reel(brand, n, d, hh, key, hook, X.ben(brand, key, n), X.END[brand][n % len(X.END[brand])], c["tracks"][(n + 2) % len(c["tracks"])],
                              f"{out}/reels/r{n + 1:02d}_{d:%m-%d}_{hh[:2]}.mp4", rng, prev))
        for j, hh in enumerate(G.SLOTS_S):
            if j < 2:
                key, st = X.ST_IMG[brand][di * 2 + j]
                posts.append(dict(date=d.isoformat(), hour=hh, type="story", media_kind="image", file=f"{out}/stories/p_{d:%m-%d}_{hh.replace(':', '')}.jpg",
                                  text="", sticker=st, networks=["instagram", "facebook"], frame=frame(brand, key)))
            else:
                key, st = X.ST_VID[brand][di]; P = cut(brand, key, rng); P = [P[0], P[2]]
                posts.append(dict(date=d.isoformat(), hour=hh, type="story", media_kind="video", file=f"{out}/stories/v_{d:%m-%d}_1900.mp4", text="", sticker=st,
                                  networks=["instagram", "facebook"], pieces=P, track=c["tracks"][(di + 4) % len(c["tracks"])]))
        if c["board"]:
            for j, hh in enumerate(["08:00", "12:00", "17:00"]):
                k = di * 3 + j; key, title = X.PINS[brand][k]
                posts.append(dict(date=d.isoformat(), hour=hh, type="pin", media_kind="image", file=f"{out}/pins/pin_{d:%m-%d}_{hh[:2]}.jpg", networks=["pinterest"],
                                  text=f"{title}. {T.PIN_DESC[brand][k % 2]}", overlay=title, frame=frame(brand, key),
                                  pinterest={"boardId": c["board"], "pinTitle": f"{title} | {c['name']}", "pinLink": G.utm(c["url"], "pinterest", brand, d)}))
    return posts

def repl(brand):
    c = G.CFG[brand]; rng = random.Random("r0104-" + brand); prev = []; res = []
    for n, (ds, hh, old, key, hook) in enumerate(X.REPL[brand]):
        d = date.fromisoformat(ds)
        res.append(reel(brand, n, d, hh, key, hook, X.ben(brand, key, n + 3), X.END[brand][(n + 5) % len(X.END[brand])], c["tracks"][(n + 4) % len(c["tracks"])],
                        f"media/{brand}/r0104/r{n + 1:02d}_{d:%m-%d}_{hh[:2]}.mp4", rng, prev, replaces_hook=old,
                        replace_rule="planuvalnyk.md §7: прибрати з існуючого поста слабку мережу, новий рілс на той самий час"))
    return res

def redo(brand):
    c = G.CFG[brand]; rng = random.Random("w0116r-" + brand); prev = []; res = []
    old = json.load(open(f"{ROOT}/projects/week_0116/draft_{brand}.json"))
    for n, (ds, hh, key, hook) in enumerate(X.REDO[brand]):
        q = next(p for p in old if p["type"] == "reel" and (p["date"], p["hour"]) == (ds, hh)); d = date.fromisoformat(ds)
        res.append(reel(brand, n, d, hh, key, hook, X.ben(brand, key, n), X.END[brand][(n + 2) % len(X.END[brand])], q["track"],
                        q["file"].replace("w0116/reels", "w0116r"), rng, prev, old_hook=q["hook"], replaces=f"запис {ds} {hh} у projects/{brand}_w0116/plan.json (ще не заплановано)"))
    for ds, hh, key, st in X.REDO_ST[brand]:
        res.append(dict(date=ds, hour=hh, type="story", media_kind="image", file=f"media/{brand}/w0116r/p_{ds[5:]}_{hh.replace(':', '')}.jpg", text="", sticker=st,
                        networks=["instagram", "facebook"], frame=frame(brand, key), replaces=f"історію {ds} {hh} у projects/{brand}_w0116/plan.json"))
    return res

# картинки: crop + фото
def render_image(brand, p):
    out = os.path.join(ROOT, p["file"]); os.makedirs(os.path.dirname(out), exist_ok=True); f = p["frame"]
    w, h = (1000, 1500) if p["type"] == "pin" else (G.W, G.H)
    tf = G.dt(G.wrap(G.clean(p["overlay"]), 18), 120, 64, box=True) if p["type"] == "pin" else G.dt(G.wrap(G.clean(p["sticker"]), 20), 1180, 66, box=True)
    cr = f"crop={f['crop']}," if f.get("crop") else ""
    ss = [] if f["src"].endswith((".png", ".jpg")) else ["-ss", f"{f['t']:.2f}"]
    G.run(["ffmpeg", "-v", "error", "-y", *ss, "-i", f["src"], "-frames:v", "1", "-vf",
           f"{cr}scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1," + ",".join(tf) + ",format=yuvj420p", "-q:v", "3", out])
G.render_image = render_image

def used_before():
    u = set(json.load(open(f"{ROOT}/projects/week_0116/used_hooks_before.json")))
    st = set()
    for f in ("week_0116", "week_1220"):
        for x in os.listdir(f"{ROOT}/projects/{f}"):
            if x.startswith(("draft_", "val_")):
                for p in json.load(open(f"{ROOT}/projects/{f}/{x}")):
                    if p.get("hook"): u.add(p["hook"])
                    if p.get("sticker"): st.add(p["sticker"])
    for b in ("steam", "flame", "cozy", "galaxy"):
        for f in (f"{b}_jan", f"{b}_w0109", f"{b}_w0102"):
            q = f"{ROOT}/projects/{f}/plan.json"
            if os.path.exists(q): u |= {p["hook"] for p in json.load(open(q))["posts"] if p.get("hook")}
    u |= {p["phrase"] for p in json.load(open(f"{ROOT}/projects/tiktok2_steam/plan_full.json")) if p["n"] <= 147}
    n = lambda s: {G.clean(x).lower() for x in s}
    return n(u), n(st)

def check(A):
    used, stk = used_before(); seen = {}
    redo_ok = {G.clean(h).lower() for b in X.REDO for *_, h in X.REDO[b]}
    for name, posts in A.items():
        b = name.split("_")[0]; last = {}
        for p in sorted(posts, key=lambda p: (p["date"], p["hour"])):
            if p.get("hook"):
                h = G.clean(p["hook"]).lower(); assert h not in used or h in redo_ok, ("вже був", name, h)
                assert h not in seen, ("повтор", h); seen[h] = 1
            if p.get("sticker"): assert G.clean(p["sticker"]).lower() not in stk, ("історія вже була", p["sticker"])
            for t in (p.get("hook"), p.get("end_text"), p.get("sticker"), p.get("overlay")):
                if not t: continue
                t = G.clean(t).lower(); d = date.fromisoformat(p["date"])
                assert t not in last or (d - last[t]).days >= 3, (name, t, d); last[t] = d
            for x in p.get("pieces", []):
                assert x["dur"] >= 1.5
                bs = G.shots(x["src"]); a, e = x["a"], x["a"] + x["dur"] * x["speed"]
                assert not [c for c in bs if a + 0.02 < c < e - 0.02], (name, x)

if __name__ == "__main__":
    A = {}
    for b in ("steam", "flame", "cozy"): A[b + "_w0123"] = week(b)
    for b in ("steam", "flame", "cozy"): A[b + "_r0104"] = repl(b)
    for b in ("flame", "cozy"): A[b + "_w0116r"] = redo(b)
    check(A)
    for k, v in A.items():
        json.dump(v, open(f"{HERE}/draft_{k}.json", "w"), indent=1, ensure_ascii=False); print(k, len(v), flush=True)
    if sys.argv[1:] == ["render"]:
        with ThreadPoolExecutor(4) as ex:
            r = list(ex.map(lambda j: G.render_post(*j), [(k.split("_")[0], p) for k, v in A.items() for p in v]))
        print("rendered", len(r), flush=True)
