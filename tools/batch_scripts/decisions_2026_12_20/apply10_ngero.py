"""Decision ross1988-composition, second table: Ross (1988), Table 26 (pp. 165-166), the Ngero family.

    python3 tools/batch_scripts/decisions_2026_12_20/apply10_ngero.py cldf /tmp/out   # then copy /tmp/out/*.csv to cldf/

The table is in tools/batch_scripts/five_sources_2026_11_24/ross1988_t26.py; its head and that of Table 27 were
looked at again on the page images. Ross prints POC > PNg/Vitiaz > PNg > language. Proto-Ngero-Vitiaz (pngv) becomes
a node under POc (listed under the North New Guinea linkage): its line has the POC consonants with their fortis and
lenis grades, *d for *d and *dr and *n for *n and *ñ. Proto-Ngero (png) becomes a node under it with the rows of the
PNg line, and the eight Ngero varieties are restated against PNg. Table 27 heads its first line 'POC/PVZ': the
Vitiaz languages will hang from the same node.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "reverts_2026_11_23"))
sys.path.insert(0, str(HERE.parent / "five_sources_2026_11_24"))
from lib import Tables  # noqa: E402
from ross_nodes import Restate, A, LOST, UNK  # noqa: E402
import ross1988_t26 as R  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
T = Tables(SRC)
C, L, D = "correspondences", "lects", "decisions"
S, DEC, PAGE = "ross1988", "ross1988-composition", "165-166"
LECT_IPA = {"lusi1240": {"r": "ɾ", "r̃": "r"}}
X = Restate(S, DEC, "Table 26")

SPEC = {0: A("p", only="i"), 1: A("v", only="i"), 2: A("v", only="m"), 3: A("v", only="f"), 4: A("b"), 5: A("w"),
        6: A("m"), 7: A("t"), 8: A("d"), 9: A("r"), 10: A("R"), 11: A("l"), 12: A("s", only="i"), 13: A("s", only="m"),
        14: A("z", only="i"), 15: A("z", only="m"), 16: A("z", only="f"), 17: A("z"), 18: A("n"), 19: A("y"),
        20: A("k", only="i"), 21: A(LOST, only="i"), 22: A("ɣ", only="m"), 23: A("ɣ", only="f"), 24: A("ɡ"),
        25: A("ŋ"), 26: A(UNK), 27: A(UNK), 28: A(UNK)}
# the columns for which Ross prints no PNg value (or, for *bw, 'PNg *mw', taken as a slip): against PNg/Vitiaz
NGV = {26: "pʷ", 27: "bʷ", 28: "mʷ"}
assert len(SPEC) == len(R.COLS)
for name, row in R.ROWS.items():
    assert len(row) == len(R.COLS), name
    lid = R.LECTS[name]
    for k, (col, cell) in enumerate(zip(R.COLS, row)):
        printed = f"{col['label']} > " + (f"{col['proto']} > " if col["proto"] else "") + f"{name} {cell}"
        if k in NGV:
            back = dict(pars=[NGV[k]], plect="pngv", derivation="", where="stated against Proto-Ngero-Vitiaz")
            grade = []
        else:
            back = dict(pars=col["poc"], plect="poc", derivation="composed", where="composed from POC")
            grade = [col["grade"] + " grade"] if col.get("grade") else []
        X.cell(lid, name, cell, printed, PAGE, SPEC[k], back, "PNg", back_extras=grade, ipa=LECT_IPA.get(lid))

# ---------------------------------------------------------------- POC > PNg/Vitiaz
MERGE = {"dr": "d", "ñ": "n"}
for col in R.COLS:
    if not col["poc"]:
        continue
    top = col["proto"].split(" > PNg ")[0]
    for par in col["poc"]:
        X.put("pngv", par, MERGE.get(par, par), "elsewhere", PAGE, f"{col['label']} > {top}",
              "Ross gives the fortis and lenis grades on this line; they are conditions of the lines below it."
              if col.get("grade") else "")

# ---------------------------------------------------------------- PNg/Vitiaz > PNg
F, LN = "fortis grade", "lenis grade"
for k, par, child, *rest in [
        (0, "p", "p", f"#_ ({F})"), (1, "p", "v", f"#_ ({LN})"), (2, "p", "v", f"V_V ({LN})"),
        (3, "p", "v", f"_# ({LN})"), (4, "b", "b"), (5, "w", "w"), (6, "m", "m"), (7, "t", "t"), (8, "d", "d"),
        (9, "r", "r"), (10, "R", "R"), (11, "l", "l"), (12, "s", "s", f"#_ ({F})"), (13, "s", "s", f"V_V ({F})"),
        (14, "s", "z", f"#_ ({LN})"), (15, "s", "z", f"V_V ({LN})"), (16, "s", "z", f"_# ({LN})"), (17, "j", "z"),
        (18, "n", "n"), (19, "y", "y"), (20, "k", "k", f"#_ ({F})"), (21, "k", "∅", f"#_ ({LN})"),
        (21, "q", "∅", "#_"), (22, "k", "ɣ", f"V_V ({LN})"), (22, "q", "ɣ", "V_V"), (23, "k", "ɣ", f"_# ({LN})"),
        (23, "q", "ɣ", "_#"), (24, "ɡ", "ɡ"), (25, "ŋ", "ŋ")]:
    col = R.COLS[k]
    X.put("png", par, child, rest[0] if rest else "elsewhere", PAGE, f"{col['label']} > {col['proto']}")

# ---------------------------------------------------------------- replace the rows, lects
lids = list(R.LECTS.values())
old = [r for r in T.rows(C, decision=DEC, locator="Table 26")]
assert len(old) == 323 and {r["child_lect_id"] for r in old} == set(lids), len(old)
n = X.finish(T, old, Path(__file__).resolve().parents[3] / "data" / "migrations" / "decisions_2026_12_20_ngero_removed.csv")

assert not T.rows(L, id="pngv") and not T.rows(L, id="png")
T.add(L, id="pngv", name="Proto-Ngero-Vitiaz", alt_names="PNg/Vitiaz;PVZ;Proto Ngero/Vitiaz", type="proto-language",
      glottocode="nger1241", parent_id="poc", tree_parent="nng",
      notes="Ross's (1988: 165-171, Tables 26-27) PNg/Vitiaz, the line between POC and the Ngero family and the "
            "Vitiaz linkage (§5.4); Table 27 heads it 'POC/PVZ'. It has the POC consonants with their fortis and "
            "lenis grades, *d for POC *d and *dr, *n for *n and *ñ, and a *pw with no POC source. Glottocode of "
            "Glottolog's Ngero-Vitiaz linkage. A node since 20 December 2026 (decision ross1988-composition, "
            "reverted by the user: 'add intermediate nodes as well').")
T.add(L, id="png", name="Proto-Ngero", alt_names="PNg", type="proto-language", glottocode="nger1240", parent_id="pngv",
      notes="Ross's (1988: 165-166, Table 26) PNg, the ancestor of the Ngero family: Kove, Lusi, Bariai, Tuam, "
            "Mutu, Malai, Gitua and Malalamai. Its consonants are the reflexes of his PNg line; no vowels are "
            "tabulated. Glottocode of Glottolog's Ngero. A node since 20 December 2026 (decision "
            "ross1988-composition).")
for node in ("pngv", "png"):
    T.add("notation_map", lect_id=node, system="canonical", source_id=S, page=PAGE,
          notes="Ross's symbols in the sheet's Oceanic spelling (pw, bw, mw as pʷ, bʷ, mʷ; g as ɡ).")
T.add("phonemes", lect_id="pngv", ipa="pʷ", source_symbol="pw", **{"class": "C"}, place="bilabial", manner="plosive",
      voicing="voiceless", origin="manual-add", source_id=S, page="166",
      reason="Ross's PNg/Vitiaz *pw (Tables 26-27), for which he prints no POC source; the daughters' rows need it.")
T.add("phonemes", lect_id="png", ipa="z", source_symbol="z", **{"class": "C"}, place="alveolar", manner="fricative",
      voicing="voiced", origin="override", source_id=S, page=PAGE,
      reason="Ross's PNg *z is the lenis grade of POC *s, and the reflex of *j (Table 26); he does not describe it, "
             "and it is charted as the voiced counterpart of *s, not as the palatal affricate that z is in the PAn "
             "orthography.")
for i in lids:
    l = T.lect(i)
    assert l["parent_id"] == "poc" and l["tree_parent"] in ("nng", ""), i
    T.set(l, parent_id="png", tree_parent="")
    T.append_note(l, "Since 20 December 2026 the rows are stated against Proto-Ngero, Ross's intermediate "
                     "reconstruction (decision ross1988-composition).")
assert not [r for r in T.rows(C) if r["child_lect_id"] in lids and r["source_id"] != S]
d = T.one(D, id=DEC)
T.append_note(d, f"20 December 2026, Table 26 done: pngv (Proto-Ngero-Vitiaz, Ross's PNg/Vitiaz) is a node under "
                 f"POc with {sum(1 for r in X.bykey.values() if r['child_lect_id'] == 'pngv')} rows, png under it "
                 f"with {sum(1 for r in X.bykey.values() if r['child_lect_id'] == 'png')} rows from the PNg line; "
                 f"the eight Ngero varieties are restated against PNg ({X.stats['node']} reflexes), and "
                 f"{X.stats['kept']} reflexes of *pw, *bw and *mw, for which Ross prints no PNg value (for *bw he "
                 "prints PNg *mw, taken as a slip), are stated against PNg/Vitiaz.")
for tab, s in T.write(OUT).items():
    if any(s.values()):
        print(f"{tab}: {s['modified']} modified in place, {s['deleted']} deleted, {s['appended']} appended")
print(n, X.stats)
