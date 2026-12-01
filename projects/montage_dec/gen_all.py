#!/usr/bin/env python3
"""Монтажер 01.12: рілси + історії для Santa, Christmas Lights (02–24.12), Galaxy (02.12–01.01), Cozy (02–08.01.2027).
Сирі відео: RAW=<dir> з підпапками santa/ galaxy/ cozy/ (відео минулих постів Metricool) і lights/ (Google Drive), music/ (Drive Luvinor/Music).
Правила: перший кадр — вау/дія; хук відповідає кадру; кожен шматок — в межах ОДНІЄЇ сцени, ≥1.5 с;
старий вшитий текст: santa/galaxy — обрізаємо верх, cozy — розмита смуга під новим хуком.
Використання: RAW=... python3 gen_all.py plan|render [brand] ; scenes.json — з scdet (threshold 8)."""
import json, os, random, re, subprocess, sys, tempfile
from datetime import date, timedelta
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hooks as H

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../.."))
RAW = os.environ.get("RAW", "")
SC = json.load(open(os.path.join(HERE, "scenes.json")))
FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
W, Hh = 720, 1280

def S(src, i):  # (file, start, end) of scene i
    a, b = SC[src]["scenes"][i]; return (src, a, b)

# ---- сцени-відкривачі (перевірено по кадру +0.3 с) і тіла ----
OPEN = {
 "santa": {"santa": [S("santa/s01.mp4",3), S("santa/s02.mp4",0), S("santa/s02.mp4",1), S("santa/s04.mp4",1), S("santa/s05.mp4",3),
                     S("santa/s06.mp4",3), S("santa/s07.mp4",1), S("santa/s07.mp4",3), S("santa/s08.mp4",0), S("santa/s08.mp4",3),
                     S("santa/s10.mp4",2), S("santa/s11.mp4",2), S("santa/s12.mp4",2), S("santa/s12.mp4",3)],
           "gnome": [S("santa/s03.mp4",1), S("santa/s03.mp4",2), S("santa/s03.mp4",3), S("santa/s09.mp4",0), S("santa/s09.mp4",2), S("santa/s09.mp4",3)]},
 "galaxy": {"sky": [S("galaxy/g01.mp4",3), S("galaxy/g02.mp4",2), S("galaxy/g03.mp4",3), S("galaxy/g04.mp4",3), S("galaxy/g06.mp4",2),
                    S("galaxy/g09.mp4",2), S("galaxy/g09.mp4",3), S("galaxy/g01.mp4",3), S("galaxy/g12.mp4",2),
                    S("galaxy/g12.mp4",3), S("galaxy/g13.mp4",3), S("galaxy/g14.mp4",2), S("galaxy/g14.mp4",3), S("galaxy/g15.mp4",3), S("galaxy/g15.mp4",5)]},
 "christmaslight": {"lit": [("lights/l01.mp4",3.0,6.0), ("lights/l01.mp4",12.1,15.0), ("lights/l07.mp4",0,5.0), ("lights/l09.mp4",0,5.0),
                            ("lights/l11.mp4",0,5.0), ("lights/l15.mp4",0,5.0), ("lights/l21.mp4",0,5.0), ("lights/l23.mp4",0,5.0),
                            ("lights/l26.mp4",0,5.0), ("lights/l13.mp4",0,5.0)],
                    "action": [("lights/l01.mp4",0,3.0), ("lights/l19.mp4",0,5.0), ("lights/l17.mp4",0,3.8), ("lights/l18.mp4",0,5.0),
                               ("lights/l05.mp4",0,5.0), ("lights/l14.mp4",0,5.0)]},
 "cozy": {"flame": [S("cozy/c01.mp4",0), S("cozy/c03.mp4",2), S("cozy/c04.mp4",0), S("cozy/c06.mp4",2),
                    S("cozy/c08.mp4",2), S("cozy/c09.mp4",3), S("cozy/c11.mp4",0), S("cozy/c11.mp4",3), S("cozy/c12.mp4",2),
                    S("cozy/c13.mp4",1), S("cozy/c15.mp4",1), S("cozy/c15.mp4",2), S("cozy/c18.mp4",0), S("cozy/c20.mp4",3)]},
}
XMAS = {"galaxy/g01.mp4":[0,1], "galaxy/g02.mp4":[1], "galaxy/g06.mp4":[0,3], "galaxy/g09.mp4":[0,1], "galaxy/g10.mp4":[3],
        "galaxy/g13.mp4":[1], "galaxy/g14.mp4":[0], "galaxy/g15.mp4":[0],
        "cozy/c01.mp4":[4], "cozy/c06.mp4":[1], "cozy/c07.mp4":[2], "cozy/c12.mp4":[1], "cozy/c20.mp4":[1], "cozy/c21.mp4":[1],
        "cozy/c05.mp4":[0,1,2], "cozy/c10.mp4":[0,1,2], "cozy/c17.mp4":[0,1,2]}
