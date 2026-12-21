"""Decisions the user settled in the sheet on 19-20 December 2026: the part that needs no source PDF.

    python3 tools/batch_scripts/decisions_2026_12_20/apply.py cldf /tmp/out   # then copy /tmp/out/*.csv to cldf/

Edits a copy of the tables in place (sheet row numbers kept); see README.md beside this file. The edits
change, delete and append rows, so they reach the sheet through Actions > Apply a migration to the sheet
(allow_append on; archive data/migrations/decisions_2026_12_20_removed.csv; dry run first).
"""
import csv, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent / "reverts_2026_11_23"))
from lib import Tables, N  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
T = Tables(SRC)
C, L, D, A, P, NM = "correspondences", "lects", "decisions", "allophones", "phonemes", "notation_map"
DAY, DAYW = "2026-12-20", "20 December 2026"
log, removed = [], []


def dec(i, applied=None, note=None):
    d = T.one(D, id=i)
    if applied:
        assert d["status"] == "reverted", (i, d["status"])
        T.set(d, applied=f"{DAY}: {applied}")
    if note:
        T.append_note(d, f"{DAYW}: {note}")
    return d


def drop(r):
    removed.append({k: v for k, v in r.items() if not k.startswith("_")})
    T.delete(r)


# ---------------------------------------------------------------- 1. the sheet edits held since 25 November
# tools/batch_scripts/eight_sources_2026_11_25/sheet_edits.py: respellings of Marshallese, Satawalese and
# Sonsorolese rows to the sourced inventories, orthography notes, Woleaian and Chamorro notes. They waited
# for bender2016-ipa, roddy2007-symbols, vandenberg2014-symbols, mayer2025-woleaian, chung2020-chamorro
# and dougherty2024-vowels, all confirmed by the user on 19-20 December 2026.
def letters(s):
    n = 0
    for ch in s:
        n = n * 26 + ord(ch) - 64
    return n - 1


held = subprocess.run([sys.executable, str(HERE.parent / "eight_sources_2026_11_25" / "sheet_edits.py")],
                      capture_output=True, text=True, check=True).stdout.splitlines()
assert Path(SRC).resolve() == (ROOT / "cldf").resolve(), "the held edits are computed from cldf/"
n_held = 0
for line in held:
    rng, key, val = line.split("\t", 2)
    tab, cell = rng.split("!")
    m = re.fullmatch(r"([A-Z]+)(\d+)", cell)
    colname, row = T.header[tab][letters(m.group(1))], int(m.group(2))
    if val.startswith("'") and (val[1:].startswith("'") or re.fullmatch(r"[\d ,\-–]+", val[1:])):
        val = val[1:]
    r = next(x for x in T.t[tab] if x["_row"] == row)
    T.set(r, **{colname: val})
    n_held += 1
for i in ("b", "d"):   # the user's comment on chung2020-chamorro: note the borrowed status of b and d
    r = T.one(P, lect_id="cham1312", ipa=i)
    assert "loanwords" in r["notes"] and "Chung (2020" in r["notes"]
    T.append_note(r, "The borrowed status that Topping and Blust give it stands here (the user's comment on "
                     "decision chung2020-chamorro).")
dec("chung2020-chamorro", note="the notes of b and d say that Chung does not mark them as loans and that their "
                               "borrowed status (Topping, Blust) stands; status marginal kept.")
log.append(f"held sheet edits of 25 November: {n_held} cells")

# ---------------------------------------------------------------- 2. Yapese ä, ae = a, aː (jensen1977-vowels)
for old, new in (("æ", "a"), ("æː", "aː")):
    r = T.one(P, lect_id="yape1248", ipa=old)
    T.set(r, ipa=new)
    T.append_note(r, f"Written {new}: the user's comment on the decision, {DAYW} (ä/ae correspond to IPA "
                     f"[a/aː]); {old} before.")
for r in T.rows(C, child_lect_id="yape1248"):
    if r["child_phoneme"] in ("æ", "æː"):
        T.set(r, child_phoneme=r["child_phoneme"].replace("æ", "a"))
        T.append_note(r, "Written a, as the sourced inventory now has ä (decision jensen1977-vowels, the user's "
                         f"comment of {DAYW}).")
