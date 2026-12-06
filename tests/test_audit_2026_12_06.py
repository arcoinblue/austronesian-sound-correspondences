"""The audit of 6 December 2026: the build's speed, the packed data files, the passes of the
validation, and two faults of the site's scripts.

Run: python3 -m unittest tests.test_audit_2026_12_06
"""
import ast
import json
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import build  # noqa: E402
from asc import export  # noqa: E402

FIXTURE = ROOT / "tests" / "fixtures" / "example"
NODE = shutil.which("node")


def compact(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


class TestRealData(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rep = build.Report()
        began = time.perf_counter()
        cls.D = build.validate_and_derive(build.load(ROOT / "cldf", rep), rep)
        assert not rep.errors, rep.errors[:5]
        cls.files = build.site_files(cls.D)
        cls.seconds = time.perf_counter() - began
        cls.packed = export.pack_files(cls.files, cls.D)

    def test_rows_of_a_lect_are_the_rows_a_scan_finds(self):
        corrs = self.D["corrs"]
        by_lect, by_reflex = {}, {}
        for r in corrs:
            by_lect.setdefault(r["child_lect_id"], []).append(r)
            by_reflex.setdefault((r["child_lect_id"], r["child_phoneme"]), []).append(r)
        self.assertEqual(sum(len(v) for v in by_lect.values()), len(corrs))
        for L in self.D["lects"]:
            self.assertEqual(list(corrs.of(L)), by_lect.get(L, []), L)
        for (L, s), rows in by_reflex.items():
            self.assertEqual(list(corrs.of_reflex(L, s)), rows, (L, s))

    def test_the_build_does_not_go_through_every_row_for_every_lect(self):
        """Validation and every file took 64 s on 6 Dec 2026 and 10 s with the rows indexed. The
        limit is loose (a slow runner), but a scan of all rows per lect or per phoneme passes it."""
        self.assertLess(self.seconds, 45)

    def test_a_row_is_written_in_full_once_per_rows_file(self):
        rows = self.packed[export.ROWS_FILE]
        self.assertEqual(sum(len(v) for v in rows.values()), len(self.D["corrs"]))
        for L, own in rows.items():
            self.assertEqual(self.packed[f"{L}/{export.ROWS_FILE}"], own, L)
        # Outside the rows files, a record that is one of the rows is a reference to it.
        def full_rows(o):
            if isinstance(o, list):
                return sum(full_rows(x) for x in o)
            if isinstance(o, dict):
                row = rows.get(o.get("child_lect_id"), {}).get(o.get("correspondence_id"))
                same = row is not None and all(k in o and o[k] == v for k, v in row.items())
                return int(same) + sum(full_rows(v) for v in o.values())
            return 0
        left = {p: n for p, n in ((p, full_rows(o)) for p, o in self.packed.items()
                                  if not p.endswith(export.ROWS_FILE)) if n}
        # A lect file keeps the rows of other lects that it lists (insertions in its daughters).
        self.assertTrue(all("/" not in p for p in left), sorted(left)[:5])
        self.assertLess(sum(left.values()), 500)

    def test_the_data_is_under_100_mb(self):
        """182 MB with every row in full in every file (6 Dec 2026); 74 MB packed."""
        total = sum(len(compact(o).encode("utf-8")) for o in self.packed.values())
        self.assertLess(total, 100_000_000)
        self.assertLess(len(compact(self.packed["pan/004e.json"]).encode("utf-8")), 600_000)

    def test_a_packed_phoneme_record_has_no_blank_field(self):
        for p in self.packed["pan.json"]["phonemes"]:
            for k in export.PHONEME_BLANKS:
                self.assertNotEqual(p.get(k), "", (p["id"], k))
            for k in export.PHONEME_LISTS:
                self.assertNotEqual(p.get(k), [], (p["id"], k))

    @unittest.skipUnless(NODE, "node is not installed")
    def test_every_file_unpacks_to_what_the_pages_read(self):
        """site/js/data.js gives back every lect and phoneme file exactly (the real data)."""
        self.unpacks(self.D, self.files)

    @unittest.skipUnless(NODE, "node is not installed")
    def test_the_fixture_unpacks_too(self):
        rep = build.Report()
        D = build.validate_and_derive(build.load(FIXTURE, rep), rep)
        self.unpacks(D, build.site_files(D))

    def unpacks(self, D, files):
        with tempfile.TemporaryDirectory() as d:
            new, old = Path(d) / "new", Path(d) / "old"
            build.write_site(D, new, ROOT / "site")
            for rel, obj in files.items():
                p = old / "data" / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(compact(obj), encoding="utf-8")
            run = subprocess.run([NODE, str(ROOT / "tests" / "unpack_check.js"), str(new), str(old)],
                                 capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stdout[-2000:] + run.stderr[-2000:])
            self.assertIn(" 0 differ", run.stdout)


class TestCode(unittest.TestCase):
    def test_the_packing_constants_agree_in_python_and_javascript(self):
        js = (ROOT / "site" / "js" / "data.js").read_text(encoding="utf-8")
        self.assertIn(f'const ROW_REF = "{export.ROW_REF}";', js)
        for k in export.PHONEME_BLANKS:
            self.assertRegex(js, rf'\b{k}: ""', k)
        for k in export.PHONEME_LISTS:
            self.assertRegex(js, rf"\b{k}: 1", k)
        html = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
        self.assertLess(html.index("js/data.js"), html.index("js/common.js"))

    def test_validation_is_a_sequence_of_passes(self):
        """validate_and_derive was one function of 1,292 lines; it now calls one function per pass."""
        tree = ast.parse((ROOT / "asc" / "validate.py").read_text(encoding="utf-8"))
        size = {n.name: n.end_lineno - n.lineno + 1 for n in tree.body if isinstance(n, ast.FunctionDef)}
        self.assertLess(size["validate_and_derive"], 30)
        for name in ("_sources", "_lects", "_entered_phonemes", "_correspondence_shape", "_inventories",
                     "_correspondence_links", "_notation_and_systems", "_allophones",
                     "_citations_and_conventions", "_assemble"):
            self.assertIn(name, size)
        self.assertLess(max(size.values()), 400)

    def test_a_map_ends_the_listeners_of_the_map_before_it(self):
        js = (ROOT / "site" / "js" / "map.js").read_text(encoding="utf-8")
        self.assertIn("mapListeners?.abort();", js)
        for line in js.splitlines():
            if 'document.addEventListener("keydown"' in line or 'matchMedia("(prefers-color-scheme: dark)").addEventListener' in line:
                self.assertIn("{ signal: live.signal }", line)

    def test_the_lect_search_waits_for_a_pause(self):
        js = (ROOT / "site" / "js" / "lects.js").read_text(encoding="utf-8")
        self.assertIn("clearTimeout(typing); typing = setTimeout(draw, 150);", js)

    def test_a_sync_deploy_does_not_run_the_tests(self):
        yml = (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
        step = yml.split("- name: Test constraints")[1].split("- name:")[0]
        self.assertIn("if: github.event_name != 'workflow_dispatch'", step)

    def test_sheet_row_finds_a_row_by_its_key(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import sheet_row
        import csv
        with (ROOT / "cldf" / "phonemes.csv").open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        want = rows[391]
        hits = sheet_row.find("phonemes", {"lect_id": want["lect_id"], "ipa": want["ipa"]})
        self.assertIn(393, [i for i, _ in hits])       # line 393: the header is row 1
        self.assertTrue(all(r["lect_id"] == want["lect_id"] and r["ipa"] == want["ipa"] for _, r in hits))
        self.assertEqual(sheet_row.find("phonemes", {"lect_id": "no-such-lect"}), [])
        with self.assertRaises(KeyError):
            sheet_row.find("phonemes", {"no_such_column": "x"})
        self.assertEqual(sheet_row.main(["phonemes", f"lect_id={want['lect_id']}"]), 1)   # ambiguous


if __name__ == "__main__":
    unittest.main()
