#!/usr/bin/env python3
"""Mead (1998), Proto-Bungku-Tolaki."""
from common import B, DAY, same, write

b = B("mead1998")
b.source(id="mead1998", author="Mead, David", year="1998", title="Proto-Bungku-Tolaki: Reconstruction of its phonology and aspects of its morphosyntax", kind="comparative", pub_type="thesis",
         place="Houston, TX", publisher="Rice University dissertation", notes=f"Consulted directly on {DAY} (UMI scan 9827423, read by OCR; tables from the page images; pp. 9-120).")
P, W, WC, IN, E_ = "pbungkutolaki", "pwbungkutolaki", "pwcbungkutolaki", "pibungkutolaki", "pebungkutolaki"
INH = dict(inherit="assumed-unchanged", inherit_source_id="mead1998")
OR = "Mead writes q for the glottal stop, ng for the velar nasal and mp, nt, ngk, mb, nd, ngg, ns for the prenasalised units; e and o are mid vowels."
b.lect(id=P, name="Proto-Bungku-Tolaki", alt_names="PBT", type="proto-language", glottocode="bung1268", parent_id="pecel", clade="Bungku-Tolaki", region="Southeastern Sulawesi", orthography_note=OR,
       notes="Inventory: Table 17 (p. 94). Mead states the changes from PMP; they are given here against Proto-Eastern Celebic of Grimes & Edwards (2026), with PMP named where Proto-Celebic has merged what Mead keeps apart. Final *p, *t, *k and *q fall together, as do the final nasals and perhaps the rest (Table 14, p. 79): his cover symbols -Q, -N and -D are not entered.")
b.canon(P, "94", "Mead's symbols, with ʔ for his q, ᵐp etc. for mp etc.")
PINV = "p t k ʔ b d ɡ s h m n ŋ l r w R y i e a o u"
PN = "ᵐp ⁿt ᵑk ᵐb ⁿd ᵑɡ ⁿs"
b.inv(P, "94", PINV + " " + PN, sym={"ʔ": "q", "ɡ": "g", "ŋ": "ng", "ᵐp": "mp", "ⁿt": "nt", "ᵑk": "ngk", "ᵐb": "mb", "ⁿd": "nd", "ᵑɡ": "ngg", "ⁿs": "ns"}, proto=True,
      notes={"R": "Medially before *a and finally; h in West Coast languages, r in Interior ones, otherwise lost with fronting of the preceding vowel (pp. 58-60).", "y": "Before *u and finally only (pp. 61-64).", "w": "A bilabial fricative or approximant in the daughters.", "ᵑɡ": "Rare (p. 109)."})
