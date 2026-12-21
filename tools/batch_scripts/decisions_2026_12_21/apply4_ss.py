"""South Sulawesi: decisions grimes1987-tree (reverted; 'see if Mills can be kept as alternative grouping') and
adelaar1994a-tamanic (reverted; 'restate the final consonant mergers to individual SS subnodes').

    python3 tools/batch_scripts/decisions_2026_12_21/apply4_ss.py cldf /tmp/out   # then copy to cldf/

Read again on 21 December 2026: Grimes & Grimes (1987: 15-17, Figure 5; book page = PDF page - 12) and Adelaar
(1994a: 5 (Table 1, from the page image), 11-13, 33-35).

grimes1987-tree
- Groups under pss after Grimes & Grimes's Figure 5 and Glottolog 5.4: Makassar (their Makassar Subfamily,
  maka1310), Bugis (Bugis Family, bugi1245), Northern South Sulawesi (nort2894) with Mandar and Pitu Ulunna Salu and
  the two subfamilies Toraja-Sa'dan (Glottolog's Torajic, tora1260) and Masenrempulu (no Glottocode: Glottolog has
  Enrekang-Maiwa apart from Duri). Seko, their Seko Family, stays directly under PSS.
- Mills's Toraja 'in the broadest sense' as an alternative grouping needs alt_parents to accept a group: PR #87
  (code). The rows that use it are in apply5_mills_toraja.py, to be applied after that PR is merged.

adelaar1994a-tamanic
- The two mergers of final consonants in Adelaar's PSS column that Tamanic does not show are *-q > zero (Tamanic -ʔ)
  and *-j > *-t (Tamanic -s). They are moved from PSS to the seven South Sulawesi languages: PSS keeps *-q (added to
  the inventory from Adelaar) with the lowering of *i, *u before it, and *z for final *j; each language has *-q > Ø and
  *-z > -ʔ (the reflex every one of them has for PSS *-t).
- Pre-Tamanic is under PSS and its rows are restated. The changes Table 1 gives for PSS too (loss of *q elsewhere
  and of *h, *z > *j, the diphthongs) are rows of PSS from Adelaar's PSS column, no longer of Pre-Tamanic.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dlib import Work, C, L, P  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
W = Work(SRC)
T = W.T
ARCH = Path(__file__).resolve().parents[3] / "data" / "migrations" / "decisions_2026_12_21_tamanic_removed.csv"
SS = ("maka1311", "bugi1244", "mand1442", "pitu1237", "tora1261", "maiw1250", "seko1241")

# ====================================================================== Grimes & Grimes (1987)
DEC = "grimes1987-tree"
GG = "Grimes & Grimes (1987: 15-17, Figure 5)"
TAIL = " A group with no proto-language here (decision grimes1987-tree, reverted by the user)."
for i, name, gc, tp, note in (
        ("makassar", "Makassar", "maka1310", "",
         f"{GG}: the Makassar Subfamily, a language chain of Makassar, Konjo and Selayar. Glottocode of Glottolog's "
         "Makassaric."),
        ("bugis", "Bugis", "bugi1245", "",
         f"{GG}: the Bugis Family, Bugis and Campalagian. Glottocode of Glottolog's Bugis, which also has Malimpung; "
         "Glottolog joins it with Tamanic as Tamanic-Bugis (bugi1243), after Adelaar (1994a), who is 'inclined' to "
         "subgroup Tamanic with Buginese."),
        ("nss", "Northern South Sulawesi", "nort2894", "",
         f"{GG}: the Northern South Sulawesi Family: Mandar, Mamuju, Pitu Ulunna Salu, Pattae', and the Toraja-Sa'dan "
         "and Masenrempulu Subfamilies. Glottocode of Glottolog's Northern South Sulawesi. Mills (1975: 217-218) has "
         "instead a 'Toraja, in the broadest sense, including PUS-Seko and Sa'dan', with Mandar apart."),
        ("toraja-sadan", "Toraja-Sa'dan Subfamily", "tora1260", "nss",
         f"{GG}: the Toraja-Sa'dan Subfamily, a language chain of Kalumpang, Mamasa, Rongkong, Toraja-Sa'dan and "
         "Toala'. Glottocode of Glottolog's Torajic."),
        ("masenrempulu", "Masenrempulu Subfamily", "", "nss",
         f"{GG}: the Masenrempulu Subfamily: Masenrempulu (Maiwa, Enrekang, Duri) and Pattinjo. No Glottocode: "
         "Glottolog 5.4 has Enrekang-Maiwa under Northern South Sulawesi and Duri with the Torajic languages.")):
    assert not T.rows(L, id=i), i
    T.add(L, id=i, name=name, type="group", glottocode=gc, parent_id="pss", tree_parent=tp, notes=note + TAIL)
for lid, grp in (("maka1311", "makassar"), ("bugi1244", "bugis"), ("mand1442", "nss"), ("pitu1237", "nss"),
                 ("tora1261", "toraja-sadan"), ("maiw1250", "masenrempulu")):
    l = T.lect(lid)
    assert l["parent_id"] == "pss" and not l["tree_parent"], lid
    T.set(l, tree_parent=grp)
pss = T.lect("pss")
old = "The daughters are entered directly under PSS (decision grimes1987-tree)."
assert old in pss["notes"]
T.set(pss, notes=pss["notes"].replace(old, "Since 21 December 2026 the daughters are listed under the families and "
                                           "subfamilies of Grimes & Grimes (1987), which are groups; their rows stay "
                                           "against PSS (decision grimes1987-tree, reverted)."))

# ====================================================================== Adelaar (1994a)
DEC2, S, PT = "adelaar1994a-tamanic", "adelaar1994a", "pretamanic"
T1 = "Table 1 (p. 5), PSS column"
LOW = ("'Before its loss in Proto-South Sulawesi and its change into -ʔ in Tamanic, it had a lowering effect on "
       "preceding high vowels' (Adelaar 1994a: 11).")
MOVED = (" Since 21 December 2026 the loss of final *q is stated on each South Sulawesi language, not here, so that "
         "Tamanic, which has -ʔ, can descend from PSS (decision adelaar1994a-tamanic, reverted by the user).")
for cid, env in (("c6e9812366e", "_q#"), ("c30e87db172", "_q#")):
    r = T.corr(cid)
    assert r["child_lect_id"] == "pss" and r["environment"] == "_+q"
    T.set(r, environment=env)
    T.append_note(r, LOW + MOVED)
for cid in ("c44afc494e0", "ccf94d9c9c9"):
    r = T.corr(cid)
    assert r["child_lect_id"] == "pss" and r["parent_phoneme"] == "q"
    W.drop(r)
T.add(P, lect_id="pss", ipa="q", source_symbol="q", **{"class": "C"}, origin="sourced", source_id=S, page="11, 35",
      notes="PMP *q in final position, kept apart at this stage: lost in the South Sulawesi languages (Mills's PSS "
             "*e < *-iq, *o < *-uq), -ʔ in Tamanic (Adelaar 1994a: 11). Tamanic 'would be highly diagnostic for the "
             "reconstruction of Proto-South Sulawesi final consonants' (p. 35). Not Mills's *q, which is the glottal "
             "stop ʔ here. Added to Mills's inventory on Adelaar's argument, not reconstructed by either as such; its "
            "value is not known (decision adelaar1994a-tamanic).")


def pss_row(par, ch, env, pr, note, page="5, 11", status="regular"):
    return W.put("pss", par, ch, env, S, page, pr, f"{T1}: {note}", status, "", "Table 1", DEC2, derivation="")


pss_row("q", "q", "_#", "-iq > -e; -uq > -o",
        "Adelaar's PSS has no final consonant here (after Mills 1975: 208), Tamanic has -ʔ. Kept as a final "
        "consonant at this stage and lost in each South Sulawesi language (decision adelaar1994a-tamanic).")
T.set(W.find("pss", "q", "q", "_#"), derivation="composed")
pss_row("q", "∅", "#_, V_V", "q > Ø", "'PMP *q became *h in PM, and it was lost in Proto-South Sulawesi' (p. 11): "
        "*qatəy > PSS *ate, *taqun > *taun.")
pss_row("h", "∅", "elsewhere", "h, ʔ > Ø", "'In Proto-South Sulawesi and Tamanic, PMP *h and *ʔ were lost "
        "altogether' (p. 11): *DuSa > PSS *dua. Mills's tentative PSS *h, in two etyma, has another source.")
pss_row("z", "j", "elsewhere", "z > j (or d, r)", "PMP *z 'is a doubtful protophoneme' and PSS *j 'was in variation "
        "with *d' (p. 10).", page="5, 10")
for v, g, ch, pr in (("e", "w", "o", "-əw > -o"), ("e", "y", "e", "-əy > -e")):
    pss_row(v, ch, f"_+{g}", pr, "Word-final (p. 12). Mills (1975: 208) has the same for *-aw and *-ay.", page="5, 12")
    pss_row(g, ch, f"{v}+_", pr, "Word-final (p. 12). Mills (1975: 208) has the same for *-aw and *-ay.", page="5, 12")

# ---- the two mergers, on each South Sulawesi language
for lid in SS:
    t = W.find(lid, "t", "ʔ", "_#")
    assert t is not None, lid
    W.put(lid, "q", "∅", "_#", S, "5, 11", "-iq > -e; -uq > -o",
          f"{T1}: PMP *-iq, *-uq > PSS *-e, *-o, with no final consonant in any South Sulawesi language (Mills 1975: "
          "208). Stated on each language since 21 December 2026: PSS keeps *-q, which Tamanic has as -ʔ (decision "
          "adelaar1994a-tamanic).", "regular", "", "Table 1", DEC2, derivation="composed")
    W.put(lid, "z", "ʔ", "_#", S, "5, 9-10", "j > z; -t",
          f"{T1}: PMP *j > PSS *z, but *-t in final position, where Tamanic has -s (*laləj > lalas). The merger with "
          "*-t is stated on each language since 21 December 2026, with the reflex the language has for PSS *-t "
          "(Mills 1975: 212-214), so that PSS keeps final *z (decision adelaar1994a-tamanic).", "regular", "",
          "Table 1", DEC2, derivation="composed")

# ---- Pre-Tamanic under PSS
pt = T.lect(PT)
assert pt["parent_id"] == "pmp" and pt["alt_parents"] == "pss:adelaar1994a"
T.set(pt, parent_id="pss", alt_parents="")
old = "listed here as a proposed daughter of PSS."
assert old in pt["notes"]
T.set(pt, notes=pt["notes"].replace(old, "a daughter of PSS since 21 December 2026, its rows restated against PSS "
                                         "(decision adelaar1994a-tamanic, reverted by the user: 'restate the final "
                                         "consonant mergers to individual SS subnodes')."))
rows = T.rows(C, child_lect_id=PT)
assert len(rows) == 30
VIA = "Stated against PSS {} since 21 December 2026."
kept = restated = shared = 0
for r in rows:
    par, ch, env = r["parent_phoneme"], r["child_phoneme"], r["environment"]
    if par == "j":
        T.set(r, parent_phoneme="z")
        T.append_note(r, VIA.format("*z (PMP *j)"))
        restated += 1
    elif par == "z":
        T.set(r, parent_phoneme="j")
        T.append_note(r, VIA.format("*j (PMP *z)"))
        restated += 1
    elif par == "e" and ch == "a":
        T.set(r, parent_phoneme="ə")
        T.append_note(r, VIA.format("*ə"))
        restated += 1
    elif par == "R":
        T.set(r, environment="_#")
        T.append_note(r, "The examples all have final *R, which PSS keeps apart as *-R (Mills 1975: 212-213); "
                         "elsewhere PSS already has *r. " + VIA.format("*-R"))
        restated += 1
    elif (par == "q" and ch == "∅") or (par in "iu" and env == "_q#") or par == "h" or "+" in env:
        W.drop(r)       # a row of PSS now
        shared += 1
    else:
        kept += 1
assert (kept, restated, shared) == (11, 7, 12), (kept, restated, shared)
r = W.find(PT, "q", "ʔ", "_#")
T.append_note(r, "PSS *-q (kept apart at PSS for this reason).")
W.applied(DEC2, "Pre-Tamanic is under PSS (alt_parents cleared). The mergers of final consonants that Tamanic does "
                "not show, *-q > Ø and *-j > *-t, are stated on the seven South Sulawesi languages (14 composed rows); "
                "PSS keeps *-q (added to the inventory, with *i, *u lowered before it) and final *z. Of Pre-Tamanic's 30 "
                f"rows {kept} stand, {restated} are restated (*j as PSS *z, *z as *j, *e as *ə, *R as final *-R) and "
                f"{shared} are now rows of PSS from Adelaar's PSS column (9 new PSS rows; 2 of Mills's fusion rows "
                "deleted).")
W.applied(DEC, "the groups makassar (maka1310), bugis (bugi1245), nss (nort2894) with toraja-sadan (tora1260) and "
               "masenrempulu (no Glottocode) under it, after Grimes & Grimes's Figure 5; six lects listed under "
               "them, Seko straight under PSS. Mills's Toraja as an alternative grouping: possible with PR #87 (a "
               "group may be named in alt_parents); its rows are in apply5_mills_toraja.py and wait for the merge.")
W.finish(OUT, ARCH)