y = T.lect("yape1248")
assert "= i e ɛ ɵ ɔ æ ɑ u" in y["orthography_note"]
T.set(y, orthography_note=y["orthography_note"].replace("= i e ɛ ɵ ɔ æ ɑ u", "= i e ɛ ɵ ɔ a ɑ u"))
assert not [a for a in T.rows(A, lect_id="yape1248") if "æ" in a["phoneme"] + a["allophone"]]
dec("jensen1977-vowels", note="the user's comment carried out: ä, ae are a, aː (were æ, æː) in the inventory, "
                              "the two rows of Dougherty (2024) and the orthography note.")
log.append("Yapese: æ, æː > a, aː")

# ---------------------------------------------------------------- 3. Nguluwan ä = a (sakiyama1982-symbols)
for old, new in (("ɐ", "a"), ("ɐː", "aː")):
    r = T.one(P, lect_id="ngul1236", ipa=old)
    T.set(r, ipa=new, place="central", manner="open",
          notes=r["notes"].replace("read as [ɐ] (decision sakiyama1982-symbols)",
                                   "read as [a] (the user's comment on decision sakiyama1982-symbols, "
                                   f"{DAYW}; ɐ before)"))
    if "the user's comment" not in r["notes"]:
        T.append_note(r, f"Written {new} (the user's comment on decision sakiyama1982-symbols, {DAYW}; {old} before).")
g = T.lect("ngul1236")
assert "ä [ɐ]" in g["orthography_note"]
T.set(g, orthography_note=g["orthography_note"].replace("ä [ɐ]", "ä [a]"))
dec("sakiyama1982-symbols", note="the user's comment carried out: ä, ää are a, aː (were ɐ, ɐː).")
log.append("Nguluwan: ɐ, ɐː > a, aː")

# ---------------------------------------------------------------- 4. Chuukese w, pw, mw (goodenoughsugita1980-symbols)
# Reverted, with the comment 'keep the retroflex affricate': the alternative minus t͡ʃ. w is the unrounded
# bilabial glide β̞, pw and mw the velarised pˠ and mˠ; the rounded variants become the allophones.
CHK = {"w": "β̞", "pʷ": "pˠ", "mʷ": "mˠ", "pʷː": "pˠː", "mʷː": "mˠː"}
for old, new in CHK.items():
    r = T.one(P, lect_id="chuu1238", ipa=old)
    T.set(r, ipa=new)
    T.append_note(r, f"Written {new} (decision goodenoughsugita1980-symbols, reverted by the user; {old} before).")
n = 0
for r in T.rows(C, child_lect_id="chuu1238"):
    if r["child_phoneme"] in CHK:
        old = r["child_phoneme"]
        T.set(r, child_phoneme=CHK[old], source_form=r["source_form"] or old,
              decision=r["decision"] or "goodenoughsugita1980-symbols")
        T.append_note(r, f"Written {CHK[old]}, the symbol of the inventory of Goodenough & Sugita (1980: xv-xvii) "
                         "(decision goodenoughsugita1980-symbols).")
        n += 1
assert n == 9, n
for ph, al, env in (("pʷ", "pˠ", "next to a back rounded vowel"), ("mʷ", "mˠ", "next to a back rounded vowel")):
    r = T.one(A, lect_id="chuu1238", phoneme=ph, allophone=al)
    T.set(r, phoneme=al, allophone=ph, environment=env,
          notes=r["notes"].replace("elsewhere velarised without rounding", "velarised without rounding elsewhere"))
r = T.one(A, lect_id="chuu1238", phoneme="pʷ", allophone="bʷ")
T.set(r, phoneme="pˠ", allophone="bˠ")
r = T.one(A, lect_id="chuu1238", phoneme="w", allophone="w")
T.set(r, phoneme="β̞")
assert not [a for a in T.rows(A, lect_id="chuu1238") if a["phoneme"] in CHK]
ck = T.lect("chuu1238")
assert "pw = pʷ, mw = mʷ, y = j" in ck["orthography_note"]
T.set(ck, orthography_note=ck["orthography_note"].replace(
    "pw = pʷ, mw = mʷ, y = j", "pw = pˠ, mw = mˠ (velarised, rounded only next to back rounded vowels), "
                               "w = β̞ (an unrounded bilabial glide), y = j")
    + " The rows of Bender et al. (2003a) and Jackson (1984, 1986) are respelled to pˠ, mˠ, β̞ (their symbol in "
      "source_form; decision goodenoughsugita1980-symbols).")
dec("goodenoughsugita1980-symbols",
    applied="Chuukese w, pʷ, mʷ (and long pʷː, mʷː) are β̞, pˠ, mˠ in the inventory, nine rows and four "
            "allophone rows; ch stays ʈ͡ʂ (the user's comment)")
