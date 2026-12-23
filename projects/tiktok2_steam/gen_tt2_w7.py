#!/usr/bin/env python3
"""steam_tt2, 7-й тиждень: 12.01–18.01.2027 — 21 відео БЕЗ звуку (Монтажер 20.12).
Той самий метод, що gen_tt2.py (білий список сцен, ритм-схеми, без музики), але 21 НОВА фраза;
жодна не збігається з фразами 01–28.12 і з хуками основного Steam (reels_dec, reels_jan, week_0109, week_0116, week_1220).
Відео tt2_127…tt2_147 дописуються в plan.json / plan_full.json (старі 126 не змінюються).
Запуск: python3 gen_tt2_w7.py plan | render"""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen_tt2 as G

NEW = {
    "oven": ["Oven glass, mid-January"], "oven2": ["Rack shadow, now visible"], "toilet": ["Under the rim, steamed"],
    "grout": ["Grout by the tub"], "grout2": ["Grout, before and during"], "hood": ["Hood grease, week three"],
    "burner1": ["Burner ring, no soak"], "burner2": ["Burner cap crust, loosened"], "micro": ["Microwave ceiling drips"],
    "drain1": ["Drain ring, close-up"], "drain2": ["Sink drain, honest view"], "fridge": ["Fridge seal folds"],
    "handle1": ["Fridge handle, cleaned"], "knob": ["Knob edges, steamed"], "seat2": ["Car seat, juice spill"],
    "glass": ["Shower glass, soap film"], "faucet2": ["Faucet base, white crust"], "cooktop": ["Cooktop, Sunday night"],
    "door": ["Cabinet door, near the stove"], "tile": ["Backsplash dots, gone"], "ovenwipe": ["Oven glass, final wipe"],
}

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "plan"
    full = os.path.join(HERE, "plan_full.json"); old = json.load(open(full))
    if mode == "plan":
        old = [p for p in old if p["n"] <= 126]
        prev = {p["phrase"].lower() for p in old}
        G.PHRASES = NEW; G.START = date(2027, 1, 12); G.DAYS = 7
        G.TWINS["ovenwipe"] = "oven2"
        posts = G.build_plan()
        assert not ({p["phrase"].lower() for p in posts} & prev)
        for f in ("projects/week_0116/draft_steam.json", "projects/week_1220/draft_steam.json"):
            wk = json.load(open(os.path.join(G.ROOT, f)))
            assert not ({p["phrase"].lower() for p in posts} & {r["hook"].lower() for r in wk if r["type"] == "reel"})
        for i, p in enumerate(posts):
            p["n"] = 127 + i
            p["file"] = f"{G.OUT}/tt2_{p['n']:02d}_{p['date'][5:]}_{p['time_chicago'][:2]}.mp4"
        allp = old + posts
        json.dump(allp, open(full, "w"), ensure_ascii=False, indent=1)
        json.dump([{k: p[k] for k in ("date", "time_chicago", "file", "caption")} for p in allp],
                  open(os.path.join(HERE, "plan.json"), "w"), ensure_ascii=False, indent=1)
        print(len(posts), "new posts; total", len(allp))
    else:
        todo = [p for p in old if p["n"] >= 127]
        with ThreadPoolExecutor(2) as ex:
            for f, d in ex.map(G.render, todo): print("OK", f, d, flush=True)
