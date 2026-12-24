#!/usr/bin/env python3
"""cinewright line check: does every narration line play once, whole and on its cue in the finished mix?

  python scripts/line_check.py MIX cues.json [--runtime S] [--max-rate 1.4] [--late 0.15] [--json]
Run it; do not read it. Python 3.9+, standard library, ffmpeg, no model. MIX is the mix or the delivered film; cues.json, --runtime and --max-rate are
those `cine.py voice fit` got, so a sped-up line is looked for sped up. Per cue: OK; CUT (0.3 s or more of its speech is gone at its head, tail or
inside); REPEATED (the recording also plays where no cue asks for it); MOVED (it plays, but not at its cue); MISSING; LISTEN (cannot tell). A verdict
says where to listen, it is no proof; its limits: SKILL.md (Step 4), references/audio-qc.md. Exit 0 when all are OK, 1 when not, 2 without verdicts when
the input cannot be used or ffmpeg cannot decode a file whole. The question is OrkasVideoStudio's (MIT, (c) 2026 Orkas), the method new (R-20261222-6).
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
from statistics import median_high as median

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cine import need_tool, run_tool, voice_fit  # noqa: E402  (synced runtime copy)

RATE, WIN, HOP = 8000, 800, 400  # samples a second, per window (0.1 s) and between windows
EDGE = "highpass=f=500:poles=1"   # tilts speech and bed alike, so bass does not hide a line
PIECE = 4 * RATE   # samples of line per matched filter
PEAK, SAME = 9.0, 0.15  # robust deviations a play stands over the filter's other output; plays closer than this (s) are one (echoes)
SPEECH_DROP = 25.0  # a window this far under the line's loud windows is a pause
HEARD, HOLE = 0.35, 0.3  # gain under this share of the play's gain is not heard; so many seconds of that are a fault
LIKE, LIKE_EXTRA = 0.35, 0.5    # correlation over the windows heard: at the cue, and anywhere else
MIN_PLAY, FAINT = 0.5, 0.25  # seconds heard for a play away from its cue, at this share of the lines' usual gain
SHIFT, THERE, ABSENT = 400, 0.45, 0.3  # samples a window of a sped-up line may sit off; its best correlation there
FADE = [0.5 - 0.5 * math.cos(2 * math.pi * n / WIN) for n in range(WIN)]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def ffmpeg(*args):
    """ffmpeg's output and its messages. Sound it could not decode is no evidence about a line, so that ends the run."""
    for strict in ([], ["-xerror"]):  # it can lose sound and still end with 0; -xerror tells that from harmless messages
        r = subprocess.run([need_tool("ffmpeg"), "-v", "error", *strict, *args, "-"], stdin=subprocess.DEVNULL, capture_output=True)
        said = r.stderr.decode("utf-8", "replace").strip()
        if r.returncode != 0 or not r.stdout or "CRC mismatch" in said:  # a page of an Ogg file is lost, and its length may be wrong too
            raise SystemExit("ffmpeg could not decode %s (exit code %d): %s" % (args[args.index("-i") + 1], r.returncode, said[-900:] or "it gave no message"))
        if not said:
            break
    return r.stdout, said[-900:]


def sound(path, af=EDGE, film=False):
    read = ["-i", str(path), "-vn", "-ac", "1", "-ar", str(RATE), "-f", "s16le", "-af"]
    data, said = ffmpeg(*read, af)
    if said and af == EDGE:  # Ogg, Matroska and cut MP4 lose sound even under -xerror: then it is shorter than the header says
        r = run_tool([need_tool("ffprobe"), "-v", "warning", "-select_streams", "a:0", "-show_entries", "stream=duration:format=duration",
                      "-of", "default=nk=1:nw=1", str(path)])
        told = [float(x) for x in r.stdout.split() if x[0].isdigit() and "Estimating" not in r.stderr]  # the sound's length, else the file's
        if told and len(data) / 2 / RATE < told[0] - 0.25:  # less can be a whole MP3's padding
            raise SystemExit("ffmpeg decoded %.2f of the %.2f s of %s: %s" % (len(data) / 2 / RATE, told[0], path, said))
        print("ffmpeg on %s, judged all the same: %s" % (path, said[:200]), file=sys.stderr)
    if film:  # on the film's clock, so sound that starts after the picture keeps its place; not for the length above: it fills holes
        data = ffmpeg(*read, af + ",aresample=async=1:first_pts=0")[0]
    return [x / 32768.0 for x in array.array("h", data)]


