#!/usr/bin/env python3
"""cinewright mix profile: learn a mix target from your own finished films, score a new mix against it,
and prove the checker catches planted faults.

Run it; do not read it. Python 3.9+, standard library only, needs ffmpeg.

  python scripts/mix_profile.py build REF1 REF2 REF3 ... --out profile.json
  python scripts/mix_profile.py score MIX [MIX ...] --profile profile.json [--json]
  python scripts/mix_profile.py score --loo --profile profile.json   (or: score --loo REF1 REF2 REF3 ...)
  python scripts/mix_profile.py selftest MIX --profile profile.json [--work DIR]

build measures each reference with model-free meters (EBU R128 loudness, true peak, loudness range,
loudest 3 s over integrated, first sound, end level, fade tail, dead air, largest gap, onset rate,
stereo width, high-band share) and stores per metric the median and a tolerance (twice the robust
spread, never under a floor). score marks each metric ok, near (inside two tolerances) or miss;
exit 1 on any miss. A silent, near-silent or under 1 s input gets status "silent" or "too short" and
exit 1. --loo scores every reference against a profile of the others. selftest renders
seven planted faults of one clean mix (10 dB quiet, 8 dB hot, mono, 3 kHz low-pass, 1.5 s late
start, 2 s hole, 4 s fade-out) and reports which rule each tripped; exit 1 when one slips through.

The idea follows earshot's launch profile (MIT, (c) 2026 Leon Lin), written fresh from harvest notes
without its code; it also scores music share with a model, left out here. Credit in the CHANGELOG.
"""
# harvestwright: earshot-launch-profile https://github.com/Leonxlnx/earshot/blob/main/eval/launch/RESULTS.md tier - 2026-12-13
import argparse
import json
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from cine import longest_run, loudness, need_tool, pcm, read_text, run_tool, window_db, write_text  # noqa: E402  (synced runtime copy)

# Metric: (floor tolerance, side, label). side "both" misses either way, "high" only above the centre, "low" only below.
PROFILE_METRICS = {
    "integrated_lufs": (1.5, "both", "integrated loudness, LUFS"),
    "true_peak_dbtp": (1.0, "high", "true peak, dBTP"),
    "lra_lu": (2.0, "both", "loudness range, LU"),
    "short_over_int_lu": (1.5, "both", "loudest 3 s over integrated, LU"),
    "first_sound_s": (0.3, "high", "seconds to the first sound at body level"),
    "end_level_db": (4.0, "low", "last second against the body, dB"),
    "fade_s": (0.6, "high", "seconds from the last body-level window to the end"),
    "dead_air_s": (0.5, "high", "seconds of near-silence"),
    "largest_gap_s": (0.4, "high", "longest near-silent run, s"),
    "onsets_per_s": (0.6, "both", "level jumps of 6 dB or more per second"),
    "width_db": (4.0, "low", "side over mid energy, dB (mono is very low)"),
    "hf_db": (4.0, "low", "energy above 4 kHz over the whole band, dB (muffled is low)"),
}
PROFILE_SPREAD = 2.0       # tolerance = max(floor, this x robust spread of the references)
PROFILE_NEAR = 2.0         # past the tolerance but inside this many tolerances is a near miss
PROFILE_BODY_DROP = 20.0   # a 100 ms window this far under the body level is not yet "sound"
PROFILE_QUIET_DROP = 35.0  # ... and this far under is near-silence (dead air, gaps)
PROFILE_ONSET_DB = 6.0
PROFILE_MIN_S = 1.0         # shorter input is "too short" to profile
PROFILE_SILENT_LUFS = -60.0  # integrated loudness at or under this is "silent"
PROFILE_SILENT_ABS = -60.0   # a window under this level is near-silence whatever the body level
# Planted faults for selftest: name -> (ffmpeg audio filter, metrics that should trip). {h} {h2} {f} come from the length.
PROFILE_FAULTS = {
    "quiet": ("volume=-10dB", ["integrated_lufs"]),
    "hot": ("volume=8dB", ["integrated_lufs", "true_peak_dbtp"]),
    "mono": ("pan=stereo|c0=0.5*c0+0.5*c1|c1=0.5*c0+0.5*c1", ["width_db"]),
    "muffled": ("lowpass=f=3000,lowpass=f=3000", ["hf_db"]),
    "late-start": ("adelay=1500:all=1", ["first_sound_s"]),
    "hole": ("volume=0:enable='between(t,{h},{h2})'", ["largest_gap_s", "dead_air_s"]),
    "fade-out": ("afade=t=out:st={f}:d=4", ["fade_s", "end_level_db"]),
}


def _median(v):
    s = sorted(v)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2.0


