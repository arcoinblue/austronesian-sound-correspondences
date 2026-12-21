"""Decision ross1988-composition, third table: Ross (1988), Table 27 (pp. 167-171), the Vitiaz linkage.

    python3 tools/batch_scripts/decisions_2026_12_20/apply11_vitiaz.py cldf /tmp/out   # then copy /tmp/out/*.csv to cldf/

The table is in tools/batch_scripts/five_sources_2026_11_24/ross1988_t27.py; all five pages were read again on the
page images. Its lines are POC, PVZ, then PSB, PAP, PMGN and PBEL, each over its languages, and eleven languages
straight under PVZ (Ross's 'residual Vitiaz'). Nodes:

  pvz    Proto-Vitiaz, under Proto-Ngero-Vitiaz (Table 26's PNg/Vitiaz keeps *r and *R apart, PVZ has one *r)
  pswnb  Proto-South-West New Britain (PSB), under pvz: Amara, Aria, Lamogai
  pap    Proto-Arawe-Pasismanua (PAP): rows against pvz, as tabulated; listed under pswnb, because Ross's
         South-West New Britain network (§5.4, Figure 5) includes the Arawe and Pasismanua chains and his PSB
         etyma have Arawe reflexes (p. 172)
  pmgn   Proto-Mengen (PMGN), under pvz
  pbel   Proto-Bel (PBEL), under pvz

'(as POC *k)' for *q in PSB, PAP and PMGN, '(as lenis grade of POC *k)' in PBEL: the merger is a row of the line,
and the copies of the *k cells that stood for *q in the languages are no longer rows.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "reverts_2026_11_23"))
sys.path.insert(0, str(HERE.parent / "five_sources_2026_11_24"))
from lib import Tables  # noqa: E402
from ross_nodes import Restate, A, LOST, UNK  # noqa: E402
import ross1988_t27 as R  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
T = Tables(SRC)
C, L, D = "correspondences", "lects", "decisions"
S, DEC, PAGE = "ross1988", "ross1988-composition", "167-171"
X = Restate(S, DEC, "Table 27")
NODE = {"psb": "pswnb", "pap": "pap", "pmgn": "pmgn", "pbel": "pbel", "vz": "pvz"}
F, LN = "fortis grade", "lenis grade"
N = 28                                     # the table's columns; the four after them are the old copies for *q
PVZ = ["p", "p", "p", "p", "b", "w", "m", "t", "t", "d", "r", "l", "s", "s", "s", "j", "n", "y", "k", "k", "k", "k",
       "q", "ɡ", "ŋ", "pʷ", "bʷ", "mʷ"]
GK = "ɡ/k"                                 # PSB, PAP *g; -k: the final reflex continues the line's *k
SPEC = {
    "vz": {0: A("p", only="i"), 1: A("p", only="i"), 2: A("p", only="m"), 3: A("p", only="f"), 4: A("b"),
           5: A("w"), 6: A("m"), 7: A("t"), 8: A("t"), 9: A("d"), 10: A("r"), 11: A("l"), 12: A("s"),
           13: A("s", only="m"), 14: A("s", only="f"), 15: A("j"), 16: A("n"), 17: A("y"), 18: A("k", only="i"),
           19: A("k", only="i"), 20: A("k", only="m"), 21: A("k", only="f"), 22: A("q"), 23: A("ɡ"), 24: A("ŋ"),
           25: A("pʷ"), 26: A("bʷ"), 27: A("mʷ")},
    "psb": {0: A("p", only="i"), 2: A(LOST, only="m"), 3: A("p", only="f"), 4: A("b"), 5: A("w"), 6: A("m"),
            7: A("t"), 9: A("d"), 10: A("r"), 11: A("l"), 12: A("s"), 13: A("y", only="m"), 14: A(UNK, only="f"),
            15: A("s"), 16: A("n"), 17: A("y"), 18: A("k", only="i"), 20: A(LOST, only="m"), 21: A(UNK, only="f"),
            23: GK, 24: A("ŋ"), 25: A("pʷ"), 26: A(UNK), 27: A("mʷ")},
    "pap": {0: A("p", only="i"), 2: A(LOST, only="m"), 3: A("p", only="f"), 4: A("v"), 5: A("w"), 6: A("m"),
            7: A("t"), 9: A("r"), 10: A("r"), 11: A("l"), 12: A("s"), 13: A("i", only="m"), 14: A("s", only="f"),
            15: A("s"), 16: A("n"), 17: A("y"), 18: A("k", only="i"), 20: A(LOST, only="m"), 21: A("k", only="f"),
            23: GK, 24: A("ŋ"), 25: A("pʷ"), 26: A(UNK), 27: A("mʷ")},
    "pmgn": {0: A("p", only="i"), 2: A(LOST, only="m"), 4: A("b"), 5: A("w"), 6: A("m"),
             7: A("t", cond={"_i": "s"}), 9: A("r"), 10: A("l"), 11: A("l"), 12: "s/t", 13: A("y", only="m"),
             15: A("r"), 16: A("n"), 17: A("y"), 18: A("k", only="i"), 19: A(UNK, only="i"), 20: A(LOST, only="m"),
             21: A("k", only="f"), 23: A("ɡ"), 24: A("ŋ"), 25: A("p"), 26: A(UNK), 27: A("mʷ")},
    "pbel": {0: A("p", only="i", vowel={"o": "f", "u": "f"}), 1: A("f", only="i"),
             2: A(LOST, only="m", vowel={"o": "w"}), 3: A("v", only="f"), 4: A("b"), 5: A("w"), 6: A("m"),
             7: A("t"), 8: A("t"), 9: A("d"), 10: A("r"), 11: A("l"), 12: A("s"),
             13: A("y", only="m", cond={"adjacent to i, e": LOST}), 14: A(UNK, only="f"), 15: A("j"), 16: A("n"),
             17: dict(i="y", m="y", f="i"), 18: A("k", only="i"), 19: A("ɣ", only="i"), 20: A(LOST, only="m"),
             21: A("ɣ", only="f"), 23: A("ɡ"), 24: A("ŋ"), 25: A("pʷ"), 26: A("bʷ"), 27: A("mʷ")},
}
GRADE = {0: F, 1: LN, 2: LN, 3: LN, 12: F, 13: LN, 14: LN, 18: F, 19: LN, 20: LN, 21: LN}

for name, row in R.ROWS.items():
    g = R.GROUP.get(name, "vz")
    lid, abbr = R.LECTS[name], g.upper()
    grade = dict(GRADE)
    if row[8] not in (".", "...", ""):          # the language keeps the two grades of *t apart
        grade.update({7: F, 8: LN})
    for k in range(N):
        col, cell = R.COLS[k], row[k]
        spec = SPEC[g].get(k)
        if k == 22 and g != "vz":
            assert cell == ".", (name, cell)
            continue
        if spec is None:
            assert cell in (".", "..."), (name, k, cell)
            continue
        printed = f"{col['label']} > {col['proto'][g]} > {name} {cell}"
        ex = [grade[k]] if k in grade else []
        back = dict(pars=[PVZ[k]], plect="pvz", derivation="", where="stated against Proto-Vitiaz")
        if g == "vz":
            X.cell(lid, name, cell, printed, PAGE, spec, back, "PVZ", extras=ex)
        elif spec == "s/t":                     # PMGN *s and *t, two sets for the fortis grade of *s
            for part in (x.strip() for x in cell.split(",")):
                X.cell(lid, name, part, printed, PAGE, A(part), back, abbr)
        elif spec == GK:
            parts = [x.strip() for x in cell.split(";")]
            fin = [x for x in parts if x.startswith("-") and not x.endswith("-")]
            rest = [x for x in parts if x not in fin]
            if rest:
                X.cell(lid, name, "; ".join(rest), printed, PAGE, A("ɡ"), back, abbr)
            if fin:
                X.cell(lid, name, "; ".join(fin), printed, PAGE, A("k", only="f"), back, abbr)
        else:
            both = g == "pbel" and k in (7, 8)   # one PBEL *t, two grades in the languages
            X.cell(lid, name, cell, printed, PAGE, spec, back, abbr, extras=[grade[k]] if both else (),
                   back_extras=ex)

# ---------------------------------------------------------------- the lines
def line(node, g, rows):
    for k, par, child, *rest in rows:
        col = R.COLS[k]
        env = rest[0] if rest else "elsewhere"
        note = rest[1] if len(rest) > 1 else ""
        X.put(node, par, child, env, PAGE, f"{col['label']} > {col['proto'][g]}", note,
              unknown="conditions unknown" in env)


QK = "Ross: '(as POC *k)' (p. 170): *q merged with *k before lenition (§8.5.1)."
PW = "No POC source is printed for PVZ *pw."
for k, col in enumerate(R.COLS[:N]):
    for par in col["poc"] or [PVZ[k]]:
        if par == "c":
            continue
        note = {"R": "Table 26's PNg/Vitiaz line keeps *r and *R apart; Table 27 has one PVZ *r for both.",
                "pʷ": PW}.get(par, "")
        if par in ("p", "s", "k"):
            note = "Ross gives the fortis and lenis grades on this line; they are conditions of the lines below it."
        X.put("pvz", "d" if par == "dr" else "n" if par == "ñ" else par, PVZ[k], "elsewhere", PAGE,
              f"{col['label']} > {col['proto']['vz']}", note)
r = X.put("pvz", "c", "s", "elsewhere", PAGE, "POC *s, *c > PVZ *s (lenis)",
          "Stated against POC (parent_lect_id): Table 26 has no PNg/Vitiaz value for POC *c. Table 27 heads the "
          "lenis-grade columns of *s 'POC *s, *c': PVZ *s from *c has the lenis-grade reflexes.", plect="poc")

line("pswnb", "psb", [
    (0, "p", "p", f"#_ ({F})"), (2, "p", "∅", f"V_V ({LN})"), (3, "p", "p", f"_# ({LN})"), (4, "b", "b"),
    (5, "w", "w"), (6, "m", "m"), (7, "t", "t"), (9, "d", "d"), (10, "r", "r"), (11, "l", "l"), (12, "s", "s", F),
    (13, "s", "y", f"V_V ({LN})"), (15, "j", "s"), (16, "n", "n"), (17, "y", "y"), (18, "k", "k", f"#_ ({F})"),
    (20, "k", "∅", f"V_V ({LN})"), (22, "q", "k", "#_", QK), (22, "q", "∅", "V_V", QK), (23, "ɡ", "ɡ"),
    (23, "ɡ", "k", "_#"), (24, "ŋ", "ŋ"), (25, "pʷ", "pʷ"), (27, "mʷ", "mʷ")])
line("pap", "pap", [
    (0, "p", "p", f"#_ ({F})"), (2, "p", "∅", f"V_V ({LN})"), (3, "p", "p", f"_# ({LN})"), (4, "b", "v"),
    (5, "w", "w"), (6, "m", "m"), (7, "t", "t"), (9, "d", "r"), (10, "r", "r"), (11, "l", "l"), (12, "s", "s", F),
    (13, "s", "i", f"V_V ({LN})", "Ross writes PAP *-i-, a vowel, where PSB, PMGN and PBEL have *-y-."),
    (14, "s", "s", f"_# ({LN})"), (15, "j", "s"), (16, "n", "n"), (17, "y", "y"), (18, "k", "k", f"#_ ({F})"),
    (20, "k", "∅", f"V_V ({LN})"), (21, "k", "k", f"_# ({LN})"), (22, "q", "k", "#_", QK),
    (22, "q", "∅", "V_V", QK), (22, "q", "k", "_#", QK), (23, "ɡ", "ɡ"), (23, "ɡ", "k", "_#"), (24, "ŋ", "ŋ"),
    (25, "pʷ", "pʷ"), (27, "mʷ", "mʷ")])
ST = "Ross prints two PMGN sets for the fortis grade of *s, *s and *t, with no condition (also Table 14, p. 72)."
line("pmgn", "pmgn", [
    (0, "p", "p", f"#_ ({F})"), (2, "p", "∅", f"V_V ({LN})"), (4, "b", "b"), (5, "w", "w"), (6, "m", "m"),
    (7, "t", "t"), (7, "t", "s", "_i"), (9, "d", "r"), (10, "r", "l"), (11, "l", "l"), (12, "s", "s", F, ST),
    (12, "s", "t", f"{F}, conditions unknown", ST), (13, "s", "y", f"V_V ({LN})"), (15, "j", "r"), (16, "n", "n"),
    (17, "y", "y"), (18, "k", "k", f"#_ ({F})"), (20, "k", "∅", f"V_V ({LN})"), (21, "k", "k", f"_# ({LN})"),
    (22, "q", "k", "#_", QK), (22, "q", "∅", "V_V", QK), (22, "q", "k", "_#", QK), (23, "ɡ", "ɡ"), (24, "ŋ", "ŋ"),
    (25, "pʷ", "p"), (27, "mʷ", "mʷ")])
QB = "Ross: '(as lenis grade of POC *k)' (p. 170)."
TB = "Ross prints one PBEL *t over the fortis and lenis columns of *t; the languages keep the grades apart."
line("pbel", "pbel", [
    (0, "p", "p", f"#_ ({F})"), (0, "p", "f", f"#_[o,u] ({F})"), (1, "p", "f", f"#_ ({LN})"),
    (2, "p", "∅", f"V_V ({LN})"), (2, "p", "w", f"V_o ({LN})"), (3, "p", "v", f"_# ({LN})"), (4, "b", "b"),
    (5, "w", "w"), (6, "m", "m"), (7, "t", "t", "elsewhere", TB), (8, "t", "t", "elsewhere", TB), (9, "d", "d"),
    (10, "r", "r"), (11, "l", "l"), (12, "s", "s", F), (13, "s", "y", f"V_V ({LN})"),
    (13, "s", "∅", f"V_V, adjacent to i, e ({LN})"), (15, "j", "j"), (16, "n", "n"), (17, "y", "y", "#_"),
    (17, "y", "i", "_#", "Ross writes PBEL *-i, a vowel, for final *y."), (18, "k", "k", f"#_ ({F})"),
    (19, "k", "ɣ", f"#_ ({LN})"), (20, "k", "∅", f"V_V ({LN})"), (21, "k", "ɣ", f"_# ({LN})"),
    (22, "q", "ɣ", "#_", QB), (22, "q", "∅", "V_V", QB), (23, "ɡ", "ɡ"), (24, "ŋ", "ŋ"), (25, "pʷ", "pʷ"),
    (26, "bʷ", "bʷ"), (27, "mʷ", "mʷ")])

# ---------------------------------------------------------------- replace the rows
lids = list(R.LECTS.values())
old = [r for r in T.rows(C, decision=DEC, locator="Table 27", source_id=S)]
assert len(old) == 1248 and {r["child_lect_id"] for r in old} == set(lids), len(old)
n = X.finish(T, old, Path(__file__).resolve().parents[3] / "data" / "migrations" / "decisions_2026_12_20_vitiaz_removed.csv")

# ---------------------------------------------------------------- lects
NEW = "A node since 20 December 2026 (decision ross1988-composition, reverted by the user: 'add intermediate nodes as well')."
for i in ("pvz", "pswnb", "pap", "pmgn", "pbel"):
    assert not T.rows(L, id=i), i
T.add(L, id="pvz", name="Proto-Vitiaz", alt_names="PVZ;Proto Vitiaz", type="proto-language", glottocode="viti1243",
      parent_id="pngv",
      notes="Ross's (1988: 167-171, Table 27) PVZ, the line over the Vitiaz linkage (§5.4): the Bel, Mengen and "
            "South-West New Britain groups and eleven languages straight under it (Kilenge, Maleu, Sio, Tami, Mangap, "
            "Barim, Lukep, Malasanga, Singorakai, Nenaya, Roinji). The first page heads the line 'POC/PVZ'; it differs "
            "from Table 26's PNg/Vitiaz in having one *r for POC *r and *R, and *s (lenis) for POC *c. No vowels are "
            "tabulated. Glottocode of Glottolog's Vitiaz linkage. " + NEW)
T.add(L, id="pswnb", name="Proto-South-West New Britain", alt_names="PSB;Proto South-West New Britain",
      type="proto-language", glottocode="sout2874", parent_id="pvz",
      notes="Ross's (1988: 167-171, Table 27) PSB. The line stands over Amara, Aria and Lamogai; the South-West New "
            "Britain network also includes the Arawe and Pasismanua chains (§5.4, Figure 5), which have their own "
            "line, PAP, and Ross's PSB etyma have Arawe reflexes (p. 172): Proto-Arawe-Pasismanua is listed under "
            "this node. Ross gives no PSB value for the final lenis grades of *s and *k or for *bw. Glottocode of "
            "Glottolog's Southwest New Britain linkage. " + NEW)
T.add(L, id="pap", name="Proto-Arawe-Pasismanua", alt_names="PAP;Proto Arawe/Pasismanua", type="proto-language",
      glottocode="araw1269", parent_id="pvz", tree_parent="pswnb",
      notes="Ross's (1988: 167-171, Table 27) PAP, over Arove, Aiklep, Apalik, Akolet, Avau, Atui, Bebeli, Mangseng, "
            "Kaulong, Sengseng and Psohoh. Its rows are stated against PVZ, as tabulated (parent_id); it is listed "
            "under Proto-South-West New Britain (tree_parent), whose network the Arawe and Pasismanua chains belong "
            "to (§5.4). Glottocode of Glottolog's Arawe-Pasismanua. " + NEW)
T.add(L, id="pmgn", name="Proto-Mengen", alt_names="PMGN;Proto-Mengenic", type="proto-language", glottocode="meng1266",
      parent_id="pvz",
      notes="Ross's (1988: 167-171, Table 27) PMGN, the ancestor of the Mengen family: Uvol, Mamusi and the Poeng "
            "and Maeng varieties of Mengen. Glottocode of Glottolog's Mengenic. " + NEW)
T.add(L, id="pbel", name="Proto-Bel", alt_names="PBEL", type="proto-language", glottocode="bell1262", parent_id="pvz",
      notes="Ross's (1988: 167-171, Table 27) PBEL, the ancestor of the Bel family: Wab, Biliau, Mindiri, Ham, "
            "Bilibil, Gedaged, Takia and Matukar. Roinji and Nenaya, which 'probably' belong with the Bel languages "
            "(p. 161), are tabulated straight under PVZ. Glottocode of Glottolog's Bel. " + NEW)
for node in ("pvz", "pswnb", "pap", "pmgn", "pbel"):
    T.add("notation_map", lect_id=node, system="canonical", source_id=S, page=PAGE,
          notes="Ross's symbols in the sheet's Oceanic spelling (pw, bw, mw as pʷ, bʷ, mʷ; g as ɡ).")

p = T.lect("pngv")
assert "Table 27 heads it" in p["notes"]
T.set(p, alt_names="PNg/Vitiaz;Proto Ngero/Vitiaz",
      notes="Ross's (1988: 165-166, Table 26) PNg/Vitiaz, the line between POC and Proto-Ngero; Proto-Vitiaz, the "
            "PVZ line of Table 27, stands under it as well. Ross (p. 161): 'No phonological innovations link the "
            "languages of the Ngero/Vitiaz family.' The line has the POC consonants with their fortis and lenis "
            "grades, *d for POC *d and *dr, *n for *n and *ñ, and a *pw with no POC source. Glottocode of Glottolog's "
            "Ngero-Vitiaz linkage. A node since 20 December 2026 (decision ross1988-composition, reverted by the "
            "user: 'add intermediate nodes as well').")

moved = []
for name, lid in R.LECTS.items():
    node = NODE[R.GROUP.get(name, "vz")]
    l = T.lect(lid)
    assert l["parent_id"] == "poc" and l["tree_parent"] in ("nng", ""), lid
    T.set(l, parent_id=node, tree_parent="")
    T.append_note(l, f"Since 20 December 2026 the rows are stated against {T.lect(node)['name']}, Ross's "
                     "intermediate reconstruction (decision ross1988-composition).")
    moved.append(lid)
for lang, node in (("meng1267", "pmgn"), ("male1289", "pvz"), ("arop1243", "pvz")):
    l = T.lect(lang)
    assert l["parent_id"] == "poc" and l["tree_parent"] == "nng", lang
    T.set(l, parent_id=node, tree_parent="")
others = 0
for r in T.rows(C):
    if r["child_lect_id"] in moved and r["source_id"] != S:
        assert not r["parent_lect_id"], r["id"]
        T.set(r, parent_lect_id="poc")
        T.append_note(r, f"Stated against POC (parent_lect_id): the lect's parent is "
                         f"{T.lect(T.lect(r['child_lect_id'])['parent_id'])['name']} since 20 December 2026.")
        others += 1
d = T.one(D, id=DEC)
cnt = {x: sum(1 for r in X.bykey.values() if r["child_lect_id"] == x) for x in ("pvz", "pswnb", "pap", "pmgn", "pbel")}
T.append_note(d, "20 December 2026, Table 27 done: pvz (Proto-Vitiaz) is a node under pngv, separate from it because "
                 "Table 26's PNg/Vitiaz keeps *r and *R apart and Table 27's PVZ has one *r "
                 f"({cnt['pvz']} rows); under it pswnb (PSB, {cnt['pswnb']} rows), pap (PAP, {cnt['pap']} rows; listed "
                 f"under pswnb, rows against PVZ as tabulated), pmgn (PMGN, {cnt['pmgn']} rows) and pbel (PBEL, "
                 f"{cnt['pbel']} rows). The 37 varieties are restated against their line ({X.stats['node']} reflexes; "
                 f"{X.stats['kept']} reflexes with no value on the group's line are stated against PVZ; "
                 f"{X.stats['skipped']} zero reflexes of a phoneme lost on the line are no longer rows). The copies "
                 "of the *k cells that stood for *q in the PSB, PAP, PMGN and PBEL languages are replaced by the "
                 f"merger rows of those lines. {others} rows of other sources for these lects name POC in "
                 "parent_lect_id.")
for tab, s in T.write(OUT).items():
    if any(s.values()):
        print(f"{tab}: {s['modified']} modified in place, {s['deleted']} deleted, {s['appended']} appended")
print(n, X.stats, cnt, others)
