#!/usr/bin/env python3
"""Монтажер, 19.12.2026 (позачерговий запуск, на основі week_0109/gen.py):
  Steam / Flame / Cozy: 16.01–22.01.2027 (09–15.01 уже змонтовано 06.12), Galaxy: 09.01–22.01.2027 (14 днів; w0102 закінчується 08.01).
  + Valentine-набір Flame/Cozy/Galaxy (7 коротких рілсів на бренд, з 25.12, без Christmas) — режим val.
  Santa / Christmas Lights — сезон закінчується 24.12, монтаж не потрібен.
На бренд: 21 рілс (10/14/19), 21 історія (09/13 — фото, 19 — відео), 21 додатковий пін (Pinterest 6/день разом із рілсами).
Правила (agents/reports/*/2026-12-06.md):
  * Steam — структура FB-переможців: 3 довгі кадри ≥3 с (9–11 с), перший — бруд крупно, хук grime/grease/stubborn, музика ≈ −16 LUFS, peak ≤ −1.5 dB;
  * Flame — перший кадр дія (вода/олія/плівка), конкретна картинка, #fyp, без 🥹-шаблону;
  * Cozy — лише сирі відео Cozy (assets/fireplace/raw), не Flame; перші 3 с — рух/зміна кольору полум'я;
  * Galaxy — перший кадр: стеля вже в зірках; хуки сон/кімната/підліток; без свят (сцени з ялинкою/Сантою/подарунками виключено вручну).
  * кожен шматок — у межах ОДНІЄЇ сцени сирого відео, ≥ 1.5 с; текст у кадрі не повторюється частіше ніж раз на 3 дні.
Запуск: python3 gen.py plan|render [brand ...];  python3 gen.py val|valrender"""
import json, os, random, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../.."))
sys.path.insert(0, HERE)
import texts as T

FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FONT2 = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
W, H = 1080, 1920
MUS = ROOT + "/assets/music/"
SLOTS_R, SLOTS_S = ["10:00", "14:00", "19:00"], ["09:00", "13:00", "19:00"]
FLAME_URL = "https://luvinor.store/products/new-flame-aromatherapy-machine-colorful-essential-oil-diffuser-home-large-fog-volume-flame-humidifier-3d-flame-fireplace-machine"

CFG = {
 "steam":  dict(start=date(2027, 1, 16), days=7, mb="7798482", raw=ROOT + "/assets/steam/raw/", out="media/steam/w0116",
                nets=["facebook", "instagram", "threads", "pinterest", "tiktok", "youtube"], board="272890127360447057",
                url="https://luvinor.store/products/handheld-steam-cleaner", name="Handheld Steam Cleaner",
                tracks=[("t07_tiktok_7318_c.mp3", 0.0), ("t13_tiktok_1293762064.mp3", 2.0), ("t09_tiktok_7318_e.mp3", 0.0),
                        ("t04_tiktok_992951993.mp3", 4.9), ("t14_tiktok_654462780.mp3", 0.0), ("t11_arabic_original.mp3", 0.0),
                        ("t07_tiktok_7318_c.mp3", 30.0)]),
 "flame":  dict(start=date(2027, 1, 16), days=7, mb="7726937", raw=ROOT + "/assets/flame/raw/", out="media/flame/w0116",
                nets=["facebook", "instagram", "pinterest", "tiktok", "youtube"], board="905927349984171958",
                url=FLAME_URL, name="Flame Fireplace Diffuser",
                tracks=[("t06_tiktok_7318_b.mp3", 2.25), ("t05_tiktok_7318_a.mp3", 0.0), ("t10_anastasia_original.mp3", 0.0),
                        ("t13_tiktok_1293762064.mp3", 0.0), ("t09_tiktok_7318_e.mp3", 9.0), ("t14_tiktok_654462780.mp3", 0.0),
                        ("t04_tiktok_992951993.mp3", 0.5)]),
 "cozy":   dict(start=date(2027, 1, 16), days=7, mb="8247119", raw=ROOT + "/assets/fireplace/raw/", out="media/cozy/w0116",
                nets=["facebook", "instagram", "threads"], board=None, url=FLAME_URL, name="Cozy Fireplace Diffuser",
                tracks=[("t10_anastasia_original.mp3", 0.0), ("t06_tiktok_7318_b.mp3", 2.25), ("t13_tiktok_1293762064.mp3", 0.0),
                        ("t05_tiktok_7318_a.mp3", 0.0), ("t14_tiktok_654462780.mp3", 0.0), ("t09_tiktok_7318_e.mp3", 9.0),
                        ("t11_arabic_original.mp3", 0.0)]),
 "galaxy": dict(start=date(2027, 1, 9), days=14, mb="7681513", raw=ROOT + "/assets/galaxy/raw/", out="media/galaxy/w0109",
                nets=["facebook", "instagram", "pinterest", "tiktok", "youtube"], board="1123859350703296654",
                url="https://luvinor.store/products/sky-projector-lamp", name="Galaxy Star Projector",
                tracks=[("t06_tiktok_7318_b.mp3", 2.25), ("t10_anastasia_original.mp3", 0.0), ("t05_tiktok_7318_a.mp3", 0.0),
                        ("t13_tiktok_1293762064.mp3", 0.0), ("t14_tiktok_654462780.mp3", 0.0), ("t04_tiktok_992951993.mp3", 0.5),
                        ("t09_tiktok_7318_e.mp3", 9.0)]),
}

