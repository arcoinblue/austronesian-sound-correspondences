"""Smith (2017a): the five reverted decisions landdayak-tables, malayic-glottal, malayic-phonetic, malayic-r, kayanic-held.

    python3 tools/batch_scripts/decisions_2026_12_21/apply1_smith2017a.py cldf /tmp/out   # then copy to cldf/

Read again in the PDF on 21 December 2026 (book page = PDF page - 30): Tables 22-23 (pp. 83, 86), 50-52 (pp. 141-142,
151), 54-55 (pp. 164, 166), 59-60 (p. 184), Figures 56-58 (pp. 185-186). The tables were read from the page images.

landdayak-tables ('add a Bidayuh (super)lect (bida1240); follow Table 51 and add notes from Table 52; keep the rest')
- New lect bida1240, Bidayuh: the column 'Bid' of Tables 50-51, whose variety Smith does not name.
- Table 51 is entered for the nine lects, with '/' read as 'or': the first reflex is regular in its position, each
  further one is regular with 'conditions unknown', a reflex in parentheses is sporadic. Cells that only repeat the
  parent's phoneme are not rows (the lects are stated-unchanged). Hliboi's cells are phonetic (Table 55 gives
  [əi̯, iə̯, ɪ] for /i/ and [əu̯, uə̯] for /u/): they are entered as the phoneme, the printed form in source_form.
  Bekati's creaky vowels are /Vʔ/ (p. 142) and go into the allophones tab.
- Table 52 is cited in the notes where it differs from Table 51 (*-i > *ih against 'is'; *-i > -itn).
- Kept as they were: the cells with '?', the optional prenasalization, the rows of Table 53.

malayic-r: the rows already have ɣ and ɹˠ as printed (changed in the sheet earlier); only `applied` was missing.
malayic-phonetic: the printed phonetic forms of Table 60 are the reflexes (Seberuang ow, ey; Iban ʊu̯, ɪi̯, ʊə̯, ɪə̯;
  Mualang oə̯, ɛə̯).
malayic-glottal: aʔ is the regular reflex of *-a in Keninjal, Kendayan, Seberuang, Iban and Mualang: the inserted
  glottal stop is regular after *a and sporadic after *i and *u.
kayanic-held: Proto-Kayanic takes the rows of Table 23, and Proto-Kayan-Murik-Merap (kaya1336) is a node between it
  and Proto-Kayan and Proto-Murik-Merap with the final glottal stop and the lowering of the high vowels.
"""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dlib import Work, C, L, D, NM, AL, N  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
W = Work(SRC)
T = W.T
S = "smith2017a"
ARCH = Path(__file__).resolve().parents[3] / "data" / "migrations" / "decisions_2026_12_21_smith2017a_removed.csv"

# ====================================================================== Land Dayak
DEC = "landdayak-tables"
CU = "conditions unknown"
OLD = (" Vowel reflexes are entered from Table 52 (p. 151) only: Table 51 separates reflexes with '/' without saying "
       "what the slash means.")
NEW = (" Since 21 December 2026 the vowel reflexes follow Table 51 (p. 142), with '/' read as 'or' (decision "
       "landdayak-tables, reverted by the user).")
SL = "Table 51 separates the reflexes with '/', read as 'or': no condition is given."
PAR = "In parentheses in Table 51."


def v(lect, par, child, env, printed, notes="", status="regular", sf="", page="142", loc="Table 51"):
    return W.put(lect, par, child, env, S, page, printed, notes, status, sf, loc, DEC)


def alts(lect, par, env, printed, first, *others, firstnote=""):
    """A cell 'x/y': x regular in the position, y regular with conditions unknown; '(z)' sporadic."""
    if first:
        v(lect, par, first, env, printed, (firstnote + " " + SL).strip() if others else firstnote)
    for o in others:
        sf = ""
        if isinstance(o, tuple):
            o, sf = o
        if o.startswith("("):
            v(lect, par, o.strip("()"), env, printed, PAR, "sporadic", sf)
        else:
            v(lect, par, o, f"{env}, {CU}", printed, SL, sf=sf)


