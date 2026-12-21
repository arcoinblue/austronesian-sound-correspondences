"""Decision barlowross2025-tree (reverted): Proto-Tomoip-New Ireland is a node.

    python3 tools/batch_scripts/decisions_2026_12_21/apply2_tomoip.py cldf /tmp/out   # then copy to cldf/

Barlow & Ross (2025: 352-358), read again in the PDF's text layer on 21 December 2026 (journal page = PDF page + 320).
- ptmni, Proto-Tomoip-New Ireland ('putative', p. 352), under POc and listed under the Meso-Melanesian linkage, with
  the splits of (70): POC *p > *p and lenis *v; POC *k and *q merged and split into *k and lenis *ɣ.
- Proto-New Ireland (Ross 1994) has no POC > PNI rows; its predecessor is now ptmni, with *ɣ > Ø (p. 357), *v as
  Ross's *f, and the continued lenition of *p and *k in the words of Tables 4-5 as lexical rows.
- Tomoip's parent is ptmni. Barlow & Ross's rows of *p, *k, *q are restated against PTMNI *p, *v, *k, *ɣ (the three
  rows of *q merge into those of *k). Ross's (1988) rows, composed from POC by grade, stay against POC
  (parent_lect_id): his grades do not line up with PTMNI *k and *ɣ.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dlib import Work, C, L, NM, AL  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
W = Work(SRC)
T = W.T
S, DEC, PT, TM = "barlowross2025", "barlowross2025-tree", "ptmni", "tomo1244"
ARCH = Path(__file__).resolve().parents[3] / "data" / "migrations" / "decisions_2026_12_21_tomoip_removed.csv"
assert not T.rows(L, id=PT)

T.add(L, id=PT, name="Proto-Tomoip-New Ireland", alt_names="PTMNI", type="proto-language", parent_id="poc",
      tree_parent="mm", inherit="assumed-unchanged",
      inherit_note="Barlow & Ross (2025: 355-358) state two innovations of PTMNI, the splits of *p and of merged *k "
                   "and *q; the other POc phonemes are taken as kept.",
      notes="Barlow & Ross (2025: 352): 'putative Proto-Tomoip-New Ireland (PTMNI), which alludes to a hypothesis "
            "that TM and PNI are coordinate branches of a single proto-language', spoken in eastern New Britain "
            "(scenario 73b, p. 358); Ross (1988: 262) had the Tomoip migrate back from New Ireland. Its evidence is "
            "the lenition of POC *p and of merged *k and *q in the same words in Tomoip and Proto-New Ireland: 14 of "
            "20 sets for *p (Table 4), 22 of 30 for *k and *q (Table 5). No Glottocode: Glottolog 5.4 has Tomoip "
            "directly under its New Ireland-Northwest Solomonic linkage (newi1242), which also has the Northwest "
            "Solomonic languages. A node since 21 December 2026 (decision barlowross2025-tree, reverted by the user).")
T.add(NM, lect_id=PT, system="canonical", source_id=S, page="355-357",
      notes="Barlow & Ross's symbols: *v is the lenis reflex of *p, phonetically [β]; *ɣ the lenis reflex of *k.")
T.add(AL, lect_id=PT, phoneme="v", allophone="β", source_id=S, page="355",
      notes="(70a): 'POC *p has split into unlenited p and lenis v [β]'.")
SP = ("'These seemingly unconditioned splits are found in many OC languages but were apparently phonemicized only "
      "after the break-up of POC' (p. 355). ")
A = ("(70a): 'In both TM and NI languages, POC *p has split into unlenited p and lenis v [β]' (p. 355). Table 4 "
     "(p. 356): 6 sets p:p, 8 v:v, 6 p:v, none v:p.")
B = ("(70b): 'POC *k and *q first merged as intermediate *k, which has subsequently split into putative PTMNI "
     "unlenited *k and putative PTMNI lenis *ɣ, reflected as TM lenis h and as Ø in NI languages' (p. 355). Table 5 "
     "(p. 357): 16 sets k:k, 6 h:Ø, 7 k:Ø, 1 h:k. 'This merger-split sequence has occurred in no other Oceanic "
     "language that we are aware of' (p. 357).")
for par, ch, env, pr, note, page in (
        ("p", "p", "fortis (unlenited)", "*p > *p, *v", SP + A, "355-356"), ("p", "v", "lenis", "*p > *p, *v", A, "355-356"),
        ("k", "k", "fortis (unlenited)", "*k, *q > *k > *k, *ɣ", SP + B, "355-358"),
        ("k", "ɣ", "lenis", "*k, *q > *k > *k, *ɣ", B, "355-358"),
        ("q", "k", "fortis (unlenited)", "*k, *q > *k > *k, *ɣ", B, "355-358"),
        ("q", "ɣ", "lenis", "*k, *q > *k > *k, *ɣ", B, "355-358")):
    W.put(PT, par, ch, env, S, page, pr, note, "regular", "", "(70); Tables 4-5", DEC)

# ---- Proto-New Ireland
pni = T.lect("pni")
assert pni["parent_id"] == "poc" and pni["tree_parent"] == "mm" and not T.rows(C, child_lect_id="pni")
T.set(pni, parent_id=PT, tree_parent="")
T.append_note(pni, "Since 21 December 2026 its predecessor is Barlow & Ross's (2025) Proto-Tomoip-New Ireland "
                   "(decision barlowross2025-tree). They write the lenis reflex of POC *p as PNI *v; Ross's system "
                   "has *f.")
W.put("pni", "v", "f", "elsewhere", S, "355-356", "PNI *v",
      "Barlow & Ross write PNI *v for the lenis reflex of POC *p (Table 4: *vatu 'stone', *vulan 'moon'), 'further "
      "reflected in the NI languages as either v or Ø' (p. 355); Ross's (1994: 556) system, the inventory here, has "
      "*f for this labial fricative. A difference of spelling, not a change.", "regular", "v", "Table 4", DEC)
W.put("pni", "p", "f", "conditions unknown", S, "356", "p:v",
      "Table 4: six sets where Tomoip has p and PNI the lenis *v (Barlow & Ross's spelling): 'ray' *vari, 'pandanus "
      "sp.' *vadan, 'stone' *vatu, 'moon' *vulan, 'bridge' *valau, 'yam' *uvi. They 'must be attributable to a "
      "continued lenition in PNI after the split of PTMNI' (p. 356).", "sporadic", "v", "Table 4", DEC,
      conditioning="lexical", scope="*paRi, *padran, *patu, *pulan, PMM *palapu, *qupi")
W.put("pni", "ɣ", "∅", "elsewhere", S, "357", "h:Ø",
      "'PTMNI *ɣ is reflected as TM h but as PNI Ø' (p. 357): *kayu > PNI *ai, *qaco > *aso, *qumun > *umun (Table "
      "5, six sets). Scenario (73): '*ɣ was lost in NI languages' (p. 358).", "regular", "", "Table 5", DEC)
W.put("pni", "k", "∅", "conditions unknown", S, "357-358", "k:Ø",
      "Table 5: seven sets where Tomoip has k and PNI zero: 'fence' *ari, 'louse' *utu, 'house post' *turu, '2SG' "
      "*ioe, 'chin, cheek' *ase-, 'fur, body hair' *ulu, 'shadow' (Kuanua nono). 'The best explanation ... is that "
      "the lenition continued to occur in the NI languages after the split from TM' (p. 358).", "sporadic", "",
      "Table 5", DEC, conditioning="lexical",
      scope="*kaRi, *kutu, *tukuRu, *i-ko[e], *qase-, *qulu-, *qanunu")

# ---- Tomoip
tm = T.lect(TM)
assert tm["parent_id"] == "poc" and tm["tree_parent"] == "mm"
T.set(tm, parent_id=PT, tree_parent="")
old = ("Neither node is entered (decision barlowross2025-tree), so the parent is POc.")
assert old in tm["notes"]
T.set(tm, notes=tm["notes"].replace(old, "Since 21 December 2026 Proto-Tomoip-New Ireland is a node and Tomoip's "
                                         "parent (decision barlowross2025-tree, reverted): Barlow & Ross's rows of "
                                         "*p, *k and *q are stated against PTMNI *p, *v, *k, *ɣ; Ross's (1988) rows "
                                         "stay against POC."))
VIA = " Stated against PTMNI {} since 21 December 2026 (Barlow & Ross 2025: 355-357)."


def restate(cid, par, env):
    r = T.corr(cid)
    assert r["child_lect_id"] == TM, cid
    T.set(r, parent_phoneme=par, environment=env)
    T.append_note(r, VIA.format("*" + par).strip())
    return r


restate("tomo-br25-1", "p", "elsewhere")
restate("tomo-br25-2", "p", "#_, before n")
restate("tomo-br25-3", "v", "elsewhere")
restate("tomo-br25-4", "v", "_o, _u")
k1 = restate("tomo-br25-37", "k", "elsewhere")
k2 = restate("tomo-br25-38", "ɣ", "#_, V_V")
k3 = restate("tomo-br25-39", "ɣ", "_#")
for cid, tgt in (("tomo-br25-43", k1), ("tomo-br25-44", k2), ("tomo-br25-45", k3)):
    r = T.corr(cid)
    assert r["parent_phoneme"] == "q"
    tgt["as_printed"] += "; *q > (merged with *k)"
    W.drop(r)
r = T.corr("tomo-br25-50")
assert r["parent_phoneme"] == "q" and r["environment"] == "_#"
T.append_note(T.corr("tomo-br25-49"), "POC *q is PTMNI *k.")
W.drop(r)
W.put(TM, "k", "h", "conditions unknown", S, "357-358", "h:k",
      "Table 5: hotel 'egg' (POC *qatoluR, PNI *katoluR), the one set with Tomoip h against PNI *k; the word 'is "
      "irregular in that it unexpectedly retains its penultimate syllable' (p. 358). Lenition of *k continued "
      "'perhaps also in TM' (p. 358).", "sporadic", "", "Table 5", DEC, conditioning="lexical", scope="*qatoluR")
n = 0
for r in T.rows(C, child_lect_id=TM, source_id="ross1988"):
    assert not r["parent_lect_id"]
    T.set(r, parent_lect_id="poc")
    T.append_note(r, "Stated against POC (parent_lect_id): the lect's parent is Proto-Tomoip-New Ireland since 21 "
                     "December 2026, and Ross's grades do not line up with PTMNI *k and *ɣ.")
    n += 1
assert n == 42
W.applied(DEC, "ptmni Proto-Tomoip-New Ireland (no Glottocode) is a node under POc, listed under the Meso-Melanesian "
               "linkage, with the six split rows of (70) and Tables 4-5; Proto-New Ireland and Tomoip are under it. "
               "PNI has four rows against it (*v as Ross's *f, *ɣ > Ø, and the continued lenition of *p and *k as "
               "lexical rows); Tomoip's rows of *p, *k, *q from Barlow & Ross are restated (4 rows of *q merged), "
               "its 42 rows from Ross (1988) stay against POC.")
W.finish(OUT, ARCH)