def starts(line, tmp):
    """(mix sample, polarity) at which the line's first sample would sit, for every play in tmp/mix.f32, strongest first."""
    cuts, found = list(range(0, max(1, len(line) - PIECE // 4), PIECE)), []
    for at, end in [(a, b) for a, b in zip(cuts, cuts[1:] + [len(line)]) if dot(line[a:b], line[a:b]) >= 1e-6]:
        rev, peaks, raw = tmp / "piece.f32", [], ["-f", "f32le", "-ar", str(RATE), "-ac", "1", "-i"]
        rev.write_bytes(array.array("f", reversed(line[at:end])).tobytes())
        out = array.array("f", ffmpeg(*raw, str(tmp / "mix.f32"), *raw, str(rev), "-filter_complex", "[0:a][1:a]afir", "-f", "f32le")[0])[end - at - 1:]
        for b in range(0, len(out), HOP):
            block = out[b:b + HOP]
            top = max(block, key=abs)
            peaks.append((abs(top), b + block.index(top) - at, 1 if top >= 0 else -1))
        mid = median(p[0] for p in peaks)
        bar = mid + PEAK * 1.4826 * median(abs(p[0] - mid) for p in peaks)
        found += [(top / bar, k, sign) for top, k, sign in peaks if top > bar > 0]
    kept = []
    for _, k, sign in sorted(found, reverse=True):
        if len(kept) < 16 and all(abs(k - o) > SAME * RATE for o, _ in kept):
            kept.append((k, sign))
    return kept


def play(mix, line, speech, k, sign):
    """The line laid at mix sample k: per speech window heard (1), gone (0) or cannot tell (None)."""
    stats = []
    for i in speech:
        a, b = line[i:i + WIN], (mix[max(0, k + i):max(0, k + i + WIN)] + [0.0] * WIN)[:WIN]  # both ends of the mix are silent
        stats.append((sign * dot(a, b), dot(a, a), dot(b, b)))
    gains = [median(ab / aa for ab, aa, _ in stats[max(0, j - 1):j + 2]) for j in range(len(stats))]
    level = median([g for g in gains if g >= max(gains) / 2 > 0] or [0.0])
    hit = [g >= HEARD * level > 0 for g in gains]
    marks = [1 if h else None for h in hit]
    for run in [list(r) for h, r in groupby(range(len(hit)), key=lambda j: hit[j]) if not h]:  # gone only when the whole stretch says so
        ab, aa, bb = (sum(stats[j][n] for j in run) for n in range(3))
        err = math.sqrt(20.0 * max(0.0, bb - ab * ab / aa) / (len(run) * WIN * aa))  # 20 samples count as one free one
        if ab / aa + 1.5 * err < HEARD * level:
            marks[run[0]:run[-1] + 1] = [0] * len(run)
    ab, aa, bb = (sum(s[n] for s, h in zip(stats, hit) if h) for n in range(3))
    at = 0 if marks[:1] == [1] else next((i for i, m in zip(speech, marks) if m == 1), 0)  # where a fragment starts
    return {"k": k, "at": k + at, "sign": sign, "marks": marks, "level": level, "heard": sum(hit) * HOP / RATE,
            "like": ab / math.sqrt(aa * bb) if aa * bb > 0 else 0.0}


def take_out(mix, line, speech, p):
    """Subtract a play from the mix where it is heard."""
    spots = [(line[i:i + WIN], p["k"] + i) for i, m in zip(speech, p["marks"]) if m == 1]
    for a, at, g in [(a, at, dot(a, mix[at:at + WIN]) / dot(a, a)) for a, at in spots]:
        mix[at:at + WIN] = [m - g * f * x for m, f, x in zip(mix[at:at + WIN], FADE, a)]


def shifted(mix, line, speech, k):
    """play()'s marks for a sped-up line laid another way: each window may sit up to SHIFT samples off."""
    best = []
    for i in speech:
        a, b = line[i:i + WIN], mix[max(0, k + i - SHIFT):k + i + WIN + SHIFT]
        aa, power = dot(a, a), [0.0] + list(accumulate(x * x for x in b))
        best.append(max([abs(dot(a, b[d:d + WIN])) / math.sqrt(aa * (power[d + WIN] - power[d]) + 1e-9)
                         for d in range(0, len(b) - WIN + 1, 2)] or [0.0]))
    return [1 if x >= THERE else 0 if x <= ABSENT else None for x in (median(best[max(0, j - 2):j + 3]) for j in range(len(best)))]


def check(mix_path, cues, runtime=None, max_rate=1.4, late=0.15):
    cues = sorted(cues, key=lambda c: float(c["start"]))
    mix = sound(mix_path, film=True)
    fits = [r["rate"] for r in voice_fit(cues, runtime or len(mix) / RATE, max_rate=max_rate)]
    mix = [0.0] * PIECE + mix + [0.0] * PIECE
    late, known, rows, extras = late * RATE, {}, [], []
    with tempfile.TemporaryDirectory(prefix="cine-lines-") as d:
        (Path(d) / "mix.f32").write_bytes(array.array("f", mix).tobytes())
        for c, fit in zip(cues, fits):
            row = {"cue": PIECE + float(c["start"]) * RATE, "path": Path(c["file"]).resolve(), "ways": [], "near": None, "traces": False,
                   "moved": [], "again": [], "rough": False, "out": {"start": float(c["start"]), "file": c["file"], "text": str(c.get("text") or "")}}
            for r in ([fit, 1.0] if fit > 1.0005 else [1.0]):  # sped up by `voice fit`, or laid in as recorded
                if (row["path"], r) not in known:
                    line = sound(c["file"], ("atempo=%.4f," % r if r > 1.0005 else "") + EDGE)
                    line += [0.0] * (WIN - len(line))
                    loud = [(i, dot(line[i:i + WIN], line[i:i + WIN])) for i in range(0, len(line) - WIN + 1, HOP)]
                    bar = max(1e-6, sorted(x for _, x in loud)[int(len(loud) * 0.9)] * 10 ** (-SPEECH_DROP / 10))
                    speech = [i for i, x in loud if x > bar]  # start samples of its speech windows
                    known[row["path"], r] = {"rate": r, "line": line, "speech": speech, "seconds": len(speech) * HOP / RATE, "seen": starts(line, Path(d))}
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
    usual = median([r["near"]["level"] for r in rows if r["near"]] or [0.0])
    def extra(way, k, sign, own):
        p = dict(play(rest, way["line"], way["speech"], k, sign), way=way, own=own)
        floor = own[0]["near"]["level"] if own[0]["near"] else usual
        return p if p["like"] >= LIKE_EXTRA and p["heard"] >= min(MIN_PLAY, 0.6 * way["seconds"]) and p["level"] >= FAINT * floor else None
    for (path, _), way in known.items():
        own = [r for r in rows if r["path"] == path]
        extras += [extra(way, k, sign, own) for k, sign in way["seen"] if all(abs(k - r["cue"]) > late for r in own)]
    for p in sorted(filter(None, extras), key=lambda p: -p["heard"]):  # the best explanation of a sound first
        p = extra(p["way"], p["k"], p["sign"], p["own"])
        if p:
            take_out(rest, p["way"]["line"], p["way"]["speech"], p)
            lost = [r for r in p["own"] if not r["near"] and not r["moved"]]
            (lost[0]["moved"] if lost else p["own"][0]["again"]).append(p)
    return [dict(r["out"], **judge(r, runtime is None and r is rows[-1])) for r in rows]


def judge(row, unknown):
    """The verdict of one cue. unknown: the last line without --runtime, whose speed is a guess from the mix's length."""
    def when(k):
        return "%.2f s" % ((k - PIECE) / RATE)
    near, way, marks, speech = row["near"], row["way"], row["marks"], row["way"]["speech"]
    out = {"rate": way["rate"], "plays": [round((k - PIECE) / RATE, 2) for k in ([near["k"]] if near else []) + [p["at"] for p in row["moved"] + row["again"]]]}
    for applies, verdict, note in (  # the first that applies
            (not speech, "MISSING", "the line's own file holds no sound"),
            (row["again"], "REPEATED", "also plays at " + ", ".join(when(p["at"]) for p in row["again"])),
            (row["moved"], "MOVED", "plays at %s, not at its cue" % "".join(when(p["at"]) for p in row["moved"])),
            (unknown and way["rate"] > 1.0005 and 0 in marks, "LISTEN", "found in part or not at all; its speed is a guess without --runtime"),
            (1 not in marks and (row["traces"] or None in marks), "LISTEN", "only traces of it at its cue: the bed is over it, or most of it is gone"),
            (1 not in marks, "MISSING", "not found at x%.2f speed: absent, buried, or laid at another speed" % way["rate"])):
        if applies:
            return dict(out, verdict=verdict, note=note)
    gone, dim = [], []
    for run in [list(r) for heard, r in groupby(range(len(marks)), key=lambda j: marks[j] == 1) if not heard]:
        none = [j for j in run if marks[j] == 0]
        if (len(none) + 1) * HOP / RATE >= (2 * HOLE if row["rough"] else HOLE):
            gone.append("%s: %.2f s of speech not heard, from %s of the mix" % ("head" if run[0] == 0 else "tail" if run[-1] == len(marks) - 1 else "inside",
                        (len(none) + 1) * HOP / RATE, when(row["k"] + speech[none[0]])))
        elif (len(run) + 1) * HOP / RATE >= HOLE:
            dim.append("%.2f s from %s" % ((len(run) + 1) * HOP / RATE, when(row["k"] + speech[run[0]])))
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
            try:
                voice_fit([c])
            except KeyError:
                raise ValueError('%s does not say how long it is; add "seconds": <its length> to its cue' % c["file"])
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
    except (SystemExit, OSError) as e:  # also how cine's helpers report a tool or a file that fails
        print(e, file=sys.stderr)
        return 2
    good = sum(r["verdict"] == "OK" for r in rows)
    text = ["%7.2fs %-8s %s%s" % (r["start"], r["verdict"], r["text"][:48] or Path(r["file"]).name, "  (%s)" % r["note"] if r["note"] else "") for r in rows]
    print(json.dumps(rows, indent=2) if a.json else "\n".join(text + ["line check: %d of %d OK" % (good, len(rows))]))
    return 0 if good == len(rows) else 1


if __name__ == "__main__":
    sys.exit(main())
