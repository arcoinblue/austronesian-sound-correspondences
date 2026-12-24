#!/usr/bin/env python3
"""Fixes from the data audit of 24 December 2026 that need no decision, and the open decisions for the rest.

    python3 tools/batch_scripts/audit_fixes_2026_12_24/apply_edits.py cldf /tmp/out   # then copy /tmp/out/*.csv to cldf/

and bring the sheet to it with Actions > Apply a migration to the sheet (allow_append on, archive empty, no deletions).

1. Jackson (1984: 261, Table 1): the Ulithian reflex of his PTK *θ, d[θ], was missing.
2. Sneddon (1978: 62): Tonsawang *p, *t, *k are also continuants word-finally after *ə.
3. Ross (2015: 17, Table 5): the Favorlang-Babuza reflexes of *S and *x were on Poavosa only.
4. Anderbeck (2007): the vowel rows cited the consonant chart (Table 2, p. 14); the vowel chart is Table 4 (p. 16).
5. Citations: the Tfuya rows carried over from Duhtu name where the Duhtu rows were read; Teng & Ross (2010) and
   Rehg (1991) page numbers.
6. Sources: Ross (1992) volume; Adelaar (2011) volume and place; places of four theses; the series of Clark (2009);
   van den Berg (1991), Himes (2006) and Anderbeck (2007) as published.
7. Eleven open decisions (batch audit-2026-12-24).
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "reverts_2026_11_23"))
from lib import Tables  # noqa: E402

T = Tables(sys.argv[1])
C, S, A, D = "correspondences", "sources", "allophones", "decisions"


def have(tab, **kw):
    return bool(T.rows(tab, **kw))


# 1. Ulithian *θ
if not have(C, child_lect_id="ulit1238", parent_phoneme="d", source_id="jackson1984"):
    T.add(C, child_lect_id="ulit1238", parent_phoneme="d", child_phoneme="ð", environment="elsewhere", status="regular",
          source_id="jackson1984", page="261",
          notes="Jackson's PTK *θ (pp. 260-262) is the PCK *d of Bender et al. (2003a): the reflex of POC *s, *ns, *j. "
                "Jackson prints d[θ]; written ð, as in the Ulithian rows of Bender et al. (2003a) and Jackson (1986).",
          source_form="d", as_printed="PTK *θ > ULI d[θ]", locator="Table 1")

# 2. Tonsawang after *ə
OLD = "Stops initially, after *ə and after a lost member of a cluster."
NEW = ("Stops initially, after *ə medially and after a lost member of a cluster; word-finally after *ə they are "
       "continuants (p. 62; separate row).")
for r in T.rows(C, child_lect_id="tons1239", source_id="sneddon1978"):
    if OLD in r["notes"]:
        T.set(r, notes=r["notes"].replace(OLD, NEW))
for pp, cp, note in (("p", "w", "'However, following ə word-finally they have become continuants' (p. 62): *ləkəp > ləkəw 'complete'."),
                     ("t", "t͡s", "Written c. 'However, following ə word-finally they have become continuants' (p. 62)."),
                     ("k", "h", "'However, following ə word-finally they have become continuants' (p. 62).")):
    if not have(C, child_lect_id="tons1239", parent_phoneme=pp, environment="ə_#", source_id="sneddon1978"):
        T.add(C, child_lect_id="tons1239", parent_phoneme=pp, child_phoneme=cp, environment="ə_#", status="regular",
              source_id="sneddon1978", page="62", notes=note, conditioning="stated", locator="§2.3.2.3(c)")

# 3. Favorlang *S, *x
for pp, cp in (("S", "s"), ("x", "∅")):
    if not have(C, child_lect_id="favo1235", parent_phoneme=pp, source_id="ross2015"):
        T.add(C, child_lect_id="favo1235", parent_phoneme=pp, child_phoneme=cp, environment="elsewhere", status="regular",
              source_id="ross2015", page="17", notes="Label in the source: Favorlang-Babuza.", system="Ross",
              locator="Table 5")

# 4. Anderbeck's vowel chart
n4 = 0
for r in T.rows(C, source_id="anderbeck2007", locator="§2.2.1, Table 2", page="14"):
    if r["parent_phoneme"] in ("a", "i", "u", "ə") and r["parent_phoneme"] == r["child_phoneme"]:
        T.set(r, locator="§2.2.2, Table 4", page="16")
        n4 += 1

# 5. Citations
duhtu = {}
for r in T.rows(C, child_lect_id="duht1237", source_id="tsuchida1976"):
    duhtu.setdefault((r["parent_phoneme"], r["child_phoneme"], r["environment"]), r)
    duhtu.setdefault((r["parent_phoneme"], r["child_phoneme"]), r)
    duhtu.setdefault(r["parent_phoneme"], r)
n5 = 0
for r in T.rows(C, child_lect_id="tfue1237", source_id="tsuchida1976"):
    if r["via_source_id"]:
        continue
    d = (duhtu.get((r["parent_phoneme"], r["child_phoneme"], r["environment"]))
         or duhtu.get((r["parent_phoneme"], r["child_phoneme"])) or duhtu.get(r["parent_phoneme"]))
    assert d and d["via_source_id"] == "shibata2025", r
    T.set(r, via_source_id="shibata2025", via_page=d["via_page"],
          via_note="As the Duhtu row from which this row is carried over, which was read in Shibata (2025).")
    n5 += 1
r = T.corr("ca4cf8ba2ae")
assert r["source_id"] == "tengross2010"
T.set(r, via_note="Shibata cites pp. 410-413, which lie outside the article (Oceanic Linguistics 49(2): 543-558 in his "
                  "own reference list); the page has not been checked against the original.")
for r in T.rows(A, source_id="rehg1991", lect_id="pmc"):
    if r["page"] == "38" and r["via_page"] == "38":
        T.set(r, page="")

# 6. Sources
def src(i, **kw):
    T.set(T.one(S, id=i), **kw)


src("ross1992", volume="31",
    notes="Consulted directly on 22 November 2026 in the JSTOR copy: volume, issue and pages confirmed (Oceanic "
          "Linguistics 31(1), Summer 1992, 23-64). Its PAn reconstruction is still entered from the summary in Shibata "
          "(2025: 36-38). Table 2 (Formosan evidence, pp. 26-27) is entered for eight lects (decision ross1992-table2); "
          "its Proto-Tsou and PMP columns and Table 3 (PAn, PMP, western MP languages and POc, p. 28) are not entered. "
          "Bibliographic details first taken from the reference list of Shibata (2025).")
src("adelaar2011", volume="30", place="Berlin")
src("jackson1983", place="Honolulu")
src("hughes2020b", place="New York")
src("pan2012", place="Cairns")
src("hsin2000", place="Storrs")
src("clark2009", series="Pacific Linguistics 603")
src("vandenberg1991", publisher="Badan Penyelenggara Seri NUSA, Universitas Katolik Indonesia Atma Jaya",
    notes="Consulted directly on 24 December 2026 (the second half through OCR). Container, series, publisher and pages "
          "are not printed on the PDF; they are as given on the author's site (bahasamuna.org, Various linguistic "
          "articles, no. 4), checked on 24 December 2026.")
src("himes2006",
    container_title="Paper presented at the Tenth International Conference on Austronesian Linguistics, Puerto Princesa "
                    "City, Palawan, 17-20 January 2006",
    notes="Consulted directly on 24 December 2026 (PDF of the conference paper, 23 pp.; no venue or date is printed on "
          "it). Venue and date from Glottolog (reference 130643), checked on 24 December 2026.")
src("anderbeck2007", pub_type="article", container_title="Studies in Philippine Languages and Cultures", volume="16",
    pages="41-165",
    notes="Published in 2007 in Studies in Philippine Languages and Cultures 16 (ed. David Mead), pp. 41-165 (details from "
          "the Austronesian Basic Vocabulary Database, checked on 24 December 2026). Consulted directly on 24 December "
          "2026 in the copy presented at the Tenth International Conference on Austronesian Linguistics (January 2006), "
          "paginated 1-115: page numbers are those of that copy, not of the journal (decision audit-reprint-pages). "
          "Read: §§2, 3 and 5. Data: lists by Walker and the SIL survey lists.")

# 7. Decisions
BATCH = "audit-2026-12-24"
DEC = [
    ("audit-tontemboan-dialects",
     "Sneddon (1978: 43-46) separates the Matana'i and Makela'i dialects of Tontemboan: *b after a vowel is Mtn w, Mkl ʔb; "
     "*d between vowels Mtn r, Mkl d; final *d Mtn r, Mkl d or ʔd; final *h lost in Mtn, ʔ in Mkl. The rows are on one "
     "lect, as alternatives with 'no firm rules'. Do the two dialects get lects of their own?",
     "Not yet: one lect, the dialects named in the notes only. The standing rule (identifiable sub-dialects get their own "
     "lects) says yes; Sneddon warns that his sources do not always separate them (p. 44).",
     "1. Two dialect lects under Tontemboan, sharing its Glottocode. 2. One lect with the `variety` column filled.",
     "sneddon1978", "43-46"),
    ("audit-cluster-inventory-retentions",
     "Anderbeck (2007) gives one phoneme chart for the whole Lampungic cluster (Tables 2 and 4, pp. 14, 16). It is cited "
     "for 298 identity rows (*p > p ...) in the 23 varieties, with `derivation` blank. How are these entered?",
     "Left as they are; only the locator of the 68 vowel rows was corrected (Table 4, p. 16).",
     "1. Mark the rows `implied-retention`. 2. Delete them and set `inherit` on the varieties, so the build generates them.",
     "anderbeck2007", "14, 16"),
    ("audit-pshwng-ts",
     "Proto-SHWNG has *t > *s / _*i (Kamholz 2024: 181, change 4), a merger with *s. Kamholz (2014: 48-49) says the "
     "palatalised *t was still distinct from *s (*ts): Moor has siné, not tiné, although *s > t there, and Gebe and Buli "
     "have hñ-. The 2014 rows of Moor, Ambel, Biga, Gebe and others therefore name Proto-SHWNG *t before *i, which the "
     "Proto-SHWNG row has turned into *s. Which stage is entered?",
     "Both left as they are: the Proto-SHWNG row as Kamholz (2024) prints it, the language rows as Kamholz (2014) states them.",
     "1. A Proto-SHWNG phoneme *ts (*t > *ts / _*i, after Kamholz 2014), with the languages' reflexes stated against it. "
     "2. Keep *t > *s and restate the 2014 rows against Proto-SHWNG *s, with Moor s as an exception.",
     "kamholz2014", "48-49"),
    ("audit-reprint-pages",
     "307 rows cite the pages of a reprint or of an author's copy, while the source record has the original's page range: "
     "Li 1977, 1979, 1981, 1988, 2003, 2004 (Selected papers, 2004), Biggs 1965 (2004 reprint), Chen et al. 2022 "
     "(online-first copy), François 2009 (author's PDF); also Anderbeck 2007 (the 2006 conference copy, 650 rows). The "
     "site prints 'Li (1977: 588)' beside pages 1-92. How are such pages shown?",
     "Left as they are; the source notes explain the pagination.",
     "1. A column on `sources` for the copy that was read (reprint and its pages), shown with the citation. "
     "2. Convert the page numbers to the original's. 3. Cite the reprint as the source and the original in the notes.",
     "", ""),
    ("audit-zorc-u-o",
     "Zorc's Table 55 gives *ə > u/o for eleven dialects (Bulalakawnon to Capiznon). A slant line separates "
     "phonologically conditioned variants (p. 204). They are entered as two reflexes with unknown conditions (22 rows).",
     "Left as they are.",
     "One reflex u with [o] as an allophone in the `allophones` tab, with the condition from Zorc's chapter 3.",
     "zorc1977", "203-204"),
    ("audit-zorc-schwa-value",
     "Zorc (1977, §8.5) says that *ə is kept as a high back unrounded vowel in Kinaray-a, Pandan, Gimaras, Kuyonon, "
     "Semirara and parts of Cebuano, Boholano, Northern Samar, Samar-Leyte and Surigaonon. The rows have ə.",
     "Left as ə.",
     "Write the reflex ɯ (or ɨ) in these attested lects, with ə as the source form.",
     "zorc1977", "§8.5"),
    ("audit-lateral-flap-symbol",
     "The retroflex lateral flap of Sangir and Tonsawang is written 𝼈 (U+1DF08, Unicode 14), which most fonts lack "
     "(five correspondences, one allophone).",
     "Left as it is.",
     "Write ɭ̆ (retroflex lateral with the extra-short mark), or bundle a font that has the character.",
     "sneddon1984", ""),
    ("audit-marck-thy",
     "Four rows from Marck (2000: 23-24) have the orthographic reflexes thy (Pukapuka) and hy (North Auckland Māori, Moriori); the "
     "source gives no phonetic value. Attested lects are written in IPA.",
     "Left as printed.",
     "Find the values in a description of each language and respell, keeping thy and hy in `source_form`.",
     "marck2000", "23-24"),
    ("audit-source-conflicts",
     "For 48 lect and phoneme pairs two sources give different regular reflexes (Pulo-Annan *f: f in Jackson 1984, ð in "
     "Jackson 1986 and Bender et al. 2003a; both as printed). The site lists both without comment.",
     "Nothing changed.",
     "A mark on the phoneme page where the sources disagree (code), or a note on each pair (data).",
     "", ""),
    ("audit-pl-publisher",
     "Books and chapters of Pacific Linguistics have the publisher 'Pacific Linguistics' in 36 source records and 'The "
     "Australian National University' in 13 (Zorc 1977 among them).",
     "Left as they are.",
     "One form for all, for example 'Pacific Linguistics'.",
     "", ""),
    ("audit-as-printed",
     "`as_printed` is blank in 38% of the correspondences, and in nearly all 4,700 rows of the two batches of 24 December "
     "2026, which were not compared row by row with the page images. Is it filled in afterwards?",
     "Not filled in.",
     "Fill it for the December batches while comparing each table with the page image; or require it for new batches only.",
     "", ""),
]
for i, q, chosen, alt, source, page in DEC:
    if not have(D, id=i):
        T.add(D, id=i, batch=BATCH, question=q, chosen_reading=chosen, alternatives=alt, status="open", source_id=source,
              page=page)

if len(sys.argv) > 2:
    print(T.write(sys.argv[2]), "vowel locators:", n4, "Tfuya rows:", n5)