PEN, FC = "penultimate syllable", "_C#"
T52IH = ("Table 52 (p. 151) has *-i > *ih for this language; Table 51 prints 'is'.")
T52ITN = "Table 52 (p. 151) marks *-i > -itn for this language; Table 51 prints '{}'."
BEN, BEK, HLI, SUN, JAN, RIB, SAN, GOL, BID = ("beny1237", "beka1241", "hliboi", "sungkung", "jang1257", "ribu1241",
                                               "sang1339", "golik", "bida1240")

# ---- the Bidayuh lect
assert not T.rows(L, id=BID)
sib = T.lect(SUN)
T.add(L, id=BID, name="Bidayuh", alt_names="Bid", type="language", glottocode="bida1240", parent_id="pbsld",
      inherit="stated-unchanged", inherit_source_id=S, inherit_page="50", inherit_note=sib["inherit_note"],
      notes="The column 'Bid' of Smith's (2017a) Tables 50-51 (pp. 141-142). He does not say which variety it is: his "
            "Bidayuh languages are Bau Bidayuh, Singai (a dialect of Bau), Bukar-Sadong and Biatah, the last three from "
            "published sources, all of far west and south-west Sarawak (Figure 39, p. 140); Table 52 "
            "(p. 151) has Singai, Biatah and Bukar-Sadong as columns. Entered as one lect for Bidayuh as a whole, with "
            "the Glottocode of Glottolog's Bidayuh family (bida1240), on the user's instruction (decision "
            "landdayak-tables). Hliboi and Sungkung, also Bidayuh for Smith, are lects of their own beside it." + NEW)
T50 = "Table 50"
for par, child, env, pr, st, note in (
        ("q", "∅", "#_", "*q- > Ø", "regular", ""), ("q", "∅", "V_V", "*-q- > Ø", "regular", ""),
        ("q", "ʔ", "_#", "*-q > ʔ", "regular", ""), ("j", "d", "V_V", "*-d-/-j- > d", "regular", ""),
        ("j", "d", "_#", "*-d/-j > d", "regular", ""),
        ("r", "r", "#_", "*l- > r", "regular", "PLD *r (PMP *l) is kept."),
        ("r", "r", "V_V", "*-l- > r", "regular", "PLD *r (PMP *l) is kept."),
        ("r", "∅", "_#", "*-l > Ø", "regular", ""), ("h", "∅", "#_", "*R- > Ø", "regular", ""),
        ("h", "∅", "V_V", "*-R- > Ø (y)", "regular", ""),
        ("h", "j", "V_V", "*-R- > Ø (y)", "sporadic", "In parentheses in the table."),
        ("h", "h", "_#", "*-R > h", "regular", "PLD *h (PMP *R) is kept."),
        ("b", "b", "_#", "*-b > b", "regular", "Kept voiced, as in Hliboi and Sungkung."),
        ("d", "d", "_#", "*-d/-j > d", "regular", "Kept voiced, as in Hliboi and Sungkung."),
        ("k", "k", "_#", "*-k > k", "regular", "")):
    W.put(BID, par, child, env, S, 141, pr, note, st, "", T50, DEC)
for r in T.rows(C, child_lect_id=SUN, derivation="stated-retention"):
    if r["parent_phoneme"] in ("ɡ", "ñ", "y", "z"):
        W.put(BID, r["parent_phoneme"], r["child_phoneme"], r["environment"], S, r["page"], "", r["notes"],
              derivation="stated-retention")
W.put(BID, "m", "m", "_#", S, 141, "*-m > m; *-n > n; *-ŋ > ŋ",
      "The final nasals are plain: 'most of the Bidayuh languages do not show' preplosion (p. 142). Stands for *-n "
      "and *-ŋ too.", "regular", "", T50, DEC)