NU = "The nasal and the stop form a prenasalised unit; the nasal assimilates (p. 33)."
b.rows(P, "32-33", "p > ᵐp / nasal_ # " + NU + "\nt > ⁿt / nasal_ # " + NU + "\nk > ᵑk / nasal_ # " + NU + "\nb > ᵐb / nasal_ # " + NU + "\nd > ⁿd / nasal_ # " + NU + "\ns > ⁿs / nasal_ # " + NU + "\n" + same("p t k m n ŋ l a o u i e"), locator="§2.1, Table 9")
b.rows(P, "32-33", "ɡ > ᵑɡ / nasal_ # " + NU + "\nɡ > ɡ # Against *g > *k in Proto-Celebic; there is a cross-over between *k and *g (§2.1.8).", locator="Table 9; §2.1.8", parent="pmp")
b.rows(P, "33-35", "q > 0 / #_\nq > ʔ", locator="§2.1.2")
b.rows(P, "35-41", "b > w / V_V\nb > b / #_ @sporadic # Both reflexes are found initially; the strong one is preferred where a prefix with a nasal was frequent.\nb > w / #_", locator="§2.1.3")
b.rows(P, "41-44", "s > s / ?\ns > h / ? # No condition for the split is apparent.", locator="§2.1.4")
b.rows(P, "44-47", "w > h / #_\nw > 0", locator="§2.1.5")
b.rows(P, "48-50", "r > r # From PMP *d and *r; a few exceptions with *d.\nd > d / ? @sporadic # Nine or so items, partly loans (p. 49).", locator="§2.1.6", parent="")
b.rows(P, "50-53", "j > s # Proto-Celebic *j is PMP *z.", locator="§2.1.7")
b.rows(P, "55", "ñ > n", locator="§2.1.9")
b.rows(P, "58-60", "R > 0 / #_ # With fronting of the next vowel.\nR > 0 / next to *i\nR > R / _a\nR > R / _#\nR > 0", locator="§2.1.11")
b.rows(P, "58-59", "a > e / #R_\nu > i / #R_ # *Rusuk > *ihuQ 'rib'.", locator="§2.1.11")
b.rows(P, "61-64", "y > y / _u\ny > y / _#\ny > 0 # Medially, after fronting *a and *ə (Proto-Eastern Celebic *o) to e.", locator="§2.1.12, §2.1.13")
b.lect(id=W, name="Proto-Western Bungku-Tolaki", alt_names="PWBT", type="proto-language", glottocode="west2566", parent_id=P, clade="Western Bungku-Tolaki", inherit_page="118", **INH, notes="Mead (1998: 117-118), innovations (a).")
b.canon(W, "118", "No separate symbols; those of the parent.")
b.rows(W, "80, 104-105, 118", "a > o / _#\nu > o / _ʔ#", locator="§§2.3.2, 3.2.1-3.2.2")
b.lect(id=WC, name="Proto-West Coast Bungku-Tolaki", type="proto-language", glottocode="west2567", parent_id=W, clade="West Coast Bungku-Tolaki", inherit_page="118", **INH, notes="Mead (1998: 117-118), innovations (c). *ns > *s is only a weak argument, because it recurs elsewhere.")
b.canon(WC, "118", "No separate symbols; those of the parent.")
b.rows(WC, "108-114, 118", "R > h / V_V\nR > 0 / _#\nᵐp > ᵐb\nⁿt > ⁿd\nᵑk > ᵑɡ\nⁿs > s\ny > 0\na > e / _y # *y is lost with fronting.\no > e / _y # *y is lost with fronting.", locator="§§3.2.5-3.2.10")
b.lect(id=IN, name="Proto-Interior Bungku-Tolaki", type="proto-language", glottocode="inte1258", parent_id=W, clade="Interior Bungku-Tolaki", inherit_page="118", **INH, notes="Mead (1998: 117-118), innovations (d); *a > *e and antepenultimate *i > *u are shared by Padoe and Mori Atas (pp. 105-107). There are no data on Tomadino in chapter 3.")
b.canon(IN, "118", "No separate symbols; those of the parent.")
b.rows(IN, "105-107, 111, 114-115, 118", "t > s / _[i,u]\nⁿt > ⁿs / _[i,u]\nR > r / V_V\nR > i / _#\ny > i / _#\ny > 0\na > e / after a syllable with *i or *u # Later than final *a > *o.\ni > u / antepenultimate syllable, next to a labial or before a syllable with *u # Regular in these languages, sporadic elsewhere.", locator="§§3.2.3-3.2.10")
b.lect(id=E_, name="Proto-Eastern Bungku-Tolaki", type="proto-language", glottocode="east2489", parent_id=P, clade="Eastern Bungku-Tolaki", inherit_page="118", **INH, notes="Mead (1998: 117-119), innovations (b). Mead doubts the unity of the eastern languages, which may be a former dialect chain (p. 119).")
b.canon(E_, "118", "No separate symbols; those of the parent.")
FR = "*R and *y are lost with fronting of the preceding vowel."
b.rows(E_, "114-115, 118", "R > 0 # Presumably through *y.\ny > 0\n" + "\n".join(f"{v} > {w} / _{c} # {FR}" for c in "Ry" for v, w in (("a", "e"), ("o", "e"), ("u", "i"))), locator="§§3.2.9-3.2.10")
b.lect(id="east-coast-bungku-tolaki", name="East Coast Bungku-Tolaki", type="group", glottocode="east2490", parent_id=E_, notes="Mead (1998: 118): a new set of free pronouns in *o- plus the genitive pronoun; no sound change.")
LANG = [("Tolaki", "tola1247", "lbw", WC, ""), ("Waru", "waru1266", "wru", WC, ""), ("Rahambuu", "raha1237", "raz", WC, ""), ("Kodeoha", "kode1237", "vko", WC, ""),
        ("Mori Atas", "mori1269", "mzq", IN, ""), ("Tomadino", "toma1248", "tdi", IN, ""), ("Moronene", "moro1287", "mqn", E_, ""),
        ("Mori Bawah", "mori1268", "xmz", E_, "ec"), ("Bungku", "bung1269", "bkz", E_, "ec"), ("Wawonii", "wawo1239", "wow", E_, "ec"), ("Kulisusu", "kuli1254", "vkl", E_, "ec"),
        ("Koroni", "koro1311", "xkq", E_, "ec"), ("Taloki", "talo1252", "tlk", E_, "ec"), ("Bahonsuai", "baho1237", "bsu", E_, "ec")]