# ---------- сцени ----------
_SH = {}
def shots(path):
    """Межі кадрів сирого відео (scene detect 0.3)."""
    if path not in _SH:
        r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-vf", "select='gt(scene,0.3)',showinfo", "-f", "null", "-"],
                           capture_output=True, text=True).stderr
        c = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", r)]
        d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]))
        _SH[path] = [0.0] + c + [d]
    return _SH[path]

def inner(path, a, b):
    """Найдовший відрізок [a,b], що не перетинає склейку."""
    bs = shots(path); best = None
    for x, y in zip(bs, bs[1:]):
        s, e = max(a, x + 0.06), min(b, y - 0.06)
        if e - s > 0 and (best is None or e - s > best[1] - best[0]): best = (s, e)
    return best

def take(path, a, b, dur, where, rng, speed_max=1.15, speed_min=0.88):
    """Шматок тривалістю dur з одного кадру; where: start|end|mid|rand. Повертає dict або None."""
    s, e = inner(path, a, b); n = e - s
    sp = min(speed_max, max(speed_min, n / dur)) if n < dur else 1.0
    if n < dur * sp: dur = n / sp
    if dur < 1.5: return None
    src = dur * sp
    st = {"start": s, "end": e - src, "mid": s + (n - src) / 2, "rand": s + rng.uniform(0, n - src)}[where]
    return {"src": path, "a": round(st, 3), "dur": round(dur, 3), "speed": round(sp, 3)}

# Steam: білий список кадр-за-кадром (projects/steam_jan/scenes_whitelist.json)
WL = json.load(open(ROOT + "/projects/steam_jan/scenes_whitelist.json")); SA = {x["id"]: x for x in WL["action"]}
# Flame: ті самі перевірені відкривачі/полум'я, що в flame_jan (без ялинки)
F_OPEN = {"W": ("f7", 5.2, 7.05), "O": ("f7", 7.2, 9.9), "P": ("f7", 3.2, 5.05), "T": ("f7", 12.2, 15.0)}  # T: полум'я запускається в темряві (f2 має ялинку на фоні — у січні не беремо)
F_FLAME = [("f1", 1.0, 3.9), ("f1", 3.9, 6.8), ("f1", 6.8, 10.0), ("f7", 12.2, 15.0)]
# Cozy (assets/fireplace/raw, переглянуто контактним аркушем): полум'я/зміна кольору та підготовка; v2 ≥7.5 с — ялинка, не беремо
C_OPEN = [("v3", 12.83, 14.95), ("v5", 14.0, 20.0), ("v6", 10.6, 15.8), ("v8", 26.5, 35.0), ("v10", 15.0, 24.0),
          ("v1", 1.3, 4.5), ("v4", 14.8, 18.7), ("v7", 4.8, 8.4), ("v9", 12.4, 16.5), ("v12", 6.0, 13.4), ("v6", 6.3, 10.5),
          ("v10", 9.3, 15.0)]
