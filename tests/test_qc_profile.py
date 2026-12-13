"""Tests for cinewright-qc scripts/mix_profile.py (build, score --loo, selftest). Run: python -m unittest discover -s tests"""
# harvestwright: earshot-launch-profile https://github.com/Leonxlnx/earshot/blob/main/eval/launch/RESULTS.md tier - 2026-12-13
import json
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
QC = REPO / "plugins" / "cinewright" / "skills" / "cinewright-qc" / "scripts" / "mix_profile.py"


def run(*args):
    r = subprocess.run([sys.executable, str(QC)] + [str(a) for a in args], capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def synth_mix(path, seed, seconds=10.0, rate=22050, level=0.12):
    """A stereo bed of independent noise per channel with a click every 0.5 s: wide, bright, no silence."""
    rnd = random.Random(seed)
    lvl = level * (1 + 0.05 * rnd.uniform(-1, 1))
    frames = bytearray()
    click_every = int(rate * 0.5)
    for i in range(int(seconds * rate)):
        c = 3.0 if i % click_every < 60 else 1.0
        left = max(-1.0, min(1.0, rnd.gauss(0, lvl) * c))
        right = max(-1.0, min(1.0, rnd.gauss(0, lvl) * c))
        frames += struct.pack("<hh", int(left * 32767), int(right * 32767))
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(bytes(frames))
    return path


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg not installed")
class TestQcProfile(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.tmp = Path(cls._tmp.name)
        cls.refs = [synth_mix(cls.tmp / ("ref%d.wav" % i), i) for i in range(5)]
        cls.clean = synth_mix(cls.tmp / "clean.wav", 99)
        cls.prof = cls.tmp / "profile.json"
        code, out = run("build", *cls.refs, "--out", cls.prof)
        assert code == 0, out

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def test_build_writes_every_metric(self):
        prof = json.loads(self.prof.read_text(encoding="utf-8"))
        self.assertEqual(len(prof["measures"]), 5)
        for k in ("integrated_lufs", "true_peak_dbtp", "first_sound_s", "fade_s", "largest_gap_s", "width_db", "hf_db"):
            self.assertIn(k, prof["metrics"])

    def test_leave_one_out_passes(self):
        code, out = run("score", "--loo", "--profile", self.prof)
        self.assertEqual(code, 0, out)
        self.assertIn("5 references, 0 misses", out)

    def test_clean_mix_passes(self):
        code, out = run("score", self.clean, "--profile", self.prof)
        self.assertEqual(code, 0, out)
        self.assertIn(" 0 miss", out)

    def test_selftest_catches_every_fault(self):
        code, out = run("selftest", self.clean, "--profile", self.prof)
        self.assertEqual(code, 0, out)
        self.assertIn("7 of 7 faults caught", out)
        for fault in ("quiet", "hot", "mono", "muffled", "late-start", "hole", "fade-out"):
            self.assertRegex(out, r"%s\s+CAUGHT" % fault)

    def test_quiet_mix_misses_loudness(self):
        quiet = self.tmp / "quiet.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(self.clean), "-af", "volume=-10dB", str(quiet)], check=True)
        code, out = run("score", quiet, "--profile", self.prof, "--json")
        self.assertEqual(code, 1, out)
        rows = json.loads(out[:out.rindex("}") + 1])["rows"]
        self.assertEqual({r["metric"]: r["status"] for r in rows}["integrated_lufs"], "miss")

    def test_loo_needs_three(self):
        small = self.tmp / "small.json"
        run("build", self.refs[0], self.refs[1], "--out", small)
        code, out = run("score", "--loo", "--profile", small)
        self.assertNotEqual(code, 0)
        self.assertIn("3 or more", out)

    def _silent(self, name, seconds):
        path = self.tmp / name
        with wave.open(str(path), "wb") as w:
            w.setnchannels(2)
            w.setsampwidth(2)
            w.setframerate(22050)
            w.writeframes(bytes(4 * int(seconds * 22050)))
        return path

    def test_short_silent_file_fails_too_short(self):
        code, out = run("score", self._silent("short.wav", 0.3), "--profile", self.prof)
        self.assertEqual(code, 1, out)
        self.assertIn("too short", out)
        self.assertNotIn(" ok, ", out)

    def test_silent_file_fails_silent(self):
        code, out = run("score", self._silent("silent.wav", 3.0), "--profile", self.prof, "--json")
        self.assertEqual(code, 1, out)
        self.assertEqual(json.loads(out[:out.index("}") + 1])["status"], "silent")

    def test_dead_air_counts_trailing_silence(self):
        mixed = self.tmp / "tail.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(self.clean), "-af", "volume=0:enable='gte(t,6)'", str(mixed)], check=True)
        code, out = run("score", mixed, "--profile", self.prof, "--json")
        rows = {r["metric"]: r for r in json.loads(out[:out.rindex("}") + 1])["rows"]}
        self.assertGreaterEqual(rows["dead_air_s"]["value"], 3.5)
        self.assertEqual(rows["dead_air_s"]["status"], "miss")

    def test_missing_profile_is_clean_error(self):
        code, out = run("score", self.clean, "--profile", self.tmp / "nope.json")
        self.assertNotEqual(code, 0)
        self.assertIn("profile not found", out)
        self.assertNotIn("Traceback", out)

    def test_missing_mix_names_the_file(self):
        code, out = run("score", self.tmp / "nope.mp4", "--profile", self.prof)
        self.assertEqual(code, 1, out)
        self.assertIn("nope.mp4: missing", out)
        self.assertNotIn("Traceback", out)

    def test_loo_from_reference_list(self):
        code, out = run("score", "--loo", *self.refs)
        self.assertEqual(code, 0, out)
        self.assertIn("5 references, 0 misses", out)


if __name__ == "__main__":
    unittest.main()
