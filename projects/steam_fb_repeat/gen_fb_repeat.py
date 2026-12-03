#!/usr/bin/env python3
"""Завдання №18 (рішення власниці 03.12): заміна FB Steam-рілсів 05–07.12 (10/14/19 Chicago) на 9 нових
за структурою переможців 12–20.11 (agents/montazher.md §11): 9–11 с, 3 кадри ≥3 с (одна сцена кожен),
перший кадр — бруд крупним планом (інший, ніж у 7 переможців: ручка плити, конфорка, мікрохвильовка, вікно),
музика ≈ −16 dB mean, peak ≤ −1 dB. Фраза зверху — унікальна; нижнього CTA немає (посилання лише в підписі)."""
import json, os, re, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
R = ROOT + "/assets/steam/raw/"; M = ROOT + "/assets/music/"; O = ROOT + "/media/steam/fb_repeat/"
TMP = os.environ.get("TMPDIR", "/tmp")
# межі сцен (scene-detect 0.3) сирих відео
B = {"s1": [0, 3.083, 6.083, 9.083, 11.417, 13.333, 15.04], "s2": [0, 3.125, 6.125, 9.167, 12.167, 14.167, 15.04],
     "s3": [0, 3.0, 6.083, 9.042, 12.042, 15.04], "s4": [0, 2.917, 5.833, 8.667, 11.583, 15.04],
     "s5": [0, 3.083, 6.375, 9.25, 12.583, 15.04], "s6": [0, 3.833, 7.667, 11.458, 15.04]}
def sc(v, i):
    a, z = B[v][i], B[v][i + 1]; return v, round(a + 0.06, 3), round(z - 0.06, 3)
LINK = "https://luvinor.store/products/handheld-steam-cleaner?utm_source=facebook&utm_medium=social&utm_campaign=steam_fb_20261205"
# (дата, час, [opener, mid, end], трек, старт треку, фраза в кадрі, рядок користі, хештеги)
P = [
 ("2026-12-05", "10:00", [("s6",3), ("s3",2), ("s4",1)], "t13_tiktok_1293762064.mp3", 0,
  "Grease splatter on the backsplash? Watch 👀", "Hot steam lifts it off — no scrubbing, no sprays.", "#cleantok #kitchencleaning #steamcleaner #cleaninghacks"),
 ("2026-12-05", "14:00", [("s2",3), ("s1",4), ("s5",3)], "t05_tiktok_7318_a.mp3", 0,
  "That greasy range hood filter… 😬", "Just tap water and heat, nothing else.", "#rangehood #deepclean #steamcleaning #homehacks"),
 ("2026-12-05", "19:00", [("s4",0), ("s6",2), ("s1",1)], "t06_tiktok_7318_b.mp3", 2.25,
  "Coffee spill on the car seat ☕ → gone", "Handheld, so it goes everywhere — car, kitchen, bathroom.", "#carcleaning #cardetailing #steamcleaner #satisfyingclean #carcare"),
 ("2026-12-06", "10:00", [("s6",1), ("s2",2), ("s3",0)], "t14_tiktok_654462780.mp3", 0,
  "Rusty sink drain? Look at it now 🚰", "Water-only steam, safe around kids and pets.", "#sinkcleaning #oddlysatisfying #cleanhome #steamclean"),
 ("2026-12-06", "14:00", [("s2",0), ("s4",3), ("s1",0)], "t04_tiktok_992951993.mp3", 0.5,
  "Can't see through your oven door? 👀", "Comes with brushes and nozzles for every spot.", "#ovencleaning #kitchenreset #beforeandafter #steamcleaner"),
 ("2026-12-06", "19:00", [("s3",3), ("s5",2), ("s4",2)], "t10_anastasia_original.mp3", 0,
  "Sticky cabinet handles, meet steam 💨", "No harsh chemicals — just hot water vapor.", "#chemicalfree #kitchencleaning #cleaningmotivation #homecare"),
 ("2026-12-07", "10:00", [("s2",1), ("s4",1), ("s6",2)], "t09_tiktok_7318_e.mp3", 0,
  "Toilet ring without harsh cleaners 🚽", "Hot steam does the work, you just hold it.", "#bathroomcleaning #cleaningtips #steamcleaning #cleanwithme"),
 ("2026-12-07", "14:00", [("s3",1), ("s5",3), ("s1",2)], "track1_vapurly_drop10s.mp3", 0,
  "What's hiding around your drain 😳", "Light, handheld and ready in minutes.", "#satisfyingclean #deepclean #cleantok #steamcleaner #sinkcleaning"),
 ("2026-12-07", "19:00", [("s6",0), ("s2",4), ("s3",4)], "t07_tiktok_7318_c.mp3", 26,
  "Burnt-on cooktop rings, one pass 🔥", "Fill it with water and go — that's it.", "#stovetopcleaning #kitchenhacks #oddlysatisfying #steamcleaner"),
]
TARGET = 3.35  # с на кадр

def measure(f):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "volumedetect", "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.search(r"mean_volume: (-?[0-9.]+)", r).group(1)), float(re.search(r"max_volume: (-?[0-9.]+)", r).group(1))

def render(k, row):
    d, t, shots, tr, ms, hook = row[:6]
    out = f"{O}fb{k+1:02d}_{d[5:]}_{t[:2]}.mp4"; raw = out.replace(".mp4", "_raw.mp4")
    clips = []
    for v, i in shots:
        v, s, e = sc(v, i); clips.append({"src": R + v + ".mp4", "start": s, "end": e, "speed": round(min(1.0, (e - s) / TARGET), 3)})
    proj = {"out": raw, "clips": clips, "audio": "music", "music": M + tr, "music_start": ms,
            "texts": [{"text": hook, "start": 0, "end": 99, "pos": "top"}]}
    jp = f"{TMP}/fbrep_{k}.json"; json.dump(proj, open(jp, "w"))
    subprocess.run([os.environ.get("REEL_PY", "python3"), ROOT + "/editor/reel.py", jp], check=True, capture_output=True)
    mean, _ = measure(raw); gain = -16.0 - mean
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-c:v", "copy", "-af",
                    f"volume={gain:.2f}dB,alimiter=limit=0.85:level=disabled,aresample=48000", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", out], check=True)
    os.remove(raw); return out

if __name__ == "__main__":
    os.makedirs(O, exist_ok=True); plan = []
    for k, row in enumerate(P):
        f = render(k, row); print("OK", f, measure(f), flush=True)
        d, t, shots, tr, ms, hook, ben, tags = row
        plan.append({"date": d, "time_chicago": t, "file": os.path.relpath(f, ROOT),
                     "caption": f"{hook}\n{ben}\n\nShop here 👉 {LINK}\n\n{tags}",
                     "fb_title": re.sub(r"[^\w\s'?,.→-]", "", hook).replace("→", "-").strip(" -"),
                     "network": "facebook", "type": "REEL", "shots": [list(s) for s in shots], "track": tr})
    json.dump(plan, open(os.path.dirname(os.path.abspath(__file__)) + "/plan.json", "w"), indent=1, ensure_ascii=False)