# ---- Table 51
# Benyadu
alts(BEN, "ʔ", "[i,u]_#", "*-u > uʔ/u; *-i > i(ʔ)", None, "∅")
alts(BEN, "u", FC, "*-uC > u/o", "u", "o")
alts(BEN, "ə", FC, "*-əC > u/(i)", "u", "(i)")
T.add(AL, lect_id=BEN, phoneme="a", allophone="ɑ", environment="in a closed final syllable", source_id=S, page="142",
      notes="Table 51: *-aC > a [ɑ].")
# Bekati
alts(BEK, "a", "_#", "*-a > a̰(ʔ)/u", "a", "u",
     firstnote="Printed a̰(ʔ): the creaky vowel is /aʔ/ (p. 142), with the glottal stop of Proto-Benyadu-Bekati.")
alts(BEK, "u", FC, "*-uC > u/o", "u", "o")
v(BEK, "ə", "u", FC, "*-əC > u")
for ph, cr in (("a", "a̰"), ("i", "ḭ"), ("u", "ṵ")):
    T.add(AL, lect_id=BEK, phoneme=ph, allophone=cr, environment="_ʔ#", source_id=S, page="142",
          notes="'In Bekati I recorded creaky voiced vowels where words were phonemically closed with a glottal stop, "
                "thus /-aʔ/ is realized as [-a̰]. It is not clear if this was a peculiarity of my consultant's speech "
                "or a wider feature of the language' (p. 142). Table 51 prints a̰(ʔ), ṵ, ḭ for final *a, *u, *i, and "
                "a/a̰ for *-aC.")
# Hliboi
PH = "Printed {} in Table 51: Table 55 (p. 166) gives it as a realisation of /{}/."
v(HLI, "ɨ", "əw", "_#", "*-a > əo̯h", "Printed əo̯h: taken as the diphthong /əw/ of Table 55 (p. 166) with the h of "
  "Proto-Bidayuh-Southern Land Dayak *ɨh.", sf="əo̯")
alts(HLI, "a", FC, "*-aC > a/iə̯", "a", ("i", "iə̯"))
T.append_note(W.find(HLI, "a", "i", f"{FC}, {CU}"), PH.format("iə̯", "i"))
r = W.find(HLI, "a", "i", CU)
assert r is not None
r["as_printed"] = N("*-aCVC > i (Table 51); *-əCVC > i/Ø/a (Table 51)")
T.append_note(r, "Table 51 (p. 142) has i alone for *-aCVC.")
alts(HLI, "u", PEN, "*-uCVC > Ø,(i,u,a)", "∅", "(i)", "(u)", "(a)")
v(HLI, "i", "∅", PEN, "*-iCVC > Ø")
v(HLI, "ə", "o", FC, "*-əC > o")
v(HLI, "u", "uj", f"_# (from *-aw), {CU}", "*-aw > uy/u",
  "Proto-Bidayuh-Southern Land Dayak *u from PMP *-aw: uy beside u. " + SL, sf="uy")
W.lect_note(HLI, "Table 51 prints Hliboi's high vowels phonetically (*-u > əu̯h, *-uC > əu̯, *-i > əi̯, *-iC > ɪ/iə̯): "
                 "these are /u/ and /i/ (Table 55, p. 166), so they are not rows. " + T52ITN.format("əi̯"))
# Sungkung
alts(SUN, "a", FC, "*-aC > a/ɪ", "a", "ɪ")
alts(SUN, "i", FC, "*-iC > i/ɛ", "i", "ɛ")
v(SUN, "ə", "ɨ", FC, "*-əC > ɨ")
W.lect_note(SUN, T52ITN.format("i"))
# Jangkang, Ribun, Sanggau, Golik, Bidayuh
O52 = "Table 52 (p. 151) marks *-aCVC > o/a for this language."
for lid, pr in ((JAN, "*-aCVC > o/a"), (RIB, "*-aCVC > o/a"), (SAN, "*-aCVC > o/a"), (GOL, "*-aCVC > ɔ/a")):
    r = W.find(lid, "a", "o", PEN)
    assert r is not None, lid
    r["as_printed"] = N((r["as_printed"] + "; " + pr + " (Table 51)").strip("; "))
    T.append_note(r, O52 + (" Table 51 prints ɔ." if lid == GOL else ""))
    v(lid, "a", "a", f"{PEN}, {CU}", pr, SL)
