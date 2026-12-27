#!/usr/bin/env python3
"""steam_tt2 (Монтажер 27.12): + 21 нове відео 19–25.01.2027 (tt2_148…168) і ПЕРЕМОНТАЖ tt2_106…147 (05–18.01).
Причина перемонтажу: gen_tt2.build_plan() має сталий seed, тож тижні 6 і 7 вийшли тими самими монтажами, що тиждень 5
(tt2_85…105), лише з іншою фразою. Тут кожна послідовність сцен унікальна серед усіх 168 відео й основного Steam.
Фрази, підписи, дати й назви файлів 106–147 не змінено. Без звуку. Запуск: python3 gen_tt2_w8.py plan | render"""
import json, os, random, sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen_tt2 as G
G.TWINS["ovenwipe"] = "oven2"
FULL = os.path.join(HERE, "plan_full.json")
NEW = [("drain1", "Drain ring, day one"), ("tile", "Splatter behind the pan"), ("glass", "Cloudy glass, one pass"),
       ("oven", "Oven glass, no razor"), ("fridge", "Gasket gunk, zoomed in"), ("seat2", "Back seat spill"),
       ("hood", "Under the hood, literally"), ("grout", "Grout line, slow pass"), ("burner2", "Burner crust, melting"),
       ("faucet2", "Limescale at the base"), ("cooktop", "Pasta water leftovers"), ("toilet", "Bowl line, steamed off"),
       ("knob", "Knob ring, finally"), ("drain2", "Sink strainer spot"), ("door", "Cabinet edge, sticky no more"),
       ("micro", "Soup splash, softened"), ("oven2", "Door window, streak by streak"), ("grout2", "Dark grout, lighter now"),
       ("burner1", "Gas ring, up close"), ("handle1", "Fingerprints, steamed off"), ("tile", "Tile wall, end of month")]

if __name__ == "__main__":
    old = json.load(open(FULL))
    if sys.argv[1] == "plan":
        old = [p for p in old if p["n"] <= 147]; keep = [p for p in old if p["n"] <= 105]; redo = [p for p in old if p["n"] >= 106]
        prev = {p["phrase"].lower() for p in old}
        main = set()
        for f in ("week_0116/draft_steam", "week_1220/draft_steam", "week_0123/draft_steam_w0123", "week_0123/draft_steam_r0104"):
            main |= {p["hook"].lower() for p in json.load(open(f"{G.ROOT}/projects/{f}.json")) if p.get("hook")}
        assert len({x[1].lower() for x in NEW}) == 21 and not ({x[1].lower() for x in NEW} & (prev | main))
        for i, (hid, ph) in enumerate(NEW):
            d = date(2027, 1, 19) + timedelta(i // 3); hh = G.SLOTS[i % 3]; n = 148 + i
            redo.append({"n": n, "date": d.isoformat(), "time_chicago": hh, "file": f"{G.OUT}/tt2_{n}_{d:%m-%d}_{hh[:2]}.mp4", "phrase": ph,
                         "caption": f"{ph}\n{G.BODY}\n{G.TAGS[(i * 5 + i // 3 + 2) % len(G.TAGS)]}", "audio": "none", "pieces": [{"scene": hid}]})
        rnd = random.Random("tt2-w8"); main_seqs, _ = G.main_combos(); pairs = {s[:2] for s in main_seqs}
        core = lambda p: tuple(x["scene"] for x in p["pieces"] if x["scene"] != "end")
        used = {core(p) for p in keep}; ids = list(G.SC); lab = lambda s: G.SC[s]["label"]
        for i, p in enumerate(redo):
            hid = p["pieces"][0]["scene"]
            for k in range(3000):
                rh = [r for r in G.RHYTHMS if "TWIN" not in r][(i + i // 3 + k // 500) % 6]
                seq = [hid]
                for _ in rh[1:]: seq.append(rnd.choice([x for x in ids if lab(x) not in {lab(y) for y in seq}]))
                t = tuple(seq)
                if t not in used and t not in main_seqs and t[:2] not in pairs and not any(t[:3] == u[:3] for u in used): break
            else: raise SystemExit("немає унікальної послідовності")
            used.add(t); P = [G.piece(s, k, rnd) for s, k in zip(seq, rh)]
            if i % 5 in (1, 3): P.append({"src": G.END["src"], "a": G.END["a"], "speed": 1.0, "dur": round(G.END["b"] - G.END["a"], 2), "scene": "end"})
            p["pieces"] = P; p["rhythm"] = "".join(k[0] for k in rh)
        allp = keep + redo; seqs = [core(p) for p in redo]; assert len(set(seqs)) == 63
        json.dump(allp, open(FULL, "w"), ensure_ascii=False, indent=1)
        json.dump([{k: p[k] for k in ("date", "time_chicago", "file", "caption")} for p in allp], open(os.path.join(HERE, "plan.json"), "w"), ensure_ascii=False, indent=1)
        print("redo", len(redo) - 21, "new 21 total", len(allp))
    else:
        with ThreadPoolExecutor(2) as ex:
            for f, d in ex.map(G.render, [p for p in old if p["n"] >= 106]): print("OK", f, d, flush=True)