C_BODY = [("v8", 4.0, 10.2), ("v10", 3.9, 7.8), ("v9", 4.5, 8.7), ("v2", 3.13, 6.8), ("v4", 2.27, 6.17), ("v7", 2.07, 4.13),
          ("v5", 8.3, 12.0), ("v8", 12.2, 14.33), ("v12", 3.56, 5.0), ("v8", 10.23, 12.2)]
C_EXT = {"v1": ".mov"}
# Galaxy: сирі = відео минулих постів бренду в Metricool (листопад), старий текст угорі обрізаємо (crop y≥260).
# 19.12: у f7 0–5 с і 10–15 с та f2–f6 на фоні ялинка → для січня/Valentine лише f7 5–10 с (вода/олія) і f1 (полум'я, без ялинки)
F_OPEN = {"W": ("f7", 5.2, 7.05), "O": ("f7", 7.2, 9.9), "T": ("f1", 0.2, 3.3)}
F_FLAME = [("f1", 0.2, 3.3), ("f1", 3.3, 6.5), ("f1", 6.5, 9.9), ("f1", 1.5, 5.0)]
G = json.load(open(ROOT + "/projects/week_0109/galaxy_scenes.json"))  # {"open": [[file,a,b],...], "body": [...]} — відібрано вручну

def gpath(brand, f):
    c = CFG[brand]
    if brand == "flame": return c["raw"] + f + ".mp4"
    if brand == "cozy": return c["raw"] + f + C_EXT.get(f, ".mp4")
    return c["raw"] + f

def pre(brand):
    return "crop=574:1020:73:260," if brand == "galaxy" else ""

# ---------- допоміжне ----------
def clean(t):
    t = re.sub(r"[^\x20-\x7E’…–—°]", "", t)
    return re.sub(r"\s+", " ", t).strip()

def wrap(t, n):
    words, lines, cur = t.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > n: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    if cur: lines.append(cur)
    return lines

def tagset(rng, pool, prev, k=5):
    for _ in range(200):
        s = rng.sample(pool, k)
        if not any(set(s) == set(p) for p in prev): return s
    return s

def utm(url, net, brand, d):
    return f"{url}?utm_source={net}&utm_medium=social&utm_campaign={brand}_{d.strftime('%Y%m%d')}"

