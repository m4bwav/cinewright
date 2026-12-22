#!/usr/bin/env python3
"""cinewright line check: does every narration line play once, whole and on its cue in the finished mix?

Run it; do not read it. Python 3.9+, standard library only, needs ffmpeg. No model.

  python scripts/line_check.py MIX cues.json [--runtime S] [--max-rate 1.4] [--late 0.15] [--json]

MIX is the mix or the delivered film. cues.json is the list `cine.py voice fit` reads ({"start", "file"} per
line, "text" optional); give the same --runtime and --max-rate, so a line that was sped up is looked for sped up.

Per cue: OK; CUT (0.3 s or more of its speech is not heard at its head, tail or inside); REPEATED (the same
recording also plays where no cue asks for it); MOVED (it plays, but not at its cue); MISSING (not found: absent
or buried); MASKED (found, but the bed is too loud there to say whether it is whole). Exit 1 unless all are OK.

How far to trust it: a repeat, a missing line or a cut in the recording you listed is reliable. MASKED is a hint
to listen. It cannot see another take of the same words, a line changed by heavy effects or a changed pitch, or
whether a line is easy to understand.

The question (each declared line once and whole in the delivered sound) comes from OrkasVideoStudio's delivery
check (MIT, (c) 2026 Orkas). The method here is different and written fresh: a matched filter finds the plays, and
the line's own gain in the mix, window by window, says which words are there.
"""
# harvestwright: ishandutta2007-awesome-video-gen https://github.com/ishandutta2007/Awesome-Video-Gen tier - 2026-12-22
import argparse
import array
import json
import math
import subprocess
import sys
import tempfile
from itertools import accumulate
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from cine import need_tool, pcm, voice_fit  # noqa: E402  (synced runtime copy)

RATE = 8000
EDGE = "highpass=f=500:poles=1"   # tilts speech and bed alike, so bass does not hide a line
PIECE = 4.0        # seconds of line per matched filter
PEAK = 9.0         # a play stands this many robust deviations over the rest of the filter's output
MIN_CORR = 0.06    # ... and correlates at least this much
SAME = 0.15        # plays closer than this are one play (echo, pitch side peaks)
WIN, HOP = 0.1, 0.05
SPEECH_DROP = 25.0  # a window this far under the line's loud windows is a pause
HEARD = 0.35       # gain under this share of the play's gain is not heard
HOLE = 0.3         # seconds of unheard speech that make a fault
MIN_PLAY = 0.4     # seconds heard for a stretch to count as a play
ALIKE = 0.35       # ... and how much those seconds must correlate with the line


