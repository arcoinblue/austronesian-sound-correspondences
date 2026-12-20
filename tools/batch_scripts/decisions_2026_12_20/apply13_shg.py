"""Decision ross1988-composition, Huon Gulf, second part: Ross (1988), Table 24 (pp. 140-142), Kaiwa and Hote.

    python3 tools/batch_scripts/decisions_2026_12_20/apply13_shg.py cldf /tmp/out   # then copy /tmp/out/*.csv to cldf/

Nodes: pshg Proto-South Huon Gulf under phg (the 'PHG/PSHG' line; PSHG differs from PHG in *z for *s, *-k for
*-r and *-k, *kw for *k before *u, and *ɣ for *q) and phbu Proto-Hote-Buang under it (no Glottolog clade: Glottolog
5.4 has Iwal, Misim-Yamap and the Buang linkage side by side under the South Huon Gulf linkage). Kaiwa is restated
against PSHG, Hote and its dialects Misim and Yamap against PHBU; the PHG/PSHG *c column, with no POC source, is
entered for both.

NOT done here: Proto Buang. The twelve Buang varieties are listed under phbu (tree_parent) and their rows stay
composed from POC. On p. 142 the Proto Buang line is shifted against the PHBU line (Table 25 shows that the column
headed Proto Buang *h continues PHBU *ɣ), and eight columns of that page were never entered because the merger
lines are unclear; they need a careful reading before a pbuang node can carry rows.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "reverts_2026_11_23"))
sys.path.insert(0, str(HERE.parent / "five_sources_2026_11_24"))
from lib import Tables  # noqa: E402
from ross_nodes import Restate, A  # noqa: E402
import ross1988_t24 as R  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
T = Tables(SRC)
C, L, D = "correspondences", "lects", "decisions"
S, DEC, PAGE = "ross1988", "ross1988-composition", "140-142"
X = Restate(S, DEC, "Table 24")
PF = "POC-final"
KC, HC = R.KAIWA_COLS, R.HOTE_COLS
PSHG = ["p", "v", "b", "m", "mʷ", "d", "l", "n", "r", "z", "k", "k", "kʷ", "w", "ɣ", "R", "y", "w", "ɡ", "c", "j", "y"]
KAIWA = {k: A(x) for k, x in enumerate(PSHG)}
KAIWA.update({10: A("k", only="f"), 13: A("w", only="m"), 16: A("y", only="m"), 21: A("y", only="i")})
assert len(KC) == len(PSHG) == 22
for name, row in R.KAIWA_ROWS.items():
    for k, (col, cell) in enumerate(zip(KC, row)):
        X.cell(R.LECTS[name], name, cell, f"{col['label']} > {col['proto']} > {name} {cell}", PAGE, KAIWA[k],
               dict(pars=[PSHG[k]], plect="phg", derivation="", where="stated against Proto-Huon Gulf"), "PSHG",
               extras=[PF] if k == 10 else ())
PHBU = ["p", "v", "b", "m", "mʲ", "d", "t", "L", "L", "l", "l", "n", "r", "z", "k", "k", "kʷ", "w", "ɣ", "y", "u", "ɡ",
        None, "c", "j", "y"]
HOTE = {k: A(x) for k, x in enumerate(PHBU) if x}
HOTE.update({7: A("L", only="i"), 9: A("l", only="m"), 14: A("k", only="f"),
             16: dict(i="kʷ", m="kʷ", f="kʷ", byreflex={"k": "k"}), 19: A("y", only="m"), 25: A("y", only="i")})
assert len(HC) == len(PHBU) == 26
for name, row in R.HOTE_ROWS.items():
    for k, (col, cell) in enumerate(zip(HC, row)):
        if k not in HOTE:
            continue
        X.cell(R.LECTS[name], name, cell, f"{col['label']} > {col['proto']} > {name} {cell}", PAGE, HOTE[k],
               dict(pars=[PHBU[k]], plect="pshg", derivation="", where="stated against Proto-South Huon Gulf"), "PHBU",
               extras=["next to a stop"] if k == 6 else ())


def line(node, cols, rows):
    for k, par, child, *rest in rows:
        col = cols[k]
        env = rest[0] if rest else "elsewhere"
        X.put(node, par, child, env, PAGE, f"{col['label']} > {col['proto']}", rest[1] if len(rest) > 1 else "",
              unknown="conditions unknown" in env)


line("pshg", KC, [
    (0, "p", "p"), (1, "v", "v"), (2, "b", "b"), (3, "m", "m"), (4, "mʷ", "mʷ"), (5, "d", "d"), (6, "l", "l"),
    (7, "n", "n"), (8, "r", "r"), (9, "s", "z"),
    (10, "r", "k", f"_# ({PF})", "Ross heads the column 'POC *-R-, *-R, *-k, *-q' over PHG *-r, *-k."),
    (10, "k", "k", f"_# ({PF})"), (11, "k", "k"), (12, "k", "kʷ", "_u"), (13, "w", "w"), (14, "ɣ", "ɣ"),
    (14, "q", "ɣ", "elsewhere", "Table 24 heads the column 'POC *k (lenis), *q' over one PHG/PSHG *ɣ; PHG *q is "
                                "from Table 22."),
    (15, "R", "R"), (16, "y", "y"), (17, "w", "w"), (18, "ɡ", "ɡ"), (19, "c", "c"), (20, "j", "j"), (21, "y", "y")])
line("pshg", HC, [(6, "t", "t"), (9, "l", "l")])
line("phbu", HC, [
    (0, "p", "p"), (1, "v", "v"), (2, "b", "b"), (3, "m", "m"), (4, "mʷ", "mʲ"), (5, "d", "d"),
    (6, "t", "t", "next to a stop"), (7, "t", "L"), (8, "t", "L"), (9, "l", "l"), (10, "l", "l"), (11, "n", "n"),
    (12, "r", "r"), (13, "z", "z"), (14, "k", "k"), (15, "k", "k"), (16, "kʷ", "kʷ"),
    (16, "kʷ", "k", "conditions unknown", "Ross prints PHBU *k, kw with a comma, without a condition."),
    (17, "w", "w"), (18, "ɣ", "ɣ"), (18, "R", "ɣ"), (19, "y", "y"),
    (20, "w", "u", "C_V", "Ross: PHG/PSHG '*w; u/C_V' > PHBU *u."), (21, "ɡ", "ɡ"), (23, "c", "c"), (24, "j", "j"),
    (25, "y", "y")])

lids = ["iwal1237", "hote1245", "misi1244", "yama1260"]
old = [r for r in T.rows(C, decision=DEC, source_id=S, locator="Table 24") if r["child_lect_id"] in lids]
assert len(old) == 93, len(old)
n = X.finish(T, old, Path(__file__).resolve().parents[3] / "data" / "migrations" / "decisions_2026_12_20_shg_removed.csv")

NEW = "A node since 20 December 2026 (decision ross1988-composition, reverted by the user: 'add intermediate nodes as well')."
for i in ("pshg", "phbu"):
    assert not T.rows(L, id=i), i
T.add(L, id="pshg", name="Proto-South Huon Gulf", alt_names="PSHG;Proto South Huon Gulf", type="proto-language",
      glottocode="sout2878", parent_id="phg",
      notes="Ross's (1988: 140-142, Table 24) PSHG, the ancestor of the South Huon Gulf chain: Kaiwa, Hote and the "
            "Buang chain. The table has one line 'PHG/PSHG', and a PSHG line of its own where the two differ (*z for "
            "PHG *s, *-k for *-r and *-k, *kw for *k before *u). The table has no column for *ŋ or *ñ. Glottocode of "
            "Glottolog's South Huon Gulf linkage. " + NEW)
T.add(L, id="phbu", name="Proto-Hote-Buang", alt_names="PHBU;Proto Hote/Buang", type="proto-language", parent_id="pshg",
      notes="Ross's (1988: 140-142, Table 24; 158, Table 25) PHBU, the ancestor of Hote and the Buang chain. No "
            "Glottocode: Glottolog 5.4 has Misim-Yamap (Hote) and the Buang linkage side by side under the South Huon "
            "Gulf linkage, with no clade of this membership. The Buang varieties are listed under this node, but "
            "their rows are still composed from POC: Ross's Proto Buang line (p. 142) is not entered yet. " + NEW)
T.add("notation_map", lect_id="pshg", system="canonical", source_id=S, page=PAGE,
      notes="Ross's symbols in the sheet's Oceanic spelling (mw, kw as mʷ, kʷ; g as ɡ).")
T.add("notation_map", lect_id="phbu", system="canonical", source_id=S, page=PAGE,
      notes="Ross's symbols in the sheet's Oceanic spelling (my as mʲ, kw as kʷ; g as ɡ). *L is Ross's own capital.")
for lid, node in (("iwal1237", "pshg"), ("hote1245", "phbu"), ("misi1244", "phbu"), ("yama1260", "phbu")):
    l = T.lect(lid)
    assert l["parent_id"] == "poc" and l["tree_parent"] in ("nng", ""), lid
    T.set(l, parent_id=node, tree_parent="")
    T.append_note(l, f"Since 20 December 2026 the rows are stated against {T.lect(node)['name']}, Ross's "
                     "intermediate reconstruction (decision ross1988-composition).")
for lid in ("vehe1237", "mang1404", "mapo1242", "mume1239", "kapi1250", "piuu1237"):
    l = T.lect(lid)
    assert l["parent_id"] == "poc" and l["tree_parent"] == "nng", lid
    T.set(l, tree_parent="phbu")
assert not [r for r in T.rows(C) if r["child_lect_id"] in lids and r["source_id"] != S]
d = T.one(D, id=DEC)
cnt = {x: sum(1 for r in X.bykey.values() if r["child_lect_id"] == x) for x in ("pshg", "phbu")}
T.append_note(d, f"20 December 2026, Table 24 in part: pshg (PSHG, {cnt['pshg']} rows) under phg and phbu (PHBU, "
                 f"{cnt['phbu']} rows, no Glottocode) under it; Kaiwa against PSHG, Hote, Misim and Yamap against "
                 f"PHBU ({X.stats['node']} reflexes, with the *c column). STILL OWED: Proto Buang. The twelve Buang "
                 "varieties are listed under phbu (tree_parent) and stay composed from POC (Tables 24 and 25): the "
                 "Proto Buang line of p. 142 is shifted against the PHBU line and eight of its columns were never "
                 "entered.")
for tab, s in T.write(OUT).items():
    if any(s.values()):
        print(f"{tab}: {s['modified']} modified in place, {s['deleted']} deleted, {s['appended']} appended")
print(n, X.stats, cnt)
