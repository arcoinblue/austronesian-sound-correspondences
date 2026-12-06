"""Checks added with the audit of 29 November 2026."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import build  # noqa: E402
from asc.schema import ipa_features, looks_vocalic, MANNERS_C, VOWELS_STATED_MIN  # noqa: E402


class TestSymbols(unittest.TestCase):
    def test_prenasalised_and_double_articulations_have_a_chart_cell(self):
        for sym, place, manner in [("ⁿr", "alveolar", "prenasalized-trill"), ("ⁿs", "alveolar", "prenasalized-fricative"),
                                   ("ⁿd͡ʒ", "postalveolar", "prenasalized-affricate"), ("ᶮɟ", "palatal", "prenasalized-plosive"),
                                   ("ʈ͡ʂ", "retroflex", "affricate"), ("ʈ͡ʂː", "retroflex", "affricate"),
                                   ("k͡p", "labial-velar", "plosive"), ("k͡pʷ", "labial-velar", "plosive"),
                                   ("ŋ͡m", "labial-velar", "nasal")]:
            got = ipa_features(sym)
            self.assertEqual((got[0], got[1], got[2]), ("C", place, manner), sym)
            self.assertIn(manner, MANNERS_C)

    def test_a_vowel_sequence_is_vocalic(self):
        for sym in ["ae̯", "ao̯", "ej", "eə̯", "əw", "i͡a", "iə̯w", "ay"]:
            self.assertTrue(looks_vocalic(sym), sym)
        for sym in ["a", "ah", "əh", "ty", "ŋɡ", "pp", "ʔb", "w", "j"]:
            self.assertFalse(looks_vocalic(sym), sym)


class TestBuiltLects(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rep = build.Report()
        cls.t = build.load(ROOT / "cldf", cls.rep)
        cls.D = build.validate_and_derive(cls.t, cls.rep)

    def lect(self, L):
        return build.lect_full(L, self.D)

    def test_no_diphthong_is_classed_as_a_consonant(self):
        bad = [(L, s) for L, inv in self.D["inventory"].items() for s, p in inv.items()
               if p["class"] == "C" and p["origin"] == "generated" and looks_vocalic(s)]
        self.assertEqual(bad, [])

    def test_vowels_stated_is_false_for_a_consonant_only_lect(self):
        # Manam: Ross (1988) tabulates consonants only; one vowel (u) turns up as a reflex.
        manam = self.lect("mana1295")
        self.assertLess(sum(p["class"] == "V" for p in manam["phonemes"]), VOWELS_STATED_MIN)
        self.assertIs(manam["vowels_stated"], False)
        for L in ("hawa1245", "pan", "poc"):
            self.assertIs(self.lect(L)["vowels_stated"], True, L)


class TestSiteScripts(unittest.TestCase):
    """The site's scripts are not run by these tests; these pin the fixes of the audit in the source."""

    def read(self, name):
        return (ROOT / "site" / "js" / name).read_text(encoding="utf-8")

    def test_a_failed_request_is_not_cached(self):
        self.assertIn("delete cache[path]", self.read("common.js"))

    def test_pages_load_through_pagejson_and_route_drops_a_stale_page(self):
        common, main = self.read("common.js"), self.read("main.js")
        self.assertIn("const lectData = id => pageData(", common)
        self.assertIn("const phonemeData = p => pageData(", common)
        self.assertIn("return unpackedJson(path, lect).then(d => { if (no !== routeNo) throw STALE; return d; }", common)
        self.assertIn("const no = ++routeNo;", main)
        self.assertIn("if (e === STALE || no !== routeNo) return;", main)
        for name in ("segments.js", "sources.js", "lect.js", "phoneme.js", "lects.js"):
            self.assertNotRegex(self.read(name), r"await json\(", name)

    def test_name_filters_fold_diacritics(self):
        self.assertIn("foldText(state.q)", self.read("lects.js"))
        self.assertIn("foldText(S.q.trim())", self.read("segments.js"))

    def test_the_lect_page_reads_vowels_stated(self):
        self.assertIn("d.vowels_stated !== false", self.read("lect.js"))


if __name__ == "__main__":
    unittest.main()
