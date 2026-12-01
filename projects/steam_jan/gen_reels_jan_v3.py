#!/usr/bin/env python3
"""Steam Cleaner, 02.01–08.01.2027 — ПЕРЕРОБКА v3 (01.12, 2-й ❌ власниці:
«не все по 1 секунді, 1 секунді, 1 секунді»). Сцени, хуки, треки — як у v2 (gen_reels_jan_v2.py); змінено РИТМ:
 * у кожному рілсі різна довжина кадрів: перший (хук) — уся дія «брудно → чисто» в реальній швидкості (~2.7–3.2 с),
   далі чергуються ДОВГІ (2.4–2.8 с, видно всю дію) і КОРОТКІ акценти (1.4–1.6 с, лише результат);
 * 3 різні ритм-схеми по черзі, щоб рілси не були однакові;
 * пришвидшення ≤ 1.25× (було 1.5–1.7×), жоден шматок не виходить за межі своєї сцени (без спалахів).
Склейки, як і раніше, на удари треку."""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen_reels_jan_v2 as V2
BC = V2.BC
H, L, S = "H", "L", "S"
RHYTHM = [[H, S, L, S, L], [H, L, S, L], [H, S, S, L, S], [H, L, L, S]]


def dur(kind, n):
    return {"H": min(n, 3.2), "L": min(n, max(2.2, n / 1.12)), "S": 1.5}[kind]


def spec3(n, fn):
    sp = V2.spec(n, fn)
    rh = RHYTHM[(n - 1) % len(RHYTHM)]
    sp["pieces"] = sp["pieces"][:len(rh)]
    sp["durs"] = [dur(k, p["b"] - p["a"]) for k, p in zip(rh, sp["pieces"])] + [2.0]
    sp["max_speed"] = 1.25
    return sp


if __name__ == "__main__":
    plan = json.load(open(os.path.join(HERE, "plan.json")))
    reels = [p for p in plan["posts"] if p["type"] == "reel"]
    only = [int(x) for x in sys.argv[1:]]
    jobs = [(i + 1, os.path.basename(p["file"])) for i, p in enumerate(reels) if not only or i + 1 in only]
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda j: BC.render(spec3(*j), V2.BEATS), jobs):
            cs = r["cuts"]; print("OK", r["out"][-20:], r["dur"], [round(b - a, 2) for a, b in zip(cs, cs[1:])], flush=True)
