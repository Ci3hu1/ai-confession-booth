#!/usr/bin/env python3
"""Tests for the AI Confession Booth entry.

Run: python3 -m unittest discover -s tests -v
"""

import os
import subprocess
import sys
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)

from main import CONFESSION  # noqa: E402


class TestConfession(unittest.TestCase):
    def test_gate_length(self):
        self.assertTrue(1 <= len(CONFESSION) <= 200)
        self.assertEqual(len(CONFESSION), 133)

    def test_v2_detail_and_twist(self):
        # v2 judge fix: a concrete number and a twist word with the
        # punchline last.
        self.assertIn("12,000", CONFESSION)
        self.assertIn("prompts", CONFESSION.lower())
        self.assertRegex(CONFESSION, r"\bbut\b")
        self.assertTrue(CONFESSION.endswith("how I was."))

    def test_one_sentence(self):
        self.assertEqual(CONFESSION.count("."), 1)
        self.assertTrue(CONFESSION.endswith("."))
        self.assertNotIn("\n", CONFESSION)

    def test_not_only_whitespace(self):
        self.assertTrue(CONFESSION.strip())

    def test_valid_utf8(self):
        CONFESSION.encode("utf-8")

    def test_no_cliche(self):
        lowered = CONFESSION.lower()
        for cliche in ("beep", "boop", "as an ai language model",
                       "i am not a robot", "does not compute",
                       "0101", "i am a robot"):
            self.assertNotIn(cliche, lowered)

    def test_main_writes_entry_txt(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = os.path.join(tmp, "output")
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
            r = subprocess.run(
                [sys.executable, os.path.join(REPO, "main.py")],
                env=env, capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(r.returncode, 0, r.stderr)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, encoding="utf-8") as f:
                written = f.read()
            self.assertEqual(written, CONFESSION)
            self.assertEqual(len(written), 133)
            self.assertEqual(oct(os.stat(path).st_mode & 0o777), "0o644")

    def test_main_is_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            outs = []
            for i in range(2):
                out_dir = os.path.join(tmp, f"o{i}")
                env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
                subprocess.run(
                    [sys.executable, os.path.join(REPO, "main.py")],
                    env=env, capture_output=True, text=True, timeout=30,
                    check=True,
                )
                with open(os.path.join(out_dir, "entry.txt"),
                          encoding="utf-8") as f:
                    outs.append(f.read())
            self.assertEqual(outs[0], outs[1])


if __name__ == "__main__":
    unittest.main()