log.append("Chuukese: w, pʷ, mʷ > β̞, pˠ, mˠ")

# ---------------------------------------------------------------- 5. Carolinian tch: a note on palatalization
r = T.one(P, lect_id="caro1242", ipa="ʈ͡ʂː")
T.append_note(r, "The palatalization that Ellis writes is not in the symbol; it is entered as the realisation "
                 "[ʈ͡ʂːʲ] (the user's comment on decision ellis2012-symbols).")
T.add(A, lect_id="caro1242", phoneme="ʈ͡ʂː", allophone="ʈ͡ʂːʲ", environment="", source_id="ellis2012",
      page="145, 151-152",
      notes="Ellis writes the geminate affricate ʈʂ͡:ʲ, 'retroflexed and palatalized' (Table 3-8, p. 152), with the "
            "symbol he uses for Woleaian ch, whose tongue position he leaves open (pp. 145, 151).")
dec("ellis2012-symbols", note="the user's comment carried out: the palatalization of ʈ͡ʂː is a note on the phoneme "
                              "and a realisation row [ʈ͡ʂːʲ].")
log.append("Carolinian: palatalization of ʈ͡ʂː noted")

# ---------------------------------------------------------------- 6. Tanapag as a language (jacksonmarck1991-dialects)
tn = T.lect("tana1281")
assert tn["type"] == "dialect" and not tn["language_id"]
T.set(tn, type="language", name="Tanapag",
      alt_names=";".join([a for a in tn["alt_names"].split(";") if a] + ["Carolinian (Tanapag)", "Talaabog", "Enne"]))
T.append_note(tn, "Entered as a language of its own, as Ellis (2012: 10-11) prefers, with the Glottocode of "
                  "Glottolog's dialect Tanapag of Carolinian kept (decision jacksonmarck1991-dialects, reverted by "
                  f"the user, {DAYW}).")
dec("jacksonmarck1991-dialects", applied="Tanapag (tana1281) is a language beside Carolinian, Glottocode kept; "
                                         "EL and LN are not split (the user's comment names Tanapag only)")
log.append("Tanapag: dialect > language")

# ---------------------------------------------------------------- 7. a Santo group (tryon2010-santo)
SANTO = ["port1296", "malo1243", "arak1252", "tolo1255", "lore1244"]
T.add(L, id="santo", name="Santo", alt_names="Espiritu Santo", type="group", parent_id="pncv",
      tree_parent="northern-vanuatu",
      notes="Tryon (2010: 289): the Santo languages 'appear more closely related to each other than to languages "
            "from any island outside Santo and so to constitute a Santo subgroup within Northern Vanuatu', on "
            "'tentative shared phonological and lexical innovation'; he lists no innovations. A group with no "
            "proto-language: Sakao, Tamambo (Malo) and Araki, and Tolomako and Shark Bay, the two Santo languages "
            "entered later from Lynch (2005b) (decision tryon2010-santo, reverted by the user).")
for i in SANTO:
    l = T.lect(i)
    assert l["tree_parent"] == "northern-vanuatu", i
    T.set(l, tree_parent="santo")
dec("tryon2010-santo", applied="group Santo under Northern Vanuatu with Sakao, Tamambo, Araki, Tolomako and "
                               "Shark Bay; no Glottocode (Glottolog 5.4 has no Santo clade with this membership)")
log.append("Santo: group with five lects")

# ---------------------------------------------------------------- 8. Massenrempulu = Glottolog's Maiwa (mills1975-lects)
ms = T.lect("duri1242")
src = {r["source_id"] for r in T.rows(C, child_lect_id="duri1242")}
assert src <= {"mills1975"}, src
for tab, cols in ((P, ["lect_id"]), (C, ["child_lect_id", "parent_lect_id"]), (NM, ["lect_id"]), (A, ["lect_id"]),
                  (L, ["parent_id", "language_id", "tree_parent", "representative"])):
    for r in T.rows(tab):
        for c in cols:
            if r.get(c) == "duri1242":
                T.set(r, **{c: "maiw1250"})
assert not any("duri1242" in (l["alt_parents"] or "") for l in T.rows(L))
T.set(ms, id="maiw1250", name="Massenrempulu", glottocode="maiw1250", iso639_3="wmm", latitude="", longitude="",
      alt_names=";".join(dict.fromkeys(["Maiwa", "Masenrempulu", "Mass."] + [a for a in ms["alt_names"].split(";")
                                                                              if a and a != "Massenrempulu'"]
                                       )))
