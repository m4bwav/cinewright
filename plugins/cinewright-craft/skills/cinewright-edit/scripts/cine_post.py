#!/usr/bin/env python3
# copied from shared/lib/cine_post.py sha256:5d36c210e1c70af9d2a1211a1294ea5f425cab451b1ac2d68d03755e303c22e9; edit the source
"""cinewright post tools: animatic before any video spend, and one grade across every shot after.

Run it; do not read it. Python 3.9+, standard library only, ffmpeg and ffprobe on PATH.

  python scripts/cine_post.py animatic PROJECT --stills DIR [--audio WAV] [--size 960x540] [--out FILE]
  python scripts/cine_post.py grade measure FILE ... [--plan PROJECT]
  python scripts/cine_post.py grade stabilize FILE ... --out DIR [--ref-time S] [--window S] [--luma-only]
  python scripts/cine_post.py grade match --ref STILL FILE ... [--luma N] [--sat C] [--warm W] [--strength S] [--cube-dir DIR]
                                         [--apply DIR [--look LOOK.cube] [--grain N]]
  python scripts/cine_post.py conform PROJECT [--cut edit/cut.json] [--out edit/cut.mp4] [--check-only]

animatic: one still per card (DIR/<card id>.png|jpg|webp, e.g. the approved first frames), held for the
card's duration with its camera move suggested by a slow push or drift, over a scratch audio track; a
card with no still shows a grey frame. Writes the video and a timing sheet (<out>.timing.md) with each
card's in and out point, beat and lines, which lock the cut before a render is paid for.

grade: measure prints each file's mean and spread per RGB channel and its luma; match fits every file to
a hero still (per-channel mean and spread, scaled by --strength) and writes one 3D LUT per file
(.cube, 17 points, readable by ffmpeg lut3d, Resolve and Premiere); --luma also sets a mean luma target,
for light that falls scene by scene; --apply writes graded copies with ffmpeg lut3d: the match, then the
film's one look LUT (--look), then grain (--grain, ffmpeg noise strength; 4 to 8 reads as fine film grain).
Stats are pooled over up to 12 frames a shot, so the correction is one fixed transform and cannot flicker.
--sat and --warm set the scene's colour-script chroma and warmth after the match.

grade measure --plan PROJECT: per shot (named by card id) mean luma, tone spread, chroma, warmth, edge
orientation and motion, each scene's colour row checked by class, and each visual_structure plan ranked
against the cut order (progression) or the intensity (peaks). Exit 1 when the cut runs against the plan.
conform: the cut list (edit/cut.json rows {slate, take, in, out, cut_type, reason}, or the edit/cut.md table) is
checked first: a row with no reason, in or out outside its take, or a take whose record is not pass or
keep-fix-in-edit stops it. REDUNDANT warns when two rows overlap in one take or look the same (mean grey
signature). Then one trim, fps and scale per row, concat, libx264 (picture only; sound is laid in cinewright-sound),
and the file's length against the table, OK within one frame (RoughCut-Bench, arXiv 2611.24098).
grade stabilize: per-frame gains toward one reference frame, smoothed over a second, applied with ffmpeg
sendcmd; fixes slow exposure and white balance drift inside a take. Order: stabilize, deflicker, match, look.
"""
import argparse
import colorsys
import importlib.util
import json
import math
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("cine_runtime", HERE / "cine.py")
cine = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cine)

STILL_EXT = (".png", ".jpg", ".jpeg", ".webp")
# a card's camera move as a zoompan over a still: (zoom start, zoom end, x drift as a share of the width)
MOVE_PAN = {"dolly-in": (1.0, 1.12, 0), "zoom-in": (1.0, 1.12, 0), "dolly-out": (1.12, 1.0, 0), "zoom-out": (1.12, 1.0, 0),
            "truck-left": (1.08, 1.08, -0.06), "truck-right": (1.08, 1.08, 0.06), "pan-left": (1.08, 1.08, -0.06),
            "pan-right": (1.08, 1.08, 0.06), "track": (1.06, 1.06, 0.04), "crane-up": (1.06, 1.1, 0),
            "crane-down": (1.1, 1.06, 0)}
FPS = 24


def ts(seconds):
    m, s = divmod(seconds, 60)
    return "%02d:%06.3f" % (m, s)


def find_still(stills, cid):
    for ext in STILL_EXT:
        f = stills / (cid + ext)
        if f.is_file():
            return f
    return None


