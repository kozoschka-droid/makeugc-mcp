#!/usr/bin/env python3
"""plan.json для Планувальника (Монтажер 27.12). Аргумент: SHA коміту з медіа.
Нові плани: <бренд>_w0123, <бренд>_r0104. Перероблені записи (redoItems) замінюються прямо у <бренд>_w0116/plan.json."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../.."))
sys.path.insert(0, HERE); sys.path.insert(0, ROOT + "/projects/week_0116")
import gen as G
sha = sys.argv[1]; URL = f"https://raw.githubusercontent.com/kozoschka-droid/makeugc-mcp/{sha}/"
CFG = json.load(open(ROOT + "/agents/brands.json"))["brands"]
def rows(n):
    return [dict({k: v for k, v in p.items() if k not in ("pieces", "frame", "track")}, url=URL + p["file"]) for p in json.load(open(f"{HERE}/draft_{n}.json"))]
def dump(f, o): os.makedirs(os.path.dirname(f), exist_ok=True); json.dump(o, open(f, "w"), indent=1, ensure_ascii=False)
for b in ("steam", "flame", "cozy"):
    prev = json.load(open(f"{ROOT}/projects/{b}_w0116/plan.json"))
    for kind in ("w0123", "r0104"):
        r = rows(f"{b}_{kind}")
        plan = {k: v for k, v in prev.items() if k not in ("posts",)}
        plan.update(period=f"{r[0]['date']}..{r[-1]['date']}", media_commit=sha, status="awaiting_dyrektor_check", do_not_schedule_before_approval=True,
                    notes=("Монтажер 27.12 (projects/week_0123/gen.py). Рілси: text = IG/TikTok; texts_by_network — FB/YouTube/Threads з посиланням і UTM; pinterest.pinLink з UTM. type=pin — додаткові піни."
                           if kind == "w0123" else "Монтажер 27.12: ЗАМІНА слабких рілсів 04–08.01 (replaces_hook = запланований рілс). Правило — planuvalnyk.md §7."), posts=r)
        dump(f"{ROOT}/projects/{b}_{kind}/plan.json", plan); print(b, kind, len(r))
for b in ("flame", "cozy"):
    f = f"{ROOT}/projects/{b}_w0116/plan.json"; plan = json.load(open(f)); n = 0
    for q in rows(f"{b}_w0116r"):
        i = [i for i, p in enumerate(plan["posts"]) if (p["type"], p["date"], p["hour"]) == (q["type"], q["date"], q["hour"])]
        assert len(i) == 1; q["revised"] = "27.12: перероблено з redoItems (хук = кадр)"; plan["posts"][i[0]] = q; n += 1
    dump(f, plan); print(b, "w0116 revised", n)
