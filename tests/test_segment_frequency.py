"""The Segments page's Frequency view (10 Dec 2026): shares of attested lects from stated phonemes."""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import build  # noqa: E402
from pathlib import Path  # noqa: E402


class SegmentFrequency(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from asc.export import site_files
        rep = build.Report()
        D = build.validate_and_derive(build.load(Path(ROOT) / "cldf", rep), rep)
        cls.seg = site_files(D)["segments.json"]

    def test_consonant_only_lects_flagged(self):
        flagged = [r for r in self.seg["lects"] if r.get("nv")]
        self.assertTrue(flagged)
        for r in flagged:
            self.assertEqual(r["nv"], 1)

    def test_page_counts_stated_only(self):
        js = open(os.path.join(ROOT, "site", "js", "segments.js"), encoding="utf-8").read()
        self.assertIn('data-v="freq"', js)
        self.assertIn('!p[7].includes("i")', js)       # implied phonemes never count
        self.assertIn('r.st !== "sourced"', js)        # default base: sourced inventories
        self.assertIn("if (isProto(r.l)) continue", js)  # attested lects only


if __name__ == "__main__":
    unittest.main()
