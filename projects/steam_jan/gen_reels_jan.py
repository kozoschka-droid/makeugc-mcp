#!/usr/bin/env python3
"""Steam Cleaner: 21 рілс 02.01–08.01.2027 (3/день 10/14/19 America/Chicago). Лише монтаж, без публікації.
Свята минули -> без святкових хуків/кадрів (HOLI, UNBOX, XMAS_END не використовуються).
Хуки — з GEN/NEWYEAR_SAFE, без повторів хуків 25.12–01.01 (беруться з фактичного грудневого reels_plan.json).
Правило аналітики 27.11: перший кадр — лише «брудний» крупний план зі STRONG, і він відповідає хуку."""
import json, os, random, sys
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../steam_dec"))
import gen_reels as G  # noqa: E402  (грудневий файл не змінюється, лише імпорт)

ROOT = G.ROOT
G.O = ROOT + "/media/steam/reels_jan/"          # render() пише в G.O
os.makedirs("/tmp/claude-0", exist_ok=True)      # render() кладе туди проєкти для editor/reel.py

# Уточнена відповідність хук -> перший кадр (перевірено по кадрах сирих відео):
# s2 0-3 / s5 6.2-9 — скло духовки в жирі, s3 0-3 — мікрохвильовка, s3 3-6 — злив раковини,
# s4 0-3 — пляма на сидінні авто, s6 0-4 і s4 9-12 — конфорки, s6 11-15 — ручка шафки в патьоках.
# Хуки, для яких немає «брудного» STRONG-кадру (range hood, fridge seal, grout, backsplash, faucet,
# shower glass, bathroom), у січні не беремо.
G.HOOK_CLIP = {"oven door": ("s2",0,3), "Car seat": ("s4",0,3), "Sink drain": ("s3",3,6), "Microwave": ("s3",0,3),
               "Burners": ("s4",9,12), "Cabinet handles": ("s6",11,15), "Kitchen reset": ("s6",0,4)}
assert all(c in G.STRONG for c in G.HOOK_CLIP.values())

# 21 хук у порядку публікації. 02–03.01 — вихідні, 04.01 — понеділок.
JAN_HOOKS = [
    "Weekend reset in 10 minutes ⏱", "Your oven door can look like this 👀", "Hot steam > scrubbing 💪",          # 02.01 сб
    "Gross → fresh in seconds ✨", "Car seat stain? Not anymore 🚗", "I could watch this all day 😍",              # 03.01 нд
    "New week, clean home 🧼", "Microwave mess, meet hot steam 💨", "Steam does the hard part 💨",                  # 04.01 пн
    "Chemical-free cleaning that actually works 🌿", "Sink drain glow up 😮", "Rate this transformation 1–10 👇",   # 05.01
    "Kitchen reset, no chemicals 🍋", "Cleaning hack you need to see 🤯", "Burners look brand new again 🔥",        # 06.01
    "Pet-safe, kid-safe, just steam 🐶", "Cabinet handles were gross 😬", "POV: cleaning is satisfying now 🫧",      # 07.01
    "My favorite cleaning tool, hands down 🫶", "Things I stopped scrubbing by hand ✋", "This is so satisfying to watch 😍",  # 08.01
]
# загальні хуки: перший кадр зі STRONG по черзі, без сусідніх повторів
GENERIC_OPENERS = [("s3",3,6),("s2",0,3),("s6",0,4),("s5",6.2,9),("s3",0,3),("s4",9,12),("s1",9,11),("s6",11,15),
                   ("s4",0,3),("s2",12,14)]


def used_hooks_dec():
    dec = json.load(open(os.path.join(HERE, "../steam_dec/reels_plan.json")))
    return {p["hook"] for p in dec if "2026-12-25" <= p["date"] <= "2027-01-01"}


def build_plan_jan():
    used = used_hooks_dec()
    assert len(JAN_HOOKS) == 21 and len(set(JAN_HOOKS)) == 21
    assert all(h in G.GEN + G.NEWYEAR_SAFE for h in JAN_HOOKS), "хук не з GEN/NEWYEAR_SAFE"
    assert not used & set(JAN_HOOKS), f"повтор хуків 25.12–01.01: {used & set(JAN_HOOKS)}"
    rng = random.Random(2027)
    plan = []; n = 0; gi = 0
    for d in [date(2027, 1, 2) + timedelta(i) for i in range(7)]:
        for hh in [10, 14, 19]:
            hook = JAN_HOOKS[n]; n += 1
            k = rng.choice([3, 3, 4])
            scenes = [list(c) for c in rng.sample(G.SC, k)]
            tr, ms = G.TRACKS[(n + 5) % len(G.TRACKS)]   # зсув, щоб не повторювати порядок треків грудня
            p = {"n": n, "date": d.isoformat(), "hour": hh, "hook": hook, "body": G.BEN[n % len(G.BEN)],
                 "tags": G.TAGS[n % 4], "scenes": scenes, "end": list(rng.choice(G.END)),
                 "track": tr, "ms": ms, "mirror": n % 3 == 0}
            specific = any(key.lower() in hook.lower() for key in G.HOOK_CLIP)
            k_idx = 0
            if not specific:
                prev = tuple(plan[-1]["scenes"][0]) if plan else None
                nxt = next((c for key, c in G.HOOK_CLIP.items() if n < 21 and key.lower() in JAN_HOOKS[n].lower()), None)
                while GENERIC_OPENERS[gi % len(GENERIC_OPENERS)] in (prev, nxt): gi += 1
                op = GENERIC_OPENERS[gi % len(GENERIC_OPENERS)]; gi += 1
                k_idx = G.STRONG.index(op)
            plan.append(G.fix_opener(p, k_idx))
    # контроль правил
    for i, p in enumerate(plan):
        assert tuple(p["scenes"][0]) in G.STRONG, p
        assert all(tuple(c) != G.UNBOX for c in p["scenes"]) and tuple(p["end"]) not in G.XMAS_END
        if i: assert p["scenes"][0] != plan[i - 1]["scenes"][0], f"однаковий перший кадр поспіль: {p['n']}"
    return plan


if __name__ == "__main__":
    plan = build_plan_jan()
    json.dump(plan, open(os.path.join(HERE, "reels_plan.json"), "w"), indent=1, ensure_ascii=False)
    only = [int(x) for x in sys.argv[1:]]
    for p in plan:
        if not only or p["n"] in only: print("OK", G.render(p), flush=True)
