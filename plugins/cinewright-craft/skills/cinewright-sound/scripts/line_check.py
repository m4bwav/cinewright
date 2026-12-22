#!/usr/bin/env python3
"""cinewright line check: does every narration line play once, whole and on its cue in the finished mix?

Run it; do not read it. Python 3.9+, standard library only, needs ffmpeg. No model.
  python scripts/line_check.py MIX cues.json [--runtime S] [--max-rate 1.4] [--late 0.15] [--json]

MIX is the mix or the delivered film. cues.json is the list `cine.py voice fit` reads ({"start", "file"} per
line, "text" optional); give the same --runtime and --max-rate, so a line that was sped up is looked for sped up.

Per cue: OK; CUT (0.3 s or more of its speech is gone at its head, tail or inside); REPEATED (the recording also
plays where no cue asks for it); MOVED (it plays, but not at its cue); MISSING; LISTEN (cannot tell: the bed is over
it, or its speed is not known). Exit 0 when all are OK, 1 when not, 2 when the input cannot be used.

Limits. A line sped up another way than `voice fit --filter` prints it (a filter before its atempo, another tool)
matches only roughly: a whole one can get LISTEN, and a hole or a repeat of it can pass. A line slowed down, or sped up
without the right --runtime, reads as MISSING. Not seen: a second copy within 0.15 s of the first, a stray fragment
under about 0.5 s, another take of the same words, heavy effects or a changed pitch, how clear a line is. A bed near
the voice's level brings LISTEN and hides faults. The mix is read in mono. A verdict says where to listen; it is no proof.

The question is OrkasVideoStudio's (MIT, (c) 2026 Orkas), the method new: a matched filter proposes plays, the line's
gain per window says which words are there, and each line found is taken out of the mix before others are looked for.
"""
# harvestwright: ishandutta2007-awesome-video-gen https://github.com/ishandutta2007/Awesome-Video-Gen tier - 2026-12-22
import argparse
import array
import json
import math
import subprocess
import sys
import tempfile
from itertools import accumulate, groupby
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from cine import need_tool, pcm, voice_fit  # noqa: E402  (synced runtime copy)

