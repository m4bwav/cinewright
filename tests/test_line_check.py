"""Tests for cinewright-sound scripts/line_check.py. Run: python -m unittest discover -s tests"""
# harvestwright: ishandutta2007-awesome-video-gen https://github.com/ishandutta2007/Awesome-Video-Gen tier - 2026-12-22
import json
import math
import random
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path

TOOL = Path(__file__).resolve().parent.parent / "plugins" / "cinewright-craft" / "skills" / "cinewright-sound" / "scripts" / "line_check.py"
RATE = 16000
FAULT = """import runpy, subprocess, sys
real, (kind, name), sys.argv = subprocess.run, sys.argv[1:3], sys.argv[3:]
def run(args, **kw):  # the ffmpeg call that reads the named file goes wrong
    if name not in " ".join(args) or "-show_entries" in args:
        return real(args, **kw)
    if kind == "unstarted":
        raise OSError("out of memory")
    p = subprocess.Popen(args, stdout=subprocess.PIPE)
    out, _, _ = p.stdout.read(9000), p.kill(), p.communicate()
    return subprocess.CompletedProcess(args, p.returncode or 1, out, b"")
subprocess.run = run
runpy.run_path(sys.argv[0], run_name="__main__")"""


def syllables(seed, seconds):
    """Speech-like sound: short syllables, each its own pitch glide, overtones and hiss, with gaps between them."""
    rnd, out = random.Random(seed), []
    while len(out) < seconds * RATE:
        n, f, bend = int(rnd.uniform(0.14, 0.24) * RATE), rnd.uniform(110, 240), rnd.uniform(-60, 60)
        tones = [rnd.uniform(0.1, 1) for _ in range(12)]
        for i in range(n):
            v = sum(a * math.sin(2 * math.pi * (f + bend * i / n / 2) * i / RATE * (h + 1)) for h, a in enumerate(tones)) / 12 + rnd.gauss(0, 0.05)
            out.append(0.5 * v * math.sin(math.pi * i / n) ** 0.5)
        out += [0.0] * int(0.03 * RATE)
    return out[:int(seconds * RATE)]


