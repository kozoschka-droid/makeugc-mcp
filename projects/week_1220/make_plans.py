#!/usr/bin/env python3
"""plan.json для Планувальника (Монтажер 20.12). Аргумент: SHA коміту з медіа."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../.."))
sys.path.insert(0, os.path.join(ROOT, "projects/week_0116")); import gen  # CFG брендів (week_0116/gen.py)
sha = sys.argv[1]
JOBS = [("steam", "steam", "steam_r1227"), ("flame", "flame", "flame_r1227"), ("cozy", "cozy", "cozy_r1227"),
        ("galaxy", "galaxy", "galaxy_r1227"), ("flame", "flame_redo", "flame_w0109r")]
for b, kind, folder in JOBS:
    c = gen.CFG[b]; posts = json.load(open(f"{HERE}/draft_{kind}.json")); res = []
    for p in posts:
        q = {k: v for k, v in p.items() if k not in ("pieces", "frame", "track")}
        q["url"] = f"https://raw.githubusercontent.com/kozoschka-droid/makeugc-mcp/{sha}/{p['file']}"
        res.append(q)
    if kind == "flame_redo":
        notes = ("ЗАМІНА відео у вже поставлених рілсах Flame 09–15.01 (flame_w0109): на фоні старих була ялинка (у січні = Christmas). "
                 "Той самий слот і той самий підпис (3 хуки змінено — old_hook). Для кожного поста: updateScheduledPost — новий медіа (+текст, якщо є old_hook); "
                 "uuid лишається, нічого не видаляти. 09.01 і 12.01 14:00 не чіпати — там Valentine-набір.")
    else:
        notes = ("Тижнева ЗАМІНА слабких слотів 27.12–03.01 (agents/planuvalnyk.md §7, ≤30% рілсів бренду, 6 з 24). replaces_hook — який уже запланований рілс замінюємо "
                 "(той самий date/hour). Прибрати з нього слабку мережу (updateScheduledPost), створити новий рілс на цей час; нічого не видаляти; слоти в найближчі 24 год не чіпати. "
                 "Аналітика: agents/reports/<бренд>/2026-12-20.md (гілка claude/brave-dirac-slley4). Історії не чіпати.")
    plan = {"brand": b, "metricool_brand_id": c["mb"], "timezone": "America/Chicago", "period": f"{res[0]['date']}..{res[-1]['date']}",
            "media_commit": sha, "status": "awaiting_dyrektor_check", "do_not_schedule_before_approval": True,
            "reel_networks": c["nets"], "pinterest_board_id": c["board"], "notes": notes, "posts": res}
    os.makedirs(f"{ROOT}/projects/{folder}", exist_ok=True)
    json.dump(plan, open(f"{ROOT}/projects/{folder}/plan.json", "w"), indent=1, ensure_ascii=False)
    print(folder, len(res))