alts(BID, "a", PEN, "*-aCVC > o/a", "o", "a")
T.append_note(W.find(BID, "a", "o", PEN), "Table 52 (p. 151) marks *-aCVC > o/a for Singai only among the Bidayuh "
                                          "varieties.")
v(JAN, "u", "o", FC, "*-uC > o")
alts(RIB, "u", FC, "*-uC > u/o", "u", "o")
alts(SAN, "u", FC, "*-uC > o, u", "o", "u")
alts(RIB, "a", FC, "*-aC > a/o", "a", "o")
for lid in (JAN, RIB):
    alts(lid, "u", PEN, "*-uCVC > u/i", "u", "i")
alts(BID, "u", PEN, "*-uCVC > u/(ɨ)", "u", "(ɨ)")
for lid in (JAN, RIB, BID):
    v(lid, "∅", "s", "i_#", "*-i > is", T52IH if lid != BID else
      "Table 52 (p. 151) has *-i > *ih for Singai, Biatah and Bukar-Sadong; Table 51 prints 'is' for Bidayuh.")
v(JAN, "i", "ɛ", FC, "*-iC > ɛ")
alts(RIB, "i", FC, "*-iC > i/ɛ", "i", "ɛ")
alts(SAN, "i", FC, "*-iC > ɛ/i", "ɛ", "i")
alts(JAN, "ə", FC, "*-əC > u/o", "u", "o")
alts(RIB, "ə", FC, "*-əC > i/u", "i", "u")
v(SAN, "ə", "u", FC, "*-əC > u")
alts(GOL, "ə", FC, "*-əC > u/i/ɨ", "u", "i", "ɨ")
alts(BID, "ə", FC, "*-əC > ɨ/u", "ɨ", "u")
v(SAN, "ɨ", "i", "_#", "*-a > uh/(ih)", PAR, "sporadic")
for lid in (JAN, RIB, SAN):
    r = W.find(lid, "ɨ", "u", "_#")
    r["as_printed"] = N(r["as_printed"] + "; *-a > uh" + ("/(ih)" if lid == SAN else "") + " (Table 51)")
E51 = ("Table 51 (p. 142) lists {} for *-əCVC without conditions; Table 53 (pp. 152-153) shows which reflex follows "
       "*p and *b where it has the word.")
v(SAN, "ə", "ɛ", f"{PEN}, {CU}", "*-əCVC > o/u/i/ɛ", E51.format("o/u/i/ɛ") + " ɛ is in no row of Table 53 here.")
v(GOL, "ə", "ə", f"{PEN}, {CU}", "*-əCVC > u/i/ə", E51.format("u/i/ə"))
for ch in ("u", "i"):
    v(BID, "ə", ch, f"{PEN}, {CU}", "*-əCVC > a/u/i",
      E51.format("a/u/i") + " The a is the merger with *a of Proto-Bidayuh-Southern Land Dayak.")
for lid in (BEN, BEK, HLI, SUN, JAN, RIB, SAN, GOL):
    W.lect_note(lid, NEW, replace=OLD)
W.applied(DEC, "the lect bida1240 (Bidayuh) with Smith's 'Bid' column of Tables 50-51; Table 51 entered for the nine "
               "lects with '/' as 'or' (first reflex regular, further ones 'conditions unknown', parenthesised ones "
               "sporadic); Table 52's *-i > *ih, *-i > -itn and *-aCVC > o/a are in the notes; the '?' cells, the "
               "optional prenasalization and the rows of Table 53 are kept as they were.",
          "21 December 2026: carried out from the page images of pp. 141-142 and 151. Hliboi's cells of Table 51 are "
          "phonetic and are entered as the phonemes of Table 55; Bekati's creaky vowels are allophones (p. 142).")