# ---------- план ----------
def build(brand):
    c = CFG[brand]; rng = random.Random("w0116-" + brand)
    reels_src = {"steam": T.STEAM_REELS, "flame": T.FLAME_REELS, "cozy": [(None, h) for h in T.COZY_REELS],
                 "galaxy": [(None, h) for h in T.GALAXY_REELS]}[brand]
    ben = {"steam": T.STEAM_BEN, "flame": T.FLAME_BEN, "cozy": T.COZY_BEN, "galaxy": T.GALAXY_BEN}[brand]
    cta = {"steam": T.STEAM_CTA, "flame": T.FLAME_CTA, "cozy": T.COZY_CTA, "galaxy": T.GALAXY_CTA}[brand]
    endl = {"steam": T.STEAM_END, "flame": T.FLAME_END, "cozy": T.COZY_END, "galaxy": T.GALAXY_END}[brand]
    tags = {"steam": T.STEAM_TAGS, "flame": T.FLAME_TAGS, "cozy": T.COZY_TAGS, "galaxy": T.GALAXY_TAGS}[brand]
    stx = {"steam": T.STEAM_STORIES, "flame": T.FLAME_STORIES, "cozy": T.COZY_STORIES, "galaxy": T.GALAXY_STORIES}[brand]
    posts, prev_tags, day_tags = [], [], []
    g_open = G["open"][:]; rng.shuffle(g_open); c_open = C_OPEN[:]; rng.shuffle(c_open)
    for di in range(c["days"]):
        d = c["start"] + timedelta(di)
        prev_tags, day_tags = day_tags, []
        for si, hh in enumerate(SLOTS_R):
            n = di * 3 + si
            key, hook = reels_src[n]
            P = []
            if brand == "steam":  # 3 довгі кадри ≥3 с
                ids = [key]
                pool = [x for x in SA if SA[x]["label"] != SA[key]["label"] and x not in ("track", "faucet1", "seat1")]
                while len(ids) < 3:
                    x = rng.choice(pool)
                    if SA[x]["label"] not in {SA[i]["label"] for i in ids}: ids.append(x)
                for i in ids:
                    s = SA[i]; nn = s["b"] - s["a"]; dur = min(3.6, max(3.0, nn)); sp = round(nn / dur, 3)
                    P.append({"src": gpath(brand, s["src"] + ".mp4"), "a": s["a"], "dur": round(dur, 3), "speed": sp, "flip": False})
            elif brand == "flame":
                seq = [F_OPEN[key]]
                if key == "P": seq.append(F_OPEN["W"])
                f1 = F_FLAME[n % 4]; seq.append(f1)
                if len(seq) < 3: seq.append(F_FLAME[(n + 2) % 4])
                for j, (f, a, b) in enumerate(seq):
                    p = take(gpath(brand, f), a, b, 3.0 if j else 2.6, "start" if j == 0 else "rand", rng, speed_min=0.85)
                    p["flip"] = j > 0 and rng.random() < 0.4; P.append(p)
            elif brand == "cozy":
                op = c_open[n % len(c_open)]
                p = take(gpath(brand, op[0]), op[1], op[2], 3.0, "start", rng); p["flip"] = False; P.append(p)
                b = C_BODY[(n * 3) % len(C_BODY)]
                p = take(gpath(brand, b[0]), b[1], b[2], 2.4, "rand", rng); p["flip"] = n % 2 == 1; P.append(p)
                e = c_open[(n + 5) % len(c_open)]
                p = take(gpath(brand, e[0]), e[1], e[2], 2.8, "rand", rng); p["flip"] = n % 3 == 0; P.append(p)
            else:  # galaxy
                bath = [x for x in g_open if x in G["open_bath"]]; room = [x for x in g_open if x not in G["open_bath"]]
                op = bath[n % len(bath)] if "Bath" in hook else room[n % len(room)]
                p = take(gpath(brand, op[0]), op[1], op[2], 2.8, "start", rng); p["flip"] = False; P.append(p)
                bodies = rng.sample(G["body"], 2)
                for b in bodies:
                    p = take(gpath(brand, b[0]), b[1], b[2], 2.2, "rand", rng); p["flip"] = rng.random() < 0.3; P.append(p)
                e = room[(n + 5) % len(room)]
                p = take(gpath(brand, e[0]), e[1], e[2], 2.4, "mid", rng); p["flip"] = n % 3 == 0; P.append(p)
            assert all(P) and all(x["dur"] >= 1.5 for x in P), (brand, n)
            tg = tagset(rng, tags, prev_tags); day_tags.append(tg)
            b1 = ben[n % len(ben)] if brand != "steam" else ben[n]
            text = f"{hook}\n{b1}\n{cta}\n{' '.join(tg)}"
            texts = {}
            for net in ("facebook", "youtube", "threads"):
                if net in c["nets"]:
                    texts[net] = f"{hook}\n{b1}\n👉 {utm(c['url'], net, brand, d)}\n{' '.join(tg)}"
            fn = f"{c['out']}/reels/r{n + 1:02d}_{d:%m-%d}_{hh[:2]}.mp4"
            post = dict(date=d.isoformat(), hour=hh, type="reel", media_kind="video", file=fn, hook=hook, text=text,
                        texts_by_network=texts, networks=c["nets"], end_text=endl[n % len(endl)],
                        track=c["tracks"][n % len(c["tracks"])], pieces=P)
            if c["board"]:
                post["pinterest"] = {"boardId": c["board"], "pinTitle": f"{clean(hook)} | {c['name']}",
                                     "pinLink": utm(c["url"], "pinterest", brand, d)}
            posts.append(post)
        # історії: 09 фото, 13 фото, 19 відео (IG+FB)
        for j, hh in enumerate(SLOTS_S):
            k = di * 3 + j; st = stx[k]
            reel = [p for p in posts if p["type"] == "reel"][di * 3 + j]
            if j < 2:
                pc = reel["pieces"][1 if j == 0 else -1]
                fn = f"{c['out']}/stories/p_{d:%m-%d}_{hh.replace(':', '')}.jpg"
                posts.append(dict(date=d.isoformat(), hour=hh, type="story", media_kind="image", file=fn, text="", sticker=st,
                                  networks=["instagram", "facebook"], frame={"src": pc["src"], "t": round(pc["a"] + pc["dur"] * pc["speed"] * 0.6, 2)}))
            else:
                src = reel["pieces"]
                pcs = [dict(src[0], dur=min(src[0]["dur"], 3.0)), dict(src[-1], dur=min(src[-1]["dur"], 3.0))]
                fn = f"{c['out']}/stories/v_{d:%m-%d}_{hh.replace(':', '')}.mp4"
                posts.append(dict(date=d.isoformat(), hour=hh, type="story", media_kind="video", file=fn, text="", sticker=st,
                                  networks=["instagram", "facebook"], pieces=pcs, track=c["tracks"][(k + 3) % len(c["tracks"])]))
        # додаткові піни (3/день; разом із 3 рілсами = 6 пінів/день/бренд)
        if c["board"]:
            for j, hh in enumerate(["08:00", "12:00", "17:00"]):
                k = di * 3 + j
                reel = [p for p in posts if p["type"] == "reel"][di * 3 + (j + 1) % 3]
                pc = reel["pieces"][(j + 1) % len(reel["pieces"])]
                title = T.PINS[brand][k]
                fn = f"{c['out']}/pins/pin_{d:%m-%d}_{hh[:2]}.jpg"
                posts.append(dict(date=d.isoformat(), hour=hh, type="pin", media_kind="image", file=fn, networks=["pinterest"],
                                  text=f"{title}. {T.PIN_DESC[brand][k % len(T.PIN_DESC[brand])]}",
                                  pinterest={"boardId": c["board"], "pinTitle": f"{title} | {c['name']}",
                                             "pinLink": utm(c["url"], "pinterest", brand, d)},
                                  overlay=title, frame={"src": pc["src"], "t": round(pc["a"] + pc["dur"] * pc["speed"] * 0.5, 2)}))
    return posts

