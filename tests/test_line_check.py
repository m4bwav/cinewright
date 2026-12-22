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

REPO = Path(__file__).resolve().parent.parent
TOOL = REPO / "plugins" / "cinewright-craft" / "skills" / "cinewright-sound" / "scripts" / "line_check.py"
RATE = 16000


def syllables(seed, seconds):
    """Speech-like sound: 0.2 s syllables, each its own pitch glide, overtones and hiss, with short gaps."""
    rnd, out = random.Random(seed), []
    while len(out) < seconds * RATE:
        n, f, bend = int(rnd.uniform(0.14, 0.24) * RATE), rnd.uniform(110, 240), rnd.uniform(-60, 60)
        tones = [rnd.uniform(0.1, 1) for _ in range(12)]
        phase = 0.0
        for i in range(n):
            phase += 2 * math.pi * (f + bend * i / n) / RATE
            v = sum(a * math.sin(phase * (h + 1)) for h, a in enumerate(tones)) / 12 + rnd.gauss(0, 0.05)
            out.append(0.5 * v * math.sin(math.pi * i / n) ** 0.5)
        out += [0.0] * int(0.03 * RATE)
    return out[:int(seconds * RATE)]


def write(path, x):
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<h", max(-32767, min(32767, int(v * 32767)))) for v in x))
    return path


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg not installed")
class TestLineCheck(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.tmp = Path(cls._tmp.name)
        cls.lines = [syllables(s, 2.4) for s in (1, 2, 3)]
        cls.at = [0.5, 3.5, 6.5]
        cls.cues = [{"start": t, "file": "l%d.wav" % i, "text": "line %d" % i} for i, t in enumerate(cls.at)]
        for i, x in enumerate(cls.lines):
            write(cls.tmp / ("l%d.wav" % i), x)
        (cls.tmp / "cues.json").write_text(json.dumps(cls.cues), encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def mix(self, laid, bed=0.02, seconds=13.0):
        rnd = random.Random(9)
        out = [bed * (math.sin(2 * math.pi * 220 * i / RATE) + math.sin(2 * math.pi * 1320 * i / RATE)) + rnd.gauss(0, bed / 4)
               for i in range(int(seconds * RATE))]
        for x, t in laid:
            k = int(round(t * RATE))
            for i, v in enumerate(x):
                if k + i < len(out):
                    out[k + i] += 0.7 * v
        return write(self.tmp / "mix.wav", out)

    def run_tool(self, *args, code=None):
        r = subprocess.run([sys.executable, str(TOOL)] + [str(a) for a in args], capture_output=True, text=True, encoding="utf-8")
        if code is not None:
            self.assertEqual(r.returncode, code, r.stdout + r.stderr)
        return r

    def verdicts(self, laid, code, bed=0.02, *extra):
        r = self.run_tool(self.mix(laid, bed), self.tmp / "cues.json", "--json", *extra, code=code)
        rows = json.loads(r.stdout)
        return [x["verdict"] for x in rows], rows

    def test_whole_lines_pass_over_a_loud_bed(self):
        self.assertEqual(self.verdicts(list(zip(self.lines, self.at)), 0, 0.08)[0], ["OK"] * 3)

    def test_each_fault_is_named(self):
        a, b, c = self.lines
        half = int(1.4 * RATE)
        gap = b[:int(0.8 * RATE)] + [0.0] * int(0.7 * RATE) + b[int(1.5 * RATE):]
        for laid, want, note in (
                ([(a, 0.5), (b[:half], 3.5), (c, 6.5)], ["OK", "CUT", "OK"], "tail"),
                ([(a, 0.5), (gap, 3.5), (c, 6.5)], ["OK", "CUT", "OK"], "inside"),
                ([(a, 0.5), (c, 6.5)], ["OK", "MISSING", "OK"], "not found"),
                ([(a, 0.5), (b, 4.0), (c, 6.5)], ["OK", "MOVED", "OK"], "4.00 s"),
                ([(a, 0.5), (b, 3.5), (c, 6.5), (b[:half], 9.5)], ["OK", "REPEATED", "OK"], "9.50 s")):
            got, rows = self.verdicts(laid, 1)
            self.assertEqual(got, want)
            self.assertIn(note, rows[1]["note"])

    def test_a_recording_two_cues_ask_for_is_no_repeat(self):
        cues = [{"start": 0.5, "file": "l0.wav"}, {"start": 6.5, "file": "l0.wav"}]
        (self.tmp / "twice.json").write_text(json.dumps(cues), encoding="utf-8")
        self.run_tool(self.mix([(self.lines[0], 0.5), (self.lines[0], 6.5)]), self.tmp / "twice.json", code=0)
        r = self.run_tool(self.mix([(self.lines[0], 0.5)]), self.tmp / "twice.json", code=1)
        self.assertIn("1 of 2 OK", r.stdout)

    def test_a_line_sped_up_by_voice_fit_is_found(self):
        cues = [{"start": 0.5, "file": "l0.wav"}, {"start": 2.6, "file": "l1.wav"}]
        (self.tmp / "fit.json").write_text(json.dumps(cues), encoding="utf-8")
        out = self.tmp / "fit.wav"
        rate = 2.4 / (2.6 - 0.5 - 0.25)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(self.tmp / "l0.wav"), "-i", str(self.tmp / "l1.wav"), "-filter_complex",
                        "[0:a]atempo=%.4f,adelay=500|500[a];[1:a]adelay=2600|2600[b];[a][b]amix=inputs=2:normalize=0" % round(rate, 3),
                        str(out)], check=True)
        rows = json.loads(self.run_tool(out, self.tmp / "fit.json", "--json", code=0).stdout)
        self.assertGreater(rows[0]["rate"], 1.2)

    def test_a_line_alone_is_not_its_own_repeat(self):
        (self.tmp / "one.json").write_text(json.dumps([{"start": 0, "file": "l0.wav"}]), encoding="utf-8")
        self.run_tool(self.tmp / "l0.wav", self.tmp / "one.json", code=0)

    def test_bad_input_is_refused(self):
        mix = self.mix([(self.lines[0], 0.5)])
        for text in ("[]", "{}", '[{"start": 0, "file": null}]', '[{"start": -1, "file": "l0.wav"}]',
                     '[{"start": "NaN", "file": "l0.wav"}]', '[{"start": 0, "file": "gone.wav"}]'):
            (self.tmp / "bad.json").write_text(text, encoding="utf-8")
            self.assertNotIn("Traceback", self.run_tool(mix, self.tmp / "bad.json", code=1).stderr, text)
        self.assertEqual(self.run_tool(mix, self.tmp / "cues.json", "--late", "nan").returncode, 2)


if __name__ == "__main__":
    unittest.main()