# ====================================================================== Malayic
W.applied("malayic-r", "nothing to change: the rows of Keninjal, Seberuang and Mualang already have ɣ (Seberuang "
                       "final ɹˠ) as printed in Table 59, with the allophone rows of Figure 56 kept.")
DEC = "malayic-phonetic"
PHN = ("As printed in Table 60. Smith calls it allophonic ({}); entered as printed (decision malayic-phonetic, "
       "reverted).")
F57, F58 = "Figure 57, p. 186: /{}/ [{}]", "Figure 58, p. 186: /{}/ [{}]"


def respell(lect, par, old, env, new, printed, why, sf="", new_row_from_retention=False):
    r = W.find(lect, par, old, env)
    assert r is not None, (lect, par, old, env)
    if r["derivation"] == "stated-retention":
        W.drop(r)
        return W.put(lect, par, new, env, S, 184, printed, PHN.format(why), "regular", sf, "Table 60", DEC,
                     merge=False)
    T.set(r, child_phoneme=new, as_printed=printed, source_form=sf, decision=r["decision"] or DEC,
          notes=(r["notes"].replace("Same sound: the attested form is written in IPA.", "").strip() + " "
                 + PHN.format(why)).strip())
    return r


SEB, IBA, MUA, KEN, KND = "sebe1242", "iban1264", "mual1241", "keni1248", "kend1254"
respell(SEB, "u", "u", "_#", "ow", "*-u > ow; (oʔ)", F57.format("kutu", "kutow"))
respell(SEB, "i", "i", "_#", "ej", "*-i > ey; iʔ", F57.format("tali", "taley"), sf="ey")
W.put(SEB, "i", "i", "_#", S, 184, "*-i > ey; iʔ", "Listed after a semicolon, with the glottal stop: 'conditioned or "
      "irregular' (Smith 2017a: 52); no condition is given.", "sporadic", "", "Table 60", "smith-semicolon")
respell(IBA, "u", "u", "_#", "ʊu̯", "*-u > ʊu̯; oʔ", F57.format("kutu", "kutʊu̯"))
respell(IBA, "i", "i", "_#", "ɪi̯", "*-i > ɪi̯; eʔ", F57.format("tali", "talɪi̯"))
respell(IBA, "u", "u", "_C#", "ʊə̯", "*-uC > ʊə̯", F58.format("taun", "taʊə̯n"))
respell(IBA, "i", "i", "_C#", "ɪə̯", "*-iC > ɪə̯", F58.format("kulit", "kulɪə̯t"))
for par, env in (("a", "_+y"), ("y", "a+_")):
    r = W.find(IBA, par, "i", env)
    T.set(r, child_phoneme="ɪi̯", as_printed="*-ay > ay; ɪi̯")
    T.append_note(r, "Printed ɪi̯, the form final /i/ has in Iban (Figure 57, p. 186); entered as printed (decision "
                     "malayic-phonetic, reverted).")
respell(MUA, "u", "o", "_C#", "oə̯", "*-uC > oə̯", F58.format("taon", "taoə̯n"))
respell(MUA, "i", "e", "_C#", "ɛə̯", "*-iC > ɛə̯", F58.format("kulet", "kulɛə̯t"))
W.applied(DEC, "the printed phonetic forms of Table 60 are the reflexes: Seberuang *-u > ow, *-i > ey; Iban *-u > "
               "ʊu̯, *-i > ɪi̯, *-uC > ʊə̯, *-iC > ɪə̯, *-ay > ay; ɪi̯; Mualang *-uC > oə̯, *-iC > ɛə̯. The allophone "
               "rows of Figures 57-58 stay.")