def _ebur_short_max(path):
    r = subprocess.run([need_tool("ffmpeg"), "-nostats", "-hide_banner", "-i", str(path), "-vn", "-filter_complex",
                        "ebur128", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)
    vals = [float(x) for x in re.findall(r"\sS:\s*(-?[\d.]+)", r.stderr)]
    vals = [v for v in vals if v > -70]
    return max(vals) if vals else None


def _energy_db(x):
    if not x:
        return -120.0
    e = sum(v * v for v in x) / len(x)
    return 10 * math.log10(e) if e > 1e-12 else -120.0


class BadInput(Exception):
    """An input the profile cannot judge; .status is "missing", "silent" or "too short"."""

    def __init__(self, path, status, why):
        Exception.__init__(self, "%s: %s (%s)" % (path, status, why))
        self.status = status


def _need_file(path, what):
    if not Path(path).is_file():
        raise SystemExit("mix_profile: %s not found: %s" % (what, path))


def mix_measure(path):
    """Model-free mix metrics of one file (needs ffmpeg). Raises BadInput for missing, silent or too-short input."""
    if not Path(path).is_file():
        raise BadInput(path, "missing", "no such file")
    m = loudness(path)
    smax = _ebur_short_max(path)
    rate, win = 8000, 0.1
    w = window_db(pcm(path, rate), rate, win)
    if not w:
        raise BadInput(path, "silent", "no audio to measure")
    if len(w) * win < PROFILE_MIN_S:
        raise BadInput(path, "too short", "%.2f s, needs %.1f s or more" % (len(w) * win, PROFILE_MIN_S))
    loud = [v for v in w if v > -70]
    il = m.get("integrated_lufs")
    if not loud or il is None or il <= PROFILE_SILENT_LUFS:
        raise BadInput(path, "silent", "integrated loudness %s LUFS" % il)
    body = _median(loud) if loud else -120.0
    first = next((i for i, v in enumerate(w) if v >= body - PROFILE_BODY_DROP), len(w))
    last = max((i for i, v in enumerate(w) if v >= body - 6), default=0)
    quiet = [v < max(body - PROFILE_QUIET_DROP, PROFILE_SILENT_ABS) for v in w]
    end = w[-int(round(1 / win)):]
    onsets = sum(1 for i in range(1, len(w)) if w[i] - w[i - 1] >= PROFILE_ONSET_DB and w[i] >= body - PROFILE_BODY_DROP)
    dur = len(w) * win
    full16 = pcm(path, 16000)
    hf = pcm(path, 16000, "highpass=f=4000,highpass=f=4000")
    mid = pcm(path, rate, "pan=mono|c0=0.5*c0+0.5*c1")
    side = pcm(path, rate, "pan=mono|c0=0.5*c0-0.5*c1")
    m.update({
        "short_over_int_lu": round(smax - m["integrated_lufs"], 2) if smax is not None else None,
        "first_sound_s": round(first * win, 2),
        "end_level_db": round(_median(end) - body, 2),
        "fade_s": round(dur - (last + 1) * win, 2),
        "dead_air_s": round(sum(quiet) * win, 2),
        "largest_gap_s": longest_run(quiet, win),
        "onsets_per_s": round(onsets / dur, 3) if dur else 0.0,
        "width_db": round(max(-60.0, _energy_db(side) - _energy_db(mid)), 2) if mid and side else -60.0,
        "hf_db": round(max(-60.0, _energy_db(hf) - _energy_db(full16)), 2),
        "duration_s": round(dur, 2),
    })
    return m


def profile_build(measures, names=None):
    prof = {"version": 1, "references": names or [], "metrics": {}}
    for k, (floor, side, label) in PROFILE_METRICS.items():
        vals = [mm[k] for mm in measures if mm.get(k) is not None and not math.isinf(mm[k])]
        if not vals:
            continue
        c = _median(vals)
        mad = _median([abs(v - c) for v in vals]) * 1.4826
        prof["metrics"][k] = {"centre": round(c, 3), "tolerance": round(max(floor, PROFILE_SPREAD * mad), 3), "side": side,
                              "label": label, "n": len(vals)}
    return prof


def profile_score(prof, mm):
    rows = []
    for k, spec in prof["metrics"].items():
        v = mm.get(k)
        if v is None:
            continue
        v = -120.0 if math.isinf(v) else v
        gap = v - spec["centre"]
        off = abs(gap) if spec["side"] == "both" else max(0.0, gap if spec["side"] == "high" else -gap)
        status = "ok" if off <= spec["tolerance"] else ("near" if off <= PROFILE_NEAR * spec["tolerance"] else "miss")
        rows.append({"metric": k, "value": v, "centre": spec["centre"], "tolerance": spec["tolerance"], "gap": round(gap, 2),
                     "status": status, "label": spec["label"]})
    return rows


def profile_lines(rows):
    out = ["%-18s %9s %9s %7s %8s  %s" % ("metric", "value", "centre", "tol", "gap", "status")]
    for r in rows:
        out.append("%-18s %9.2f %9.2f %7.2f %+8.2f  %s" % (r["metric"], r["value"], r["centre"], r["tolerance"], r["gap"], r["status"]))
    return out


def profile_selftest(mix, prof, work):
    work = Path(work)
    work.mkdir(parents=True, exist_ok=True)
    dur = mix_measure(mix)["duration_s"]
    res = []
    for name, (af, expect) in PROFILE_FAULTS.items():
        af = af.format(h=round(dur / 2 - 1, 2), h2=round(dur / 2 + 1, 2), f=round(max(0.0, dur - 4), 2))
        out = work / ("fault-%s.wav" % name)
        run_tool([need_tool("ffmpeg"), "-v", "error", "-y", "-i", str(mix), "-vn", "-ac", "2", "-af", af, "-c:a", "pcm_s16le", str(out)])
        rows = profile_score(prof, mix_measure(out))
        tripped = [r["metric"] for r in rows if r["status"] == "miss"]
        res.append({"fault": name, "expect": expect, "tripped": tripped, "caught": any(e in tripped for e in expect)})
    return res


def cmd_profile(a):
    if a.action == "build":
        ms = []
        for f in a.files:
            try:
                ms.append(mix_measure(f))
            except BadInput as e:
                raise SystemExit("mix_profile build: reference %s" % e)
        prof = profile_build(ms, [Path(f).name for f in a.files])
        prof["measures"] = {Path(f).name: m for f, m in zip(a.files, ms)}
        out = Path(a.out or "mix-profile.json")
        write_text(out, json.dumps(prof, indent=2) + "\n")
        print("wrote %s: %d references, %d metrics" % (out, len(ms), len(prof["metrics"])))
        return 0
    if a.action == "score" and a.loo and not a.profile:
        if len(a.files) < 3:
            raise SystemExit("--loo needs 3 or more reference mixes, or --profile built from them")
        ms = {}
        for f in a.files:
            try:
                ms[Path(f).name] = mix_measure(f)
            except BadInput as e:
                raise SystemExit("mix_profile loo: reference %s" % e)
        prof = {"measures": ms}
    elif a.profile:
        _need_file(a.profile, "profile")
        try:
            prof = json.loads(read_text(a.profile))
        except ValueError as e:
            raise SystemExit("mix_profile: profile %s is not valid JSON: %s" % (a.profile, e))
    else:
        raise SystemExit("give --profile (score --loo can take the reference mixes instead)")
    if a.action == "score":
        if a.loo:
            ms = prof.get("measures") or {}
            if len(ms) < 3:
                raise SystemExit("--loo needs a profile built from 3 or more references")
            misses = 0
            for name, m in ms.items():
                rows = profile_score(profile_build([v for k, v in ms.items() if k != name]), m)
                bad = ["%s %s" % (r["metric"], r["status"]) for r in rows if r["status"] != "ok"]
                misses += sum(1 for r in rows if r["status"] == "miss")
                print("%s: %s" % (name, ", ".join(bad) or "all ok"))
            print("mix_profile loo: %d references, %d misses" % (len(ms), misses))
            return 1 if misses else 0
        if not a.files:
            raise SystemExit("give a mix to score, or --loo")
        worst = 0
        for f in a.files:
            try:
                mm = mix_measure(f)
            except BadInput as e:
                if a.json:
                    print(json.dumps({"file": str(f), "status": e.status, "error": str(e)}, indent=2))
                print("== %s" % f)
                print("mix_profile score: %s" % e)
                worst = max(worst, 1)
                continue
            rows = profile_score(prof, mm)
            n = sum(1 for r in rows if r["status"] == "miss")
            if a.json:
                print(json.dumps({"file": str(f), "rows": rows}, indent=2))
            else:
                print("== %s" % f)
                for line in profile_lines(rows):
                    print(line)
            print("mix_profile score: %d ok, %d near, %d miss" % (sum(1 for r in rows if r["status"] == "ok"),
                                                                 sum(1 for r in rows if r["status"] == "near"), n))
            worst = max(worst, n)
        return 1 if worst else 0
    if len(a.files) != 1:
        raise SystemExit("selftest takes one clean mix")
    try:
        with tempfile.TemporaryDirectory() as tmp:
            res = profile_selftest(a.files[0], prof, a.work or tmp)
    except BadInput as e:
        raise SystemExit("mix_profile selftest: %s" % e)
    for r in res:
        print("%-10s %-6s tripped: %s" % (r["fault"], "CAUGHT" if r["caught"] else "MISSED", ", ".join(r["tripped"]) or "nothing"))
    missed = [r["fault"] for r in res if not r["caught"]]
    print("mix_profile selftest: %d of %d faults caught%s" % (len(res) - len(missed), len(res),
                                                            (" (missed: %s)" % ", ".join(missed)) if missed else ""))
    return 1 if missed else 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="mix_profile.py", description="mix profile from reference films (needs ffmpeg)")
    ap.add_argument("action", choices=["build", "score", "selftest"])
    ap.add_argument("files", nargs="*", help="build: reference mixes; score: mixes; selftest: one clean mix")
    ap.add_argument("--out", help="build: profile JSON (default mix-profile.json)")
    ap.add_argument("--profile", help="score/selftest: profile JSON (score --loo can take reference mixes instead)")
    ap.add_argument("--loo", action="store_true", help="score: each reference against a profile of the others")
    ap.add_argument("--work", help="selftest: keep the faulted files here")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_intermixed_args(argv)  # 3.9 argparse drops positionals after a flag otherwise
    if a.action == "build" and len(a.files) < 2:
        ap.error("build needs two or more reference mixes")
    return cmd_profile(a)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