# ---------- рендер ----------
def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr[-2000:])

def dt(lines, y0, fs, t0=None, t1=None, box=False, font=FONT, gap=1.25):
    out = []
    en = "" if t0 is None else f":enable='between(t,{t0:.2f},{t1:.2f})'"
    for k, ln in enumerate(lines):
        fd, p = tempfile.mkstemp(suffix=".txt"); os.write(fd, ln.encode()); os.close(fd)
        st = ("box=1:boxcolor=white@0.94:boxborderw=26:fontcolor=black" if box else
              "fontcolor=white:borderw=6:bordercolor=black@0.85:shadowx=3:shadowy=3:shadowcolor=black@0.5")
        out.append(f"drawtext=fontfile={font}:textfile={p}:fontsize={fs}:{st}:x=(w-text_w)/2:y={int(y0 + k * fs * (1.7 if box else gap))}{en}")
    return out

def vchain(brand, i, p):
    flip = ",hflip" if p.get("flip") else ""
    return (f"[{i}:v]{pre(brand)}setpts=(PTS-STARTPTS)/{p['speed']},trim=duration={p['dur']},setpts=PTS-STARTPTS,"
            f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}{flip},setsar=1,fps=30,format=yuv420p[v{i}]")

def render_video(brand, p, story=False):
    out = os.path.join(ROOT, p["file"]); os.makedirs(os.path.dirname(out), exist_ok=True)
    P = p["pieces"]; cmd = ["ffmpeg", "-v", "error", "-y"]
    for x in P: cmd += ["-ss", f"{x['a']:.3f}", "-t", f"{x['dur'] * x['speed'] + 0.15:.3f}", "-i", x["src"]]
    total = round(sum(x["dur"] for x in P), 3)
    tr, ms = p["track"]
    cmd += ["-ss", f"{ms:.2f}", "-i", MUS + tr]
    fc = [vchain(brand, i, x) for i, x in enumerate(P)]
    fc.append("".join(f"[v{i}]" for i in range(len(P))) + f"concat=n={len(P)}:v=1:a=0[c]")
    if story:
        tf = dt(wrap(clean(p["sticker"]), 20), 1180, 66, box=True)
    else:
        te = total - 2.2
        tf = dt(wrap(clean(p["hook"]), 18), 250, 78, 0, te) + dt(wrap(clean(p["end_text"]), 18), 250, 78, te, total + 1)
    fc.append("[c]" + ",".join(tf) + "[vo]")
    fc.append(f"[{len(P)}:a]aresample=44100,loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=in:d=0.15,"
              f"afade=t=out:st={max(0, total - 0.6):.2f}:d=0.6[ao]")
    cmd += ["-filter_complex", ";".join(fc), "-map", "[vo]", "-map", "[ao]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22",
            "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ar", "44100",
            "-movflags", "+faststart", "-t", f"{total:.3f}", out]
    run(cmd); return out