DEC = "malayic-glottal"
GL = {KEN: "*-a > aʔ; a; *-u > u; (uʔ); *-i > i; (iʔ)", KND: "*-a > aʔ; a; *-u > u; uʔ; *-i > i; iʔ",
      SEB: "*-a > aʔ; a; *-u > ow; (oʔ); *-i > ey; iʔ", IBA: "*-a > aʔ; a; *-u > ʊu̯; oʔ; *-i > ɪi̯; eʔ",
      MUA: "*-a > aʔ; a; *-u > u; (oʔ); *-i > i; iʔ"}
for lid, pr in GL.items():
    r = W.find(lid, "∅", "ʔ", "V_#")
    assert r is not None and r["status"] == "sporadic" and r["decision"] == DEC, lid
    T.set(r, environment="a_#", status="regular", as_printed=pr.split("; *-u")[0],
          notes="Table 60 lists aʔ first for *-a and plain a after a semicolon ('conditioned or irregular', Smith "
                "2017a: 52): the glottal stop is the regular outcome after final *a (decision malayic-glottal, "
                "reverted by the user). In Ibanic the words without it are 'a specific set of lexemes' (Figure 60, "
                "p. 196).")
    W.put(lid, "∅", "ʔ", "[i,u]_#", S, 184, "*-u" + pr.split("; *-u")[1],
          "A glottal stop after final *u and *i in some words: listed after a semicolon in Table 60, in parentheses "
          "for some. The vowel before it is lowered in part of the words (oʔ, eʔ).", "sporadic", "", "Table 60", DEC)
    a = W.find(lid, "a", "a", "_#")
    T.set(a, notes=a["notes"].replace("The final ʔ printed in the table is entered as an inserted glottal stop.",
                                      "The final ʔ printed in the table is entered as an inserted glottal stop, "
                                      "regular after *a (decision malayic-glottal)."))
W.applied(DEC, "aʔ is the regular reflex of *-a in Keninjal, Kendayan, Seberuang, Iban and Mualang: the inserted "
               "glottal stop is a regular row after *a and a sporadic row after *i and *u.")

# ====================================================================== Kayanic
DEC = "kayanic-held"
PK, PKM = "pkayanic", "pkmm"
assert not T.rows(L, id=PKM) and not T.rows(C, child_lect_id=PK)
PRE = re.compile(r"^Smith states this for .*?on each microgroup\.\s*")
moved = dropped = 0
for lid in ("pkayan", "pmurik", "psegmod"):
    for r in T.rows(C, child_lect_id=lid, derivation="composed"):
        if not PRE.match(r["notes"]):
            continue
        pkm = r["decision"] == "pkmm-glottal"
        tgt = PKM if pkm else PK
        if W.find(tgt, r["parent_phoneme"], r["child_phoneme"], r["environment"]) is not None:
            W.drop(r)
            dropped += 1
            continue
        if r["parent_phoneme"] == "j" and r["child_phoneme"] == "n":      # Murik-Merap: PKAY *-d > -n covers it
            W.drop(r)
            dropped += 1
            continue
        T.set(r, child_lect_id=tgt, derivation="", notes=PRE.sub("", r["notes"]).strip())
        moved += 1
assert (moved, dropped) == (16, 27), (moved, dropped)
r = W.find("pkayan", "R", "∅", "#_")
T.set(r, parent_phoneme="h", notes="Figure 10 states PMP *R- > Proto-Kayan Ø; Proto-Kayanic has *h- (Table 23), so "
                                   "this is the loss of that *h-.")
r = W.find("psegmod", "z", "c", "elsewhere")
T.set(r, parent_phoneme="j")
T.append_note(r, "Stated against Proto-Kayanic *j (PMP *z) since 21 December 2026.")
r = W.find("pmurik", "d", "n", "_#")
T.append_note(r, "PMP *-j is Proto-Kayanic *-d (Table 23), so it ends as -n too.")
for lid in ("pkayan", "psegmod"):
    r = W.find(lid, "n", "∅", "_z")
    T.set(r, environment="_j")
    T.append_note(r, "Proto-Kayanic *nj (PMP *nz).")