RATE = 8000
EDGE = "highpass=f=500:poles=1"   # tilts speech and bed alike, so bass does not hide a line
PIECE = 4 * RATE   # samples of line per matched filter
PEAK = 9.0         # a play stands this many robust deviations over the rest of the filter's output
SAME = 0.15        # plays closer than this are one play (echo, pitch side peaks)
WIN, HOP = 800, 400  # samples per window (0.1 s) and between windows
SPEECH_DROP = 25.0  # a window this far under the line's loud windows is a pause
HEARD, HOLE = 0.35, 0.3  # gain under this share of the play's gain is not heard; so many seconds of that are a fault
LIKE, LIKE_EXTRA = 0.35, 0.5    # correlation over the windows heard: at the cue, and anywhere else
MIN_PLAY, FAINT = 0.5, 0.25  # seconds heard for a play away from its cue, at this share of the lines' usual gain
SHIFT, THERE, ABSENT = 400, 0.45, 0.3  # samples a window of a sped-up line may sit off; its best correlation there
FADE = [0.5 - 0.5 * math.cos(2 * math.pi * n / WIN) for n in range(WIN)]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def starts(mix_file, line, tmp):
    """(mix sample, polarity) at which the line's first sample would sit, for every play proposed, strongest first."""
    cuts, found = list(range(0, max(1, len(line) - PIECE // 4), PIECE)), []
    for at, end in zip(cuts, cuts[1:] + [len(line)]):
        if dot(line[at:end], line[at:end]) < 1e-6:
            continue
        rev, raw = tmp / "piece.f32", ["-f", "f32le", "-ar", str(RATE), "-ac", "1", "-i"]
        rev.write_bytes(array.array("f", reversed(line[at:end])).tobytes())
        r = subprocess.run([need_tool("ffmpeg"), "-v", "error", *raw, str(mix_file), *raw, str(rev),
                            "-filter_complex", "[0:a][1:a]afir", "-f", "f32le", "-"], capture_output=True)
        if r.returncode != 0:
            raise SystemExit("ffmpeg afir failed: %s" % r.stderr.decode("utf-8", "replace").strip()[-400:])
        out, peaks = array.array("f", r.stdout[:len(r.stdout) // 4 * 4])[end - at - 1:], []
        for b in range(0, len(out), HOP):
            block = out[b:b + HOP]
            hi, lo = max(block), min(block)
            peaks.append((max(hi, -lo), b + block.index(hi if hi >= -lo else lo) - at, 1 if hi >= -lo else -1))
        quiet = sorted(p[0] for p in peaks)
        mid = quiet[len(quiet) // 2]
        bar = mid + PEAK * 1.4826 * sorted(abs(p - mid) for p in quiet)[len(quiet) // 2]
        found += [(top / bar, k, sign) for top, k, sign in peaks if top > bar > 0]
    kept = []
    for _, k, sign in sorted(found, reverse=True):
        if len(kept) < 16 and all(abs(k - o) > SAME * RATE for o, _ in kept):
            kept.append((k, sign))
    return kept


def windows(line):
    """Start samples of the line's speech windows."""
    e = [(i, dot(line[i:i + WIN], line[i:i + WIN])) for i in range(0, len(line) - WIN + 1, HOP)]
    loud = sorted(x for _, x in e)[int(len(e) * 0.9)] if e else 0.0
    return [i for i, x in e if x > 1e-6 and x > loud * 10 ** (-SPEECH_DROP / 10)]


def play(mix, line, speech, k, sign):
    """The line laid at mix sample k: per speech window heard (1), gone (0) or cannot tell (None)."""
    stats, gains = [], []
    for i in speech:
        a, b = line[i:i + WIN], mix[max(0, k + i):max(0, k + i + WIN)]
        b = b if len(b) == WIN else [0.0] * WIN
        stats.append((sign * dot(a, b), dot(a, a), dot(b, b)))
    for j in range(len(stats)):  # median of three
        near = sorted(ab / aa for ab, aa, _ in stats[max(0, j - 1):j + 2])
        gains.append(near[len(near) // 2])
    good = sorted(g for g in gains if g >= max(gains) / 2 > 0) or [0.0]
    level = good[len(good) // 2]
    hit = [g >= HEARD * level > 0 for g in gains]
    marks = [1 if h else None for h in hit]
    for h, run in groupby(range(len(hit)), key=lambda j: hit[j]):  # gone only when the whole stretch says so
        run = list(run)
        ab, aa, bb = (sum(stats[j][n] for j in run) for n in range(3))
        err = math.sqrt(20.0 * max(0.0, bb - ab * ab / aa) / (len(run) * WIN * aa))  # 20 samples count as one free one
        if not h and ab / aa + 1.5 * err < HEARD * level:
            marks[run[0]:run[-1] + 1] = [0] * len(run)
    ab, aa, bb = (sum(s[n] for s, h in zip(stats, hit) if h) for n in range(3))
    return {"k": k, "sign": sign, "marks": marks, "level": level, "heard": sum(hit) * HOP / RATE,
            "like": ab / math.sqrt(aa * bb) if aa * bb > 0 else 0.0}


def take_out(mix, line, speech, p):
    """Subtract a play from the mix where it is heard."""
    spots = [(line[i:i + WIN], p["k"] + i) for i, m in zip(speech, p["marks"]) if m == 1]
    gains = [dot(a, mix[at:at + WIN]) / dot(a, a) for a, at in spots]
    for (a, at), g in zip(spots, gains):
        for n in range(WIN):
            mix[at + n] -= g * FADE[n] * a[n]


def shifted(mix, line, speech, k):
    """play()'s marks for a sped-up line laid another way: each window may sit up to SHIFT samples off."""
    best = []
    for i in speech:
        a, b = line[i:i + WIN], mix[max(0, k + i - SHIFT):k + i + WIN + SHIFT]
        aa, power = dot(a, a), [0.0] + list(accumulate(x * x for x in b))
        best.append(max([abs(dot(a, b[d:d + WIN])) / math.sqrt(aa * (power[d + WIN] - power[d]) + 1e-9)
                         for d in range(0, len(b) - WIN + 1, 2)] or [0.0]))
    marks = []
    for j in range(len(best)):
        near = sorted(best[max(0, j - 2):j + 3])
        marks.append(1 if near[len(near) // 2] >= THERE else 0 if near[len(near) // 2] <= ABSENT else None)
    return marks


def check(mix_path, cues, runtime=None, max_rate=1.4, late=0.15):
    cues = sorted(cues, key=lambda c: float(c["start"]))
    mix = pcm(mix_path, RATE, EDGE)
    if not mix:
        raise SystemExit("%s: no such file, or no sound in it" % mix_path)
    fits = [r["rate"] for r in voice_fit(cues, runtime or len(mix) / RATE, max_rate=max_rate)]
    mix = [0.0] * PIECE + mix + [0.0] * PIECE
    late, known, rows, extras = late * RATE, {}, [], []
    with tempfile.TemporaryDirectory(prefix="cine-lines-") as d:
        (Path(d) / "mix.f32").write_bytes(array.array("f", mix).tobytes())
        for c, fit in zip(cues, fits):
            row = {"cue": PIECE + float(c["start"]) * RATE, "path": Path(c["file"]).resolve(), "ways": [], "near": None, "traces": False,
                   "moved": None, "again": [], "rough": False, "out": {"start": float(c["start"]), "file": c["file"], "text": str(c.get("text") or "")}}
            for r in ([fit, 1.0] if fit > 1.0005 else [1.0]):  # sped up by `voice fit`, or laid in as recorded
                if (row["path"], r) not in known:
                    line = pcm(c["file"], RATE, ("atempo=%.4f," % r if r > 1.0005 else "") + EDGE)
                    line += [0.0] * (WIN - len(line))
                    speech = windows(line)
                    known[row["path"], r] = {"rate": r, "line": line, "speech": speech, "seconds": len(speech) * HOP / RATE,
                                             "seen": starts(Path(d) / "mix.f32", line, Path(d))}
                way = known[row["path"], r]
                row["ways"].append(way)
                for k, sign in way["seen"]:
                    if abs(k - row["cue"]) <= late:
                        p = dict(play(mix, way["line"], way["speech"], k, sign), way=way)
                        row["traces"] = True
                        if p["like"] >= LIKE and p["heard"] * p["like"] >= min(0.25, 0.3 * way["seconds"]) \
                                and p["heard"] >= p["marks"].count(None) * HOP / RATE and p["heard"] > (row["near"] or {"heard": 0})["heard"]:
                            row["near"] = p
            rows.append(row)
    rest = list(mix)
    for row in rows:
        near, way = row["near"], row["ways"][0]
        if near and near["way"] is not way and 0 in near["marks"] and \
                shifted(mix, way["line"], way["speech"], int(row["cue"])).count(1) * HOP / RATE > near["heard"]:
            near = row["near"] = None  # patches of the line as recorded, but more of it sped up
        way = row["way"] = near["way"] if near else way
        row["marks"], row["k"] = near["marks"] if near else [0] * len(way["speech"]), near["k"] if near else int(round(row["cue"]))
        if near:
            take_out(rest, way["line"], way["speech"], near)
        if way["rate"] > 1.0005 and set(row["marks"]) != {1}:
            exact, row["marks"] = row["marks"], [m or s for m, s in zip(row["marks"], shifted(mix, way["line"], way["speech"], row["k"]))]
            row["rough"] = (row["marks"].count(1) - exact.count(1)) * HOP / RATE >= HOLE  # laid another way: a short gap is no proof
            for i, m in zip(way["speech"], row["marks"]):  # its sound cannot be subtracted, so nothing else is looked for there
                if m != 0:
                    a, b = max(0, row["k"] + i - SHIFT), min(len(rest), row["k"] + i + WIN + SHIFT)
                    rest[a:b] = [0.0] * max(0, b - a)
    usual = sorted(r["near"]["level"] for r in rows if r["near"])

    def extra(way, k, sign, own):
        p = dict(play(rest, way["line"], way["speech"], k, sign), way=way, own=own)
        floor = own[0]["near"]["level"] if own[0]["near"] else usual[len(usual) // 2] if usual else 0.0
        return p if p["like"] >= LIKE_EXTRA and p["heard"] >= min(MIN_PLAY, 0.6 * way["seconds"]) and p["level"] >= FAINT * floor else None

    for (path, _), way in known.items():
        own = [r for r in rows if r["path"] == path]
        extras += [extra(way, k, sign, own) for k, sign in way["seen"] if all(abs(k - r["cue"]) > late for r in own)]
    for p in sorted(filter(None, extras), key=lambda p: -p["heard"]):  # the best explanation of a sound first
        p = extra(p["way"], p["k"], p["sign"], p["own"])
        if p:
            take_out(rest, p["way"]["line"], p["way"]["speech"], p)
            lost = [r for r in p["own"] if not r["near"] and not r["moved"]]
            if lost:
                lost[0]["moved"] = p
            else:
                p["own"][0]["again"].append(p)
    for row in rows:
        row["out"].update(judge(row, runtime is None and row is rows[-1]))
    return [r["out"] for r in rows]


def judge(row, unknown):
    """The verdict of one cue. unknown: the last line without --runtime, whose speed is a guess from the mix's length."""
    def when(p, i=0):
        return "%.2f s" % ((p["k"] + i - PIECE) / RATE)
    near, way, marks, speech = row["near"], row["way"], row["marks"], row["way"]["speech"]
    out = {"rate": way["rate"], "plays": [round((p["k"] - PIECE) / RATE, 2) for p in [near or row["moved"]] + row["again"] if p]}
    if not speech:
        return dict(out, verdict="MISSING", note="the line's own file holds no sound")
    if row["again"]:
        return dict(out, verdict="REPEATED", note="also plays at " + ", ".join(when(p) for p in row["again"]))
    if row["moved"]:
        return dict(out, verdict="MOVED", note="plays at %s, not at its cue" % when(row["moved"]))
    if unknown and way["rate"] > 1.0005 and 0 in marks:
        return dict(out, verdict="LISTEN", note="found in part or not at all; its speed is a guess without --runtime")
    if 1 not in marks:
        if row["traces"] or None in marks:
            return dict(out, verdict="LISTEN", note="only traces of it at its cue: the bed is over it, or most of it is gone")
        return dict(out, verdict="MISSING", note="not found at x%.2f speed: absent, buried, or laid at another speed" % way["rate"])
    first, last, gone, dim = marks.index(1), len(marks) - 1 - marks[::-1].index(1), [], []
    for heard, run in groupby(range(len(marks)), key=lambda j: marks[j] == 1):
        run = list(run)
        none = [j for j in run if marks[j] == 0]
        if not heard and (len(none) + 1) * HOP / RATE >= (2 * HOLE if row["rough"] else HOLE):
            gone.append("%s: %.2f s of speech not heard, from %s of the mix" % ("head" if run[0] < first else "tail" if run[0] > last else "inside",
                        (len(none) + 1) * HOP / RATE, when(row, speech[none[0]])))
        elif not heard and (len(run) + 1) * HOP / RATE >= HOLE:
            dim.append("%.2f s from %s" % ((len(run) + 1) * HOP / RATE, when(row, speech[run[0]])))
    if gone:
        return dict(out, verdict="CUT", note="; ".join(gone))
    return dict(out, verdict="LISTEN" if dim else "OK", note="cannot be told from the bed: " + ", ".join(dim) if dim else "")


def read_cues(path):
    try:
        cues = json.loads(Path(path).read_bytes().decode("utf-8-sig"))
        if not cues or not all(isinstance(c["file"], str) and 0 <= float(c["start"]) < math.inf for c in cues):
            raise ValueError("need a list of cues, each with a file and a start of 0 or more seconds")
        for c in cues:
            c["file"] = next((str(f) for f in (Path(c["file"]), Path(path).resolve().parent / c["file"]) if f.is_file()), "no such file: " + c["file"])
        voice_fit(cues)  # every line exists and has a length
    except (OSError, ValueError, TypeError, KeyError, SystemExit) as e:
        raise SystemExit("%s: cannot use these cues: %s: %s" % (path, type(e).__name__, e))
    return cues


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("mix")
    ap.add_argument("cues")
    ap.add_argument("--runtime", type=float, help="film length in seconds, as given to `voice fit`")
    ap.add_argument("--max-rate", type=float, default=1.4, help="as given to `voice fit`")
    ap.add_argument("--late", type=float, default=0.15, help="seconds a line may sit off its cue (default 0.15)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if not (0 < a.late < math.inf and 1 <= a.max_rate <= 100 and (a.runtime is None or 0 < a.runtime < math.inf)):
        ap.error("--late and --runtime must be above 0, --max-rate from 1 to 100")
    sys.stdout.reconfigure(errors="replace")
    try:
        rows = check(a.mix, read_cues(a.cues), a.runtime, a.max_rate, a.late)
    except SystemExit as e:  # also how cine's helpers report a tool or a file that fails
        print(e, file=sys.stderr)
        return 2
    good = sum(r["verdict"] == "OK" for r in rows)
    if a.json:
        print(json.dumps(rows, indent=2))
    else:
        for r in rows:
            print("%7.2fs %-8s %s%s" % (r["start"], r["verdict"], r["text"][:48] or Path(r["file"]).name, "  (%s)" % r["note"] if r["note"] else ""))
        print("line check: %d of %d OK" % (good, len(rows)))
    return 0 if good == len(rows) else 1


if __name__ == "__main__":
    sys.exit(main())