EXCL = {"cozy/c22.mp4", "cozy/c23.mp4", "cozy/c24.mp4"}   # це історії з іншим макетом тексту
GNOME_SRC = {"santa/s03.mp4", "santa/s09.mp4"}
LIGHTS_BODY = ["lights/%s.mp4" % x for x in ["l02","l03","l04","l06","l08","l10","l12","l16","l20","l22","l24","l25","l05","l18","l17","l14"]]
LIGHTS_END = OPEN["christmaslight"]["lit"]

def body_pool(brand, sub=None, noxmas=False):
    out = []
    if brand == "christmaslight":
        for f in LIGHTS_BODY:
            for a, b in SC[f]["scenes"]:
                if b - a >= 1.7: out.append((f, a, b))
        return out
    pref = {"santa": "santa/", "galaxy": "galaxy/", "cozy": "cozy/"}[brand]
    for f, v in SC.items():
        if not f.startswith(pref) or f in EXCL: continue
        if brand == "santa" and ((f in GNOME_SRC) != (sub == "gnome")): continue
        for i, (a, b) in enumerate(v["scenes"]):
            if b - a < 1.7: continue
            if noxmas and i in XMAS.get(f, []): continue
            out.append((f, a, b))
    return out

def clean(t):  # для вшитого тексту — без емодзі
    t = re.sub(r"[^\x20-\x7E’…–—→]", "", t).replace("→", "->")
    return re.sub(r"\s+", " ", t).strip()

def wrap(t, n=20):
    words, lines, cur = t.split(), [], ""
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) > n and cur: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    if cur: lines.append(cur)
    return lines

def pre(brand, flip):
    if brand in ("santa", "galaxy"):  # старий текст угорі (до ~250 px) — обрізаємо
        f = "crop=574:1020:73:260,scale=%d:%d" % (W, Hh)
    elif brand == "cozy":
        f = "scale=%d:%d,split[a][b];[b]crop=%d:230:0:290,boxblur=28:3,eq=brightness=-0.12[bb];[a][bb]overlay=0:290" % (W, Hh, W)
    else:
        f = "scale=%d:%d" % (W, Hh)
    if flip: f += ",hflip"
    return f + ",setsar=1,fps=30,format=yuv420p"

def text_filters(lines, y0, fs, t0=None, t1=None, box=False, color="white"):
    out = []
    en = "" if t0 is None else ":enable='between(t,%.2f,%.2f)'" % (t0, t1)
    for k, ln in enumerate(lines):
        fd, p = tempfile.mkstemp(suffix=".txt"); os.write(fd, ln.encode()); os.close(fd)
        st = ("box=1:boxcolor=white@0.93:boxborderw=18:fontcolor=black" if box else
              "fontcolor=%s:borderw=4:bordercolor=black@0.85:shadowx=2:shadowy=2:shadowcolor=black@0.6" % color)
        out.append("drawtext=fontfile=%s:textfile=%s:fontsize=%d:%s:x=(w-text_w)/2:y=%d%s" % (FONT, p, fs, st, y0 + k * int(fs * (1.55 if box else 1.22)), en))
    return out

def hook_y(brand): return 330 if brand == "cozy" else 150

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr[-1500:])

