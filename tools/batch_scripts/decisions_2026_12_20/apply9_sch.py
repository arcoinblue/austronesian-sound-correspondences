"""Decision ross1988-composition (reverted: 'add intermediate nodes as well'), first table: Ross (1988), Table 21
(pp. 126-128), the Schouten chain.

    python3 tools/batch_scripts/decisions_2026_12_20/apply9_sch.py cldf /tmp/out   # then copy /tmp/out/*.csv to cldf/

The table is in tools/batch_scripts/five_sources_2026_11_24/ross1988_t21.py. Proto-Schouten (psch) becomes a node
under POc (listed under the North New Guinea linkage) with the rows of Ross's PSCH line, and the thirteen languages
are restated against it. PSCH *pw, which has no POC source, is added by hand, and its column, left out so far, is
entered.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "reverts_2026_11_23"))
sys.path.insert(0, str(HERE.parent / "five_sources_2026_11_24"))
from lib import Tables  # noqa: E402
from ross_nodes import Restate, A, LOST  # noqa: E402
import ross1988_t21 as R  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
T = Tables(SRC)
C, L, D = "correspondences", "lects", "decisions"
S, DEC, PAGE = "ross1988", "ross1988-composition", "126-128"
KAIRIRU = {"r": "ɾ", "r̃": "r", "q": "k̠", "f": "ɸ", "fw": "ɸʷ", "c": "t͡ʃ"}
LECT_IPA = {"kair1263": KAIRIRU}
X = Restate(S, DEC, "Table 21")

# column -> PSCH phoneme by position. Lenis *p: PSCH *v, but *w before *o and zero before *u (and *i medially).
SPEC = {0: A("p", only="i"), 1: A("v", only="i", vowel={"o": "w", "u": LOST}),
        2: A("v", only="m", vowel={"o": "w", "i": LOST, "u": LOST}), 3: A("v", only="f"), 4: A("b"), 5: A("w"),
        6: A("m"), 7: A("t"), 8: A("d"), 9: dict(i="d", m="r", f="r"), 10: A("r"), 11: A("l"), 12: A("s"),
        13: A("z"), 14: A("s", only="f"), 15: A("j"), 16: A("n"), 17: A("ñ"), 18: A("y"), 19: A("k"),
        20: A("ɣ", only="i"), 21: A("ɣ", only="m"), 22: A(LOST, only="f"), 23: A("q"), 24: A("ɡ"), 25: A("ŋ"),
        26: A("pʷ"), 27: A("bʷ"), 28: A("mʷ")}
assert len(SPEC) == len(R.COLS)
for name, row in R.ROWS.items():
    assert len(row) == len(R.COLS), name
    lid = R.LECTS[name]
    for k, (col, cell) in enumerate(zip(R.COLS, row)):
        printed = f"{col['label']} > {col['proto']} > {name} {cell}"
        grade = [col["grade"] + " grade"] if col.get("grade") else []
        X.cell(lid, name, cell, printed, PAGE, SPEC[k],
               dict(pars=col["poc"], plect="poc", derivation="composed", where="composed from POC"), "PSCH",
               back_extras=grade, ipa=LECT_IPA.get(lid))

# ---------------------------------------------------------------- POC > PSCH, the PSCH line
F, LN = "fortis grade", "lenis grade"
for k, par, child, *rest in [
        (0, "p", "p", f"#_ ({F})"), (1, "p", "v", f"#_ ({LN})"), (1, "p", "w", f"#_o ({LN})"),
        (1, "p", "∅", f"#_u ({LN})"), (2, "p", "v", f"V_V ({LN})"), (2, "p", "w", f"V_o ({LN})"),
        (2, "p", "∅", f"V_[i,u] ({LN})"), (3, "p", "v", f"_# ({LN})"), (4, "b", "b"), (5, "w", "w"), (6, "m", "m"),
        (7, "t", "t"), (8, "d", "d"), (8, "dr", "d"), (9, "r", "d", "#_"), (9, "r", "r"), (10, "R", "r"),
        (11, "l", "l"), (12, "s", "s", F), (13, "s", "z", LN), (14, "s", "s", f"_# ({LN})"), (15, "j", "j"),
        (16, "n", "n"), (17, "ñ", "ñ"), (18, "y", "y"), (19, "k", "k", F), (20, "k", "ɣ", f"#_ ({LN})"),
        (21, "k", "ɣ", f"V_V ({LN})"), (22, "k", "∅", f"_# ({LN})"), (23, "q", "q"), (24, "ɡ", "ɡ"), (25, "ŋ", "ŋ"),
        (27, "bʷ", "bʷ"), (28, "mʷ", "mʷ")]:
    col = R.COLS[k]
    X.put("psch", par, child, rest[0] if rest else "elsewhere", PAGE, f"{col['label']} > {col['proto']}")

# ---------------------------------------------------------------- replace the rows, lects
lids = list(R.LECTS.values())
old = [r for r in T.rows(C, decision=DEC, locator="Table 21")]
assert len(old) == 496 and {r["child_lect_id"] for r in old} == set(lids), len(old)
n = X.finish(T, old, Path(__file__).resolve().parents[3] / "data" / "migrations" / "decisions_2026_12_20_sch_removed.csv")

assert not T.rows(L, id="psch")
T.add(L, id="psch", name="Proto-Schouten", alt_names="PSCH;Proto Schouten", type="proto-language", glottocode="scho1242",
      parent_id="poc", tree_parent="nng",
      notes="Ross's (1988: 126-128, Table 21) PSCH, the ancestor of the Schouten chain (§5.2): Medebur, Manam, Bam, "
            "Wogeo, Kis, Kaiep, Terebu, Kairiru, Ulau-Suain, Ali, Tumleo, Sissano and Sera. Its consonants are the "
            "reflexes of his PSCH line; no vowels are tabulated. Glottocode of Glottolog's Schouten linkage. A node "
            "since 20 December 2026 (decision ross1988-composition, reverted by the user: 'add intermediate nodes "
            "as well').")
T.add("notation_map", lect_id="psch", system="canonical", source_id=S, page=PAGE,
      notes="Ross's symbols in the sheet's Oceanic spelling (pw, bw, mw as pʷ, bʷ, mʷ; g as ɡ).")
T.add("phonemes", lect_id="psch", ipa="pʷ", source_symbol="pw", **{"class": "C"}, place="bilabial", manner="plosive",
      voicing="voiceless", origin="manual-add", source_id=S, page=PAGE,
      reason="Ross's PSCH *pw (Table 21), for which he prints no POC source; the daughters' rows need it.")
T.add("phonemes", lect_id="psch", ipa="z", source_symbol="z", **{"class": "C"}, place="alveolar", manner="fricative",
      voicing="voiced", origin="override", source_id=S, page=PAGE,
      reason="Ross's PSCH *z is the lenis grade of POC *s (Table 21); he does not describe it, and it is charted as "
             "the voiced counterpart of *s, not as the palatal affricate that z is in the PAn orthography.")
for i in lids:
    l = T.lect(i)
    assert l["parent_id"] == "poc" and l["tree_parent"] == "nng", i
    T.set(l, parent_id="psch", tree_parent="")
    T.append_note(l, "Since 20 December 2026 the rows are stated against Proto-Schouten, Ross's intermediate "
                     "reconstruction (decision ross1988-composition).")
for r in T.rows(C):
    if r["child_lect_id"] in lids and r["source_id"] != S:
        assert not r["parent_lect_id"], r["id"]
        T.set(r, parent_lect_id="poc")
        T.append_note(r, "Stated against POC (parent_lect_id): the lect's parent is Proto-Schouten since 20 December "
                         "2026.")
d = T.one(D, id=DEC)
assert d["status"] == "reverted"
T.append_note(d, f"20 December 2026, Table 21 done: psch is a node under POc (listed under the North New Guinea "
                 f"linkage) with {sum(1 for r in X.bykey.values() if r['child_lect_id'] == 'psch')} rows from Ross's "
                 f"PSCH line; the thirteen Schouten languages are restated against it ({X.stats['node']} reflexes, "
                 f"with the PSCH *pw column, not entered before), {X.stats['kept']} reflexes stay composed from POC "
                 f"and {X.stats['skipped']} zero reflexes of a phoneme lost in PSCH are no longer rows. Tables 22-27 "
                 "(PHG, PNHG, PMK, PSHG, PHBU, Proto Buang, PNg, PVZ and its sub-lines) are still composed from POC.")
for tab, s in T.write(OUT).items():
    if any(s.values()):
        print(f"{tab}: {s['modified']} modified in place, {s['deleted']} deleted, {s['appended']} appended")
print(n, X.stats)
