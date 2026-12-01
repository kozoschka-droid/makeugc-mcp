#!/usr/bin/env python3
"""Формує projects/<folder>/plan.json (формат як у steam_jan) з draft_<brand>.json. Аргумент: SHA коміту з медіа."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("RAW", "")
import gen_all as G
sha = sys.argv[1]
TREE = set(subprocess.check_output(["git", "ls-tree", "-r", "--name-only", sha, "media/"], cwd=os.path.dirname(os.path.abspath(__file__))+"/../..").decode().split())
RAWURL = "https://raw.githubusercontent.com/kozoschka-droid/makeugc-mcp/%s/" % sha
for b, c in G.CFG.items():
    posts = G.build(b)
    out = []
    for p in posts:
        q = {k: p[k] for k in ("date", "hour", "type", "media_kind", "file")}
        q["url"] = RAWURL + p["file"]
        if p["type"] == "reel":
            q["hook"] = p["hook"]; q["opener"] = p["opener"]
        else:
            q["sticker"] = p["story_text"]
        q["text"] = p["text"]; q["networks"] = p["networks"]
        assert p["file"] in TREE, p["file"]
        out.append(q)
    plan = {"brand": b, "metricool_brand_id": c["mb"], "timezone": "America/Chicago",
            "period": "%s..%s" % (c["start"], c["end"]), "media_commit": sha, "status": "awaiting_approval",
            "do_not_schedule_before_approval": True, "reel_networks": c["nets"], "story_networks": ["instagram", "facebook"],
            "pinterest_board_id": c["board"], "pinterest_link": c["link"],
            "notes": "Рілси: перший кадр — вау-момент, хук = кадр; шматки ≥1.5 с у межах однієї сцени. Threads у Santa/Lights/Galaxy не включено (authentication failure в Metricool). Не чіпати пости до 01.12 включно.",
            "posts": out}
    d = os.path.join(G.ROOT, "projects", c["folder"]); os.makedirs(d, exist_ok=True)
    json.dump(plan, open(os.path.join(d, "plan.json"), "w"), indent=1, ensure_ascii=False)
    print(b, len(out), os.path.join("projects", c["folder"], "plan.json"))
