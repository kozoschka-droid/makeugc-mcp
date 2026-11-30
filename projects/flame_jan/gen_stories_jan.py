#!/usr/bin/env python3
"""Flame Fireplace: історії 02.01–08.01.2027 — 09:00 і 13:00 фото, 19:00 відео, тим самим стилем, що й грудень
(projects/flame_dec/gen_stories.py імпортується як текст, змінюються лише дати і папка). Свята минули ->
лише фото p11–p20 (без ялинки) і відео f1 (без ялинки). Цін не пишемо. CTA — Link in bio."""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
SRC = ROOT + "/projects/flame_dec/gen_stories.py"
src = open(SRC).read()
src = src[:src.index('if __name__ == "__main__":')]
DEC = "date(2026,12,2)+timedelta(k) for k in range(31)"
assert src.count(DEC) == 2
src = src.replace(DEC, "date(2027,1,2)+timedelta(k) for k in range(7)")
src = src.replace('O = ROOT + "/media/flame/stories_dec/"', 'O = ROOT + "/media/flame/stories_jan/"')
src = src.replace("st = VST[i % len(VST)]", "st = VST[(i + 3) % len(VST)]")   # інший порядок стилів, ніж 02–08.12
ns = {"__file__": SRC, "__name__": "flame_stories_jan"}
exec(compile(src, SRC, "exec"), ns)
os.makedirs(ns["O"], exist_ok=True)
what = sys.argv[1] if len(sys.argv) > 1 else "all"
if what in ("all", "photo"):
    cs, ps = ns["photo_specs"](); print(len(cs) + len(ps), "photo stories", flush=True)
    for s in cs: ns["cards"].build(s)
    for s in ps: ns["pstory"].build(s)
if what in ("all", "video"):
    vs = ns["video_specs"](); print(len(vs), "video stories", flush=True)
    for s in vs: ns["vstory"].build(s)