NT = {"Tolaki": "The Watu and Karunsi'e dialects of Mori Bawah show a West Coast substratum (pp. 119-120).", "Moronene": "Dialects: Rumbia-Poleang, Tokotu'a. Mead's Southwest branch.", "Mori Bawah": "The Watu and Karunsi'e dialects have a West Coast substratum, with relics of final *-a > o (p. 119).", "Kulisusu": "Younger speakers level the alternation of t and t͡ʃ (pp. 112-113)."}
OL = "Mead writes w for β, ng for ŋ, g for ɡ, ' for ʔ and c for t͡ʃ."
for n, gc, iso, par, t in LANG:
    b.lect(id=gc, name=n, type="language", glottocode=gc, iso639_3=iso, parent_id=par, tree_parent="east-coast-bungku-tolaki" if t else "", region="Southeastern Sulawesi", orthography_note=OL, inherit_page="15-23, 108-115", **INH, notes=NT.get(n, ""))
C = {n: gc for n, gc, *_ in LANG}
C["Padoe"] = "pado1242"
STD, V = "p t k ʔ b d ɡ β s h m n ŋ l r", "i e a o u"
VL, VD = "ᵐp ⁿt ᵑk", "ᵐb ⁿd ᵑɡ"
SY = {"ɡ": "g", "β": "w", "ᵑɡ": "ŋg", "ᵑk": "ŋk", "ᵐp": "mp", "ⁿt": "nt", "ᵐb": "mb", "ⁿd": "nd", "ⁿs": "ns", "ʔ": "'"}
LN = "In loans; adopted with borrowings."
for n in ("Wawonii", "Mori Bawah", "Mori Atas"):
    b.inv(C[n], "18", f"{STD} {VL} {VD} ⁿs {V}", sym=SY)
b.inv(C["Padoe"], "18", f"{STD} {VL} {VD} {V}", sym=SY, notes={"s": "Also from *ns, in all dialects but the western one (pp. 18, 110)."})
b.inv(C["Tolaki"], "19", f"{STD} {VD} {V}", sym=SY)
b.inv(C["Kodeoha"], "19", f"{STD} {V}", sym=SY)
b.inv(C["Bungku"], "20", f"{STD} {VL} {VD} ⁿs ⁿt͡ʃ ⁿd͡ʒ t͡ʃ d͡ʒ {V}", sym=SY, notes={k: LN for k in ("ⁿt͡ʃ", "ⁿd͡ʒ", "t͡ʃ", "d͡ʒ")})
b.inv(C["Kulisusu"], "21", f"{STD} ɓ ɗ d̪ {VL} {VD} ⁿs ⁿt͡ʃ ⁿd͡ʒ t͡ʃ d͡ʒ {V}", sym=SY, notes={"d͡ʒ": LN, "ⁿd͡ʒ": LN})
b.inv(C["Moronene"], "22", f"p t k ʔ b d ɡ β s h m n ŋ r ɽ {VL} {VD} {V}", sym=dict(SY, ɽ="l"), notes={"ɽ": "The continuation of *l."})
for n in ("Tolaki",):
    b.allo(C[n], "b", "ɓ", "free variation", "19", "The voiced stops may be imploded."); b.allo(C[n], "d", "ɗ", "free variation", "19", "The voiced stops may be imploded.")