T.append_note(ms, "Mills's Massenrempulu' (Mass.) is Glottolog's Maiwa (maiw1250, ISO wmm), not Duri (duri1242), "
                  f"under which it stood until {DAYW} (decision mills1975-lects, reverted by the user). Glottolog "
                  "5.4 has Cakke and Kalosi, the varieties that supply most of Mills's forms, as dialects of Duri.")
dec("mills1975-lects", applied="the lect of Mills's Mass. is Massenrempulu (maiw1250, Glottolog's Maiwa), no "
                               "longer Duri (duri1242); its rows keep their ids. Not done: the separate Seko and "
                               "Duri dialect lects of the alternative, which the comment does not ask for")
log.append("Massenrempulu: duri1242 > maiw1250")

# ---------------------------------------------------------------- 9. PMc *L in the main system (goodenough1995-l)
nm = T.one(NM, lect_id="pmc", system="Goodenough", symbol="L")
T.add(P, lect_id="pmc", ipa="L", source_symbol="L", **{"class": "C"}, place="palatal", manner="lateral-approximant",
      voicing="voiced", origin="sourced", source_id="goodenough1995", page="74-79, 83", status="dubious",
      notes=nm["notes"].replace(" Listed against *l, the default phoneme whose reflexes cover it (decision "
                                "goodenough1995-l).", "")
      + " Not in the inventory of Bender et al. (2003a), where it is part of *l. In the main system as a dubious "
        f"protophoneme (decision goodenough1995-l, reverted by the user, {DAYW}).")
T.set(nm, phoneme="L", notes="Goodenough's *L, in the main inventory as a dubious protophoneme (decision "
                             "goodenough1995-l).")
n = 0
for r in T.rows(C, source_id="goodenough1995", parent_phoneme="L"):
    if r["system"] == "Goodenough":
        assert r["child_lect_id"] in ("kosr1238", "pcmc"), r["child_lect_id"]
        T.set(r, system="")
        n += 1
assert n == 2, n
dec("goodenough1995-l", applied="*L is a phoneme of the main PMc inventory, status dubious; its two PMc rows are "
                                "in the main system and the Goodenough notation row L points to it")
log.append("PMc *L: main inventory, dubious")

# ---------------------------------------------------------------- 10. Jackson's Nauruan reflexes as notes (jackson1986-nauruan)
rows = [r for r in T.rows(C, child_lect_id="naur1243", source_id="jackson1986")]
assert len(rows) == 30, len(rows)
cells = []
for r in rows:
    m = re.fullmatch(r"POC (.+?) > PMC (.+?) > NAU (.+)", r["as_printed"])
    cell = f"POC {m.group(1)} (PMC {m.group(2)}) > {m.group(3).replace(',', ', ').replace('  ', ' ')}"
    if cell not in cells:
        cells.append(cell)
    drop(r)
na = T.lect("naur1243")
T.append_note(na, "Jackson (1986: 211, Table 4), from Nathan's data (1973, n.d.), gives Nauruan reflexes of the POC "
                  "consonants, with the PMC reflexes for reference and without deriving Nauruan from PMC: "
                  + "; ".join(cells) + ". He suggests that Nauruan p reflects nasal-grade *mp and that oral *p is "
                  "lost (§2.1 (2), p. 212). These are notes, not rows (decision jackson1986-nauruan, reverted by "
                  "the user: 'add as notes'); the rows are those of Blumenfeld (2022a, b) and Hughes (2020b).")
dec("jackson1986-nauruan", applied="the 30 rows composed PMc > Nauruan are deleted (archived in "
                                   "data/migrations/decisions_2026_12_20_removed.csv) and Table 4 is a note of "
                                   "Nauruan, in Jackson's POC terms")
log.append(f"Nauruan: 30 rows of Jackson (1986) deleted, {len(cells)} cells in the lect note")

# ---------------------------------------------------------------- 11. Bunun dialects: retentions as inheritance (shibata2020-dialects)
BUN = {"takituduh": "64-72, 138", "taki1252": "64-72, 138", "takbanuad": "64-72, 139", "taki1251": "64-72, 139",
       "sout2930": "64-72"}
