#!/usr/bin/env python3
"""cinewright remake tools: fit a generated take to a source shot, stack source over remake.

Run it; do not read it. Python 3.9+, standard library only, needs ffmpeg and ffprobe.

  python scripts/remake.py fit TAKE (--frames N | --source SRC [--start S --end S]) [--speed X]
                           [--keep-tail] [--match off|auto|on] [--strength 0.7] [--out OUT] [--json]
  python scripts/remake.py compare SRC REMAKE [--out OUT] [--width 640]
  python scripts/remake.py lint PROJECT   (cards with remake_source: fl-source-short, fl-source-long)

fit: drop a frozen tail (unless --keep-tail), resample the rest evenly to exactly N frames, or
with --speed X use the first N*X take frames. Warns outside 0.5-2.5x and above 3x. --match auto
moves the take's per-channel colour mean and spread toward the source shot only when their mean
CIE76 dE is 3 or more (real joins sit under 2, cinewright-qc seam research).

Rules adapted, in fresh code, from the video-remake and copy-kakasi skills of
limin112/min-skill (MIT, (c) 2026 limin112 and Berryxia). Full credit in the plugin CHANGELOG.
"""
# harvestwright: ms-video-remake https://github.com/limin112/min-skill/tree/main/skills/video-remake tier - 2026-12-04
# harvestwright: ms-copy-kakasi https://github.com/limin112/min-skill/tree/main/skills/copy-kakasi tier - 2026-12-04
import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cine import Project, need_tool, probe, run_tool  # noqa: E402  (the synced runtime copy beside this file)

FREEZE = 0.5  # mean abs luma step (0-255) under which a tail frame counts as frozen
SPEED_OK = (0.5, 2.5)  # take frames per output frame; outside reads dragged or rushed
SPEED_STOP = 3.0
MATCH_DE = 3.0
PW, PH = 64, 36  # probe size for freeze and colour stats


def frame_count(clip):
    r = run_tool([need_tool("ffprobe"), "-v", "error", "-count_frames", "-select_streams", "v:0",
                  "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", str(clip)])
    return int(r.stdout.strip().split(",")[0])


def tiny_frames(clip, pix="gray", start=None, end=None, every=1):
    args = [need_tool("ffmpeg"), "-v", "error"]
    if start is not None:
        args += ["-ss", "%.3f" % start]
    if end is not None:
        args += ["-to", "%.3f" % end]
    vf = "scale=%d:%d" % (PW, PH)
    if every > 1:
        vf = "framestep=%d,%s" % (every, vf)
    args += ["-i", str(clip), "-vf", vf, "-fps_mode", "passthrough", "-pix_fmt", pix, "-f", "rawvideo", "-"]
    r = subprocess.run(args, capture_output=True, stdin=subprocess.DEVNULL)
    if r.returncode != 0:
        raise SystemExit("ffmpeg could not read %s: %s" % (clip, r.stderr.decode("utf-8", "replace").strip()[-300:]))
    n = PW * PH * (1 if pix == "gray" else 3)
    return [r.stdout[i:i + n] for i in range(0, len(r.stdout) - n + 1, n)]


def frozen_tail(frames, thresh=FREEZE):
    k = 0
    for i in range(len(frames) - 1, 0, -1):
        a, b = frames[i], frames[i - 1]
        if sum(abs(x - y) for x, y in zip(a, b)) / float(len(a)) >= thresh:
            break
        k += 1
    return k


def fit_plan(kept, n, speed=None):
    """Take frames to use (span), implied speed, warnings."""
    want = kept if not speed else int(round(n * speed))
    span = min(want, kept)
    s = span / float(n)
    warn = []
    if s > SPEED_STOP:
        warn.append("speed-high: %.2fx is over %.1fx; motion reads sped up, regenerate longer or split the shot" % (s, SPEED_STOP))
    elif not SPEED_OK[0] <= s <= SPEED_OK[1]:
        warn.append("speed-range: %.2fx is outside %.1f-%.1fx; motion reads %s" % (s, SPEED_OK[0], SPEED_OK[1], "rushed" if s > 1 else "dragged"))
    if want > kept:
        warn.append("speed-short: speed asks for %d frames, the take has %d; the last frame is held" % (want, kept))
    return span, s, warn