def render_image(brand, p):
    out = os.path.join(ROOT, p["file"]); os.makedirs(os.path.dirname(out), exist_ok=True)
    f = p["frame"]
    if p["type"] == "pin":
        w, h = 1000, 1500
        tf = dt(wrap(clean(p["overlay"]), 18), 120, 64, box=True)
    else:
        w, h = W, H
        tf = dt(wrap(clean(p["sticker"]), 20), 1180, 66, box=True)
    vf = (f"{pre(brand)}scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1," + ",".join(tf))
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{f['t']:.2f}", "-i", f["src"], "-frames:v", "1", "-vf", vf, "-q:v", "3", out])
    return out

def render_post(brand, p):
    out = os.path.join(ROOT, p["file"])
    if os.path.exists(out) and os.path.getsize(out) > 1000: return p["file"]
    if p["media_kind"] == "image": render_image(brand, p)
    else: render_video(brand, p, story=p["type"] == "story")
    return p["file"]

# ---------- перевірки ----------
def check(brand, posts):
    used = set(json.load(open(os.environ.get("USED_HOOKS", HERE + "/used_hooks_before.json"))))
    hooks = [p["hook"] for p in posts if p["type"] == "reel"]
    N = CFG[brand]["days"] * 3
    assert len(set(hooks)) == N, "повтор хука"
    rep = [h for h in hooks if h in used]; assert not rep, rep
    st = [p["sticker"] for p in posts if p["type"] == "story"]; assert len(set(st)) == N, "повтор історії"
    # текст у кадрі: жодна фраза не повторюється частіше ніж раз на 3 дні
    seen = {}
    for p in posts:
        for t in [p.get("hook"), p.get("end_text"), p.get("sticker"), p.get("overlay")]:
            if not t: continue
            t = clean(t).lower(); d = date.fromisoformat(p["date"])
            if t in seen: assert (d - seen[t]).days >= 3, (brand, t, d)
            seen[t] = d
    caps = [p["text"] for p in posts if p["type"] == "reel"]; assert len(set(caps)) == N
    for p in posts:
        for x in p.get("pieces", []): assert x["dur"] >= 1.5
    return True

# ---------- Valentine-набір (з 25.12, без Christmas) ----------
VAL_DATES = [date(2026, 12, 25), date(2026, 12, 28), date(2026, 12, 31), date(2027, 1, 3), date(2027, 1, 6),
             date(2027, 1, 9), date(2027, 1, 12)]
VAL_HOUR = "14:00"  # пропозиція: замінити рілс 14:00 у ці дні (Планувальник, після ✅ Директора)

