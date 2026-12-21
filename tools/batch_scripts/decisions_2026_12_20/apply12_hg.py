"""Decision ross1988-composition, Huon Gulf, first part: Ross (1988), Tables 22 (p. 136) and 23 (pp. 137-139).

    python3 tools/batch_scripts/decisions_2026_12_20/apply12_hg.py cldf /tmp/out   # then copy /tmp/out/*.csv to cldf/

The tables are in five_sources_2026_11_24/ross1988_t22.py and ross1988_t23.py; both were read again on the page
images. Nodes: phg Proto-Huon Gulf under POc (its line is that of Table 22, the fullest: *q and *l, *r, *R apart;
*ñ, final *-r and final *-k from *-q are from Table 23), pnhg Proto-North Huon Gulf and pmk Proto-Markham under it.
Numbami is stated against PHG, Yabem, Bukawa and Kela against PNHG, the fifteen languages of Table 23 against PMK.
The five PMK columns with no POC source (*-b-; *-b, *mb-, *t, *nd-, and *-c-; -c from PHG *c), not entered so far,
are read from the page image (cropped at 150 dpi) and entered. Tables 24 and 25 (South Huon Gulf) follow in apply13.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "reverts_2026_11_23"))
sys.path.insert(0, str(HERE.parent / "five_sources_2026_11_24"))
from lib import Tables  # noqa: E402
from ross_nodes import Restate, A, LOST, UNK  # noqa: E402
from ross1988_lib import cells  # noqa: E402
import ross1988_t22 as R22  # noqa: E402
import ross1988_t23 as R23  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
T = Tables(SRC)
C, L, D = "correspondences", "lects", "decisions"
S, DEC = "ross1988", "ross1988-composition"
P22, P23 = "136", "137-139"
X = Restate(S, DEC, "Table 22")
PF = "POC-final"
BACK = lambda pars: dict(pars=pars, plect="phg", derivation="", where="stated against Proto-Huon Gulf")  # noqa: E731


def adapt(spec, cell):
    """A line with another phoneme word-finally: only a reflex printed as final is stated against it."""
    if "only" not in spec and spec["m"] == spec["i"] != spec["f"] and not any(it["pos"] == "f" for it in cells(cell)):
        return dict(spec, f=spec["i"])
    return spec


# ---------------------------------------------------------------- Table 22
PHG22 = [["p"], ["v"], ["b"], ["b"], ["w"], ["m"], ["m"], ["mʷ"], ["t"], ["d"], ["n"], ["n"], ["l", "r", "R"], ["s"],
         ["s"], ["c"], ["j"], ["y"], ["k"], ["k"], ["ɣ"], ["q"], ["ɡ"], ["ŋ"]]
ONLY22 = {2: "i", 3: "m", 6: "f", 11: "f", 14: "f", 15: "f", 19: "f"}
EXTRA22 = {6: [PF], 11: [PF], 14: [PF], 19: [PF]}
NHG = {0: A("p"), 1: dict(i="h", m="h", f=LOST, byreflex={"p": "p"}), 2: A("b", only="i"),
       3: dict(i=UNK, m=UNK, f=UNK, byreflex={"b": "b", "p": "p"}), 4: A("w"), 5: A("m"), 6: A(LOST, only="f"),
       7: A("mʷ"), 8: dict(i="t", m="t", f="ʔ"), 9: A("d"), 10: dict(i="n", m="n", f="ŋ"), 11: A(LOST, only="f"),
       12: dict(i="l", m="l", f="ʔ", zero_lost=True), 13: dict(i="s", m="s", f="ʔ", zero_lost=True),
       14: A(LOST, only="f"), 15: A(LOST, only="f"), 16: dict(i="j", m="j", f="ŋ"), 17: dict(i="y", m=LOST, f="i"),
       18: A("k"), 19: A(UNK, only="f"), 20: A(LOST), 21: dict(i=LOST, m=LOST, f="ʔ"), 22: dict(i="ɡ", m="ɡ", f="ŋ"),
       23: A("ŋ")}
assert len(R22.COLS) == len(PHG22) == 24
for name, row in R22.ROWS.items():
    lid, chain = R22.LECTS[name], R22.CHAIN[name]
    for k, (col, cell) in enumerate(zip(R22.COLS, row)):
        printed = f"{col['label']} > {col['proto'][chain]} > {name} {cell}"
        ex = EXTRA22.get(k, [])
        if chain == "nm":
            for par in PHG22[k]:
                sp = A(par, only=ONLY22[k]) if k in ONLY22 else A(par)
                X.cell(lid, name, cell, printed, P22, sp, BACK(PHG22[k]), "PHG", extras=ex)
        else:
            X.cell(lid, name, cell, printed, P22, adapt(NHG[k], cell), BACK(PHG22[k]), "PNHG",
                   extras=["POC-medial"] if k == 3 else (), back_extras=ex)

F, LN = "fortis grade", "lenis grade"
c22 = R22.COLS


def line(node, page, rows, cols, key=None):
    for k, par, child, *rest in rows:
        col = cols[k]
        env = rest[0] if rest else "elsewhere"
        note = rest[1] if len(rest) > 1 else ""
        proto = col["proto"][key] if key else col["proto"]
        X.put(node, par, child, env, page, f"{col['label']} > {proto}", note, unknown="conditions unknown" in env)


N_T23 = "From Table 23 (pp. 138-139); Table 22 does not separate it."
line("phg", P22, [
    (0, "p", "p", F), (1, "p", "v", LN), (2, "b", "b"), (3, "b", "b"), (4, "w", "w"), (5, "m", "m"), (6, "m", "m"),
    (7, "mʷ", "mʷ"), (8, "t", "t"), (9, "d", "d"), (9, "dr", "d"), (10, "n", "n"), (11, "n", "n"), (12, "l", "l"),
    (12, "r", "r"), (12, "R", "R"), (13, "s", "s"), (14, "s", "s"), (14, "c", "s", f"_# ({PF})"), (16, "j", "j"),
    (17, "y", "y"), (18, "k", "k", F), (19, "k", "k", f"_# ({PF})"), (20, "k", "ɣ", LN), (21, "q", "q"),
    (22, "ɡ", "ɡ"), (23, "ŋ", "ŋ")], c22, "nm")
c23 = R23.COLS
line("phg", P23, [
    (26, "ñ", "ñ", "elsewhere", "Table 23 has PHG *ñ; Table 22 heads its column 'POC *n, *ñ' over PHG *n."),
    (28, "R", "r", f"_# ({PF})", N_T23), (28, "q", "k", f"_# ({PF})", N_T23)], c23)
LOWT = "Ross writes a grave accent: low tone on the following vowel."
ALT = "Ross prints the two final values with a comma, without a condition."
line("pnhg", P22, [
    (0, "p", "p"), (1, "v", "h", "elsewhere", LOWT), (1, "v", "∅", "_#, conditions unknown", ALT),
    (1, "v", "p", "_#, conditions unknown", ALT), (2, "b", "b", "#_"), (3, "b", "b", "V_V, _V̀ (low tone)"),
    (3, "b", "p", "V_V"), (4, "w", "w"), (5, "m", "m"), (6, "m", "∅", f"_# ({PF})"), (7, "mʷ", "mʷ"), (8, "t", "t"),
    (8, "t", "ʔ", "_#"), (9, "d", "d"), (10, "n", "n"), (10, "n", "ŋ", "_#"),
    (10, "ñ", "n", "elsewhere", "Table 22 heads the column 'POC *n, *ñ' over PHG *n; PHG *ñ is from Table 23."),
    (11, "n", "∅", f"_# ({PF})"), (12, "l", "l"), (12, "r", "l"), (12, "R", "l"),
    (12, "l", "∅", "_#, conditions unknown", ALT), (12, "l", "ʔ", "_#, conditions unknown", ALT),
    (12, "r", "∅", "_#, conditions unknown", ALT), (12, "r", "ʔ", "_#, conditions unknown", ALT),
    (12, "R", "∅", "_#, conditions unknown", ALT), (12, "R", "ʔ", "_#, conditions unknown", ALT), (13, "s", "s"),
    (13, "s", "∅", "_#, conditions unknown", ALT), (13, "s", "ʔ", "_#, conditions unknown", ALT),
    (14, "s", "∅", f"_# ({PF})"), (15, "c", "∅", "_#"), (16, "j", "j"), (16, "j", "ŋ", "_#"), (17, "y", "y", "#_"),
    (17, "y", "∅", "V_V"), (17, "y", "i", "_#", "Ross writes PNHG *-i, a vowel."), (18, "k", "k"),
    (20, "ɣ", "∅", "elsewhere", LOWT), (21, "q", "∅"), (21, "q", "ʔ", "_#"), (22, "ɡ", "ɡ"), (22, "ɡ", "ŋ", "_#"),
    (23, "ŋ", "ŋ")], c22, "nhg")

# ---------------------------------------------------------------- Table 23
X.LOC = "Table 23"
NEWCELLS = {   # the PMK columns with no POC source: 3 *-b-; *-b, 4 *mb-, 12 *t, 14 nd-, 22 *-c-; -c (PHG *c)
    "Mari": ("-b-; -0-/_u", "p-", ".", ".", "-s-; -s, -t"), "Wampur": ("-b-; -0-/_u; -p", "mp-", "t; -nt-", "t-", "-c-, -s-; -s, -t"),
    "Sukurum": ("-b-; -b", "p-", ".; -nt-", ".", "-c-, -s-; -s, -t"), "Sarasira": ("-b-; -p", "p-", ".", ".", "-c-; -s, -t"),
    "Adzera": ("-b-; -b", "mp-", "nt", "nt-", "-z-; -s, -t"), "Maralango": ("-0-/_u", "mb-", ".", ".", "-c"),
    "Dangal": ("-w-/_u", "mb-", "t", ".", "-c"), "Silisili": ("-b-; -g-/_u", "p-", "t", ".", "-c"),
    "Bubwaf": ("-w-/_u", "p-", ".", ".", "-c, -s"), "Musom": (".", "b-", ".", ".", "-c"), "Duwet": (".", "b-", ".", ".", "-s"),
    "Sirak": (".", "b-", ".", ".", "-0"), "Yalu": ("-w-/_u; -b", "b-, p-", ".; c/_i", "c/_i", "-c"),
    "Wampar": ("-b-", "mp-, p-", "t, nt; c/_i", "t-, nt-; c/_i", "-c"), "Labu": ("h/_u", "mb-", ".", ".", "-0")}
MK = {0: A("p"), 1: A("f"), 2: A("b", only="i"), 3: A("b"), 4: A("ᵐb", only="i"), 5: A("ᵐb"), 6: A("w"), 7: A("m"),
      8: A("m", only="f"), 9: A("mʷ"), 10: dict(i="r", m="r", f="t"), 11: A(LOST, only="f"), 12: A("t"),
      13: dict(i="d", m="ⁿd", f="ⁿd"), 14: A("ⁿd", only="i"), 15: A("n"), 16: A(UNK, only="f"), 17: A("l"),
      18: A("r"), 19: A("s"), 20: A("s", only="f"), 21: A("c", only="i"), 22: A("c"), 23: A("j", only="i"),
      24: A("j", only="m"), 25: A("i", only="f"), 26: A("ñ"), 27: A("k"), 28: A("k", only="f"), 29: A("ɣ"),
      30: A("ɡ", only="i"), 31: A("ᵑɡ"), 32: A("ŋ")}
EXTRA23 = {8: [PF], 16: [PF], 20: [PF], 28: [PF]}
NEWCOL = {3: 0, 4: 1, 12: 2, 14: 3, 22: 4}
assert len(c23) == 33
for name, row in R23.ROWS.items():
    lid = R23.LECTS[name]
    for k, (col, cell) in enumerate(zip(c23, row)):
        if k in NEWCOL:
            assert cell == R23.X
            cell = NEWCELLS[name][NEWCOL[k]]
        printed = f"{col['label']} > {col['proto']} > {name} {cell}"
        ex = EXTRA23.get(k, [])
        X.cell(lid, name, cell, printed, P23, adapt(MK[k], cell), BACK(["n"]), "PMK",
               extras=ex if k != 16 else (), back_extras=ex)
NOSRC = "Ross prints no POC or PHG source for this PMK column."
line("pmk", P23, [
    (0, "p", "p"), (1, "v", "f"), (2, "b", "b", "#_"), (5, "b", "ᵐb", "V_V"), (6, "w", "w"), (7, "m", "m"),
    (8, "m", "m"), (9, "mʷ", "mʷ"), (10, "t", "r"), (10, "t", "t", "_#"), (11, "t", "∅", f"_# ({PF})"),
    (13, "d", "d", "#_"), (13, "d", "ⁿd", "V_V"), (13, "d", "ⁿd", "_#"), (15, "n", "n"), (17, "l", "l"),
    (18, "r", "r"), (18, "R", "r"), (19, "s", "s"), (20, "s", "s"), (21, "j", "c", "#_"), (22, "c", "c"),
    (23, "y", "j", "#_"), (24, "j", "j", "V_V"),
    (25, "y", "i", "V_V", "Ross writes PMK *-i, a final vowel, for medial PHG *-y-."), (26, "ñ", "ñ"), (27, "k", "k"),
    (28, "k", "k", f"_# ({PF})"), (28, "r", "k", f"_# ({PF})"), (29, "ɣ", "ɣ"),
    (29, "q", "ɣ", "elsewhere", "Table 23 heads the column 'POC *k (lenis), *q' over one PHG *ɣ; PHG *q is from "
                                "Table 22."),
    (30, "ɡ", "ɡ", "#_"), (31, "ɡ", "ᵑɡ", "V_V"), (31, "ɡ", "ᵑɡ", "_#"), (32, "ŋ", "ŋ")], c23)

# ---------------------------------------------------------------- replace the rows
lids22, lids23 = list(R22.LECTS.values()), list(R23.LECTS.values())
old = [r for r in T.rows(C, decision=DEC, source_id=S) if r["locator"] in ("Table 22", "Table 23")]
assert len(old) == 194 + 638 and {r["child_lect_id"] for r in old} == set(lids22 + lids23), len(old)
n = X.finish(T, old, Path(__file__).resolve().parents[3] / "data" / "migrations" / "decisions_2026_12_20_hg_removed.csv")

# ---------------------------------------------------------------- lects
NEW = "A node since 20 December 2026 (decision ross1988-composition, reverted by the user: 'add intermediate nodes as well')."
for i in ("phg", "pnhg", "pmk"):
    assert not T.rows(L, id=i), i
T.add(L, id="phg", name="Proto-Huon Gulf", alt_names="PHG;Proto Huon Gulf", type="proto-language", glottocode="huon1245",
      parent_id="poc", tree_parent="nng",
      notes="Ross's (1988: 136-142, Tables 22-24) PHG, the ancestor of the Huon Gulf family (§5.3): Numbami, the North "
            "Huon Gulf chain, the Markham family and the South Huon Gulf chain. The line is that of Table 22, which "
            "keeps *q and *l, *r, *R apart; Tables 23 and 24 merge some columns in their headings and add *ñ, final "
            "*-r (POC *-r, *-R) and final *-k from POC *-q. PHG *c has no POC source. No vowels are tabulated. "
            "Glottocode of Glottolog's Huon Gulf. " + NEW)
T.add(L, id="pnhg", name="Proto-North Huon Gulf", alt_names="PNHG;Proto North Huon Gulf", type="proto-language",
      glottocode="nort2858", parent_id="phg",
      notes="Ross's (1988: 136, Table 22) PNHG, the ancestor of the North Huon Gulf chain: Yabem, Bukawa and Kela. "
            "A grave accent in Ross's line (*h`, *Ø`, *b/`) is low tone on the following vowel. Glottocode of "
            "Glottolog's North Huon Gulf linkage. " + NEW)
T.add(L, id="pmk", name="Proto-Markham", alt_names="PMK;Proto Markham", type="proto-language", glottocode="mark1257",
      parent_id="phg",
      notes="Ross's (1988: 137-139, Table 23) PMK, the ancestor of the Markham family: Mari, Wampur, Sukurum, "
            "Sarasira, Adzera, Maralango, Dangal, Silisili, Bubwaf, Musom, Duwet, Sirak, Yalu, Wampar and Labu. Five "
            "PMK columns have no POC source (*-b-; *-b, *mb-, *t, *nd-, and *-c-; -c from PHG *c). Ross prints no PMK "
            "value for POC final *-n. "
            "Glottocode of Glottolog's Markham. " + NEW)
T.add("notation_map", lect_id="phg", system="canonical", source_id=S, page="136-142",
      notes="Ross's symbols in the sheet's Oceanic spelling (mw as mʷ; g as ɡ).")
T.add("notation_map", lect_id="pnhg", system="canonical", source_id=S, page=P22,
      notes="Ross's symbols in the sheet's Oceanic spelling (mw as mʷ; g as ɡ; ? as ʔ).")
T.add("notation_map", lect_id="pmk", system="canonical", source_id=S, page=P23,
      notes="Ross's symbols in the sheet's Oceanic spelling (mw as mʷ; g as ɡ; mb, nd, ŋg as ᵐb, ⁿd, ᵑɡ).")
T.add("phonemes", lect_id="phg", ipa="c", source_symbol="c", **{"class": "C"}, place="palatal", manner="plosive",
      voicing="voiceless", origin="manual-add", source_id=S, page="136-142",
      reason="Ross's PHG *c (Table 22 *-c, Tables 23 and 24 *c), for which he prints no POC source; the daughters' "
             "rows need it. Charted like POC *c.")
moved = []
for name, lid in list(R22.LECTS.items()) + list(R23.LECTS.items()):
    node = "pmk" if name in R23.LECTS else "phg" if R22.CHAIN[name] == "nm" else "pnhg"
    l = T.lect(lid)
    assert l["parent_id"] == "poc" and l["tree_parent"] in ("nng", ""), lid
    T.set(l, parent_id=node, tree_parent="")
    T.append_note(l, f"Since 20 December 2026 the rows are stated against {T.lect(node)['name']}, Ross's "
                     "intermediate reconstruction (decision ross1988-composition).")
    moved.append(lid)
l = T.lect("sout2877")
assert l["parent_id"] == "poc" and l["tree_parent"] == "nng"
T.set(l, parent_id="pmk", tree_parent="")
others = 0
for r in T.rows(C):
    if r["child_lect_id"] in moved and r["source_id"] != S:
        assert not r["parent_lect_id"], r["id"]
        T.set(r, parent_lect_id="poc")
        T.append_note(r, f"Stated against POC (parent_lect_id): the lect's parent is "
                         f"{T.lect(T.lect(r['child_lect_id'])['parent_id'])['name']} since 20 December 2026.")
        others += 1
d = T.one(D, id=DEC)
cnt = {x: sum(1 for r in X.bykey.values() if r["child_lect_id"] == x) for x in ("phg", "pnhg", "pmk")}
T.append_note(d, f"20 December 2026, Tables 22 and 23 done: phg (Proto-Huon Gulf, {cnt['phg']} rows) under POc, with "
                 f"pnhg (PNHG, {cnt['pnhg']} rows) and pmk (PMK, {cnt['pmk']} rows) under it; Numbami against PHG, "
                 f"Yabem, Bukawa and Kela against PNHG, the fifteen Markham languages against PMK ({X.stats['node']} "
                 f"reflexes; {X.stats['kept']} with no value on the line are against PHG; {X.stats['skipped']} zeros "
                 "of a phoneme lost on the line are no longer rows). The five PMK columns with no POC source are "
                 f"entered for the first time. {others} rows of other sources for these lects name POC in "
                 "parent_lect_id. Tables 24 and 25 (PSHG, PHBU, Proto Buang) are still composed from POC.")
for tab, s in T.write(OUT).items():
    if any(s.values()):
        print(f"{tab}: {s['modified']} modified in place, {s['deleted']} deleted, {s['appended']} appended")
print(n, X.stats, cnt, others)
