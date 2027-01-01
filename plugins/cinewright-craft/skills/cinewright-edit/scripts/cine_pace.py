#!/usr/bin/env python3
"""cinewright pace: how even the shot lengths of a cut are. Run it; do not read it.

  python scripts/cine_pace.py CUT [--json]

CUT is a cut list (edit/cut.json or the table in edit/cut.md) or a project folder that holds one; not a video, since
scene detection found 8 of 12 cuts in one of ours and a missed cut makes a film look more varied. Spread = standard deviation of the shot lengths / their mean.
It is held against 145,319 shots of 134 Hollywood films (1935-2005, N. Redfern's hollywood-hawkes data) and 200
annotated phone videos (AutoShot), which agree. EVEN marks a stretch more even than 99 in 100 there; it says
unusual, not bad: a cut to a steady beat, or a trailer's fast last run of one-second shots, is even on purpose. Python 3.9+, standard library only.
"""
# harvestwright: the-cinema-of-eisenstein-with-a Bordwell, The Cinema of Eisenstein (1993), pp. 46, 131 tier A 2027-01-01
import argparse
import importlib.util
import json
import math
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("cine_post", HERE / "cine_post.py")
post = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(post)

WINDOW = 13
# shots in a row: spread that 1 in 100 runs is under, and the middle run
FILMS = {6: (0.19, 0.63), 8: (0.24, 0.67), 10: (0.27, 0.71), 13: (0.30, 0.74), 20: (0.36, 0.80), 40: (0.47, 0.88)}


def usual(n):
    """(1 in 100 is under, middle) for a run of n shots, between the rows of FILMS; None under 6 shots."""
    if n < 6:
        return None
    n, keys = min(n, 40), sorted(FILMS)
    hi = next(k for k in keys if k >= n)
    lo = max([k for k in keys if k <= n])
    w = 0 if hi == lo else math.log(n / lo) / math.log(hi / lo)
    return tuple(a + (b - a) * w for a, b in zip(FILMS[lo], FILMS[hi]))


def spread(v):
    return statistics.stdev(v) / statistics.mean(v)


def lengths(cut):
    """[(name, seconds)] of every shot, in order."""
    if cut.is_dir():
        cut = next((cut / "edit" / f for f in ("cut.json", "cut.md") if (cut / "edit" / f).is_file()), cut / "edit" / "cut.json")
    if not cut.is_file():
        raise SystemExit("%s not found" % cut)
    if cut.suffix.lower() not in (".json", ".md"):
        raise SystemExit("%s is no cut list (.json or .md)" % cut)
    try:
        rows = post.cut_rows(cut)
        out = [(str(r.get("slate", i)), float(r["out"]) - float(r["in"])) for i, r in enumerate(rows, 1)]
    except (ValueError, KeyError, TypeError, AttributeError) as e:
        raise SystemExit("%s is no cut list with in and out per row (%s: %s)" % (cut, type(e).__name__, e))
    bad = [n for n, s in out if not 0 < s < 1e6]
    if bad:
        raise SystemExit("row(s) %s: out is not after in" % ", ".join(bad))
    return out


def even_runs(v):
    """Stretches [(first, last, lowest spread)] in which every run of WINDOW shots (or the whole cut, if shorter) is under 1 in 100."""
    n = min(WINDOW, len(v))
    if n < 6:
        return []
    out = []
    for i in range(len(v) - n + 1):
        s = spread(v[i:i + n])
        if s >= usual(n)[0]:
            continue
        if out and i <= out[-1][1]:
            out[-1] = (out[-1][0], i + n - 1, min(s, out[-1][2]))
        else:
            out.append((i, i + n - 1, s))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(prog="cine_pace.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cut", type=Path)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    shots = lengths(a.cut)
    v = [s for _n, s in shots]
    if not v:
        raise SystemExit("%s has no rows" % a.cut)
    runs = even_runs(v)
    rep = {"shots": len(v), "seconds": round(sum(v), 3), "mean": round(sum(v) / len(v), 3), "shortest": round(min(v), 3), "longest": round(max(v), 3),
           "spread": round(spread(v), 3) if len(v) > 1 else None, "usual": [round(x, 2) for x in usual(len(v))] if len(v) > 5 else None,
           "even": [{"from": shots[i][0], "to": shots[j][0], "shots": j - i + 1, "spread": round(s, 3)} for i, j, s in runs]}
    if a.json:
        print(json.dumps(rep, indent=2, ensure_ascii=False))
        return 0
    print("%d shots, %.1f s, mean %.2f s, %.2f to %.2f s" % (rep["shots"], rep["seconds"], rep["mean"], rep["shortest"], rep["longest"]))
    if not rep["usual"]:
        print("pace: too few shots to say how even the cut is (6 or more)")
        return 0
    print("spread %.2f; films: %.2f in the middle, 1 in 100 under %.2f, for %d shots in a row" % (rep["spread"], rep["usual"][1], rep["usual"][0], min(40, len(v))))
    for e in rep["even"]:
        print("EVEN shots %s to %s (%d): spread %.2f, as even as a drum beat; on purpose where the piece keeps a beat, or in a trailer's fast last run. "
              "Else give the shots that carry the scene more time and cut the rest shorter" % (e["from"], e["to"], e["shots"], e["spread"]))
    print("pace: %s" % ("%d even stretch(es)" % len(runs) if runs else "OK"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
