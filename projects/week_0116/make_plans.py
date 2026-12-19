#!/usr/bin/env python3
"""Збирає plan.json для Планувальника з draft_<бренд>.json і val_<бренд>.json (Монтажер 19.12).
Аргумент: SHA коміту з медіа (url = raw.githubusercontent.com/.../<SHA>/<file>)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../.."))
sys.path.insert(0, HERE); import gen
sha = sys.argv[1]
JOBS = [("steam", "draft", "steam_w0116"), ("flame", "draft", "flame_w0116"), ("cozy", "draft", "cozy_w0116"),
        ("galaxy", "draft", "galaxy_w0109"), ("flame", "val", "flame_val"), ("cozy", "val", "cozy_val"), ("galaxy", "val", "galaxy_val")]
for b, kind, folder in JOBS:
    c = gen.CFG[b]; posts = json.load(open(f"{HERE}/{kind}_{b}.json")); res = []
    for p in posts:
        q = {k: v for k, v in p.items() if k not in ("pieces", "frame", "track")}
        q["url"] = f"https://raw.githubusercontent.com/kozoschka-droid/makeugc-mcp/{sha}/{p['file']}"
        res.append(q)
    notes = ("Монтажер 19.12 (projects/week_0116/gen.py). Рілси: text = IG/TikTok (CTA бренду); texts_by_network — FB/YouTube/Threads з прямим посиланням і UTM; "
             "pinterest.pinLink з UTM. type=pin — додаткові піни (3/день, разом з рілсами 6/день). end_text — фраза в кадрі наприкінці (чергується).")
    if kind == "val":
        notes = ("Valentine-набір (пропозиція, без Christmas): 7 коротких рілсів 7–7.5 с. Кожен ЗАМІНЮЄ вже запланований рілс 14:00 у свою дату "
                 "(updateScheduledPost: новий медіа+текст, uuid лишається; не видаляти). Дати 25.12, 28.12, 31.12, 03.01, 06.01, 09.01, 12.01.")
    plan = {"brand": b, "metricool_brand_id": c["mb"], "timezone": "America/Chicago", "period": f"{res[0]['date']}..{res[-1]['date']}",
            "media_commit": sha, "status": "awaiting_dyrektor_check", "do_not_schedule_before_approval": True,
            "reel_networks": c["nets"], "story_networks": ["instagram", "facebook"], "pinterest_board_id": c["board"],
            "notes": notes, "posts": res}
    os.makedirs(f"{ROOT}/projects/{folder}", exist_ok=True)
    json.dump(plan, open(f"{ROOT}/projects/{folder}/plan.json", "w"), indent=1, ensure_ascii=False)
    print(folder, len(res))
