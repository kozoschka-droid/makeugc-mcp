#!/usr/bin/env python3
"""steam_tt2, 5-й тиждень: 29.12.2026–04.01.2027 — 21 відео БЕЗ звуку (Монтажер 06.12).
Той самий метод, що gen_tt2.py (білий список сцен, ритм-схеми, без музики), але 21 НОВА фраза;
жодна не збігається з фразами 01–28.12 і з хуками основного Steam (reels_dec, reels_jan, week_0109).
Відео тт2_85…тт2_105 дописуються в plan.json / plan_full.json (старі 84 не змінюються).
Запуск: python3 gen_tt2_w5.py plan | render"""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen_tt2 as G

NEW = {
    "oven": ["Oven door, year-end edition"], "oven2": ["Last grime of 2026"], "toilet": ["Toilet rim, no brush"],
    "grout": ["Grout before guests"], "grout2": ["New Year grout reset"], "hood": ["Hood filter grease"],
    "burner1": ["Holiday cooking aftermath"], "burner2": ["Burner after the feast"], "micro": ["Leftovers splatter fix"],
    "drain1": ["Post-party sink check"], "drain2": ["Drain gunk, year's end"], "fridge": ["Fridge seal, fresh start"],
    "handle1": ["Handles everyone touched"], "knob": ["Knob grease after holidays"], "seat2": ["Road trip car seat"],
    "glass": ["Shower glass, new year clear"], "faucet2": ["Faucet crust, January fix"], "cooktop": ["Cooktop after New Year's Eve"],
    "door": ["Cabinet grease, wiped clean"], "tile": ["Backsplash after the feast"], "ovenwipe": ["One wipe, clear glass"],
}

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "plan"
    full = os.path.join(HERE, "plan_full.json"); old = json.load(open(full))
    if mode == "plan":
        old = [p for p in old if p["n"] <= 84]
        prev = {p["phrase"].lower() for p in old}
        G.PHRASES = NEW; G.START = date(2026, 12, 29); G.DAYS = 7
        G.TWINS["ovenwipe"] = "oven2"
        posts = G.build_plan()
        assert not ({p["phrase"].lower() for p in posts} & prev)
        wk = json.load(open(os.path.join(G.ROOT, "projects/week_0109/draft_steam.json")))
        assert not ({p["phrase"].lower() for p in posts} & {r["hook"].lower() for r in wk if r["type"] == "reel"})
        for i, p in enumerate(posts):
            p["n"] = 85 + i
            p["file"] = f"{G.OUT}/tt2_{p['n']:02d}_{p['date'][5:]}_{p['time_chicago'][:2]}.mp4"
        allp = old + posts
        json.dump(allp, open(full, "w"), ensure_ascii=False, indent=1)
        json.dump([{k: p[k] for k in ("date", "time_chicago", "file", "caption")} for p in allp],
                  open(os.path.join(HERE, "plan.json"), "w"), ensure_ascii=False, indent=1)
        print(len(posts), "new posts; total", len(allp))
    else:
        todo = [p for p in old if p["n"] >= 85]
        with ThreadPoolExecutor(2) as ex:
            for f, d in ex.map(G.render, todo): print("OK", f, d, flush=True)
