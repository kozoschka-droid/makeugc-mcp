#!/usr/bin/env python3
"""beatcut — монтаж рілса під біт музики (Монтажер, переробка 01.12).
Правила (власниця 01.12 + аналітика конкурентів):
 * кожен шматок = ОДНА зрозуміла дія з білого списку (брудно -> чисто), жодних випадкових кадрів;
 * склейки рівно на удари треку (beats.json), шматок >= 1.2 с;
 * хук великим текстом на першому шматку, підпис зони малим, фінал — товар + CTA;
 * 720x1280, H.264 yuv420p, AAC, faststart.
spec = {"pieces":[{"src","a","b","label"}], "end":{"src","a","b"}, "hook", "cta", "track", "mstart", "out"}"""
import json, os, subprocess, sys, tempfile

FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FONT2 = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
W, H = 720, 1280
MIN_PIECE, MAX_SPEED = 1.2, 1.7


def esc(t):
    return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace("%", "\\%")


def wrap(t, n):
    words, lines, cur = t.split(), [], ""
    for w in words:
        if len((cur + " " + w).strip()) > n and cur:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur: lines.append(cur)
    return lines


def text_block(lines, y0, fs, t0, t1, boxcol="black@0.0", border=6):
    out = []
    for i, ln in enumerate(lines):
        out.append(f"drawtext=fontfile={FONT}:text='{esc(ln)}':fontsize={fs}:fontcolor=white:borderw={border}:bordercolor=black@0.9:"
                   f"x=(w-text_w)/2:y={y0 + i * int(fs * 1.18)}:enable='between(t,{t0:.3f},{t1:.3f})'")
    return out


def label_chip(txt, t0, t1, y=1040):
    return (f"drawtext=fontfile={FONT2}:text='{esc(txt.upper())}':fontsize=34:fontcolor=black:box=1:boxcolor=white@0.92:boxborderw=14:"
            f"x=(w-text_w)/2:y={y}:enable='between(t,{t0:.3f},{t1:.3f})'")


def cut_times(beats, mstart, durs, minf=0.0):
    """durs — бажані тривалості шматків; повертає межі, прив'язані до ударів (у часі ролика)."""
    bt = [b - mstart for b in beats if b - mstart > 0.05]
    t, cuts = 0.0, [0.0]
    for d in durs:
        target = t + d
        cand = [b for b in bt if b >= t + max(MIN_PIECE, d * minf)]
        nb = min(cand, key=lambda b: abs(b - target)) if cand else target
        cuts.append(round(nb, 3)); t = nb
    return cuts


def render(spec, beats_db):
    tr = beats_db[spec["track"]]
    pieces = spec["pieces"] + [dict(spec["end"], label=None, end=True)]
    nat = [p["b"] - p["a"] for p in pieces]
    pace = spec.get("pace", 1.5)
    want = [min(n * 1.15, max(MIN_PIECE, n / pace)) for n in nat]           # пришвидшуємо ~1.5x — динамічніше, але видно всю дію
    want[-1] = spec.get("end_len", max(1.6, min(nat[-1], 2.2)))
    if spec.get("durs"):                                                       # v3 (01.12): різний ритм — довгі кадри + короткі акценти
        want = list(spec["durs"])
    cuts = cut_times(tr["beats"], spec["mstart"], want, 0.85 if spec.get("durs") else 0.0)
    total = cuts[-1]
    if spec["mstart"] + total > tr["dur"] - 0.1:
        raise SystemExit(f"трек закороткий для {spec['out']}")
    tmp = tempfile.mkdtemp()
    parts = []
    for i, p in enumerate(pieces):
        d = cuts[i + 1] - cuts[i]
        n = p["b"] - p["a"]
        speed = max(min(n / d, spec.get("max_speed", MAX_SPEED)), 0.85)
        src_len = d * speed
        a = p["a"] + max(0.0, (n - src_len)) * (0.0 if p.get("keep_start") else 0.5 if p.get("end") else 1.0) if n > src_len else p["a"]
        # для дії беремо КІНЕЦЬ шматка (видно результат), для фіналу — середину
        if n > src_len and not p.get("end") and not p.get("keep_start"):
            a = p["b"] - src_len
        if p.get("keep_start"): a = p["a"]
        o = f"{tmp}/p{i}.mp4"
        vf = f"setpts=(PTS-STARTPTS)/{speed:.4f},fps=30,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{src_len + 0.1:.3f}", "-i", p["src"], "-an",
                        "-vf", vf, "-t", f"{d:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", o], check=True)
        parts.append(o)
    with open(f"{tmp}/list.txt", "w") as f:
        for o in parts: f.write(f"file '{o}'\n")
    filt = []
    hook_end = max(cuts[1], 2.2) if len(cuts) > 2 else cuts[1]
    filt += text_block(wrap(spec["hook"], 18), 170, 64, 0, min(hook_end, cuts[-2]))
    for i, p in enumerate(pieces[:-1]):
        if p.get("label") and i > 0:
            filt.append(label_chip(p["label"], cuts[i], cuts[i + 1]))
    filt += text_block(wrap(spec["cta"], 20), 180, 58, cuts[-2], total + 1)
    vf = ",".join(filt)
    fade = max(0, total - 0.5)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt",
                    "-ss", f"{spec['mstart']:.3f}", "-i", spec["music"],
                    "-filter_complex", f"[0:v]{vf}[v];[1:a]afade=t=in:d=0.05,afade=t=out:st={fade:.3f}:d=0.5,volume=1.0[a]",
                    "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "21",
                    "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "160k", "-ar", "44100",
                    "-movflags", "+faststart", spec["out"]], check=True)
    return {"out": spec["out"], "dur": round(total, 2), "cuts": cuts}


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1])); db = json.load(open(sys.argv[2]))
    print(render(spec, db))
