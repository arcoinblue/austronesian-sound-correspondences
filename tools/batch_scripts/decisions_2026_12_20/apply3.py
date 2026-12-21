"""Two decisions that need a source, read from the PDFs in Downloads/austdic on 20 December 2026.

    python3 tools/batch_scripts/decisions_2026_12_20/apply3.py cldf /tmp/out   # then copy /tmp/out/*.csv to cldf/

1. jackson1986-composition (confirmed; the user's comment: 'prioritize Bender et al; add Mapian as a lect'):
   the MAP row of Jackson (1986), Table 1 (pp. 202-203), read from the page images.
2. audit-s1-not-entered (reverted), first half: Marck's (2000) sporadic changes that Walworth (2014)
   questions get her objection and page in their notes (status still sporadic: see below). Li's (1985)
   Table 2 is still owed.
Appends one lect and 24 rows; changes 10 rows and 2 decisions in place. No row is deleted.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "reverts_2026_11_23"))
from lib import Tables  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
T = Tables(SRC)
C, L, D = "correspondences", "lects", "decisions"

# ---------------------------------------------------------------- 1. Mapian
T.add(L, id="mapi1250", name="Mapian", alt_names="Mapia;MAP", type="language", glottocode="mapi1250", iso639_3="mpy",
      parent_id="pck", tree_parent="nuclear-trukic", region="Mapia Atoll, Papua, Indonesia",
      latitude="0.908889", longitude="134.304722",
      orthography_note="Jackson's (1986) letters, with ṅ = ŋ ('a velar nasal', n. 21) and tʸ = tʲ. He does not "
                       "state the values of b, g, c, j and v: they are kept as printed (g as ɡ).",
      notes="The MAP row of Jackson (1986: 202-203, Table 1), consonants only; the cells for PMC *T and for POC *y "
            "are printed '(?)' and are not entered. Entered on the user's comment on decision "
            "jackson1986-composition ('add Mapian as a lect'). Under Nuclear Trukic as in Glottolog 5.4, whose "
            "Glottocode, ISO code and coordinates these are.")
BASE = "Stated against PMC (Table 1); restated against the immediate parent through the rows of Bender et al. (2003a)."
UNK = "conditions unknown"
N42 = ("'PMC *t is reflected as MAP t before word-final *a which is deleted and as MAP tʸ or j before *a elsewhere; "
       "it is lost before other historical word-final vowels and reflected as MAP h before non-low vowels which "
       "are retained' (n. 42).")
N21 = "'MAP ṅ is a velar nasal; MAP m occurs in final position' (n. 21)."
ROWS = [  # parent (PCK), child, environment, as printed, source form, extra note
    ("f", "f", UNK, "*f > f,v", "", ""), ("f", "v", UNK, "*f > f,v", "", ""),
    ("p", "p", "elsewhere", "*p > p", "", ""),
    ("pʷ", "b", UNK, "*pw > b,∅", "", ""), ("pʷ", "∅", UNK, "*pw > b,∅", "", ""),
    ("k", "ɡ", UNK, "*k > g,k", "g", "No footnote; Woleaian and Ulithian have g, kk, single and geminate (n. 18)."),
    ("k", "k", UNK, "*k > g,k", "", "No footnote; Woleaian and Ulithian have g, kk, single and geminate (n. 18)."),
    ("m", "m", "elsewhere", "*m > m", "", ""),
    ("mʷ", "ŋ", "elsewhere", "*mw > ṅ,m²¹", "ṅ", N21), ("mʷ", "m", "_#", "*mw > ṅ,m²¹", "", N21),
    ("n", "n", "elsewhere", "*n > n", "", ""),
    ("ñ", "∅", "elsewhere", "*ñ > ∅", "", ""),
    ("ŋ", "ŋ", "elsewhere", "*ŋ > ṅ", "ṅ", N21),
    ("l", "l", "elsewhere", "*l > l", "", ""), ("r", "r", "elsewhere", "*r > r", "", ""),
    ("c", "c", UNK, "*c > c,t", "", "The value of c is not stated."), ("c", "t", UNK, "*c > c,t", "", ""),
    ("t", "t", "_a# (the *a deleted)", "*t > t,tʸ,j,h,∅⁴²", "", N42),
    ("t", "tʲ", "_a, not word-final", "*t > t,tʸ,j,h,∅⁴²", "tʸ", N42 + " tʸ and j alternate in this environment."),
    ("t", "j", "_a, not word-final", "*t > t,tʸ,j,h,∅⁴²", "", N42 + " tʸ and j alternate in this environment; the "
                                                              "value of j is not stated."),
    ("t", "∅", "_V#, V not *a", "*t > t,tʸ,j,h,∅⁴²", "", N42),
    ("t", "h", "_V[-low], the vowel retained", "*t > t,tʸ,j,h,∅⁴²", "", N42),
    ("d", "t", "elsewhere", "*d > t; *z > t", "", ""),
    ("w", "v", "elsewhere", "*w > v(?)", "", "Printed with a query: 'v(?)'."),
]
for par, ch, env, pr, sf, extra in ROWS:
    T.add(C, child_lect_id="mapi1250", parent_phoneme=par, child_phoneme=ch, environment=env, status="regular",
          source_id="jackson1986", page="202-203", notes=(BASE + " " + extra).strip(), derivation="composed",
          source_form=sf, as_printed=pr, locator="Table 1", decision="jackson1986-composition")
d = T.one(D, id="jackson1986-composition")
T.append_note(d, "20 December 2026: the user's comment carried out. Mapian (mapi1250) is a lect under Proto-Chuukic "
                 "with the 24 rows of the MAP row of Table 1, read from the page images. 'Prioritize Bender et al.': "
                 "Jackson's rows are already restated through Bender et al.'s chain and stand beside theirs; nothing "
                 "else was changed.")

# ---------------------------------------------------------------- 2. Walworth (2014) on Marck's sporadic changes
W = "Walworth (2014: {p}) questions this change: {why}"
MARKS = {  # lexical_scope prefix -> (lects that carry the row, page, reason)
    "*kumi 'strangle'": (("pce", "pta"), "261-262", "no Central Eastern language shows *kumu, and Mangarevan, "
                         "Marquesan, Rarotongan and Tuamotuan kukumi and Hawaiian ʻumi continue *kumi."),
    "*taiti": (("pmq",), "264-265", "teiti 'baby' is also found in Rapa Iti (her field notes, 2013)."),
    "*tao-kete": (("pmq",), "264-265", "Penrhyn has tookete 'brother-in-law'."),
    "*tua-ngaqane": (("pmq",), "264-265", "Māori and Tuamotuan, both 'Tahitic', have tungane."),
    "*mutie": (("pta",), "265", "Mangarevan has matie 'green'."),
    "*nonu": (("pta",), "265", "Marquesan and Mangarevan have nono."),
    "*tufunga": (("pta",), "265", "Hawaiian kahuna shows it too; Marck (2000: 134) takes that as a loan from "
                 "Tahitian, which she finds cannot be shown."),
    "*toko-mauru": (("pta",), "265", "Hawaiian has mauli-ʻawa 'hiccup'."),
    "*tanga-a-mimi": (("pta",), "265-266", "Mangarevan tungamimi and Marquesan tuʻumimi point to *a > *o in "
                      "Proto-Central East Polynesian already; Rapa Nui keeps *taŋaamimi."),
}
GENERIC = "Walworth (2014: 265-266) finds this change also in Marquesic languages, or finds no eviden"
n = 0
for scope, (lects, page, why) in MARKS.items():
    for lid in lects:
        r = T.one(C, child_lect_id=lid, source_id="marck2000", lexical_scope=scope)
        assert r["status"] == "sporadic", r["id"]
        notes = r["notes"]
        if notes.startswith(GENERIC):     # the general sentence of an earlier session, replaced by the specific one
            notes = ""
        # The status stays sporadic: in a stated-unchanged lect a disputed row counts as a statement of the
        # phoneme's fate and stops its retention (Proto-Marquesic *a, Proto-Tahitic *u would lose their X > X rows).
        T.set(r, notes=notes)
        T.append_note(r, "Disputed. " + W.format(p=page, why=why))
        n += 1
assert n == 10, n
d = T.one(D, id="audit-s1-not-entered")
T.append_note(d, "20 December 2026: first half carried out. Ten rows of Marck (2000) say 'Disputed' in their notes, "
                 "with Walworth's page and reason; their status is still sporadic, because the build stops the "
                 "retention of a phoneme of a stated-unchanged lect whose only rows are disputed (to change with "
                 "the build, then the status). The rows: PCE *kumi > *kumu (and its copy on Proto-Tahitic), Proto-Marquesic *teiti, "
                 "*to-kete, *tu-ngaane, Proto-Tahitic *matie, *nono, *tahunga, *toko-mauri, *tonga-a-mimi. Her "
                 "other questioned etyma (*here, *muko; *kimi, *aruhe, *waele) are not rows. Still owed: Li's "
                 "(1985) Table 2, which is in Li (2004), Selected papers.")
for tab, s in T.write(OUT).items():
    if any(s.values()):
        print(f"{tab}: {s['modified']} modified in place, {s['deleted']} deleted, {s['appended']} appended")