def segment(ff, still, card, w, h, out):
    n = max(1, round(float(card["duration_s"]) * FPS))
    if still is None:
        src, vf = ["-f", "lavfi", "-i", "color=0x404040:s=%dx%d:r=%d" % (w, h, FPS)], ""
    else:
        z0, z1, dx = MOVE_PAN.get(card["camera"].get("move"), (1.0, 1.0, 0))
        # 2x: zoompan's integer crop steps would judder
        zoom = "%.4f+(%.4f)*on/%d" % (z0, z1 - z0, n)
        x = "(iw-iw/zoom)/2+(%.4f)*iw*(on/%d-0.5)" % (dx, n)
        vf = ("scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,"
              "zoompan=z='%s':x='%s':y='(ih-ih/zoom)/2':d=%d:s=%dx%d:fps=%d,") % ((w * 2, h * 2) * 2 + (zoom, x, n, w, h, FPS))
        src = ["-i", str(still)]
    vf += "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709"
    cine.run_tool([ff, "-y", "-v", "error"] + src + ["-vf", vf, "-frames:v", str(n), "-c:v", "libx264", "-crf", "20", str(out)])


def cmd_animatic(a):
    p = cine.Project(a.project)
    ff = cine.need_tool("ffmpeg")
    stills = Path(a.stills)
    w, h = (int(x) for x in a.size.lower().split("x"))
    out = Path(a.out or Path(a.project) / "animatic.mp4")
    work = out.parent / (out.stem + "_parts")
    work.mkdir(parents=True, exist_ok=True)
    rows, missing, t = [], [], 0.0
    lst = []
    for c in p.cards:
        still = find_still(stills, c["id"])
        if still is None:
            missing.append(c["id"])
        part = work / ("%03d_%s.mp4" % (len(lst), c["id"]))
        segment(ff, still, c, w, h, part)
        lst.append("file '%s'" % part.resolve().as_posix())
        lines = " / ".join("%s: %s" % (p.chars[d["character"]]["name"], d["line"]) for d in c.get("dialogue", []))
        rows.append((c["id"], t, t + c["duration_s"], c.get("beat", ""), lines, still.name if still else "(grey)"))
        t += c["duration_s"]
    (work / "list.txt").write_text("\n".join(lst) + "\n", encoding="utf-8")
    args = [ff, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt")]
    if a.audio:
        # the scratch track sets nothing: the cards' durations are the cut, the audio is trimmed or padded to it
        args += ["-i", a.audio, "-map", "0:v", "-map", "1:a", "-af", "apad", "-t", "%.3f" % t, "-c:a", "aac"]
    cine.run_tool(args + ["-c:v", "copy", str(out)])
    sheet = ["# Animatic timing: %s" % p.style.get("title", ""), "",
             "%d cards, %s total. Stills from `%s`." % (len(rows), ts(t), stills.as_posix()), "",
             "| card | in | out | s | beat | lines | still |", "|---|---|---|---|---|---|---|"]
    for cid, a0, a1, beat, lines, still in rows:
        sheet.append("| %s | %s | %s | %g | %s | %s | %s |" % (cid, ts(a0), ts(a1), a1 - a0, beat.replace("|", "/"), lines.replace("|", "/"), still))
    timing = out.with_suffix(".timing.md")
    timing.write_text("\n".join(sheet) + "\n", encoding="utf-8")
    print("wrote %s (%s) and %s" % (out, ts(t), timing))
    if missing:
        print("no still for %s: grey frames; put <card id>.png in %s" % (", ".join(missing), stills))
    return 0


# ---------- grade ----------

def frames_rgb(path, size=(64, 36), fps=1.0, max_frames=12):
    ff = cine.need_tool("ffmpeg")
    w, h = size
    vf = "scale=%d:%d" % (w, h)
    args = [ff, "-v", "error", "-i", str(path)]
    if Path(path).suffix.lower() not in STILL_EXT:
        vf = "fps=%g,%s" % (fps, vf)
        args += ["-frames:v", str(max_frames)]
    r = subprocess.run(args + ["-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
    if r.returncode != 0 or not r.stdout:
        raise SystemExit("ffmpeg could not read %s: %s" % (path, r.stderr.decode(errors="replace")[-300:]))
    n = w * h * 3
    return [r.stdout[i:i + n] for i in range(0, len(r.stdout) - n + 1, n)]


def stats(path):
    sums, sq, count = [0.0] * 3, [0.0] * 3, 0
    for fr in frames_rgb(path):
        for c in range(3):
            ch = fr[c::3]
            sums[c] += sum(ch)
            sq[c] += sum(v * v for v in ch)
        count += len(fr) // 3
    mean = [s / count / 255 for s in sums]
    sd = [math.sqrt(max(0.0, q / count / 65025 - m * m)) for q, m in zip(sq, mean)]
    luma = 255 * (0.2126 * mean[0] + 0.7152 * mean[1] + 0.0722 * mean[2])
    return {"mean": mean, "sd": sd, "luma": luma}


def fit(src, ref, strength=1.0, luma=None):
    gains, offs = [], []
    for c in range(3):
        g = ref["sd"][c] / src["sd"][c] if src["sd"][c] > 1e-4 else 1.0
        g = min(2.5, max(0.4, g))  # a near-flat shot would otherwise blow up its noise
        o = ref["mean"][c] - g * src["mean"][c]
        gains.append(1 + strength * (g - 1))
        offs.append(strength * o)
    if luma is not None:
        now = 255 * sum(k * (g * m + o) for k, g, m, o in zip((0.2126, 0.7152, 0.0722), gains, src["mean"], offs))
        k = luma / now if now > 1 else 1.0
        gains = [g * k for g in gains]
        offs = [o * k for o in offs]
    return gains, offs


def transform(v, gains, offs, sat=1.0, warm=0.0):
    c = [gains[i] * v[i] + offs[i] for i in range(3)]
    if sat != 1.0:
        y = 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
        c = [y + sat * (x - y) for x in c]
    return [min(1.0, max(0.0, x)) for x in (c[0] + warm / 2, c[1], c[2] - warm / 2)]


def write_cube(path, gains, offs, n=17, title="cinewright match", sat=1.0, warm=0.0):
    lines = ['TITLE "%s"' % title, "LUT_3D_SIZE %d" % n, "DOMAIN_MIN 0 0 0", "DOMAIN_MAX 1 1 1"]
    for b in range(n):  # .cube order: red changes fastest
        for g in range(n):
            for r in range(n):
                lines.append(" ".join("%.6f" % x for x in transform([x / (n - 1) for x in (r, g, b)], gains, offs, sat, warm)))
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


# ---------- look measures (Block's components, cinewright-design visual-structure) ----------

# Class bounds: brightness by thirds of the grey scale (Block); chroma and warmth at the sixths of 354 shots from 118
# reviewed takes of local multi-shot films (2026-10-22), so each end class holds about a sixth (shot-matching, Numbers)
BRIGHT_THIRDS = (85, 170)
CHROMA_BOUNDS = (0.10, 0.155)
WARM_BOUNDS = (0.02, 0.13)
CLASSES = {"brightness": ("dark", "middle", "bright"), "saturation": ("muted", "mid", "saturated"), "warmth": ("cool", "neutral", "warm")}
ORD = {"dark": 0, "middle": 1, "bright": 2, "muted": 0, "desaturated": 0, "mid": 1, "saturated": 2, "cool": 0, "neutral": 1, "warm": 2,
       "low": 0, "narrow": 0, "affinity": 0, "high": 2, "wide": 2, "contrast": 2, "horizontal": 0, "vertical": 1, "diagonal": 2,
       "still": 0, "static": 0, "calm": 0, "moving": 2, "fast": 2}
MEASURED = {"tone": "contrast", "brightness": "luma", "saturation": "chroma", "warmth": "warmth", "line": "diagonal", "movement": "motion"}
STABILIZE_WARN = 8  # luma; 7 of 8 real shots drifted 0.3-4.3, the one at 11.9 was a tracking shot whose street changed
PLAN_RHO = 0.3  # |Spearman rho| below this is "weak": the measure neither follows nor fights the plan


def look_stats(path):
    w, h = 160, 90
    ys, chroma, warm, edges = [], 0.0, 0.0, [0, 0, 0]  # edges: horizontal, vertical, diagonal
    count, bins = 0, [0.0] * 36
    for fr in frames_rgb(path, size=(w, h), fps=2.0):
        y = [0.2126 * fr[i] + 0.7152 * fr[i + 1] + 0.0722 * fr[i + 2] for i in range(0, len(fr), 3)]
        ys.extend(y)
        for i in range(0, len(fr), 3):
            r, g, b = fr[i], fr[i + 1], fr[i + 2]
            c = (max(r, g, b) - min(r, g, b)) / 255
            chroma += c
            warm += (r - b) / 255
            if c >= 0.04:
                bins[int(colorsys.rgb_to_hsv(r, g, b)[0] * 36) % 36] += c
        count += len(y)
        mags = []
        for yy in range(1, h - 1):
            for xx in range(1, w - 1):
                k = yy * w + xx
                gx = y[k - w + 1] + 2 * y[k + 1] + y[k + w + 1] - y[k - w - 1] - 2 * y[k - 1] - y[k + w - 1]
                gy = y[k + w - 1] + 2 * y[k + w] + y[k + w + 1] - y[k - w - 1] - 2 * y[k - w] - y[k - w + 1]
                mags.append((abs(gx) + abs(gy), gx, gy))
        mags.sort(reverse=True)
        for m, gx, gy in mags[:len(mags) // 5]:  # the strongest fifth of the edges carry the line
            if m < 40:
                break
            ax, ay = abs(gx), abs(gy)
            edges[0 if ay > 2.4 * ax else 1 if ax > 2.4 * ay else 2] += 1  # a vertical gradient is a horizontal edge; 2.4 = tan 67.5
    ys.sort()
    n = max(1, sum(edges))
    out = {"luma": sum(ys) / len(ys), "contrast": ys[int(0.95 * (len(ys) - 1))] - ys[int(0.05 * (len(ys) - 1))],
           "chroma": chroma / count, "warmth": warm / count, "horizontal": edges[0] / n, "vertical": edges[1] / n, "diagonal": edges[2] / n}
    sm = [bins[i - 1] + bins[i] + bins[(i + 1) % 36] for i in range(36)]  # chroma-weighted, 30-degree window
    out["hue"] = max(range(36), key=lambda i: (sm[i], bins[i])) * 10 + 5
    if Path(path).suffix.lower() not in STILL_EXT:
        mo = [m for _, m in cine.frame_motion(path)][1:]
        out["motion"] = sum(mo) / len(mo) if mo else 0.0
    return out


HUES = {"red": 0, "crimson": 350, "rust": 20, "orange": 30, "amber": 40, "ochre": 40, "gold": 45, "yellow": 55, "lime": 80, "green": 120,
        "teal": 175, "turquoise": 175, "cyan": 185, "blue": 220, "navy": 225, "indigo": 250, "violet": 270, "purple": 280, "magenta": 320, "pink": 335}
HUE_OFF = 45  # degrees; 11 of 12 kept multi-shot takes read by eye matched the nearest word (2026-11-13)


def hue_gap(a, b):
    return min(abs(a - b) % 360, 360 - abs(a - b) % 360)


def hue_word(deg):
    return min(("red", "orange", "yellow", "green", "teal", "blue", "purple", "magenta"), key=lambda k: hue_gap(HUES[k], deg))


def classify(s):
    def third(v, lo_hi, names):
        return names[0] if v < lo_hi[0] else names[2] if v >= lo_hi[1] else names[1]
    return {"brightness": third(s["luma"], BRIGHT_THIRDS, CLASSES["brightness"]), "saturation": third(s["chroma"], CHROMA_BOUNDS, CLASSES["saturation"]),
            "warmth": third(s["warmth"], WARM_BOUNDS, CLASSES["warmth"])}


def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2
        i = j + 1
    return r


def spearman(xs, ys):
    rx, ry = ranks(xs), ranks(ys)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    sxy = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    sx, sy = math.sqrt(sum((a - mx) ** 2 for a in rx)), math.sqrt(sum((b - my) ** 2 for b in ry))
    return sxy / (sx * sy) if sx and sy else None


def card_for(p, path):
    stem = Path(path).stem
    hits = [c for c in p.cards if re.search(r"(?<![0-9A-Za-z])%s(?![A-Z0-9])" % re.escape(c["id"]), stem)]
    return max(hits, key=lambda c: len(c["id"])) if hits else None


def plan_report(p, shots):
    out, against = [], 0
    rows = []
    for path, c, s in shots:
        sc = p.scene_map.get(c["scene"], {})
        cls, want = classify(s), sc.get("color", {})
        miss = []
        for k in ("brightness", "saturation", "warmth"):
            if want.get(k) in CLASSES[k]:
                gap = abs(CLASSES[k].index(want[k]) - CLASSES[k].index(cls[k]))
                if gap:
                    miss.append("%s %s, planned %s" % (k, cls[k], want[k]))
                    against += gap == 2
        named = [HUES[w] for w in re.findall(r"[a-z]+", str(want.get("hue", "")).lower()) if w in HUES]
        if named and "hue" in s and min(hue_gap(d, s["hue"]) for d in named) > HUE_OFF:
            miss.append("hue %s, planned %s" % (hue_word(s["hue"]), want["hue"]))
        rows.append((c, s, c.get("intensity", sc.get("intensity")), miss))
        out.append("%-5s int %3s  luma %5.1f  contrast %5.1f  chroma %.3f  warmth %+.3f  hue %s  diagonal %.2f  motion %s%s" % (
            c["id"], "-" if rows[-1][2] is None else rows[-1][2], s["luma"], s["contrast"], s["chroma"], s["warmth"], hue_word(s["hue"]), s["diagonal"],
            "%.2f" % s["motion"] if "motion" in s else "-", ("  OFF " + "; ".join(miss)) if miss else ""))
    vs = p.style.get("visual_structure", {})
    graded = [r for r in rows if r[2] is not None]
    for pl in vs.get("plans", []):
        key = MEASURED.get(pl["component"])
        if not key:
            out.append("plan %s: not measured (judge it on the contact sheet)" % pl["component"])
            continue
        pts = [r for r in rows if key in r[1]]
        if len(pts) < 4:
            out.append("plan %s: %d shots, too few to rank (4 or more)" % (pl["component"], len(pts)))
            continue
        vals = [r[1][key] for r in pts]
        if pl["mode"] == "progression":
            rho = spearman(list(range(len(pts))), vals)
            a, b = ORD.get(str(pl.get("from", "")).lower()), ORD.get(str(pl.get("to", "")).lower())
            sign = (b > a) - (b < a) if a is not None and b is not None else 0
            what = "over the cut"
        else:
            mid = sorted(vals)[len(vals) // 2]
            pts = [r for r in pts if r[2] is not None]
            rho = spearman([r[2] for r in pts], [abs(r[1][key] - mid) for r in pts]) if len(pts) >= 4 else None
            sign, what = 1, "as contrast against intensity"
        if rho is None:
            out.append("plan %s (%s): no spread to rank" % (pl["component"], pl["mode"]))
            continue
        verdict = "follows" if sign and rho * sign >= PLAN_RHO else "AGAINST" if sign and rho * sign <= -PLAN_RHO else "weak" if sign else "no direction"
        against += verdict == "AGAINST"
        out.append("plan %s (%s %s): %s rho %+.2f %s" % (pl["component"], pl["mode"], "%s to %s" % (pl.get("from", "?"), pl.get("to", "?"))
                   if pl["mode"] == "progression" else "at " + ",".join(pl.get("peaks", [])), key, rho, "%s %s" % (verdict, what)))
    if len(graded) >= 4:
        for key in ("contrast", "chroma", "motion"):
            pts = [r for r in graded if key in r[1]]
            rho = spearman([r[2] for r in pts], [r[1][key] for r in pts]) if len(pts) >= 4 else None
            if rho is not None:
                out.append("intensity vs %s: rho %+.2f" % (key, rho))
    out.append("grade measure --plan: %d shots, %d against the plan (a class two steps off, or a plan the cut runs against)" % (len(shots), against))
    return out, against


def frames_all(path, size=(64, 36)):
    info = cine.probe(path)
    w, h = size
    r = subprocess.run([cine.need_tool("ffmpeg"), "-v", "error", "-i", str(path), "-an", "-vf", "scale=%d:%d" % (w, h),
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
    n = w * h * 3
    return [r.stdout[i:i + n] for i in range(0, len(r.stdout) - n + 1, n)], info["fps"]


def channel_means(fr):
    k = len(fr) // 3
    return [sum(fr[c::3]) / k for c in range(3)]


def drift(means, fps):
    y = [0.2126 * m[0] + 0.7152 * m[1] + 0.0722 * m[2] for m in means]
    win = max(1, int(round(fps)))
    sm = [sum(y[i:i + win]) / win for i in range(0, max(1, len(y) - win + 1))]
    return max(sm) - min(sm)


def stabilize_gains(means, fps, ref_t=None, window=1.0, luma_only=False):
    n = len(means)
    i0 = min(n - 1, max(0, int(round((ref_t if ref_t is not None else n / fps / 2) * fps))))
    near = means[max(0, i0 - int(fps / 4)):i0 + int(fps / 4) + 1]
    ref = [sum(m[c] for m in near) / len(near) for c in range(3)]
    raw = []
    for m in means:
        if luma_only:
            ry, my = (0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2] for v in (ref, m))
            g = [ry / my if my > 1 else 1.0] * 3
        else:
            g = [ref[c] / m[c] if m[c] > 1 else 1.0 for c in range(3)]
        raw.append([min(1.6, max(0.6, x)) for x in g])
    half = max(0, int(window * fps / 2))
    out = []
    for i in range(n):
        span = raw[max(0, i - half):i + half + 1]
        out.append([sum(g[c] for g in span) / len(span) for c in range(3)])
    return out


def cmd_grade(a):
    if a.cmd == "measure" and a.plan:
        p = cine.Project(a.plan)
        shots, loose = [], []
        for f in a.files:
            c = card_for(p, f)
            if c:
                shots.append((f, c, look_stats(f)))
            else:
                loose.append(f)
        if loose:
            print("no card id in the name of %s; name shots <card id>.mp4 (1A.mp4, take_1A-2.mp4)" % ", ".join(str(x) for x in loose))
        shots.sort(key=lambda x: x[1]["order"])
        lines, against = plan_report(p, shots)
        print("\n".join(lines))
        return 1 if against else 0
    if a.cmd == "measure":
        for f in a.files:
            s = stats(f)
            print("%s  luma %.1f  mean %s  sd %s" % (f, s["luma"], " ".join("%.3f" % x for x in s["mean"]), " ".join("%.3f" % x for x in s["sd"])))
        return 0
    if a.cmd == "stabilize":
        out = Path(a.out)
        out.mkdir(parents=True, exist_ok=True)
        ff = cine.need_tool("ffmpeg")
        for f in a.files:
            frames, fps = frames_all(f)
            means = [channel_means(x) for x in frames]
            gains = stabilize_gains(means, fps, a.ref_time, a.window, a.luma_only)
            cmd = out / (Path(f).stem + ".sendcmd.txt")
            cmd.write_text("".join("%.4f colorchannelmixer rr %.4f, colorchannelmixer gg %.4f, colorchannelmixer bb %.4f;\n" % (i / fps, g[0], g[1], g[2])
                                   for i, g in enumerate(gains)), encoding="utf-8")
            dest = out / Path(f).name
            path = cmd.resolve().as_posix().replace(":", r"\:")
            cine.run_tool([ff, "-y", "-loglevel", "error", "-i", str(f), "-vf", "sendcmd=f='%s',colorchannelmixer" % path,
                           "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "copy", str(dest)])
            after, fps2 = frames_all(dest)
            was = drift(means, fps)
            print("%s  drift %.1f -> %.1f luma (1 s means), gains %.2f-%.2f  -> %s" % (
                f, was, drift([channel_means(x) for x in after], fps2), min(min(g) for g in gains), max(max(g) for g in gains), dest))
            if was > STABILIZE_WARN:
                print("WARN %s: drift over %d luma is usually the picture changing (a moving camera, a lamp switched on), not exposure; "
                      "compare it by eye and keep the original when the change is meant" % (Path(f).name, STABILIZE_WARN))
        return 0
    ref = stats(a.ref)
    print("ref %s  luma %.1f" % (a.ref, ref["luma"]))
    cube_dir = Path(a.cube_dir or Path(a.files[0]).parent / "grade")
    cube_dir.mkdir(parents=True, exist_ok=True)
    report = {"ref": str(a.ref), "strength": a.strength, "luma": a.luma, "sat": a.sat, "warm": a.warm, "files": {}}
    ff = cine.need_tool("ffmpeg") if a.apply else None
    for f in a.files:
        s = stats(f)
        gains, offs = fit(s, ref, a.strength, a.luma)
        sat, warm = 1.0, 0.0
        if a.sat is not None or a.warm is not None:
            # targets from the colour script: chroma and R minus B after the match, measured on the shot's own frames
            # sampled as look_stats reads them (every 3rd pixel); the warm shift adds chroma and saturation scales R - B, so solve both a few rounds
            px = [[v / 255 for v in fr[i:i + 3]] for fr in frames_rgb(f, size=(160, 90), fps=2.0) for i in range(0, len(fr), 9)]
            for _ in range(4):
                moved = [transform(v, gains, offs, sat, warm) for v in px]
                if a.sat is not None:
                    now = sum(max(v) - min(v) for v in moved) / len(moved)
                    sat = min(2.0, max(0.3, sat * a.sat / now)) if now > 1e-3 else sat
                if a.warm is not None:
                    warm += a.warm - sum(v[0] - v[2] for v in moved) / len(moved)
        cube = cube_dir / (Path(f).stem + ".cube")
        write_cube(cube, gains, offs, title="match %s to %s" % (Path(f).name, Path(a.ref).name), sat=sat, warm=warm)
        row = {"luma": round(s["luma"], 1), "gain": [round(x, 3) for x in gains], "offset": [round(x, 4) for x in offs], "cube": cube.name}
        if sat != 1.0 or warm:
            row.update(sat=round(sat, 3), warm=round(warm, 4))
        if a.apply:
            dest = Path(a.apply) / Path(f).name
            dest.parent.mkdir(parents=True, exist_ok=True)
            # lut3d wants a path ffmpeg can parse inside a filter string: forward slashes, colon escaped
            lut = cube.resolve().as_posix().replace(":", r"\:")
            chain = ["lut3d=file='%s'" % lut]
            if a.look:
                chain.append("lut3d=file='%s'" % Path(a.look).resolve().as_posix().replace(":", r"\:"))
            if a.grain:
                chain.append("noise=alls=%d:allf=t" % a.grain)
            args = [ff, "-y", "-loglevel", "error", "-i", str(f), "-vf", ",".join(chain)]
            if Path(f).suffix.lower() not in STILL_EXT:
                args += ["-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "copy"]
            cine.run_tool(args + [str(dest)])
            row["after_luma"] = round(stats(dest)["luma"], 1)
        report["files"][str(f)] = row
        print("%s  luma %.1f -> %s  gain %s" % (f, s["luma"], row.get("after_luma", "(not applied)"), " ".join("%.2f" % x for x in gains)))
    (cube_dir / "grade.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print("cubes and grade.json in %s" % cube_dir)
    return 0


# ---------- conform (RoughCut-Bench, arXiv 2611.24098: model-made cuts score worst on repeated material) ----------

def cut_rows(path):
    """edit/cut.json (a list of rows), or the table in edit/cut.md: slate, take, in, out, cut type, reason."""
    if path.suffix == ".json":
        return json.loads(path.read_text(encoding="utf-8"))
    rows, num = [], lambda s: float(re.match(r"\s*([0-9.]+)", s).group(1))
    for line in path.read_text(encoding="utf-8").splitlines():
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) >= 8 and c[0].isdigit():
            rows.append({"slate": c[1], "take": c[2].strip("`"), "in": num(c[3]), "out": num(c[4]), "cut_type": c[6], "reason": c[7]})
    return rows


def signature(f, t0, t1):
    """Mean 64x36 grey picture of a row, one frame a second: two rows that look the same have close signatures."""
    r = subprocess.run([cine.need_tool("ffmpeg"), "-v", "error", "-ss", "%.3f" % t0, "-t", "%.3f" % max(0.04, t1 - t0), "-i", str(f),
                        "-vf", "fps=1,scale=64:36", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True)
    fr = [r.stdout[i:i + 2304] for i in range(0, len(r.stdout) - 2303, 2304)] or [bytes(2304)]
    return [sum(x[k] for x in fr) / len(fr) for k in range(2304)]


def conform_checks(p, rows):
    errs, warns, verdict = [], [], {}
    for f in sorted((p.root / "takes").glob("*.json")):
        rec = json.loads(f.read_text(encoding="utf-8"))
        if rec.get("file"):
            verdict[(p.root / rec["file"]).resolve()] = (rec.get("verdict"), f.name)
    order = {c["id"]: k for k, c in enumerate(p.cards)}
    last = -1
    for i, r in enumerate(rows, 1):
        f = (p.root / r.get("take", "")).resolve()
        tag = "row %d (%s)" % (i, r.get("slate", "?"))
        if not str(r.get("reason", "")).strip():
            errs.append("%s: no reason; every cut says why it is there (rule of six)" % tag)
        if not f.is_file():
            errs.append("%s: take %s not found" % (tag, r.get("take")))
            continue
        r["path"], dur = f, cine.probe(f)["duration"]
        if not 0 <= r["in"] < r["out"] <= dur + 0.001:
            errs.append("%s: in %.3f, out %.3f outside the take (0-%.3f)" % (tag, r["in"], r["out"], dur))
        v = verdict.get(f)
        if not v or v[0] not in ("pass", "keep-fix-in-edit"):
            errs.append("%s: %s has %s; only a take qc passed (pass or keep-fix-in-edit) goes in the cut"
                        % (tag, r["take"], "verdict %s in %s" % v if v else "no take record (takes log)"))
        k = order.get(str(r.get("slate", "")).split("-")[0])
        if k is not None and k < last:
            warns.append("ORDER %s comes before an earlier slate in the cards; fine if its reason says why" % tag)
        last = max(last, k if k is not None else last)
    ok = [r for r in rows if "path" in r]
    for i, a in enumerate(ok):
        for b in ok[i + 1:]:
            if a["path"] == b["path"]:
                inter = min(a["out"], b["out"]) - max(a["in"], b["in"])
                if inter > 0:
                    warns.append("REDUNDANT %s and %s use the same part of %s (tIoU %.2f)" % (a.get("slate"), b.get("slate"), a["take"],
                                 inter / (max(a["out"], b["out"]) - min(a["in"], b["in"]))))
    sig = [signature(r["path"], r["in"], r["out"]) for r in ok] if not errs else []
    for i in range(len(sig)):
        for j in range(i + 1, len(sig)):
            d = sum(abs(x - y) for x, y in zip(sig[i], sig[j])) / 2304
            if ok[i]["path"] != ok[j]["path"] and d < 4:
                warns.append("REDUNDANT %s and %s look the same (mean grey difference %.1f of 255)" % (ok[i].get("slate"), ok[j].get("slate"), d))
    return errs, warns


def cmd_conform(a):
    p = cine.Project(a.project)
    cut = Path(a.cut) if a.cut else p.root / "edit" / "cut.json"
    if not a.cut and not cut.is_file():
        cut = cut.with_suffix(".md")
    rows = cut_rows(cut)
    if not rows:
        raise SystemExit("%s has no rows" % cut)
    errs, warns = conform_checks(p, rows)
    for line in ["FAIL %s" % e for e in errs] + warns:
        print(line)
    if errs:
        print("conform: %d problems; fix the cut list before rendering" % len(errs))
        return 1
    st, total = p.style, sum(r["out"] - r["in"] for r in rows)
    fps, (w, h) = st["fps"], cine.resolution_size(st["resolution"], st["aspect_ratio"])
    target = st.get("target_seconds")
    print("table %.3f s in %d rows%s" % (total, len(rows), ", target %g s (%+.2f)" % (target, total - target) if target else ""))
    if a.check_only:
        return 0
    out = Path(a.out) if a.out else p.root / "edit" / "cut.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    args, fl = [cine.need_tool("ffmpeg"), "-v", "error", "-y"], []
    for k, r in enumerate(rows):
        args += ["-i", str(r["path"])]
        fl.append("[%d:v]trim=%.3f:%.3f,setpts=PTS-STARTPTS,fps=%g,scale=%d:%d,setsar=1[v%d]" % (k, r["in"], r["out"], fps, w, h, k))
    fc = ";".join(fl) + ";" + "".join("[v%d]" % k for k in range(len(rows))) + "concat=n=%d:v=1:a=0[o]" % len(rows)
    cine.run_tool(args + ["-filter_complex", fc, "-map", "[o]", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", str(out)])
    got = cine.probe(out)["duration"]
    off = abs(got - total) * fps
    print("%s: %.3f s against the table's %.3f s, %.1f frames off: %s" % (out, got, total, off, "OK" if off <= 1.001 else "FAIL"))
    return 0 if off <= 1.001 else 1


def build_parser():
    ap = argparse.ArgumentParser(prog="cine_post.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_subparsers(dest="group", required=True)
    s = g.add_parser("animatic", help="stills timed to the cards, over scratch audio, plus a timing sheet")
    s.add_argument("project")
    s.add_argument("--stills", required=True, help="folder of <card id>.png|jpg|webp")
    s.add_argument("--audio", help="scratch track (temp voices, music) laid under the stills")
    s.add_argument("--size", default="960x540")
    s.add_argument("--out", help="default PROJECT/animatic.mp4")
    gr = g.add_parser("grade", help="measure shots, match them to a hero still").add_subparsers(dest="cmd", required=True)
    s = gr.add_parser("measure", help="per-channel stats; with --plan, Block's components against the visual plan")
    s.add_argument("files", nargs="+")
    s.add_argument("--plan", metavar="PROJECT", help="check each shot (named by its card id) against the scene colour rows and visual_structure plans")
    s = gr.add_parser("stabilize", help="hold exposure and white balance inside a shot to one reference frame (slow drift; before match)")
    s.add_argument("files", nargs="+")
    s.add_argument("--out", required=True, help="folder for the stabilised copies")
    s.add_argument("--ref-time", type=float, help="seconds into the shot of the reference frame (default the middle)")
    s.add_argument("--window", type=float, default=1.0, help="seconds the gains are smoothed over (default 1; flicker is deflicker's job)")
    s.add_argument("--luma-only", action="store_true", help="one gain for all channels: fix brightness, keep the colour drift")
    s = gr.add_parser("match")
    s.add_argument("files", nargs="+")
    s.add_argument("--ref", required=True, help="the hero still every shot is matched to")
    s.add_argument("--strength", type=float, default=0.7, help="0 = no change, 1 = full match (default 0.7)")
    s.add_argument("--luma", type=float, help="mean luma target 0-255 (full range), e.g. darker for night scenes")
    s.add_argument("--sat", type=float, help="mean chroma target after the match (0-1, as grade measure --plan prints it)")
    s.add_argument("--warm", type=float, help="mean R minus B target after the match (-1 to 1, as grade measure --plan prints it)")
    s.add_argument("--cube-dir", help="where the .cube files and grade.json go (default <first file's folder>/grade)")
    s.add_argument("--apply", metavar="DIR", help="write graded copies here")
    s.add_argument("--look", metavar="CUBE", help="the film's one look LUT, applied after the match (with --apply)")
    s.add_argument("--grain", type=int, default=0, help="film grain after the look, ffmpeg noise strength (with --apply)")
    s = g.add_parser("conform", help="check the cut list, then render it with one re-encode and check its length")
    s.add_argument("project")
    s.add_argument("--cut", help="default PROJECT/edit/cut.json, else edit/cut.md")
    s.add_argument("--out", help="default PROJECT/edit/cut.mp4")
    s.add_argument("--check-only", action="store_true", help="run the checks, render nothing")
    return ap


def main(argv=None):
    a = build_parser().parse_args(argv)
    return {"animatic": cmd_animatic, "conform": cmd_conform}.get(a.group, cmd_grade)(a)


if __name__ == "__main__":
    sys.exit(main())
