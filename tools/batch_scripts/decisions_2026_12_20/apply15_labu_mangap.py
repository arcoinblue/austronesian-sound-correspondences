"""Decisions holzknecht1994-labu (reverted: 'accept Holzknecht's grouping and restate the changes') and
bugenhagen1994-mangap (confirmed, comment: 'restate the changes according to Ross' subgrouping, if possible').

    python3 tools/batch_scripts/decisions_2026_12_20/apply15_labu_mangap.py cldf /tmp/out   # then copy to cldf/

Holzknecht (1994: 352-353, 362-366), read again in the PDF (book page = PDF page - 11):
- Her three subgroups of the Markham family go under pmk: groups Upper Markham (uppe1423) and Watut (watu1246), and
  plmk Proto-Lower Markham (lowe1411), a proto-language because she reconstructs PLMK forms and states four changes
  PMK > PLMK (§5.1). The Markham lects keep parent_id pmk (their rows are Ross's, against his PMK) and take the
  subgroup as tree_parent.
- The PLMK rows are stated against pmk. Her PMK *g (POC lenis *k, *q > PHG *ɣ > PMK *g, §4.1.3) is Ross's PMK *ɣ.
  PMK has no vowels from Ross; her five (*i, *e, *a, *o, *u, p. 365) are added to pmk so that *u > *i can be stated.
- Labu's thirteen rows, composed from POC so far, are restated against PMK: *r > l, *f > h, the four Lower Markham
  changes as they show in Labu (through PLMK), the irregular vowel splits, and the Bukawa loans with t against
  Bukawa, the donor.

Bugenhagen (1994): Mangap's parent is Proto-Vitiaz since apply11. His consonant rows are restated against PVZ where
PVZ has one phoneme for the POC one (POC *R is PVZ *r, *ñ is *n). Not possible, and left against POC: *d and *dr
(PVZ has one *d; Bugenhagen keeps them apart: *dr > ⁿd, *d > r), *c (PVZ *s; *c > z but *s > s between vowels) and
the vowels (the PVZ line has none).
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "reverts_2026_11_23"))
sys.path.insert(0, str(HERE.parent / "five_sources_2026_11_24"))
from lib import Tables  # noqa: E402
from ross_nodes import Restate  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
T = Tables(SRC)
C, L, D = "correspondences", "lects", "decisions"
ARCH = Path(__file__).resolve().parents[3] / "data" / "migrations" / "decisions_2026_12_20_labu_removed.csv"

# ================================================================ Holzknecht (1994)
S, DEC = "holzknecht1994", "holzknecht1994-labu"
X = Restate(S, DEC, "")
G = ("Holzknecht writes PMK *g for the reflex of PHG *ɣ (POC lenis *k and *q, §4.1.3); it is Ross's PMK *ɣ.")
KEEP = ("Holzknecht's own PLMK *kunub 'wooden headrest' and *ganif 'centipede' (§5.1.1) keep the initial consonant.")
X.put("plmk", "l", "n", "V_V", "362-363", "PMK *-l- merges with PMK *-n- as PLMK *-n-",
      "§5.1.1: 'incomplete in the other sub-groups, but ... complete in the Lower-Markham sub-group': PMK *kulub > PLMK "
      "*kunub 'wooden headrest', PMK *galif > PLMK *ganif 'centipede'.")
X.put("plmk", "k", "∅", "#_", "363", "PMK *k- and *g- are lost by the Lower-Markham languages",
      "§5.1.2: PMK *kijom 'dog' > PLMK *ijom, PMK *kitomb 'earth' > PLMK *itamb. " + KEEP)
X.put("plmk", "ɣ", "∅", "#_", "363", "PMK *k- and *g- are lost by the Lower-Markham languages",
      "§5.1.2; no example of *g- is given. " + G + " " + KEEP)
X.put("plmk", "ɣ", "∅", "V_V", "363", "PMK *-g- is lost in Proto-Lower-Markham",
      "§5.1.3: POC *paqal 'thigh' > PMK *faga- > PLMK *fa(a)- 'foot, leg'. " + G)
X.put("plmk", "u", "i", "elsewhere", "363", "PMK *u > PLMK *i",
      "§5.1.4: PMK *lijun 'seed, fruit' > PLMK *nijin, PMK *jufif 'march fly' > PLMK *jifif.")

LB = "labu1248"
X.put(LB, "r", "l", "elsewhere", "353-354", "PHG *t, *R, *r > PMK *r",
      "§4.1.1: PHG *t, *R (non-final) and *r merge as PMK *r, 'which in Labu is realised as /l/ only': POC *tagi(s) > "
      "PHG *tayis > PMK *rag > LAB lang 'cry', *kaRati > PMK *-garar > LAB -kalu 'bite'. Bukawa keeps t. As in Ross "
      "(1988).")
X.put(LB, "f", "h", "elsewhere", "357", "POC *p(lenis) > PHG *v > PMK *f",
      "§4.1.4: PMK *f, Labu h: *paqal > PMK *faga- > LAB ha- 'foot, leg'. As in Ross (1988).")
X.put(LB, "l", "n", "V_V", "362-363", "PMK *-l- merges with PMK *-n- as PLMK *-n-",
      "Through PLMK *-n- (§5.1.1): PMK *kulub > PLMK *kunub > LAB ini 'wooden headrest', PMK *galif > PLMK *ganif > LAB "
      "ani 'centipede'. Ross (1988) has PMK *l > Labu n only before i, u.", derivation="composed")
X.put(LB, "k", "∅", "#_", "363", "PMK *k- and *g- are lost by the Lower-Markham languages",
      "Through PLMK (§5.1.2): PMK *kijom > PLMK *ijom > LAB iya 'dog', PMK *kitomb > PLMK *itamb > LAB uta 'earth'.",
      derivation="composed")
X.put(LB, "ɣ", "∅", "elsewhere", "356, 363", "PMK *k- and *g- are lost; PMK *-g- is lost",
      "Through PLMK (§§5.1.2-5.1.3): *kani > PMK *-gan > LAB -a 'eat', *kuron > PMK *gur > LAB u 'clay pot', *paqal > "
      "PMK *faga- > PLMK *fa(a)- > LAB ha- 'foot, leg'. " + G, derivation="composed")
X.put(LB, "u", "i", "elsewhere", "363, 365", "PMK *u > PLMK *i",
      "Through PLMK (§5.1.4): PMK *lijun > LAB nindyi 'seed, fruit', *jufif > LAB sihi 'march fly', *-ruk > -li "
      "'downwards'.", derivation="composed")
VN = ("§6.1.1: the five PMK vowels 'split in Labu into i, ê, e, a, o, ô and u in imitation of Bukawa's vowel system', "
      "but 'the splits were irregular': {}. Labu ê, ô are written as in Bukawa (close-mid e, o; e and o are the "
      "open-mid vowels).")
for v, ch, ex, st in (("i", "i", "PMK *jinji > si 'Cordyline', *rasi- > lasi(nala) 'yr. sister (fs)'", "regular"),
                      ("i", "e", "PMK *fina- > hêna 'female', *rini- > nênê 'skin, body'", "sporadic"),
                      ("u", "u", "PMK *gur > u 'clay pot', *-fuŋg > -hu 'blow'", "sporadic"),
                      ("u", "o", "PMK *mundu- > môtô 'brother-in-law', *-muŋg > -mô 'go ahead'", "sporadic")):
    r = X.put(LB, v, ch, "conditions unknown", "365", "", VN.format(ex), sf=ch.replace("e", "ê").replace("o", "ô"))
    r["status"] = st
r = X.put(LB, "t", "t", "in loans from Bukawa", "366", "",
          "§6.1.3: 'Labu has borrowed items from Bukawa which retain POC *t > PHG *t': *taqi > LAB ta 'faeces', *qate > "
          "BUK ŋatê, LAB anatê 'liver', *katimun > BUK gatim, LAB êti 'cucumber'; *topu > BUK tê, LAB di 'sugarcane'. "
          "'Comparatively rare'; PMK *r (POC *t) is regularly l. Stated against Bukawa, the donor (parent_lect_id).",
          plect="buga1250")
r["status"] = "loan-stratum"
old = T.rows(C, source_id=S)
assert len(old) == 13 and {r["child_lect_id"] for r in old} == {LB}
n = X.finish(T, old, ARCH)

for i in ("plmk", "upper-markham", "watut"):
    assert not T.rows(L, id=i), i
H = "Holzknecht (1994: 352-353, after Holzknecht 1989)"
T.add(L, id="upper-markham", name="Upper Markham", type="group", glottocode="uppe1423", parent_id="pmk",
      notes=f"{H}: the Upper Markham sub-group of the Markham family: Mari, Adzera, Wampur, Sukurum and Sarasira. A "
            "group with no proto-language here: its languages keep Ross's (1988) rows against Proto-Markham (decision "
            "holzknecht1994-labu, reverted by the user: 'accept Holzknecht's grouping').")
T.add(L, id="watut", name="Watut", type="group", glottocode="watu1246", parent_id="pmk",
      notes=f"{H}: the Watut sub-group of the Markham family: South Watut (Dangal and Maralango), Middle Watut "
            "(Silisili) and North Watut. Ross's Bubwaf, not identified, is listed here: Table 23 of Ross (1988) has it "
            "between Silisili and Musom, and it is perhaps a North Watut variety. A group with no proto-language here "
            "(decision holzknecht1994-labu).")
T.add(L, id="plmk", name="Proto-Lower Markham", alt_names="PLMK;Proto-Lower-Markham", type="proto-language",
      glottocode="lowe1411", parent_id="pmk", inherit="assumed-unchanged",
      inherit_note="Holzknecht (1994: 362-363) states four phonological innovations of Proto-Lower-Markham; the other "
                   "Proto-Markham phonemes are taken as kept.",
      notes=f"{H}: the Lower-Markham sub-group of the Markham family: Wampar, Musom, Duwet, Nafi (Sirak), Aribwaungg "
            "(Yalu), Aribwatsa (extinct; not entered) and Labu. Its innovations from Proto-Markham (§5.1, pp. 362-363): "
            "*-l- merges with *-n-, *k- and *g- are lost, *-g- is lost, *u > *i. Its languages keep Ross's (1988) rows "
            "against Proto-Markham (parent_id) and are listed here (tree_parent). Glottocode of Glottolog's Lower "
            "Markham. A node since 21 December 2026 (decision holzknecht1994-labu, reverted by the user: 'accept "
            "Holzknecht's grouping and restate the changes').")
T.add("notation_map", lect_id="plmk", system="canonical", source_id=S, page="362-363",
      notes="Holzknecht's symbols, with g as ɡ; her PMK and PLMK *g from PHG *ɣ is Ross's *ɣ.")
for ipa, place, manner, rnd in (("i", "front", "close", "unrounded"), ("e", "front", "close-mid", "unrounded"),
                                ("a", "central", "open", "unrounded"), ("o", "back", "close-mid", "rounded"),
                                ("u", "back", "close", "rounded")):
    T.add("phonemes", lect_id="pmk", ipa=ipa, source_symbol=ipa, **{"class": "V"}, place=place, manner=manner,
          rounding=rnd, origin="manual-add", source_id=S, page="365",
          reason="Holzknecht (1994: 365): 'Proto-Markham had five vowels, *i, *e, *a, *o, *u'. Ross (1988) tabulates "
                 "the consonants only.")
T.append_note(T.lect("pmk"), "Vowels from Holzknecht (1994: 365). Her sub-groups Upper Markham, Watut and "
                             "Lower-Markham are listed under this node (decision holzknecht1994-labu).")
for grp, members in (("upper-markham", ["mari1429", "adze1240", "wamp1248", "suku1264", "sara1323"]),
                     ("watut", ["sout2877", "midd1327", "bubwaf"]),
                     ("plmk", ["wamp1247", "muso1238", "duwe1237", "nafi1237", "arib1240", "labu1248"])):
    for lid in members:
        l = T.lect(lid)
        assert l["parent_id"] == "pmk" and not l["tree_parent"], lid
        T.set(l, tree_parent=grp)
T.append_note(T.lect(LB), "Since 21 December 2026 Holzknecht's (1994) rows are stated against Proto-Markham too, the "
                          "Lower Markham innovations are rows of Proto-Lower Markham, and Labu is listed under it "
                          "(decision holzknecht1994-labu).")
d = T.one(D, id=DEC)
T.set(d, applied="2026-12-21: groups Upper Markham and Watut and the node plmk (Proto-Lower Markham, 5 rows from §5.1) "
                 "are under pmk, with the Markham lects listed under them (tree_parent; their rows stay against "
                 "Proto-Markham); Labu's 13 rows composed from POC are 11 rows against Proto-Markham and one loan row "
                 "against Bukawa; PMK has Holzknecht's five vowels.")

# ================================================================ Bugenhagen (1994)
S2, DEC2, MG = "bugenhagen1994", "bugenhagen1994-mangap", "mbul1263"
OLDN = " Stated against POC (parent_lect_id): the lect's parent is Proto-Vitiaz since 20 December 2026."
WHY = {"d": "PVZ has one *d for POC *d and *dr, which Bugenhagen keeps apart", "dr": None, "c": "PVZ has *s for POC *c, "
       "and Bugenhagen's reflexes of *c and *s differ"}
WHY["dr"] = WHY["d"]
rows = T.rows(C, source_id=S2, child_lect_id=MG)
assert len(rows) == 78 and all(r["parent_lect_id"] == "poc" and OLDN.strip() in r["notes"] for r in rows)
byk = {(r["parent_phoneme"], r["child_phoneme"], r["environment"]): r for r in rows}
restated = kept = merged = 0
for r in rows:
    par, base = r["parent_phoneme"], r["notes"].replace(OLDN, "").replace(OLDN.strip(), "").strip()
    if par in "ieaou":
        T.set(r, notes=base + " Stated against POC (parent_lect_id): Ross's PVZ line, Mangap's parent, has no vowels.")
        kept += 1
    elif par in WHY:
        T.set(r, notes=base + f" Stated against POC (parent_lect_id): {WHY[par]}.")
        kept += 1
    elif par in ("R", "ñ"):
        tgt = byk[("r" if par == "R" else "n", r["child_phoneme"], r["environment"])]
        if par == "ñ":
            T.append_note(tgt, "POC *ñ is PVZ *n: " + base)
        T.delete(r)
        merged += 1
    else:
        T.set(r, parent_lect_id="", notes=base)
        restated += 1
assert (restated, kept, merged) == (50, 25, 3), (restated, kept, merged)
T.append_note(T.lect(MG), "Since 21 December 2026 Bugenhagen's (1994) consonant rows are stated against Proto-Vitiaz, "
                          "except those of POC *d, *dr and *c and the vowel rules, which stay against POC (decision "
                          "bugenhagen1994-mangap).")
d = T.one(D, id=DEC2)
T.append_note(d, "21 December 2026, the comment carried out: Mangap's parent is pvz (Ross's PVZ, Table 27; Mangap is "
                 "one of the languages straight under it). 50 of Bugenhagen's rows are stated against PVZ, 3 rows of "
                 "POC *R and *ñ are merged into those of PVZ *r and *n, and 25 stay against POC (parent_lect_id): *d "
                 "and *dr (one PVZ *d), *c (PVZ *s), and the 16 vowel rows (no vowels on the PVZ line).")
T.set(d, applied="2026-12-21: restated against Proto-Vitiaz where possible; see the notes.")
for tab, st in T.write(OUT).items():
    if any(st.values()):
        print(f"{tab}: {st['modified']} modified in place, {st['deleted']} deleted, {st['appended']} appended")
print(n, restated, kept, merged)