def build_val(brand):
    c = CFG[brand]; rng = random.Random("val-" + brand); posts = []
    cta = {"flame": T.FLAME_CTA, "cozy": T.COZY_CTA, "galaxy": T.GALAXY_CTA}[brand]
    endl = {"flame": T.FLAME_END, "cozy": T.COZY_END, "galaxy": T.GALAXY_END}[brand]
    room = [x for x in G["open"] if x not in G["open_bath"]]
    for n, d in enumerate(VAL_DATES):
        item = T.VAL[brand][n]; P = []
        if brand == "flame":
            key, hook = item
            seq = [F_OPEN[key], F_FLAME[(n + 1) % 4], F_FLAME[(n + 3) % 4]]
            for j, (f, a, b) in enumerate(seq):
                p = take(gpath(brand, f), a, b, 2.6 if j == 0 else 2.4, "start" if j == 0 else "rand", rng, speed_min=0.85)
                p["flip"] = j == 2 and n % 2 == 0; P.append(p)
        elif brand == "cozy":
            hook = item
            for j, (f, a, b) in enumerate([C_OPEN[(n * 2) % len(C_OPEN)], C_BODY[(n * 3 + 1) % len(C_BODY)], C_OPEN[(n * 2 + 7) % len(C_OPEN)]]):
                p = take(gpath(brand, f), a, b, 2.6 if j == 0 else 2.4, "start" if j == 0 else "rand", rng)
                p["flip"] = j == 1 and n % 2 == 1; P.append(p)
        else:
            hook = item
            op = room[(n * 3) % len(room)]
            p = take(gpath(brand, op[0]), op[1], op[2], 2.6, "start", rng); p["flip"] = False; P.append(p)
            for b in rng.sample(G["body"], 2):
                p = take(gpath(brand, b[0]), b[1], b[2], 2.4, "rand", rng); p["flip"] = rng.random() < 0.3; P.append(p)
        assert all(P) and all(x["dur"] >= 1.5 for x in P), (brand, n)
        tg = rng.sample(T.VAL_TAGS[brand], 5); b1 = T.VAL_BEN[brand][n % 3]
        texts = {net: f"{hook}\n{b1}\n👉 {utm(c['url'], net, brand + '_val', d)}\n{' '.join(tg)}"
                 for net in ("facebook", "youtube", "threads") if net in c["nets"]}
        post = dict(date=d.isoformat(), hour=VAL_HOUR, type="reel", media_kind="video", replaces="рілс 14:00 цього дня",
                    file=f"media/{brand}/val/val{n + 1:02d}_{d:%m-%d}.mp4", hook=hook, text=f"{hook}\n{b1}\n{cta}\n{' '.join(tg)}",
                    texts_by_network=texts, networks=c["nets"], end_text=T.VAL_END[brand][n],
                    track=c["tracks"][(n + 2) % len(c["tracks"])], pieces=P)
        if c["board"]:
            post["pinterest"] = {"boardId": c["board"], "pinTitle": f"{clean(hook)} | {c['name']}",
                                 "pinLink": utm(c["url"], "pinterest", brand + "_val", d)}
        posts.append(post)
    used = set(json.load(open(HERE + "/used_hooks_before.json")))
    assert not [p["hook"] for p in posts if p["hook"] in used]
    return posts

if __name__ == "__main__":
    mode = sys.argv[1]; brands = sys.argv[2:] or list(CFG)
    if mode.startswith("val"):
        for b in (sys.argv[2:] or ["flame", "cozy", "galaxy"]):
            posts = build_val(b); json.dump(posts, open(os.path.join(HERE, f"val_{b}.json"), "w"), indent=1, ensure_ascii=False)
            print(b, "val", len(posts), flush=True)
            if mode == "valrender":
                with ThreadPoolExecutor(4) as ex: list(ex.map(lambda p: render_post(b, p), posts))
        sys.exit(0)
    for b in brands:
        posts = build(b); check(b, posts)
        json.dump(posts, open(os.path.join(HERE, f"draft_{b}.json"), "w"), indent=1, ensure_ascii=False)
        print(b, len(posts), "posts OK", flush=True)
        if mode == "render":
            with ThreadPoolExecutor(4) as ex:
                for r in ex.map(lambda p: render_post(b, p), posts): pass
            print(b, "rendered", flush=True)