def write(path, x):
    with wave.open(str(path), "wb") as w:
        w.setparams((1, 2, RATE, 0, "NONE", ""))
        w.writeframes(b"".join(struct.pack("<h", max(-32767, min(32767, int(v * 32767)))) for v in x))
    return path


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg not installed")
class TestLineCheck(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        cls.addClassCleanup(shutil.rmtree, cls.tmp)
        cls.lines = [syllables(s, 2.4) for s in (1, 2, 3)]
        cls.files = [write(cls.tmp / ("l%d.wav" % i), x).name for i, x in enumerate(cls.lines)]

    def check(self, laid, cues, bed=0.02, code=None, mix=None, fault=(), said=""):
        random.seed(9)  # laid: (samples, start) over a bed; cues: (start, file) or the text of the file
        out = [bed * (math.sin(1382 * i / RATE) + math.sin(8294 * i / RATE)) + random.gauss(0, bed / 4) for i in range(13 * RATE)]
        for x, t in laid:
            for i, v in enumerate(x[:len(out) - int(t * RATE)]):
                out[int(t * RATE) + i] += 0.7 * v
        (self.tmp / "cues.json").write_text(cues if isinstance(cues, str) else json.dumps([{"start": t, "file": f} for t, f in cues]), encoding="utf-8")
        r = subprocess.run([sys.executable, *fault, str(TOOL), str(mix or write(self.tmp / "mix.wav", out)), str(self.tmp / "cues.json"), "--json"],
                           capture_output=True, text=True, encoding="utf-8")
        self.assertNotIn("Traceback", r.stderr)
        self.assertIn(said, r.stderr)
        rows = json.loads(r.stdout or "[]")
        self.assertEqual(r.returncode, code if code is not None else int(any(x["verdict"] != "OK" for x in rows)), r.stdout + r.stderr)
        return [x["verdict"] for x in rows], rows

    def test_whole_lines_pass_and_each_fault_is_named(self):
        (a, b, c), half, cues = self.lines, int(1.4 * RATE), list(zip((0.5, 3.5, 6.5), self.files))
        gap = b[:int(0.8 * RATE)] + [0.0] * int(0.7 * RATE) + b[int(1.5 * RATE):]
        self.assertEqual(self.check([(a, 0.5), (b, 3.5), (c, 6.5)], cues, 0.08)[0], ["OK"] * 3)
        subprocess.run("ffmpeg -v error -ss 0.4 -itsoffset 0.4 -i mix.wav -f lavfi -i color=s=64x64:r=5:d=13 -c:v mpeg4 late.mp4".split(), cwd=self.tmp, check=True)
        self.assertEqual(self.check([], cues, mix=self.tmp / "late.mp4")[0], ["OK"] * 3)  # a film whose sound starts after its picture
        self.assertEqual(self.check([(a, 0.5), ([-v for v in b], 3.5), (c, 6.5)], cues)[0], ["OK"] * 3)  # polarity is no fault
        for laid, want, note in (([(b[:half], 3.5)], "CUT", "tail"), ([(gap, 3.5)], "CUT", "inside"), ([], "MISSING", "not found"),
                                 ([(b, 4.0)], "MOVED", "4.00 s"), ([(b, 3.5), (b[:half], 9.5)], "REPEATED", "9.50 s"),
                                 ([(b, 3.5), (b[half:], 9.5)], "REPEATED", "9.45 s")):  # a fragment is named where it is heard, on a grid of 0.05 s
            got, rows = self.check([(a, 0.5), (c, 6.5)] + laid, cues)
            self.assertEqual((got, note in rows[1]["note"]), (["OK", want, "OK"], True), rows[1])

    def test_listed_lines_that_share_sound_are_not_each_others_repeats(self):
        (a, _, c), cut = self.lines, int(1.2 * RATE)  # one recording under two names, two lines with the same first words, two similar sentences
        for name, x in (("twin", a), ("opening", a[:cut] + c[:cut]), ("like", [0.5 * x + 0.85 * y for x, y in zip(a, c)])):
            write(self.tmp / (name + ".wav"), x)
            cues = [(0.5, "l0.wav"), (6.5, name + ".wav")]
            self.assertEqual(self.check([(a, 0.5), (x, 6.5)], cues)[0], ["OK", "OK"], name)
            self.assertEqual(self.check([(a, 0.5)], cues)[0], ["OK", "MISSING"], name)
            self.assertEqual(self.check([(a, 0.5), (x[:cut], 6.5)], cues)[0], ["OK", "CUT"], name)
        self.assertEqual(self.check([(a, 0.5), (a, 6.5)], [(0.5, "l0.wav"), (6.5, "l0.wav")])[0], ["OK", "OK"])

    def test_a_sped_up_line_is_found_and_never_called_a_fault_when_whole(self):
        whole = ["OK", "LISTEN"]
        for before, after, want in (("", "", ["OK"]), ("aresample=48000,", "", whole), ("atrim=start=0.01,", "", whole), ("", "atrim=end=0.9,", ["CUT"])):
            chain = "[0:a]%satempo=1.297,%sadelay=500|500[a];[1:a]adelay=2600|2600[b];[a][b]amix=inputs=2:normalize=0" % (before, after)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "l0.wav", "-i", "l1.wav", "-filter_complex", chain, "fit.wav"], cwd=self.tmp, check=True)
            got, rows = self.check([], [(0.5, "l0.wav"), (2.6, "l1.wav")], mix=self.tmp / "fit.wav")
            self.assertIn(got[0], want, before + after)
            self.assertEqual((got[1], rows[0]["rate"]), ("OK", 1.297))

    def test_input_that_cannot_be_used_is_told_from_a_fault(self):
        write(self.tmp / "empty.wav", [])
        for text in ("", "[]", "{}", "not json", '[{"start": 0, "file": null}]', '[{"start": -1, "file": "l0.wav"}]', '[{"start": 0, "file": "empty.wav"}]',
                     '[{"start": "NaN", "file": "l0.wav"}]', '[{"start": 0, "file": "gone.wav"}]'):
            self.check([], text, mix=self.tmp / "l0.wav", code=2)
        self.check([], [(0, "l0.wav")], mix=self.tmp / "gone.wav", code=2)
        subprocess.run("ffmpeg -v error -i l0.wav -f flac - > pipe.flac", shell=True, cwd=self.tmp, check=True)  # its header gives no length
        self.check([], [(0, "pipe.flac")], mix=self.tmp / "l0.wav", code=2, said='add "seconds"')
        self.check([], "\ufeff" + '[{"start": 0, "file": "pipe.flac", "seconds": 2.4}]', mix=self.tmp / "l0.wav", code=0)

    def test_sound_ffmpeg_does_not_decode_whole_gives_its_error_and_no_verdict(self):
        cues, mix, bad = list(zip((0.5, 3.5, 6.5), self.files)), self.tmp / "mix.wav", self.tmp / "bad.flac"
        self.check(list(zip(self.lines, (0.5, 3.5, 6.5))), cues, code=0)
        for fault, said in (("killed l1.wav", "no message"), ("killed mix.wav", "mix.wav"), ("killed mix.f32", "mix.f32"), ("unstarted l1.wav", "memory")):
            self.check([], cues, mix=mix, code=2, fault=("-c", FAULT, *fault.split()), said=said)
        for name, kind, said in [(n, *k) for n in ("l1.wav", "mix.wav") for k in (("flac", "[flac"), ("matroska", "ended"), ("ogg", "CRC mismatch"))]:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", self.tmp / name, "-c:a", "flac", "-f", kind, bad], check=True)
            data, at = bad.read_bytes(), bad.stat().st_size * 4 // 5  # damaged for real, a hole or cut short: ffmpeg skips that and still ends with 0
            bad.write_bytes(data[:at] + (bytes(at // 5) + data[at + at // 5:] if kind != "matroska" else b""))
            self.check([], [(t, f.replace(name, "bad.flac")) for t, f in cues], mix=bad if name == "mix.wav" else mix, code=2, said=said)
        stream, data = self.tmp / "stream.wav", mix.read_bytes()  # no length in its header, as speech servers send it: no damage
        stream.write_bytes(data[:40] + b"\xff" * 4 + data[44:])
        got, rows = self.check([], cues[:2] + [(6.5, write(self.tmp / "silent.wav", [0.0] * RATE).name)], mix=stream)
        self.assertEqual((got, rows[2]["note"]), (["OK", "OK", "MISSING"], "the line's own file holds no sound"))