def render_video(brand, pieces, flip, lines_main, lines_end, music, out, story=False):
    """pieces: [(src, start, dur)] — кожен у межах однієї сцени."""
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for src, st, du in pieces: cmd += ["-ss", "%.3f" % st, "-t", "%.3f" % du, "-i", os.path.join(RAW, src)]
    total = sum(p[2] for p in pieces)
    msrc, moff = music
    cmd += ["-ss", "%.2f" % moff, "-t", "%.3f" % total, "-i", os.path.join(RAW, msrc)]
    fc = []
    for i in range(len(pieces)):
        fc.append("[%d:v]%s,trim=duration=%.3f,setpts=PTS-STARTPTS[v%d]" % (i, pre(brand, flip), pieces[i][2], i))
    fc.append("".join("[v%d]" % i for i in range(len(pieces))) + "concat=n=%d:v=1:a=0[c]" % len(pieces))
    tf = []
    if story:
        tf += text_filters(lines_main, 760, 50, box=True)
        tf += text_filters(lines_end, 1040, 34, box=True)
    else:
        te = total - 2.0
        tf += text_filters(lines_main, hook_y(brand), 54, 0, te)
        tf += text_filters(lines_end, hook_y(brand), 60, te, total + 1)
    fc.append("[c]" + ",".join(tf) + "[vo]")
    ai = len(pieces)
    fc.append("[%d:a]aresample=44100,afade=t=in:d=0.2,afade=t=out:st=%.2f:d=0.6,volume=0.9[ao]" % (ai, max(0, total - 0.6)))
    cmd += ["-filter_complex", ";".join(fc), "-map", "[vo]", "-map", "[ao]", "-c:v", "libx264", "-preset", "veryfast",
            "-crf", "25", "-maxrate", "1800k", "-bufsize", "3600k", "-profile:v", "high", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-t", "%.3f" % total, out]
    run(cmd)

def render_photo(brand, src, t, flip, lines_main, lines_end, out):
    f = pre(brand, flip).replace(",fps=30", "")
    tf = text_filters(lines_main, 760, 50, box=True) + text_filters(lines_end, 1040, 34, box=True)
    run(["ffmpeg", "-v", "error", "-y", "-ss", "%.2f" % t, "-i", os.path.join(RAW, src), "-frames:v", "1",
         "-filter_complex", "[0:v]%s,%s,scale=1080:1920:flags=lanczos[o]" % (f, ",".join(tf)), "-map", "[o]", "-q:v", "3", out])

# ---- план ----
CFG = {
 "santa": dict(start=date(2026,12,2), end=date(2026,12,24), mb="7741888", folder="santa_dec",
               nets=["facebook","instagram","pinterest","youtube"], board="1084171378987084783",
               link="https://luvinor.store/products/bubble-blowing-santa", cta="🎅 Bubble Blowing Santa — link in bio", end_txt="Link in bio"),
 "christmaslight": dict(start=date(2026,12,2), end=date(2026,12,24), mb="7581386", folder="christmaslight_dec",
               nets=["facebook","instagram","pinterest","tiktok","youtube"], board="887350001521291355",
               link="https://luvinor.store/products/christmas-magic-trail-wall-light-led-cascading-holiday-decor-warm-white-glow-space-saving-wall-decor-easy-wall-placement-1", cta="🎄 Magic Trail Wall Light — link in bio", end_txt="Link in bio"),
 "galaxy": dict(start=date(2026,12,2), end=date(2027,1,1), mb="7681513", folder="galaxy_dec",
               nets=["facebook","instagram","pinterest","tiktok","youtube"], board="1123859350703296654",
               link="https://luvinor.store/products/sky-projector-lamp", cta="🌌 Galaxy Projector — link in bio", end_txt="Link in bio"),
 "cozy": dict(start=date(2027,1,2), end=date(2027,1,8), mb="8247119", folder="cozy_jan",
               nets=["facebook","instagram","threads"], board=None, link=None,
               cta="Comment COZY and I'll send you the link 👇", end_txt="Comment COZY for the link"),
}
SLOTS_R, SLOTS_S = ["10:00","14:00","19:00"], ["09:00","13:00","19:00"]

def days(c):
    d = c["start"]
    while d <= c["end"]: yield d; d += timedelta(1)

def pick_body(rng, pool, n, avoid):
    out = []
    cand = [p for p in pool if (p[0], p[1]) not in avoid]
    rng.shuffle(cand)
    for p in cand:
        if len(out) == n: break
        if out and out[-1][0] == p[0] and abs(out[-1][1] - p[1]) < 0.01: continue
        out.append(p)
    return out

def seg(rng, sc, dur, opener=False):
    f, a, b = sc
    dur = min(dur, b - a - 0.1)
    st = a + 0.05 if opener else a + 0.05 + rng.uniform(0, max(0, (b - a - 0.1) - dur))
    return (f, round(st, 3), round(dur, 3))

def build(brand):
    c = CFG[brand]; rng = random.Random("luvinor-" + brand)
    music_src = sorted(k for k in SC if k.startswith({"santa":"santa/","galaxy":"galaxy/","cozy":"cozy/","christmaslight":"x"}[brand]) and k not in EXCL and SC[k]["dur"] >= 9.5)
    posts = []; n = 0; prev_open = None
    ocyc = {k: v[:] for k, v in OPEN[brand].items()}
    for k in ocyc: rng.shuffle(ocyc[k])
    oi = {k: 0 for k in ocyc}
    hi = {}
    for d in days(c):
        xmas = d <= date(2026, 12, 24)
        for hh in SLOTS_R:
            n += 1
            # категорія відкривача
            if brand == "santa": cat = "gnome" if n % 4 == 2 else "santa"
            elif brand == "christmaslight": cat = "action" if n % 4 == 3 else "lit"
            else: cat = list(ocyc)[0]
            lst = ocyc[cat]
            while True:
                op = lst[oi[cat] % len(lst)]; oi[cat] += 1
                if brand == "galaxy" and not xmas and op[0] in XMAS and SC[op[0]]["scenes"].index([op[1], op[2]]) in XMAS[op[0]] if op[0] in SC and [op[1], op[2]] in SC[op[0]]["scenes"] else False: continue
                if op != prev_open: break
            prev_open = op
            pool = {"santa": H.SANTA if cat == "santa" else H.GNOME,
                    "christmaslight": H.LIGHTS_LIT if cat == "lit" else H.LIGHTS_ACTION,
                    "galaxy": H.GALAXY_GIFT if xmas else H.GALAXY_WINTER, "cozy": H.COZY}[brand]
            key = (brand, cat, xmas); hk = pool[hi.get(key, 0) % len(pool)]; hi[key] = hi.get(key, 0) + 1
            # шматки
            if brand == "christmaslight":
                o = (op[0], op[1] + (0.3 if cat == "lit" else 0.0), op[2])
                pieces = [seg(rng, o, 2.4 if cat == "lit" else 2.8, opener=True)]
                for b in pick_body(rng, body_pool(brand), 2, {(op[0], op[1])}): pieces.append(seg(rng, b, rng.choice([1.8, 2.0, 2.2])))
                e = rng.choice([x for x in LIGHTS_END if x[0] != op[0]]); pieces.append(seg(rng, e, 2.4))
                flip = False
            else:
                pieces = [seg(rng, op, 2.2, opener=True)]
                bp = body_pool(brand, cat, noxmas=(brand == "cozy" or (brand == "galaxy" and not xmas)))
                k = rng.choice([2, 3])
                for b in pick_body(rng, bp, k, {(op[0], op[1])}): pieces.append(seg(rng, b, rng.choice([1.7, 1.9, 2.1])))
                ends = [x for x in OPEN[brand][cat] if (x[0], x[1]) != (op[0], op[1])]
                if brand == "galaxy" and not xmas: ends = [x for x in ends if x[1:] and [x[1], x[2]] in SC[x[0]]["scenes"] and SC[x[0]]["scenes"].index([x[1], x[2]]) not in XMAS.get(x[0], [])]
                pieces.append(seg(rng, rng.choice(ends), 2.2))
                flip = (n % 3 == 0)
            if brand == "christmaslight":
                music = ("music/m%d.mp3" % (1 + n % 5), round(rng.uniform(2, 40), 1))
            else:
                music = (music_src[n % len(music_src)], 0.0)
            if brand == "galaxy": body = H.GALAXY_BODY_GIFT if xmas else H.GALAXY_BODY; tags = H.GALAXY_TAGS_GIFT if xmas else H.GALAXY_TAGS
            else: body = {"santa": H.SANTA_BODY, "christmaslight": H.LIGHTS_BODY, "cozy": H.COZY_BODY}[brand]; tags = {"santa": H.SANTA_TAGS, "christmaslight": H.LIGHTS_TAGS, "cozy": H.COZY_TAGS}[brand]
            text = "%s\n%s\n%s\n%s" % (hk, body[n % len(body)], c["cta"], " ".join(tags[n % len(tags)]))
            fn = "media/%s/reels/r%02d_%s_%s.mp4" % (c["folder"], n, d.strftime("%m-%d"), hh[:2])
            posts.append(dict(date=d.isoformat(), hour=hh, type="reel", media_kind="video", file=fn, hook=hk, text=text,
                              networks=c["nets"], opener="%s@%.2f" % (op[0], op[1]), pieces=pieces, flip=flip, music=music))
        # історії: 09 фото, 13 фото, 19 відео
        sk = "galaxy_gift" if (brand == "galaxy" and xmas) else brand
        st_pool = H.STORY[sk]
        allsc = [x for v in OPEN[brand].values() for x in v]
        if brand == "galaxy" and not xmas: allsc = [x for x in allsc if [x[1], x[2]] not in [SC[x[0]]["scenes"][i] for i in XMAS.get(x[0], [])]]
        for j, hh in enumerate(SLOTS_S):
            sidx = len([p for p in posts if p["type"] == "story"])
            txt = st_pool[sidx % len(st_pool)]
            endt = "COMMENT COZY" if brand == "cozy" else "LINK IN BIO"
            if j < 2:
                scn = allsc[(sidx * 7) % len(allsc)]
                t = round(scn[1] + min(1.2, (scn[2] - scn[1]) / 2), 2)
                fn = "media/%s/stories/p_%s_%s.jpg" % (c["folder"], d.strftime("%m-%d"), hh.replace(":", ""))
                posts.append(dict(date=d.isoformat(), hour=hh, type="story", media_kind="image", file=fn, text="",
                                  networks=["instagram", "facebook"], story_text=txt, src=scn[0], t=t, flip=False, end=endt))
            else:
                a = allsc[(sidx * 5) % len(allsc)]; b = allsc[(sidx * 5 + 3) % len(allsc)]
                pieces = [seg(rng, a, 3.0, opener=True), seg(rng, b, 3.0)]
                music = ("music/m%d.mp3" % (1 + sidx % 5), 10.0) if brand == "christmaslight" else (music_src[sidx % len(music_src)], 0.0)
                fn = "media/%s/stories/v_%s_%s.mp4" % (c["folder"], d.strftime("%m-%d"), hh.replace(":", ""))
                posts.append(dict(date=d.isoformat(), hour=hh, type="story", media_kind="video", file=fn, text="",
                                  networks=["instagram", "facebook"], story_text=txt, pieces=pieces, flip=False, music=music, end=endt))
    return posts

def render_post(brand, p):
    out = os.path.join(ROOT, p["file"]); os.makedirs(os.path.dirname(out), exist_ok=True)
    if os.path.exists(out) and os.path.getsize(out) > 1000: return out
    if p["type"] == "reel":
        render_video(brand, p["pieces"], p["flip"], wrap(clean(p["hook"]), 19), [clean(CFG[brand]["end_txt"])], p["music"], out)
    elif p["media_kind"] == "image":
        render_photo(brand, p["src"], p["t"], p["flip"], wrap(p["story_text"], 22), [p["end"]], out)
    else:
        render_video(brand, p["pieces"], False, wrap(p["story_text"], 22), [p["end"]], p["music"], out, story=True)
    return out

if __name__ == "__main__":
    mode = sys.argv[1]; brands = sys.argv[2:] or list(CFG)
    for b in brands:
        posts = build(b)
        json.dump(posts, open(os.path.join(HERE, "draft_%s.json" % b), "w"), indent=1, ensure_ascii=False)
        print(b, len(posts), "posts")
        if mode == "render":
            only = os.environ.get("ONLY")
            todo = [p for p in posts if not only or p["file"].endswith(tuple(only.split(",")))]
            with ThreadPoolExecutor(4) as ex:
                for r in ex.map(lambda p: render_post(b, p), todo): pass
            print(b, "rendered", len(todo))