T.add(L, id=PKM, name="Proto-Kayan-Murik-Merap", alt_names="PKM;Proto-Kayan-Murik", type="proto-language",
      glottocode="kaya1336", parent_id=PK, clade="Kayan-Murik-Merap", inherit="assumed-unchanged",
      notes="Smith (2017a: 83-84, §2.2.4.1): Kayan and Murik-Merap closed every original final vowel with a glottal "
            "stop and lowered the high vowels before it (Table 22), which Segai-Modang did not; 'this chapter endorses "
            "the view that Proto-Kayanic developed into Proto-Kayan-Murik-Merap and Proto-Segai-Modang before PKM "
            "further diversified into PKYN and PMUR' (p. 84). Against it: the loss of the nasal in nasal-obstruent "
            "clusters, shared by Kayan and Segai-Modang but not Murik-Merap. Glottocode of Glottolog's Kayan-Murik "
            "(kaya1336: Kayanic and Murik, which has Merap as a dialect). A node since 21 December 2026 (decision "
            "kayanic-held, reverted by the user).")
T.add(NM, lect_id=PKM, system="canonical", source_id=S, page="83-84", notes="Smith's spelling.")
for lid in ("pkayan", "pmurik"):
    l = T.lect(lid)
    assert l["parent_id"] == PK
    T.set(l, parent_id=PKM)
HELD = re.compile(r"Proto-Kayanic \(Smith's Table 23, p\. 86\)( and Proto-Kayan-Murik-Merap \(section 2\.2\.4\.1\))? "
                  r"(are|is) held back as (intermediate stages|an intermediate stage); (their|its) changes are "
                  r"entered on this node \(decision kayanic-held\)\.")
for lid in ("pkayan", "pmurik", "psegmod"):
    l = T.lect(lid)
    assert HELD.search(l["notes"]), lid
    T.set(l, notes=HELD.sub("Since 21 December 2026 the changes of Table 23 (p. 86) are rows of Proto-Kayanic"
                            + (", and the final glottal stop with the lowering of the high vowels is on "
                               "Proto-Kayan-Murik-Merap" if lid != "psegmod" else "")
                            + " (decision kayanic-held, reverted).", l["notes"]))
l = T.lect(PK)
old = ("Smith (2017a: 86) finds no phonological evidence for Kayanic, so the node has no changes of its own; the "
       "shared changes stay on Proto-Kayan, Proto-Murik-Merap and Proto-Segai-Modang (decision kayanic-held).")
assert old in l["notes"]
T.set(l, notes=l["notes"].replace(old, "Its rows are Smith's (2017a: 86) Table 23, PMP against PKAY; he finds 'zero "
                                       "high quality sound changes' in it and rests the group on lexical innovations. "
                                       "Its daughters are Proto-Kayan-Murik-Merap and Proto-Segai-Modang (p. 84; "
                                       "decision kayanic-held, reverted on 21 December 2026)."))
W.applied(DEC, f"Proto-Kayanic has the {moved - 3} rows of Table 23 (they were composed on its three daughters), and "
               "pkmm Proto-Kayan-Murik-Merap (kaya1336) is a node under it with the final glottal stop and the "
               "lowering of final *i, *u; Proto-Kayan and Proto-Murik-Merap are under pkmm. Proto-Kayan *R- > Ø is "
               "restated as the loss of PKAY *h-, Proto-Segai-Modang *z > c as PKAY *j > c.")
# ====================================================================== the dropped column (PR #86)
W.applied("audit-unused-columns", "decisions.instructions is dropped from the schema and the documentation (PR #86, "
                                  "merged on 21 December 2026; the sync after it wrote cldf/decisions.csv without the "
                                  "column); lects.competes_with and allophones.system stay.")
W.finish(OUT, ARCH)
