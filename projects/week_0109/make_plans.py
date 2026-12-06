#!/usr/bin/env python3
"""Збирає projects/<бренд>_<період>/plan.json для Планувальника з draft_<бренд>.json.
Аргумент: SHA коміту з медіа (url = raw.githubusercontent.com/.../<SHA>/<file>)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../.."))
sys.path.insert(0, HERE); import gen
sha = sys.argv[1]
OUT = {"steam": "steam_w0109", "flame": "flame_w0109", "cozy": "cozy_w0109", "galaxy": "galaxy_w0102"}
for b, folder in OUT.items():
    c = gen.CFG[b]; posts = json.load(open(f"{HERE}/draft_{b}.json")); res = []
    for p in posts:
        q = {k: v for k, v in p.items() if k not in ("pieces", "frame", "track")}
        q["url"] = f"https://raw.githubusercontent.com/kozoschka-droid/makeugc-mcp/{sha}/{p['file']}"
        res.append(q)
    d0 = res[0]["date"]; d1 = res[-1]["date"]
    plan = {"brand": b, "metricool_brand_id": c["mb"], "timezone": "America/Chicago", "period": f"{d0}..{d1}",
            "media_commit": sha, "status": "awaiting_dyrektor_check", "do_not_schedule_before_approval": True,
            "reel_networks": c["nets"], "story_networks": ["instagram", "facebook"], "pinterest_board_id": c["board"],
            "notes": "Монтажер 06.12 (projects/week_0109/gen.py). Рілси: text = IG/TikTok (CTA бренду); texts_by_network — FB/YouTube/Threads з прямим посиланням і UTM; "
                     "pinterest.pinLink з UTM. type=pin — додаткові піни (3/день, разом з рілсами 6/день). end_text — фраза в кадрі наприкінці (чергується).",
            "posts": res}
    os.makedirs(f"{ROOT}/projects/{folder}", exist_ok=True)
    json.dump(plan, open(f"{ROOT}/projects/{folder}/plan.json", "w"), indent=1, ensure_ascii=False)
    print(folder, len(res))
