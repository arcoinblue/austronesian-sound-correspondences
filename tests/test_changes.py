"""The Changes page (#/changes/, 24 Dec 2026): data/changes.json and the page's search.

The user's choices: one entry per change; direct steps only; sporadic, borrowed and disputed
reflexes and stated retentions are in; implied retentions and restated (composed) rows are out;
the search takes segments, feature words and an environment.

Run: python3 -m unittest tests.test_changes
"""
import gzip
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import build  # noqa: E402

NODE = shutil.which("node")


def words(seg):
    """The search words of a [symbol, class, place, manner, voicing, rounding] entry."""
    cls = {"C": "consonant", "V": "vowel"}.get(seg[1], "")
    return set(" ".join([cls] + seg[2:]).replace("-", " ").split())


class TestChanges(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rep = build.Report()
        cls.D = build.validate_and_derive(build.load(ROOT / "cldf", rep), rep)
        assert not rep.errors, rep.errors[:5]
        cls.files = build.site_files(cls.D)
        cls.c = cls.files["changes.json"]
        c = cls.c
        cls.rows = [{"f": c["seg"][r[0]], "t": c["seg"][r[1]], "c": c["lects"][r[2]], "p": c["lects"][r[3]],
                     "e": c["env"][r[4]], "s": c["src"][r[5]], "pg": r[6], "fl": r[7], "sys": r[8] if len(r) > 8 else ""}
                    for r in c["rows"]]

    def test_rows_are_the_stated_rows(self):
        """As-stated rows and stated retentions with a reflex, each once; nothing composed or implied."""
        want = Counter((r["parent_phoneme_id"], r["child_phoneme_id"], r["source_id"], r["page"])
                       for r in self.D["corrs"]
                       if (r.get("derivation") or "as-stated") in ("as-stated", "stated-retention") and r["child_phoneme"])
        got = Counter((f'{r["p"]}:{r["f"][0]}' + (f'@{r["sys"]}' if r["sys"] else ""), f'{r["c"]}:{r["t"][0]}', r["s"], r["pg"])
                      for r in self.rows)
        self.assertEqual(got, want)
        left_out = Counter(r.get("derivation") for r in self.D["corrs"])
        self.assertGreater(left_out["composed"], 0)
        self.assertGreater(left_out["implied-retention"], 0)
        self.assertLess(len(self.rows), len(self.D["corrs"]) - left_out["composed"] - left_out["implied-retention"] + 1)

    def test_irregular_reflexes_are_in_and_marked(self):
        n = Counter(r["status"] for r in self.D["corrs"]
                    if (r.get("derivation") or "as-stated") in ("as-stated", "stated-retention") and r["child_phoneme"])
        for status, flag in (("sporadic", "s"), ("loan-stratum", "b"), ("disputed", "d")):
            self.assertGreater(n[status], 0)
            self.assertEqual(sum(flag in r["fl"] for r in self.rows), n[status], status)

    def test_retentions(self):
        """The same symbol is a retention; so is the reconstruction's letter in IPA (*y > j) and a
        generated stated retention. A letter read as another sound in the reflex's lect is a change."""
        for r in self.rows:
            if "u" in r["fl"]:
                self.assertIn("r", r["fl"])
            if r["f"][0] != r["t"][0] and "r" in r["fl"] and "u" not in r["fl"]:
                self.assertEqual(r["f"][2:4], r["t"][2:4], r)
        self.assertTrue(any(r["f"][0] == "y" and r["t"][0] == "j" and "r" in r["fl"] for r in self.rows))
        same_letter_changes = [r for r in self.rows if r["f"][0] == r["t"][0] and "r" not in r["fl"]]
        self.assertTrue(same_letter_changes)
        for r in same_letter_changes:
            self.assertIn(r["f"][0], build.PROTO_ORTHO)
            self.assertNotEqual(r["f"][2:4], r["t"][2:4])
        self.assertTrue(all("r" in r["fl"] for r in self.rows if r["f"] == r["t"]))

    def test_unconditioned_is_the_only_reflex(self):
        """An environment of "" is the lect's only reflex of that phoneme in that source."""
        n = Counter((r["child_lect_id"], r["parent_phoneme_id"], r["source_id"]) for r in self.D["corrs"])
        for r in self.rows:
            key = (r["c"], f'{r["p"]}:{r["f"][0]}' + (f'@{r["sys"]}' if r["sys"] else ""), r["s"])
            if r["e"] == "":
                self.assertEqual(n[key], 1, key)
            elif r["e"] == "elsewhere":
                self.assertGreater(n[key], 1, key)

    def test_every_segment_but_zero_has_features_and_a_page(self):
        self.assertEqual([s[0] for s in self.c["seg"] if not s[1]], ["∅"])
        pages = set()
        for L, lite in ((k[:-5], v) for k, v in self.files.items() if "/" not in k and k[:-5] in self.D["lects"]):
            for p in lite["phonemes"] + lite["stray_phonemes"] + [q for s in lite["systems"] for q in s["phonemes"]]:
                pages.add(p["id"])
        for r in self.rows:
            if r["f"][0] != "∅":
                self.assertIn(f'{r["p"]}:{r["f"][0]}' + (f'@{r["sys"]}' if r["sys"] else ""), pages)
            if r["t"][0] != "∅":
                self.assertIn(f'{r["c"]}:{r["t"][0]}', pages)

    def test_a_row_of_24_december_is_there(self):
        """Ulithian *d > ð (Jackson 1984: 261), added on 24 Dec 2026."""
        hits = [r for r in self.rows if r["f"][0] == "d" and r["t"][0] == "ð" and r["pg"] == "261"
                and self.D["lects"][r["c"]]["name"] == "Ulithian"]
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0]["s"], "jackson1984")

    def test_file_is_small_enough_to_load_at_once(self):
        raw = json.dumps(self.c, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        self.assertLess(len(raw), 1_500_000)
        self.assertLess(len(gzip.compress(raw)), 250_000)

    @unittest.skipUnless(NODE, "node is not installed")
    def test_the_pages_search_finds_what_the_file_has(self):
        """site/js/changes.js run in Node over the built file, against counts made here."""
        ret = lambda r: "r" in r["fl"]
        cases = [
            ({"from": "p", "to": "f", "kind": "change"},
             lambda r: r["f"][0] == "p" and r["t"][0] == "f" and not ret(r)),
            ({"from": "voiceless plosive", "to": "fricative", "kind": "change"},
             lambda r: {"voiceless", "plosive"} <= words(r["f"]) and "fricative" in words(r["t"]) and not ret(r)),
            ({"from": "stops", "to": "nasals"},
             lambda r: "plosive" in words(r["f"]) and "nasal" in words(r["t"])),
            ({"from": "*q", "env": "_#"}, lambda r: r["f"][0] == "q" and "_#" in r["e"]),
            ({"to": "0", "status": "sporadic"}, lambda r: r["t"][0] == "∅" and "s" in r["fl"]),
            ({"from": "zero"}, lambda r: r["f"][0] == "∅"),
            ({"from": "g"}, lambda r: r["f"][0] == "ɡ"),
            ({"from": "S"}, lambda r: r["f"][0] == "S"),
            ({"from": "s"}, lambda r: r["f"][0] == "s"),
            ({"from": "p b", "kind": "retention"}, lambda r: r["f"][0] in ("p", "b") and ret(r)),
            ({"to": "tʃ"}, lambda r: r["t"][0] == "t͡ʃ"),
            ({"env": "unconditioned", "kind": "change", "status": "regular"},
             lambda r: r["e"] == "" and not ret(r) and not set("sbd") & set(r["fl"])),
            ({"from": "front vowel", "to": "back vowel"},
             lambda r: {"front", "vowel"} <= words(r["f"]) and {"back", "vowel"} <= words(r["t"])),
            ({"from": "xyz"}, lambda r: False),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "changes.json").write_text(json.dumps(self.c, ensure_ascii=False), encoding="utf-8")
            (Path(tmp) / "q.json").write_text(json.dumps([q for q, _ in cases], ensure_ascii=False), encoding="utf-8")
            run = subprocess.run([NODE, str(ROOT / "tests" / "changes_check.js"), str(ROOT / "site"),
                                  str(Path(tmp) / "changes.json"), str(Path(tmp) / "q.json")],
                                 capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stderr[-2000:])
        got = json.loads(run.stdout)
        for (q, keep), g in zip(cases, got):
            rows = [r for r in self.rows if keep(r)]
            entries = Counter((r["f"][0], r["t"][0], ret(r)) for r in rows)
            self.assertEqual((g["rows"], g["groups"], g["lects"]),
                             (len(rows), len(entries), len({r["c"] for r in rows})), q)
            if q != {"from": "xyz"}:
                self.assertGreater(len(rows), 0, q)
        self.assertNotEqual(got[7]["rows"], got[8]["rows"])   # *S and *s are different phonemes


if __name__ == "__main__":
    unittest.main()