nb, kept = 0, []
for r in T.rows(C, decision="shibata2020-dialects"):
    assert r["child_lect_id"] in BUN and r["source_id"] == "shibata2020", r["id"]
    if r["parent_phoneme"] == r["child_phoneme"] and r["status"] == "regular" and r["environment"] in ("", "elsewhere"):
        # stated-unchanged gives no complement to a conditioned row: where the dialect has another regular row
        # of the phoneme (Takibakha *a, *i, *u beside e and o), the retention stays a row.
        if [x for x in T.rows(C, child_lect_id=r["child_lect_id"], parent_phoneme=r["parent_phoneme"])
                if x is not r and x["status"] == "regular"]:
            kept.append(f"{r['child_lect_id']} *{r['parent_phoneme']}")
            continue
        drop(r)
        nb += 1
for i, pg in BUN.items():
    l = T.lect(i)
    T.set(l, inherit="stated-unchanged", inherit_source_id="shibata2020", inherit_page=pg,
          inherit_note="Shibata (2020) Tables 4.2-4.13 give the reflex of every Proto-Bunun phoneme in the five "
                       "dialects"
                       + (", and Tables 6.11 and 6.13 the same through Proto-Northern and Proto-Central Bunun"
                          if i != "sout2930" else "")
                       + ": a phoneme with no row of change is unchanged per the source (decision "
                         "shibata2020-dialects, the user's comment: 'as inheritance').")
dec("shibata2020-dialects", note=f"the user's comment carried out ('as inheritance'): the {nb} retention rows are "
                                 "deleted (archived in data/migrations/decisions_2026_12_20_removed.csv) and the "
                                 "five dialects are stated-unchanged with Shibata's tables as the source. Kept as rows, "
                                 "because the dialect has a conditioned row of the same phoneme: "
                                 + ", ".join(kept) + ".")
log.append(f"Bunun dialects: {nb} retention rows deleted, {len(kept)} kept ({', '.join(kept)}), inherit stated-unchanged")

# ---------------------------------------------------------------- 12. Malagasy: Glottolog's subgroups (adelaar2013-classification)
GROUPS = [  # id, name, glottocode, tree parent
    ("north-central-malagasic", "North-Central Malagasic", "nort3196", ""),
    ("central-eastern-malagasic", "Central-Eastern Malagasic", "cent2382", "north-central-malagasic"),
    ("northern-malagasic", "Northern Malagasic", "nort3207", "north-central-malagasic"),
    ("southwestern-malagasic", "Southwestern Malagasic", "sout3174", ""),
    ("inland-western-malagasic", "Inland-Western Malagasic", "inla1273", "southwestern-malagasic"),
    ("bara-tanosy", "Bara-Tanosy", "bara1407", "inland-western-malagasic"),
]
MEMBERS = {"plat1254": "central-eastern-malagasic", "sout2920": "central-eastern-malagasic",
           "anta1255": "northern-malagasic", "tsim1257": "northern-malagasic",
           "bara1369": "bara-tanosy", "tano1246": "bara-tanosy", "saka1291": "inland-western-malagasic",
           "tand1256": "southwestern-malagasic"}
for i, name, gc, tp in GROUPS:
    T.add(L, id=i, name=name, type="group", glottocode=gc, parent_id="pmlg", tree_parent=tp,
          notes="A subgroup of Malagasic in Glottolog 5.4, entered as a group with no proto-language: the user's "
                "comment on decision adelaar2013-classification, 'follow Glottolog until new sources arrive'. "
                "Adelaar (2013: 476-477) only tentatively groups the northern dialects with the central and eastern "
                "ones against the southwestern ones.")
for i, grp in MEMBERS.items():
    l = T.lect(i)
    assert l["parent_id"] == "pmlg" and not l["tree_parent"], i
    T.set(l, tree_parent=grp)
dec("adelaar2013-classification",
    applied="six groups after Glottolog 5.4 under Proto-Malagasy (North-Central with Central-Eastern and Northern; "
            "Southwestern with Inland-Western and Bara-Tanosy). Glottolog's nodes with one member here "
            "(Tsimihety-Betsimisaraka, Western Malagasic) and the chain South West-Central > Nuclear South "
            "West-Central are left out; North Sakalava and Old South East Malagasy, which Glottolog does not have, "
            "stay directly under Proto-Malagasy")
log.append("Malagasy: six Glottolog groups")

# ---------------------------------------------------------------- write
arch = ROOT / "data" / "migrations" / "decisions_2026_12_20_removed.csv"
with open(arch, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=T.header[C], lineterminator="\n")
    w.writeheader()
    w.writerows(removed)
for tab, d in T.write(OUT).items():
    print(f"{tab}: {d['modified']} modified in place, {d['deleted']} deleted, {d['appended']} appended")
print(f"{len(removed)} correspondences archived in {arch.relative_to(ROOT)}")
print("\n".join(log))