def matched(mix_file, piece, tmp):
    """Correlation of the piece with the mix at every start (index 0 = the mix's first sample)."""
    rev = tmp / "piece.f32"
    rev.write_bytes(array.array("f", reversed(piece)).tobytes())
    raw = ["-f", "f32le", "-ar", str(RATE), "-ac", "1", "-i"]
    r = subprocess.run([need_tool("ffmpeg"), "-v", "error"] + raw + [str(mix_file)] + raw + [str(rev), "-filter_complex",
                       "[0:a][1:a]afir", "-f", "f32le", "-"], capture_output=True)
    if r.returncode != 0:
        raise SystemExit("ffmpeg afir failed: %s" % r.stderr.decode("utf-8", "replace").strip()[-400:])
    out = array.array("f")
    out.frombytes(r.stdout[:len(r.stdout) // 4 * 4])
    return out[len(piece) - 1:]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def starts(mix, energy, mix_file, line, tmp):
    """Mix samples at which the line's first sample would sit, for every play found, strongest first."""
    n, found = int(PIECE * RATE), []
    cuts = list(range(0, max(1, len(line) - n // 4), n))
    for i, at in enumerate(cuts):
        piece = line[at:cuts[i + 1] if i + 1 < len(cuts) else len(line)]
        size, power = len(piece), dot(piece, piece)
        if power <= 1e-9 * size:
            continue
        out = matched(mix_file, piece, tmp)
        step = RATE // 20
        peaks = []
        for b in range(0, len(out), step):
            block = out[b:b + step]
            top = max(block)
            peaks.append((top, b + block.index(top)))
        quiet = sorted(p for p, _ in peaks)
        mid = quiet[len(quiet) // 2]
        dev = 1.4826 * sorted(abs(p - mid) for p in quiet)[len(quiet) // 2]
        tried = []
        for top, k in sorted(peaks, reverse=True):
            if top <= mid + PEAK * dev or len(tried) == 12:
                break
            if k + size > len(mix) or any(abs(k - o) <= SAME * RATE for o in tried):
                continue
            tried.append(k)
            e = energy[k + size] - energy[k]
            corr = dot(piece, mix[k:k + size]) / math.sqrt(power * e) if e > 1e-9 else 0.0
            if corr >= MIN_CORR:
                found.append((corr, k - at))
    found.sort(reverse=True)
    kept = []
    for corr, k in found:
        if all(abs(k - o) > SAME * RATE for _, o in kept):
            kept.append((corr, k))
    return kept


def windows(line):
    """Start samples of the line's speech windows."""
    w, h = int(WIN * RATE), int(HOP * RATE)
    e = [(i, dot(line[i:i + w], line[i:i + w]) / w) for i in range(0, max(1, len(line) - w + 1), h)]
    loud = sorted(x for _, x in e)[int(len(e) * 0.9)] if e else 0.0
    return [i for i, x in e if x > 1e-9 and x > loud * 10 ** (-SPEECH_DROP / 10)]


def play(mix, line, speech, k):
    """One play at mix sample k: per speech window heard (1), not heard (0) or masked by the bed (None)."""
    w, gains = int(WIN * RATE), []
    for i in speech:
        a, b = line[i:i + w], mix[max(0, k + i):max(0, k + i + w)]
        if k + i < 0 or len(b) < len(a):
            gains.append((0.0, 0.0))
            continue
        p = dot(a, a)
        g = dot(a, b) / p
        rest = max(0.0, dot(b, b) - g * g * p)
        gains.append((g, math.sqrt(20.0 * rest / (len(a) * p))))  # its error, taking 20 samples as one free one
    near = [sorted(g for g, _ in gains[max(0, j - 1):j + 2]) for j in range(len(gains))]
    smooth = [g[len(g) // 2] for g in near]
    level = max(smooth) if smooth else 0.0
    if level <= 0:
        return [0] * len(speech)
    level = sorted(g for g in smooth if g >= level / 2)
    level = level[len(level) // 2]
    marks = []
    for g, (_, err) in zip(smooth, gains):
        marks.append(1 if g >= HEARD * level else None if err > HEARD * level else 0)
    return marks


def likeness(mix, line, speech, k, marks):
    """Correlation over the windows heard: a chance match of other speech stays low."""
    w, ab, aa, bb = int(WIN * RATE), 0.0, 0.0, 0.0
    for i, m in zip(speech, marks):
        if m == 1:
            a, b = line[i:i + w], mix[k + i:k + i + w]
            ab, aa, bb = ab + dot(a, b), aa + dot(a, a), bb + dot(b, b)
    return ab / math.sqrt(aa * bb) if aa * bb > 0 else 0.0


def seconds(marks, speech, want):
    """Seconds of the line under the windows marked `want`, overlaps counted once."""
    end, total = -1.0, 0.0
    for i, m in zip(speech, marks):
        if m == want:
            a, b = i / RATE, i / RATE + WIN
            total += b - max(a, end) if end > a else WIN
            end = b
    return total


def holes(marks, speech):
    """(where, line second, length) for each stretch of speech not heard, long enough to matter."""
    out, j = [], 0
    hit = [n for n, m in enumerate(marks) if m == 1]
    while j < len(marks):
        if marks[j] != 0:
            j += 1
            continue
        e = j
        while e + 1 < len(marks) and marks[e + 1] == 0:
            e += 1
        length = seconds(marks[j:e + 1], speech[j:e + 1], 0)
        if length >= HOLE:
            where = "tail" if hit and j > hit[-1] else "head" if hit and e < hit[0] else "inside"
            out.append((where, round(speech[j] / RATE, 2), round(length, 2)))
        j = e + 1
    return out


def check(mix_path, cues, runtime=None, max_rate=1.4, late=0.15):
    cues = sorted(cues, key=lambda c: float(c["start"]))
    mix = pcm(mix_path, RATE, EDGE)
    if not mix:
        raise SystemExit("%s: no sound could be read" % mix_path)
    pad = int(PIECE * RATE)
    mix = [0.0] * pad + mix + [0.0] * pad
    energy = [0.0] + list(accumulate(x * x for x in mix))
    rates = [r["rate"] for r in voice_fit(cues, runtime, max_rate=max_rate)]
    rows = []
    with tempfile.TemporaryDirectory(prefix="cine-lines-") as d:
        tmp = Path(d)
        mix_file = tmp / "mix.f32"
        mix_file.write_bytes(array.array("f", mix).tobytes())
        known = {}
        for c, rate in zip(cues, rates):
            best = None
            for r in ([rate, 1.0] if rate > 1.0005 else [1.0]):  # sped up by `voice fit`, or laid in as recorded
                key = (str(Path(c["file"]).resolve()), r)
                if key not in known:
                    line = pcm(c["file"], RATE, ("atempo=%.4f," % r if r > 1.0005 else "") + EDGE)
                    speech = windows(line) if line else []
                    plays, faint = [], []
                    for corr, k in (starts(mix, energy, mix_file, line, tmp) if speech else []):
                        marks = play(mix, line, speech, k)
                        heard, masked = seconds(marks, speech, 1), seconds(marks, speech, None)
                        real = heard >= masked and likeness(mix, line, speech, k, marks) >= ALIKE and heard >= min(MIN_PLAY, 0.6 * seconds([1] * len(speech), speech, 1))
                        (plays if real else faint).append({"at": (k - pad) / RATE, "corr": corr, "heard": heard, "marks": marks})
                    known[key] = {"rate": r, "speech": speech, "plays": plays, "faint": faint}
                k = known[key]
                if best is None or sum(p["heard"] for p in k["plays"]) > sum(p["heard"] for p in best["plays"]):
                    best = k
            rows.append({"start": float(c["start"]), "file": str(c["file"]), "text": str(c.get("text", "")), "found": best})
    out = []
    for row in rows:
        f = row.pop("found")
        # cues that share this recording: each owns the play nearest its start
        mates = [r["start"] for r in rows if Path(r["file"]).resolve() == Path(row["file"]).resolve()]
        near = [p for p in f["plays"] if abs(p["at"] - row["start"]) <= late]
        extra = [p for p in f["plays"] if all(abs(p["at"] - s) > late for s in mates)]
        row.update(rate=f["rate"], plays=[round(p["at"], 2) for p in sorted(f["plays"], key=lambda p: p["at"])])
        if not f["speech"]:
            row.update(verdict="MISSING", note="the line's own file holds no sound")
        elif not near and any(abs(p["at"] - row["start"]) <= late for p in f["faint"]):
            row.update(verdict="MASKED", note="only traces of it at its cue: the bed is over it, or most of it is gone")
        elif not near and not extra:
            row.update(verdict="MISSING", note="not found in the mix: absent, or buried under the bed")
        elif not near and len(extra) == 1:
            row.update(verdict="MOVED", note="plays at %.2f s, not at its cue" % extra[0]["at"])
        elif extra:
            row.update(verdict="REPEATED", note="also plays at %s" % ", ".join("%.2f s" % p["at"] for p in sorted(extra, key=lambda p: p["at"])))
        else:
            p = max(near, key=lambda p: p["heard"])
            gone = holes(p["marks"], f["speech"])
            masked = seconds(p["marks"], f["speech"], None)
            if gone:
                row.update(verdict="CUT", note="; ".join("%s: %.2f s of speech not heard, from %.2f s of the mix"
                           % (w, n, p["at"] + s) for w, s, n in gone))
            elif masked >= HOLE:
                row.update(verdict="MASKED", note="%.2f s of it cannot be told from the bed; listen there" % masked)
            else:
                row.update(verdict="OK", note="")
        out.append(row)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("mix")
    ap.add_argument("cues")
    ap.add_argument("--runtime", type=float, help="film length in seconds, as given to `voice fit`")
    ap.add_argument("--max-rate", type=float, default=1.4, help="as given to `voice fit`")
    ap.add_argument("--late", type=float, default=0.15, help="seconds a line may sit off its cue (default 0.15)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if not (math.isfinite(a.late) and a.late > 0 and math.isfinite(a.max_rate) and a.max_rate >= 1):
        ap.error("--late must be above 0 and --max-rate at least 1")
    if not Path(a.mix).is_file():
        raise SystemExit("%s: no such file" % a.mix)
    cues = json.loads(Path(a.cues).read_text(encoding="utf-8"))
    if not isinstance(cues, list) or not cues or not all(isinstance(c, dict) and c.get("file") and c.get("start") is not None for c in cues):
        raise SystemExit("%s: need a non-empty list of {\"start\", \"file\"} cues" % a.cues)
    for c in cues:
        try:
            ok = math.isfinite(float(c["start"])) and float(c["start"]) >= 0
        except (TypeError, ValueError):
            ok = False
        if not ok:
            raise SystemExit("%s: a cue's start must be 0 or more seconds, not %r" % (a.cues, c["start"]))
        if not Path(c["file"]).is_file():
            beside = Path(a.cues).resolve().parent / c["file"]
            if not beside.is_file():
                raise SystemExit("%s: no such file" % c["file"])
            c["file"] = str(beside)
    rows = check(a.mix, cues, a.runtime, a.max_rate, a.late)
    bad = [r for r in rows if r["verdict"] != "OK"]
    if a.json:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
    else:
        for r in rows:
            print("%7.2fs %-8s %s%s" % (r["start"], r["verdict"], r["text"][:48] or Path(r["file"]).name, "  (%s)" % r["note"] if r["note"] else ""))
        print("line check: %d of %d OK" % (len(rows) - len(bad), len(rows)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