b.allo(C["Bungku"], "β", "ɸ", "frequent variant", "20", "Often written f.")
for a, o in (("k", "t͡ʃ"), ("ᵑk", "ⁿt͡ʃ"), ("ɡ", "d͡ʒ"), ("ŋ", "ɲ"), ("ɽ", "lʲ")):
    b.allo(C["Moronene"], a, o, "after i", "23, 113", "A phonemic contrast is developing where the i is lost." if a == "k" else "")
FINALS = "\n".join(f"{x} > 0 / _#" for x in "ʔ n ŋ l".split())
for n in C:
    if n in ("Padoe", "Tomadino", "Waru", "Rahambuu", "Koroni", "Taloki", "Bahonsuai"):
        continue
    b.rows(C[n], "72, 79", FINALS, locator="§2.3", notes="All final consonants are lost in the modern languages.")
    moro = n == "Moronene"
    b.rows(C[n], "18-23", "w > β\n" + ("l > ɽ\n" if moro else ""), locator="§1.5")
b.rows(C["Tolaki"], "63, 115", "y > s / _u @sporadic # Beside zero with fronting; the change of *y is stated for the branch.", locator="§3.2.10", parent=W)
b.rows(C["Tolaki"], "108", "ⁿd > n / ? @sporadic # Five items, only from *nd, not from *nt.", locator="§3.2.5")
b.rows(C["Kodeoha"], "19, 108-109", "ᵐb > b\nⁿd > d\nᵑɡ > ɡ", locator="§3.2.5")
b.rows(C["Kulisusu"], "111-113", "t > t͡ʃ / _[i,u]\nⁿt > ⁿt͡ʃ / _[i,u]", locator="§3.2.7")
DIA = "Landawe and Tulambatu dialects only; perhaps still an allophone."
b.rows(C["Bungku"], "111-112", f"t > t͡ʃ / _[i,u] @sporadic # {DIA}\nⁿt > ⁿt͡ʃ / _[i,u] @sporadic # {DIA}", locator="§3.2.7")
b.rows(C["Moronene"], "110-111", "ⁿs > s # Rumbia-Poleang dialect; the Tokotu'a dialect keeps ns.", locator="§3.2.6")
b.rows(C["Mori Atas"], "108-110", "ᵑk > ᵑɡ / ? @sporadic # Lexical diffusion (Table 20).\nⁿd > n / ? @sporadic # Two items.", locator="§3.2.5")
LATER = {"pado1242": (IN, "18, 72, 108-111", "w > β\n" + FINALS + "\nⁿs > s # In all dialects but the western one.\nᵑk > ᵑɡ / ? @sporadic # Lexical diffusion (Table 20).\nⁿd > n / ? @sporadic # Two items.")}
if __name__ == "__main__":
    b.dec("mead1998-node", "Mead derives Proto-Bungku-Tolaki from PMP. Which stage is its predecessor in the sheet?",
          "Proto-Eastern Celebic (Grimes & Edwards 2026), whose changes *ə > o, *-iq > *-eq and antepenultimate *a > o Mead states for Proto-Bungku-Tolaki. PMP is named for *g, which Proto-Celebic (Zobel 2020) has as *k.",
          "PMP directly, with Mead's rows as printed.", "32-73")
    b.dec("mead1998-finals", "Table 14 (p. 79) gives Proto-Bungku-Tolaki five contrasts in final position, three of them mergers with cover symbols (-Q, -N, -D).",
          "In the note only; Mead calls the analysis provisional. The final consonants are entered as lost in the languages.", "Enter -Q, -N and -D as phonemes.", "74-79")
    write("mead1998-bungku-tolaki", b.t, """# mead1998-bungku-tolaki

**Source.** Mead, David. 1998. *Proto-Bungku-Tolaki: Reconstruction of its phonology and aspects of its morphosyntax*. Rice University dissertation. Read from the scan by OCR, the tables from the page images.

**Entered.** Proto-Bungku-Tolaki with its inventory and changes; four lower proto-languages; fourteen languages, with the inventories of Tables 2-7 and the changes of §3.2; the inventory of Padoe.

**After the merge.** `apply_edits.py` moves Padoe, which is in the sheet, under Proto-Interior Bungku-Tolaki with its rows.

**Not entered.** The cover symbols for final consonants; irregular vowel changes (§§2.2.4, 3.2.4); vowel lengthening (§3.2.11); morphology.
""")
