#!/usr/bin/env python3
"""steam_tt2, 6-й тиждень: 05.01–11.01.2027 — 21 відео БЕЗ звуку (Монтажер 19.12).
Той самий метод, що gen_tt2.py (білий список сцен, ритм-схеми, без музики), але 21 НОВА фраза;
жодна не збігається з фразами 01–28.12 і з хуками основного Steam (reels_dec, reels_jan, week_0109).
Відео tt2_106…tt2_126 дописуються в plan.json / plan_full.json (старі 105 не змінюються).
Запуск: python3 gen_tt2_w5.py plan | render"""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen_tt2 as G

NEW = {
    "oven": ["Oven glass, Tuesday edition"], "oven2": ["Can you see the rack now?"], "toilet": ["Rim gunk, steamed"],
    "grout": ["Grout under the mat"], "grout2": ["Grout, week two of January"], "hood": ["Sticky hood, slow melt"],
    "burner1": ["Burner ring rescue"], "burner2": ["Crust on the burner cap"], "micro": ["Soup splatter fix"],
    "drain1": ["Ring around the drain"], "drain2": ["Sink gunk check-in"], "fridge": ["Fridge gasket gunk"],
    "handle1": ["Handle grime, 10 seconds"], "knob": ["Knob gunk, gone"], "seat2": ["Coffee spill on the seat"],
    "glass": ["Shower door haze"], "faucet2": ["Tap base buildup"], "cooktop": ["Cooktop film, wiped"],
    "door": ["Cabinet door film"], "tile": ["Tile splatter, faded"], "ovenwipe": ["Glass you can see through"],
}

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "plan"
    full = os.path.join(HERE, "plan_full.json"); old = json.load(open(full))
    if mode == "plan":
        old = [p for p in old if p["n"] <= 105]
        prev = {p["phrase"].lower() for p in old}
        G.PHRASES = NEW; G.START = date(2027, 1, 5); G.DAYS = 7
        G.TWINS["ovenwipe"] = "oven2"
        posts = G.build_plan()
        assert not ({p["phrase"].lower() for p in posts} & prev)
        wk = json.load(open(os.path.join(G.ROOT, "projects/week_0116/draft_steam.json")))
        assert not ({p["phrase"].lower() for p in posts} & {r["hook"].lower() for r in wk if r["type"] == "reel"})
        for i, p in enumerate(posts):
            p["n"] = 106 + i
            p["file"] = f"{G.OUT}/tt2_{p['n']:02d}_{p['date'][5:]}_{p['time_chicago'][:2]}.mp4"
        allp = old + posts
        json.dump(allp, open(full, "w"), ensure_ascii=False, indent=1)
        json.dump([{k: p[k] for k in ("date", "time_chicago", "file", "caption")} for p in allp],
                  open(os.path.join(HERE, "plan.json"), "w"), ensure_ascii=False, indent=1)
        print(len(posts), "new posts; total", len(allp))
    else:
        todo = [p for p in old if p["n"] >= 106]
        with ThreadPoolExecutor(2) as ex:
            for f, d in ex.map(G.render, todo): print("OK", f, d, flush=True)
