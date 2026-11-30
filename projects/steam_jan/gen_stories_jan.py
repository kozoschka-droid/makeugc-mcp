#!/usr/bin/env python3
"""Steam Cleaner: історії 02.01–08.01.2027 у затвердженому стилі «стікери» — 09:00 і 13:00 фото (gen_stories_v2.py),
19:00 відео (gen_vstories_v2.py). Грудневі файли імпортуються як текст, змінюються лише дати/папка, плюс:
- свята минули -> святкових фото/заголовків немає (xmas=False для всіх днів);
- «free US shipping» прибрано (не підтверджений факт), замість нього «water only»;
- відео: кожен шматок обрізається до однієї сцени сирого відео (snap з gen_reels.py) — без спалахів < 1 с."""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
DEC = "date(2026, 12, 2) + timedelta(k) for k in range(31)"
JAN = "date(2027, 1, 2) + timedelta(k) for k in range(7)"
O_OLD, O_NEW = 'O = "media/steam/stories_v2/"', 'O = "media/steam/stories_jan/"'

def run(path, extra=()):
    src = open(path).read()
    assert DEC in src and O_OLD in src
    src = src.replace(DEC, JAN).replace(O_OLD, O_NEW).replace('"free US shipping"', '"water only"')
    for a, b in extra:
        assert a in src, a; src = src.replace(a, b)
    exec(compile(src, path, "exec"), {"__file__": path, "__name__": "__main__"})

what = sys.argv[1] if len(sys.argv) > 1 else "all"; del sys.argv[1:]   # грудневі main() читають argv як фільтр дат
if what in ("all", "photo"):
    run(ROOT + "/projects/steam_dec/gen_stories_v2.py",
        [('fmts = ["title", "faq", "poll", "chat"', 'fmts = ["chat", "list", "title", "faq", "poll", "quote", "title", "faq", "poll", "chat"')])
if what in ("all", "video"):
    sys.path.insert(0, ROOT + "/projects/steam_dec")
    import gen_reels as G
    run(ROOT + "/projects/steam_dec/gen_vstories_v2.py",
        [('("holiday mess? done", "water only")', '("kitchen reset? done", "water only")'),
         ("setsar=1,fps=30[c{k}]", "setsar=1,fps=30,setpts=PTS-STARTPTS[c{k}]"),   # без білого першого кадру
         ("dur = round(min(e - s, 2.8), 2)", "s, e = __import__('gen_reels').snap(v, s, e); dur = round(min(e - s, 2.8), 2)")])