def _lab(rgb):
    def lin(c):
        c /= 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(float(v)) for v in rgb)
    xyz = ((0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047, 0.2126 * r + 0.7152 * g + 0.0722 * b,
           (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883)
    f = [t ** (1 / 3.0) if t > 0.008856 else 7.787 * t + 16 / 116.0 for t in xyz]
    return 116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])


def colour_stats(clip, start=None, end=None, samples=8):
    """Per-channel (mean, std) over about `samples` frames."""
    if start is None and end is None:
        n = frame_count(clip)
    else:
        i = probe(clip)
        n = max(1, int(((end if end is not None else i["duration"]) - (start or 0.0)) * i["fps"]))
    frames = tiny_frames(clip, "rgb24", start, end, every=max(1, n // samples))
    out = []
    for c in range(3):
        vals = b"".join(f[c::3] for f in frames)
        m = sum(vals) / float(len(vals))
        out.append((m, max(1.0, (sum((v - m) ** 2 for v in vals) / float(len(vals))) ** 0.5)))
    return out


def delta_e(sa, sb):
    la, lb = _lab([m for m, _ in sa]), _lab([m for m, _ in sb])
    return sum((x - y) ** 2 for x, y in zip(la, lb)) ** 0.5


def match_filter(take, src, strength=0.7):
    esc = chr(92) + ","  # a comma inside a filter expression is escaped
    ex = ["%s=clip(val+%.4f*((val-%.3f)*%.4f+%.3f-val)%s0%s255)" % (ch, strength, mt, ss / st, ms, esc, esc)
          for (mt, st), (ms, ss), ch in zip(take, src, "rgb")]
    return "lutrgb=" + ":".join(ex)


def fit_take(clip, out, n, fps=24.0, speed=None, keep_tail=False, thresh=FREEZE,
             match="off", ref=None, ref_start=None, ref_end=None, strength=0.7):
    total = frame_count(clip)
    dropped = 0 if keep_tail else frozen_tail(tiny_frames(clip), thresh)
    kept = max(1, total - dropped)
    span, s, warn = fit_plan(kept, n, speed)
    factor = (n / float(fps)) / (span / probe(clip)["fps"])
    vf = ["trim=end_frame=%d" % span, "setpts=(PTS-STARTPTS)*%.6f" % factor, "fps=%s" % fps,
          "tpad=stop_mode=clone:stop=%d" % n]
    res = {"clip": str(clip), "out": str(out), "frames_in": total, "dropped_tail": dropped, "kept": kept,
           "used": span, "frames_target": n, "speed": round(s, 3), "retime_factor": round(n / float(kept), 3)}
    if match != "off":
        if not ref:
            raise SystemExit("--match needs --source")
        st, ss = colour_stats(clip), colour_stats(ref, ref_start, ref_end)
        res["de_before"] = round(delta_e(st, ss), 2)
        res["matched"] = match == "on" or res["de_before"] >= MATCH_DE
        if res["matched"]:
            vf.insert(0, match_filter(st, ss, strength))
    Path(out).parent.mkdir(parents=True, exist_ok=True)

    def render(filters):
        run_tool([need_tool("ffmpeg"), "-v", "error", "-y", "-i", str(clip), "-vf", ",".join(filters),
                  "-frames:v", str(n), "-an", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", str(out)])

    render(vf)
    if match != "off":
        res["de_after"] = round(delta_e(colour_stats(out), colour_stats(ref, ref_start, ref_end)), 2)
        if res["matched"] and match == "auto" and res["de_after"] > res["de_before"]:
            # The mean/std transfer can land further from the source than the raw take; keep the raw one.
            render(vf[1:])
            warn = list(warn) + ["match-worse: dE %.2f -> %.2f, colour match dropped" % (res["de_before"], res["de_after"])]
            res["matched"] = False
            res["de_after"] = res["de_before"]
    res["frames_out"] = frame_count(out)
    res["frozen_tail_out"] = frozen_tail(tiny_frames(out), thresh)
    res["warnings"] = warn
    return res


def compare_stack(src, remake, out, width=640):
    h = int(round(width * 9 / 16.0 / 2)) * 2
    sc = "scale=%d:%d:force_original_aspect_ratio=decrease,pad=%d:%d:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=24" % (width, h, width, h)
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    run_tool([need_tool("ffmpeg"), "-v", "error", "-y", "-i", str(src), "-i", str(remake), "-filter_complex",
              "[0:v]%s[a];[1:v]%s[b];[a][b]vstack=shortest=1" % (sc, sc), "-an", "-c:v", "libx264", "-crf", "20",
              "-pix_fmt", "yuv420p", str(out)])


def remake_lint(card):
    """Source span checks for a remake card (remake_source {start, end, fps})."""
    rs = card.get("remake_source")
    if not rs:
        return []
    dur = rs["end"] - rs["start"]
    n = int(round(dur * rs.get("fps", 24)))
    out = []
    if dur < 1.5:
        out.append("fl-source-short: source shot %.2fs is under 1.5s; a 124-frame take fitted into it runs %.1fx fast, "
                   "pick a longer source shot" % (dur, 124.0 / max(n, 1)))
    if n > 362:
        out.append("fl-source-long: source shot is %d frames, over H3's 362; split it at a still point" % n)
    return out


def main(argv=None):
    g = argparse.ArgumentParser(prog="remake.py", description=__doc__.split("\n")[0])
    sp = g.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("fit", help="fit a generated take to a source shot's exact frame count")
    s.add_argument("clip")
    s.add_argument("--frames", type=int, help="target frame count")
    s.add_argument("--source", help="source clip: target frames from it (whole, or --start/--end) and the colour reference")
    s.add_argument("--start", type=float)
    s.add_argument("--end", type=float)
    s.add_argument("--fps", type=float, help="output fps (default the source's, else 24)")
    s.add_argument("--speed", type=float, help="use frames*speed take frames from the start, not the whole take")
    s.add_argument("--keep-tail", action="store_true", help="keep a frozen tail (the source beat is itself still)")
    s.add_argument("--freeze", type=float, default=FREEZE, help="mean luma step under which a tail frame is frozen")
    s.add_argument("--match", choices=["off", "auto", "on"], default="off", help="auto: match colour only at 3 dE or more")
    s.add_argument("--strength", type=float, default=0.7)
    s.add_argument("--out")
    s.add_argument("--json", action="store_true")
    s = sp.add_parser("compare", help="source shot stacked over its remake")
    s.add_argument("source")
    s.add_argument("remake")
    s.add_argument("--out")
    s.add_argument("--width", type=int, default=640)
    s = sp.add_parser("lint", help="check remake cards' source spans")
    s.add_argument("project")
    a = g.parse_args(argv)
    if a.cmd == "lint":
        bad = 0
        for c in Project(a.project).cards:
            for w in remake_lint(c):
                bad += 1
                print("%s: %s" % (c.get("id"), w))
        print("remake lint: %d problem(s)" % bad)
        return 1 if bad else 0
    if a.cmd == "compare":
        out = a.out or str(Path(a.remake).with_suffix("")) + ".compare.mp4"
        compare_stack(a.source, a.remake, out, a.width)
        print("wrote %s: source on top, remake below; play it through once before judging timing" % out)
        return 0
    n, fps = a.frames, a.fps
    if a.source:
        si = probe(a.source)
        fps = fps or si["fps"]
        if n is None:
            if a.start is not None or a.end is not None:
                n = int(round(((a.end if a.end is not None else si["duration"]) - (a.start or 0.0)) * si["fps"]))
            else:
                n = frame_count(a.source)
    if not n:
        raise SystemExit("fit needs --frames N or --source")
    out = a.out or str(Path(a.clip).with_suffix("")) + ".fit.mp4"
    res = fit_take(a.clip, out, n, fps or 24.0, a.speed, a.keep_tail, a.freeze, a.match, a.source, a.start, a.end, a.strength)
    if a.json:
        print(json.dumps(res, indent=2))
    else:
        de = "" if "de_before" not in res else ", dE %.2f -> %.2f%s" % (
            res["de_before"], res["de_after"], "" if res["matched"] else " (under 3, left alone)")
        print("wrote %s: %d frames (target %d) from %d, frozen tail dropped %d, speed %.2fx%s" % (
            out, res["frames_out"], n, res["frames_in"], res["dropped_tail"], res["speed"], de))
        for w in res["warnings"]:
            print("  warning: %s" % w)
    return 0 if res["frames_out"] == n else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
