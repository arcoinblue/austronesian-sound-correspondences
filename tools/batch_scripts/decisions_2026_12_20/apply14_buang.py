"""Decision ross1988-composition, last part: Proto Buang (Ross 1988, Table 24, pp. 140-143; Table 25, p. 158).

    python3 tools/batch_scripts/decisions_2026_12_20/apply14_buang.py cldf /tmp/out   # then copy /tmp/out/*.csv to cldf/

Read again on 150-260 dpi crops of pp. 140-143 and 158. What the merger lines say, as read here:

- p. 141: PHBU *r and *z (POC *s) are joined over Proto Buang *r (Ross, p. 155: POC *s is r in Mangga and Mapos
  Buang, l in Mumeng, Kapin and Piu, the reflexes of the *r column).
- p. 141: Proto Buang *k-, *-k-, *-k have no source ('...'); PHBU *k is Proto Buang *q.
- p. 142: PHBU *w is Proto Buang *ɣ; PHBU *ɣ and *y (POC *-y-) are joined over *ɣ/i and *h (Table 25: POC *R > PHBU
  *ɣ > Proto Buang *h; *ɣ/i). Proto Buang *ɣ has three columns by position: *ɣ; *-ɣ; *ɣ/C.
- p. 142: PHBU *c is Proto Buang *s (one column '*s, *s/C'); PHBU *j and *y (POC *y-) are joined over *j. *ḡ
  continues PHBU *g; *g and *gw have no source.
- p. 143 (never transcribed before; Table 24 ends there, not on p. 142): POC, PHG, PSHG *ñ; PHG *-n; ŋ > PSHG *ŋ >
  PHBU *ŋ; Proto Buang *ŋ (under *ñ; three columns *ŋ; *-ŋ; *ŋ/C, the last two headed *ŋ/C, _i), *ŋ̄-; ŋ̄/a, o_
  and *ŋw (no source). Kaiwa and Hote get their *ŋ cells, PSHG and PHBU their rows.

Ross's ḡ is entered as ɢ (as in the 24 November batch); ŋ̄ is entered as ɴ by the same reading, ŋw as ŋʷ.
The Proto Buang line prints '*n' under PHBU *m: taken as *m (the daughters have m).
Table 25's Kumaru cell for *ɣ/C was entered as 'ɣ; -ɣ-'; both tables print 'y; -ɣ-'.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "reverts_2026_11_23"))
sys.path.insert(0, str(HERE.parent / "five_sources_2026_11_24"))
from lib import Tables  # noqa: E402
from ross_nodes import Restate, A, LOST  # noqa: E402
import ross1988_t24 as R  # noqa: E402
import ross1988_t25 as R25  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
T = Tables(SRC)
C, L, D = "correspondences", "lects", "decisions"
S, DEC = "ross1988", "ross1988-composition"
X = Restate(S, DEC, "Table 24")
IPA = {"ŋw": "ŋʷ", "ŋ̄": "ɴ"}
PB = "Proto Buang"

NEWKEYS = ["k1", "k2", "k3", "ga", "g2", "gw", "s", "j", "na", "nb", "nc", "nd", "ne"]
NEW = {
    "Vehes": ["c, s", "j, s", "k", "y", "-g-", "g", "s", "j", "n, ŋ", "n, ŋ", "ŋ", "ŋ", "ŋ"],
    "Mangga Buang": ["s", "s", "s", "y, h", "-g-, -j-", "gw-, -g-", "s; j/Cvd", "j", "ñ, ŋ", "n, ŋ", "ŋ, n, m", "ŋ", "."],
    "Mapos Buang": ["s", "s", "k", "ɣ", "-ḡ-, -j-", "gw-", "s; j/Cvd", "j", "ŋ", "n, ŋ", "ŋ, n", "ŋ, ŋ̄", "ŋw"],
    "Mapos (Mambump)": ["k", "k", "k", "y", "-g-", "gw", "s", "j", "n, ŋ", "n, ŋ", "ŋ", "ŋ", "ŋw"],
    "Mumeng (Patep)": ["k, h, 0", "h", "k", "y; ɣ-", "j", "gw", "h, 0; s, h, 0/C", "z, j; d/C; -d", "ñ", "n", "0, k",
                       "ŋ", "ŋw"],
    "Mumeng (Yanta)": ["h", "h, 0", "0", "y", "j-; -j-, -c-", "gw", "0; s, 0/C", "z; d/C; -d", "ñ", "n, ŋ", "0, k", "ŋ",
                       "ñ"],
    "Mumeng (Zenag)": ["z", "z, j", "k, 0", "y", "j, z", "gw", "h, 0; s, h, 0/C", "z, j; d/C; -d", "ñ", "n, ŋ", "ŋ", "ŋ",
                       "ŋw"],
    "Mumeng (Latep)": ["0", "z", "k", "y", "j-", "gw", "0", "z, j", "ñ", "n", "ŋ", "ŋ", "ñ"],
    "Mumeng (Dambi)": ["0", "0", "k", "y", ".", "gw", "s; 0/C", "z", "ñ", "n", ".", "ŋ", "ŋw"],
    "Mumeng (Kumaru)": ["0, k", "0", "k", "y; ɣ-", "-j-", "gw", "s; 0/C", "z", "ñ", "ñ, n, ŋ", "ñ", "ŋ", "ŋw, ŋ"],
    "Kapin": ["z", "z, j", "k", "y; v-", "j-; -z-", "gw", "s; z/Cvd", "z", "ñ", "ñ, ŋ", "ŋ", "ŋ", "ñ"],
    "Piu": ["0", "0", "0", "s, 0", "-j-", "gw", "h, 0; 0/C", "z; -d", "n, ŋ", "ŋ", "ŋ, 0", "ŋ", "n"],
}
# as printed, where the cell above is respelled for the parser
PRINTED = {("Mumeng (Patep)", "s"): "h, 0; s, h, 0/Ci", ("Mumeng (Patep)", "j"): "z, j; d/C,_#",
           ("Mumeng (Yanta)", "j"): "z; d/C,_#", ("Mumeng (Zenag)", "j"): "z, j; d/C,_#"}
T25 = {name: dict(h=r[0], gc=r[1], gb=r[2]) for name, r in R25.ROWS.items()}
assert T25["Mumeng (Kumaru)"]["gc"] == "ɣ; -ɣ-"
T25["Mumeng (Kumaru)"]["gc"] = "y; -ɣ-"

chain = {}
for col in R.BUANG_COLS:
    chain.setdefault(col["src"], []).append(f"{col['label']} > {col['proto']}")
chain = {k: "; ".join(v) for k, v in chain.items()}
G = "PHBU *ɣ, *y"
chain.update({
    "k1": f"(no source) > {PB} *k-", "k2": f"(no source) > {PB} *-k-", "k3": f"(no source) > {PB} *-k",
    "ga": f"POC *-w- > PHG/PSHG *-w- > PHBU *w > {PB} *ɣ (*ɣ;)", "gb": f"{G} > {PB} *ɣ/i (*-ɣ;)",
    "gc": f"{G} > {PB} *ɣ/i (*ɣ/C)", "h": f"{G} > {PB} *h", "g2": f"(no source) > {PB} *g",
    "gw": f"(no source) > {PB} *gw", "s": f"(no POC source) PHG/PSHG *c > PHBU *c > {PB} *s, *s/C",
    "j": f"POC *j, *y- > PHG/PSHG *j, *y- > PHBU *j, *y > {PB} *j", "na": f"POC *ñ > PHG *ñ > PSHG *ñ > {PB} *ŋ (*ŋ;)",
    "nb": f"POC *-n; ŋ > PHG *-n; ŋ > PSHG *ŋ > PHBU *ŋ > {PB} *ŋ/C, _i (*-ŋ;)",
    "nc": f"POC *-n; ŋ > PHG *-n; ŋ > PSHG *ŋ > PHBU *ŋ > {PB} *ŋ/C, _i (*ŋ/C)",
    "nd": f"POC *-n; ŋ > PHG *-n; ŋ > PSHG *ŋ > PHBU *ŋ > {PB} *ŋ̄-; ŋ̄/a, o_", "ne": f"(no source) > {PB} *ŋw"})
BC = "before a consonant"
SPEC = {   # key: (spec against Proto Buang, extras, page)
    "p": (A("p"), (), "140"), "v": (A("v"), (), "140"), "b": (A("b"), (), "140"), "m": (A("m"), (), "140"),
    "mw": (A("mʲ"), (), "140"), "d": (A("d"), (), "140"), "t": (A("t"), (), "140"),
    "Lverb": (A("L", only="i"), ["in verbs"], "140"), "lV": (A("l", only="i"), ["before a vowel"], "140"),
    "0C": (A(LOST, only="i"), (), "140"), "l": (A("l"), (), "140"), "ly": (A("y"), (), "141"),
    "llab": (A("l"), ["#_(V)C[labial]"], "141"), "ln": (A("n", only="f"), (), "141"), "n": (A("n"), (), "141"),
    "r": (A("r"), (), "141"), "q_": (A("q", only="f"), (), "141"), "kq": (A("q"), (), "141"),
    "k1": (A("k", only="i"), (), "141"), "k2": (A("k", only="m"), (), "141"), "k3": (A("k", only="f"), (), "141"),
    "kw": (A("kʷ"), (), "141"), "ga": (A("ɣ"), (), "142"), "gb": (A("ɣ", only="f"), (), "142; 158"),
    "gc": (A("ɣ"), [BC], "142; 158"), "h": (A("h"), (), "142; 158"), "w": (A("w"), (), "142"),
    "g": (A("ɢ"), (), "142"), "g2": (A("ɡ"), (), "142"), "gw": (A("ɡʷ"), (), "142"), "s": (A("s"), (), "142"),
    "j": (A("j"), (), "142"), "na": (A("ŋ"), (), "143"), "nb": (A("ŋ", only="f"), (), "143"),
    "nc": (A("ŋ"), [BC], "143"), "nd": (A("ɴ"), (), "143"), "ne": (A("ŋʷ"), (), "143")}
assert set(SPEC) == set(chain), set(SPEC) ^ set(chain)
DUMMY = dict(pars=["?"], plect="phbu", derivation="", where="")
for name, old in R.BUANG.items():
    cellsof = dict(old, **dict(zip(NEWKEYS, NEW[name])), **T25[name])
    assert set(cellsof) == set(SPEC), (name, set(cellsof) ^ set(SPEC))
    for key, (spec, ex, page) in SPEC.items():
        cell = cellsof[key]
        printed = f"{chain[key]} > {name} {PRINTED.get((name, key), cell)}"
        X.cell(R.LECTS[name], name, cell, printed, page, spec, DUMMY, PB, extras=ex, ipa=IPA)
assert X.stats["kept"] == 0

# ---------------------------------------------------------------- p. 143 for Kaiwa, Hote, PSHG and PHBU
N143 = "POC *-n; ŋ > PHG *-n; ŋ > PSHG *ŋ"
X.cell("iwal1237", "Kaiwa", "ŋ; n/i_#", f"{N143} > Kaiwa ŋ; n/i_#", "143", A("ŋ"), DUMMY, "PSHG")
X.cell("hote1245", "Hote", "ŋ", f"{N143} > PHBU *ŋ > Hote ŋ", "143", A("ŋ"), DUMMY, "PHBU")
X.put("pshg", "ñ", "ñ", "elsewhere", "143", "POC *ñ > PHG *ñ > PSHG *ñ")
X.put("pshg", "ŋ", "ŋ", "elsewhere", "143", N143)
X.put("pshg", "n", "ŋ", "_# (POC-final)", "143", N143)
X.put("phbu", "ŋ", "ŋ", "elsewhere", "143", f"{N143} > PHBU *ŋ")

# ---------------------------------------------------------------- PHBU > Proto Buang
JOIN = "Ross's line joins PHBU *ɣ and *y (POC *-y-) over Proto Buang *ɣ/i and *h; Table 25 (p. 158) has POC *R > PHBU *ɣ > Proto Buang *h; *ɣ/i."
JJ = "Ross's line joins PHBU *j and *y (POC *y-) over Proto Buang *j."
NG = "Proto Buang *ŋ has three columns by position (*ŋ; *-ŋ; *ŋ/C); the last two are headed *ŋ/C, _i."
for par, child, env, page, printed, note in [
        ("p", "p", "elsewhere", "140", chain["p"], ""),
        ("v", "p", "next to a consonant", "140", chain["p"], ""),
        ("v", "v", "elsewhere", "140", chain["v"], ""), ("b", "b", "elsewhere", "140", chain["b"], ""),
        ("m", "m", "elsewhere", "140", chain["m"], "The Proto Buang line prints *n here; the daughters have m."),
        ("mʲ", "mʲ", "elsewhere", "140", chain["mw"], ""), ("d", "d", "elsewhere", "140", chain["d"], ""),
        ("t", "t", "elsewhere", "140", chain["t"], ""), ("L", "L", "#_ (in verbs)", "140", chain["Lverb"], ""),
        ("L", "l", "#_V", "140", chain["lV"], ""), ("L", "∅", "#_C", "140", chain["0C"], ""),
        ("L", "l", "elsewhere", "140", chain["l"], ""), ("l", "l", "V_V", "140", chain["l"], ""),
        ("l", "y", "#_", "141", chain["ly"], ""), ("l", "y", "next to a consonant", "141", chain["ly"], ""),
        ("l", "l", "#_(V)C[labial]", "141", chain["llab"], ""), ("l", "n", "_#", "141", chain["ln"], ""),
        ("n", "n", "elsewhere", "141", chain["n"], ""), ("r", "r", "elsewhere", "141", chain["r"], ""),
        ("z", "r", "elsewhere", "141", "POC *s > PHG *s > PSHG *z > PHBU *z > Proto Buang *r",
         "Ross's line joins PHBU *r and *z over Proto Buang *r; p. 155: POC *s is r in Mangga and Mapos Buang, l in "
         "Mumeng, Kapin and Piu."),
        ("k", "q", "elsewhere", "141", chain["kq"] + "; " + chain["q_"], ""),
        ("kʷ", "kʷ", "elsewhere", "141", chain["kw"], ""), ("w", "ɣ", "elsewhere", "142", chain["ga"], ""),
        ("ɣ", "h", "elsewhere", "142; 158", chain["h"], JOIN), ("ɣ", "ɣ", "next to i", "142; 158", chain["gb"], JOIN),
        ("y", "h", "V_V", "142", chain["h"], JOIN), ("y", "ɣ", "V_V, next to i", "142", chain["gb"], JOIN),
        ("u", "w", "elsewhere", "142", chain["w"], ""), ("ɡ", "ɢ", "elsewhere", "142", chain["g"], ""),
        ("c", "s", "elsewhere", "142", chain["s"], ""), ("j", "j", "elsewhere", "142", chain["j"], JJ),
        ("y", "j", "#_", "142", chain["j"], JJ),
        ("ŋ", "ŋ", "before a consonant; before i", "143", chain["nb"], NG),
        ("ŋ", "ɴ", "#_", "143", chain["nd"], ""), ("ŋ", "ɴ", "after a, o", "143", chain["nd"], "")]:
    X.put("pbuang", par, child, env, page, printed, note)
X.put("pbuang", "ñ", "ŋ", "elsewhere", "143", chain["na"],
      "Stated against PSHG (parent_lect_id): Ross prints no PHBU value for *ñ. " + NG, plect="pshg")

# ---------------------------------------------------------------- replace the rows
lids = [R.LECTS[n] for n in R.BUANG]
old = [r for r in T.rows(C, decision=DEC, source_id=S)
       if r["child_lect_id"] in lids and r["locator"] in ("Table 24", "Table 25")]
assert len(old) == 490, len(old)
n = X.finish(T, old, Path(__file__).resolve().parents[3] / "data" / "migrations" / "decisions_2026_12_20_buang_removed.csv")

assert not T.rows(L, id="pbuang")
T.add(L, id="pbuang", name="Proto-Buang", alt_names="Proto Buang", type="proto-language", glottocode="buan1245",
      parent_id="phbu",
      notes="Ross's (1988: 140-143, Table 24; 158, Table 25) Proto Buang, the ancestor of the Buang chain: Vehes, "
            "Mangga Buang, Mapos Buang with Mambump, Mumeng (Patep, Yanta, Zenag, Latep, Dambi, Kumaru), Kapin and "
            "Piu. Ross prints no source for *k, *g, *gw and *ŋw. His ḡ and ŋ̄ are entered as ɢ and ɴ. How the merger "
            "lines of pp. 141-143 are read is in the notes of the rows (PHBU *r and *z > *r; *w > *ɣ; *ɣ and medial "
            "*y > *h, *ɣ next to *i; *j and initial *y > *j; *c > *s). No vowels are tabulated. Glottocode of "
            "Glottolog's Buang linkage. A node since 21 December 2026 (decision ross1988-composition, reverted by the "
            "user: 'add intermediate nodes as well').")
T.add("notation_map", lect_id="pbuang", system="canonical", source_id=S, page="140-143",
      notes="Ross's symbols in the sheet's Oceanic spelling (my, kw, gw, ŋw as mʲ, kʷ, ɡʷ, ŋʷ; g as ɡ; ḡ, ŋ̄ as ɢ, ɴ). "
            "*L is Ross's own capital.")
for ipa, sym, place, manner, voicing in (("k", "k", "velar", "plosive", "voiceless"),
                                         ("ɡ", "g", "velar", "plosive", "voiced"),
                                         ("ɡʷ", "gw", "velar", "plosive", "voiced"),
                                         ("ŋʷ", "ŋw", "velar", "nasal", "voiced")):
    T.add("phonemes", lect_id="pbuang", ipa=ipa, source_symbol=sym, **{"class": "C"}, place=place, manner=manner,
          voicing=voicing, origin="manual-add", source_id=S, page="141-143",
          reason=f"Ross's Proto Buang *{sym} (Table 24), for which he prints no source; the daughters' rows need it.")
for lid in lids + ["mume1239"]:
    l = T.lect(lid)
    assert l["parent_id"] == "poc" and l["tree_parent"] in ("phbu", ""), lid
    T.set(l, parent_id="pbuang", tree_parent="")
    if lid in lids:
        T.append_note(l, "Since 21 December 2026 the rows are stated against Proto-Buang, Ross's intermediate "
                         "reconstruction (decision ross1988-composition).")
assert not [r for r in T.rows(C) if r["child_lect_id"] in lids and r["source_id"] != S]
p = T.lect("pshg")
assert "The table has no column for *ŋ or *ñ. " in p["notes"]
T.set(p, notes=p["notes"].replace("140-142, Table 24", "140-143, Table 24").replace(
    "The table has no column for *ŋ or *ñ. ", "PHG final *-n and *ŋ are PSHG *ŋ (p. 143). "))
p = T.lect("phbu")
s = ("The Buang varieties are listed under this node, but their rows are still composed from POC: Ross's Proto Buang "
     "line (p. 142) is not entered yet. ")
assert s in p["notes"]
T.set(p, notes=p["notes"].replace(s, "").replace("140-142, Table 24", "140-143, Table 24"))
d = T.one(D, id=DEC)
cnt = sum(1 for r in X.bykey.values() if r["child_lect_id"] == "pbuang")
msg = (f"pbuang (Proto-Buang, buan1245, {cnt} rows) is a node under phbu and the twelve Buang varieties are restated "
       f"against it ({X.stats['node']} reflexes; {X.stats['skipped']} zeros of *Ø-/C dropped), with the thirteen "
       "columns never entered before: *k-, *-k-, *-k, *ɣ, *g, *gw, *s, *j on pp. 141-142 and the five columns of "
       "p. 143, where Table 24 ends (*ŋ in three positions, *ŋ̄, *ŋw). Kaiwa, Hote, PSHG and PHBU get their *ŋ and "
       "*ñ rows from p. 143. Readings of the merger lines are in the row notes; ŋ̄ is entered as ɴ, like ḡ as ɢ. "
       "Table 25's Kumaru cell 'ɣ; -ɣ-' is corrected to 'y; -ɣ-'.")
T.append_note(d, "21 December 2026, Proto Buang done: " + msg)
T.set(d, applied="2026-12-21: every reconstruction of Tables 21-27 is a node (psch; phg, pnhg, pmk, pshg, phbu, pbuang; "
                 "pngv, png; pvz, pswnb, pap, pmgn, pbel) and every variety is restated against the line above it; "
                 "the steps are in the notes.")
for tab, st in T.write(OUT).items():
    if any(st.values()):
        print(f"{tab}: {st['modified']} modified in place, {st['deleted']} deleted, {st['appended']} appended")
print(n, X.stats, cnt)
