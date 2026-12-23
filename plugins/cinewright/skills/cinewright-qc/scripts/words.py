#!/usr/bin/env python3
"""cinewright words check: did a native-voice take say the card's planned lines?

Run it; do not read it. Python 3.9+, standard library only, needs ffmpeg; the speech check is
voicewright's `vw.py words --transcribe` (faster-whisper), found beside this plugin, in the
agent plugin folder, or at $CINE_VW. Without voicewright it prints SKIP and exits 0.

  python scripts/words.py CLIP --project P --card ID [--max 0.15] [--lang en] [--json]
  python scripts/words.py CLIP --line "the planned line" [--vw PATH/vw.py]

PASS under the word error cap (0.15, i.e. 85 % right). CHECK or WRONGLANG from voicewright is a
FAIL (exit 1): re-render the take before the edit. Run it after `cine.py qc measure` on takes
whose card plans dialogue.

The listen-back gate follows the digital-human-koubo skill of limin112/min-skill (MIT, (c) 2026
Berryxia and andyhuo520), written fresh; credit in the plugin CHANGELOG.
"""
# harvestwright: ms-digital-human https://github.com/limin112/min-skill/tree/main/skills/digital-human-koubo tier - 2026-12-04
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from cine import Project, card_by_id, need_tool, run_tool  # noqa: E402  (synced runtime copy)

CAP = 0.15


def find_vw():
    env = os.environ.get("CINE_VW")
    if env:
        return Path(env) if Path(env).is_file() else None
    for r in list(HERE.parents)[1:6] + [Path.home() / ".claude" / "plugins"]:
        for d in range(4):
            hits = sorted(r.glob("*/" * d + "voicewright/scripts/vw.py"))
            if hits:
                return hits[-1]
    return None


def words_check(clip, lines, lang=None, cap=CAP, vw=None):
    vw = vw or find_vw()
    if not vw:
        return {"status": "SKIP", "text": "voicewright not found (install it or set CINE_VW); words not checked"}
    if not lines:
        return {"status": "SKIP", "text": "no planned line; words not checked"}
    tmp = Path(tempfile.mkdtemp(prefix="cine-words-"))
    try:
        wav = tmp / "take.wav"
        run_tool([need_tool("ffmpeg"), "-v", "error", "-y", "-i", str(clip), "-vn", "-ac", "1", "-ar", "16000", str(wav)])
        args = [sys.executable, str(vw), "words", str(wav), "--transcribe", "--json", "--max", str(cap), "--text", " ".join(lines)]
        r = subprocess.run(args + (["--lang", lang] if lang else []), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)
    finally:
        shutil.rmtree(str(tmp), ignore_errors=True)
    rows = []
    for ln in r.stdout.splitlines():
        try:
            row = json.loads(ln)
        except ValueError:
            continue
        if isinstance(row, dict) and "status" in row:
            rows.append(row)
    if not rows:
        return {"status": "SKIP", "text": "voicewright gave no result (%s)" % (r.stderr.strip()[-200:] or "exit %d" % r.returncode)}
    st = rows[0]["status"]
    bad = st in ("CHECK", "WRONGLANG")
    err = rows[0].get("wer", rows[0].get("cer"))
    return {"status": "FAIL" if bad else "PASS", "voicewright": rows[0],
            "text": "words %s: error %s, cap %.2f%s" % (st, err, cap, "; re-render the take before the edit" if bad else "")}


def main(argv=None):
    g = argparse.ArgumentParser(prog="words.py", description=__doc__.split("\n")[0])
    g.add_argument("clip")
    g.add_argument("--project")
    g.add_argument("--card", help="card id or a label such as 1A+1B")
    g.add_argument("--line", action="append", default=[], help="a planned line (instead of --card)")
    g.add_argument("--lang", help="expected language code; another language is WRONGLANG")
    g.add_argument("--max", type=float, default=CAP)
    g.add_argument("--vw", help="path to voicewright's vw.py")
    g.add_argument("--json", action="store_true")
    a = g.parse_args(argv)
    lines, lang = list(a.line), a.lang
    if a.card:
        if not a.project:
            g.error("--card needs --project")
        p = Project(a.project)
        for cid in a.card.split("+"):
            c = card_by_id(p, cid)
            lines += [d["line"] for d in c.get("dialogue", []) if d.get("line")]
            lang = lang or c.get("language")
    res = words_check(a.clip, lines, lang, a.max, Path(a.vw) if a.vw else None)
    print(json.dumps(res, indent=2, ensure_ascii=False) if a.json else "%-4s %s" % (res["status"], res["text"]))
    return 1 if res["status"] == "FAIL" else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
