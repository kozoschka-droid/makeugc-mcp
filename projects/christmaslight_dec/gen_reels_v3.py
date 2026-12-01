#!/usr/bin/env python3
"""Christmas Wall Lights, 02–24.12 — ПЕРЕРОБКА v3 (01.12, 2-й ❌ власниці: «не все по 1 секунді»).
Кадри, хуки, треки — як у v2 (gen_reels_v2.py); змінено РИТМ:
 * різна довжина кадрів: довгий кадр-хук (до 3.6 с, у реальній швидкості) / довгий «вау» (3–3.4 с) / короткі акценти (1.5 с);
 * 3 ритм-схеми по черзі; довгі кадри подовжуються лише в межах того самого суцільного кліпу (файли без внутрішніх склейок);
 * без пришвидшення (≤1.0×)."""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen_reels_v2 as V2
BC = V2.BC
# суцільні кліпи (scene-detect 0.12: без внутрішніх склейок), тривалість 5.05 с
NOCUT = {"L01", "L06", "L11", "L12", "L14", "L15", "L16", "L18", "L19", "L20", "L21", "L25", "L26"}
# внутрішні склейки (scene-detect 0.12) — шматок не має їх перетинати (інакше спалах < 1 с)
CUTS = {"L05": [2.29], "L09": [3.0, 6.04, 9.04, 12.08], "L10": [3.83], "L17": [4.25]}
RHYTHM = {2: [[3.6, 1.5, 3.0, 2.4], [2.6, 3.4, 1.5, 2.6]], 3: [[3.2, 1.5, 3.0, 1.5, 2.4], [2.6, 1.5, 1.5, 3.2, 2.4]]}


def extend(p, want):
    src = os.path.basename(p["src"])[:-4]
    nxt = [c for c in CUTS.get(src, []) if c > p["a"] + 0.1]
    if nxt and p["b"] > nxt[0] - 0.08: p = dict(p, b=round(nxt[0] - 0.08, 2))
    n = p["b"] - p["a"]
    if want > n and src in NOCUT:
        b = min(5.0, p["a"] + want + 0.2); a = max(0.0, b - want - 0.2)
        return dict(p, a=round(a, 2), b=round(b, 2), keep_start=True)
    return dict(p, keep_start=True)


def build3(reels):
    out = []
    for s in V2.build(reels):
        k = len(s["pieces"]) - 1
        rh = RHYTHM[k][(s["n"] - 1) % 2]
        s["pieces"] = [extend(p, d) for p, d in zip(s["pieces"], rh)]
        s["end"] = extend(s["end"], rh[-1])
        s["durs"] = [min(d, p["b"] - p["a"]) for p, d in zip(s["pieces"], rh)] + [min(rh[-1], s["end"]["b"] - s["end"]["a"])]
        s["max_speed"] = 1.0
        if s["mstart"] + sum(s["durs"]) + 0.8 > V2.BEATS[s["track"]]["dur"]:   # довші кадри -> трек може закінчитись
            tr, ms = next(t for t in V2.TR[s["n"] % len(V2.TR):] + V2.TR if t[1] + sum(s["durs"]) + 0.8 < V2.BEATS[t[0]]["dur"])
            s.update(track=tr, music=V2.MUS + tr, mstart=ms)
        out.append(s)
    return out


if __name__ == "__main__":
    plan = json.load(open(os.path.join(HERE, "plan.json")))
    reels = [p for p in plan["posts"] if p["type"] == "reel"]
    specs = build3(reels); only = [int(x) for x in sys.argv[1:]]
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda s: BC.render(s, V2.BEATS), [s for s in specs if not only or s["n"] in only]):
            cs = r["cuts"]; print("OK", r["out"][-20:], r["dur"], [round(b - a, 2) for a, b in zip(cs, cs[1:])], flush=True)
