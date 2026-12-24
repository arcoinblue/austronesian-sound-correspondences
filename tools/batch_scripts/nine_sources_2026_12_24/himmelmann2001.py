#!/usr/bin/env python3
"""Himmelmann (2001), Sourcebook on Tomini-Tolitoli languages: segment inventories (§3.4)."""
from common import B, DAY, write

b = B("himmelmann2001")
b.source(id="himmelmann2001", author="Himmelmann, Nikolaus P.", year="2001", title="Sourcebook on Tomini-Tolitoli languages: General information and word lists", kind="comparative", pub_type="book",
         place="Canberra", publisher="Pacific Linguistics", series="Pacific Linguistics 511", notes=f"Consulted directly on {DAY} (§§1-3, pp. 1-85; the word lists only for the letters that occur).")
b.lect(id="tomini", name="Tomini", type="group", glottocode="tomi1242", parent_id="pgecel", notes="Himmelmann (2001: 19-20) divides the languages into a northern and a southern group, in part on geographic grounds, and leaves the relation to Tolitoli open. No proto-language is reconstructed.")
b.lect(id="northern-tomini", name="Northern Tomini", type="group", glottocode="nort2897", parent_id="pgecel", tree_parent="tomini", notes="Himmelmann (2001: 19-20): tentative.")
b.lect(id="southern-tomini", name="Southern Tomini", type="group", glottocode="sout2925", parent_id="pgecel", tree_parent="tomini", notes="Himmelmann (2001: 19-20): tentative.")
b.lect(id="tolitoli", name="Tolitoli", type="group", glottocode="toli1244", parent_id="pcel", notes="Himmelmann (2001: 19-20): Totoli and Boano. Glottolog keeps the group apart from Celebic; placing it under Proto-Celebic follows the name Tomini-Tolitoli, not a demonstrated subgroup.")
OR = "Himmelmann writes ' for ʔ, ng for ŋ, ny for ɲ, y for j and j for the palatal stop ɟ."
GL = {"Totoli": "no", "Balaesang": "no"}
L_ = [  # name, alt, code, iso, group, language, labial fricative, note
    ("Totoli", "", "toto1304", "txe", "tolitoli", "", "", "No phonemic glottal stop; non-phonemic glottals after final vowels are very frequent (p. 75). Two identical CV syllables may be reduced to a geminate: kuku > kku 'foot' (p. 71)."),
    ("Boano", "Bolano", "boan1243", "bzl", "tolitoli", "", "", "Many glottal stops appear to be non-etymological (p. 76). Two identical CV syllables may be reduced to a geminate (p. 71)."),
    ("Dondo", "", "dond1249", "dok", "northern-tomini", "", "", "Glottal stops are variable, above all initially (p. 76)."),
    ("Tialo", "Tomini", "tomi1243", "txm", "northern-tomini", "", "", "Glottal stops occur in all positions (p. 75)."),
    ("Lauje", "", "lauj1238", "law", "northern-tomini", "", "", "Glottal stops occur in all positions (p. 75)."),
    ("Ampibabo-Lauje", "Ampibabo;Sidole", "ampi1237", "", "northern-tomini", "", "", "Glottal stops are clear in the coastal dialect and seem to be lost in the Sidole variety (p. 76). Glottolog: a dialect of Lauje; Himmelmann lists it as a language."),
    ("Dampelas", "", "damp1237", "dms", "southern-tomini", "", "", "Glottal stops occur in all positions (p. 75)."),
    ("Pendau", "", "pend1242", "ums", "southern-tomini", "", "", "Glottal stops occur in all positions (p. 75)."),
    ("Balaesang", "", "bala1314", "bls", "southern-tomini", "", "β", "No phonemic glottal stop (p. 75). The labial fricative may be due to loans from Kaili (p. 69)."),
    ("Taje", "", "taje1237", "pee", "southern-tomini", "", None, "Two varieties, Petapa and Tanampedagi."),
    ("Petapa Taje", "Petapa", "petapa-taje", "", "", "taje1237", "β", "Of four contributors, two have a voiced bilabial fricative, one h and one a voiceless bilabial; the choice is Himmelmann's (p. 69)."),
    ("Tanampedagi Taje", "Tanampedagi", "tanampedagi-taje", "", "", "taje1237", "v", "No phonemic glottal stop (p. 75)."),
    ("Tajio", "", "taji1246", "tdj", "southern-tomini", "", "f", "The Maninili contributors mostly used the voiced bilabial fricative (p. 69). Initial glottal stops are doubtful (p. 76)."),
]
SY = {"ʔ": "'", "ŋ": "ng", "j": "y", "ɟ": "j", "ɡ": "g", "β": "B", "ɲ": "ny"}
for n, alt, i, iso, g, lang, fr, note in L_:
    b.lect(id=i, name=n, alt_names=alt, type="dialect" if lang else "language", glottocode=i if "-" not in i else "taje1237", iso639_3=iso, parent_id="pcel" if g == "tolitoli" else "pgecel", tree_parent=g, language_id=lang, region="Central Sulawesi",
           representative="petapa-taje" if n == "Taje" else "", orthography_note=OR, notes=note)
    if fr is None:
        continue
    q = "" if n in ("Totoli", "Balaesang", "Tanampedagi Taje") else " ʔ"
    b.inv(i, "68-76", f"p t k{q} b d ɟ ɡ {fr} s m n ŋ l r j i e a o u", sym=SY)
    if n in ("Pendau", "Lauje", "Dondo", "Tialo", "Boano"):
        b.allo(i, "b", "β", "_u", "69-70", "Not after a nasal. Also ɸ, v and f" + (", and h." if n == "Boano" else "."))
    if n == "Ampibabo-Lauje":
        b.allo(i, "b", "β", "_u", "70", "Not as regular as in the other Tomini languages.")
    if n in ("Totoli", "Dondo"):
        b.allo(i, "l", "𝼈" if False else "ɭ̆", "after back vowels", "70", "A retroflex lateral flap; " + ("regular." if n == "Totoli" else "frequent, less regular than in Totoli."))
    if n in ("Totoli", "Boano"):
        b.allo(i, "l", "∅", "_#", "70", "The preceding vowel is overlong and has a high pitch. " + ("The lateral reappears before suffixes." if n == "Totoli" else "Not after i, and sometimes not after e; the lateral does not reappear before suffixes."))
    if n == "Boano":
        b.allo(i, "l", "∅", "V_V", "70-71", "Omission is the rule rather than the exception.")
    if n == "Lauje":
        b.allo(i, "n", "ŋ", "_#", "71", "Often; velar nasals for final alveolar ones.")
    b.allo(i, "e", "ɛ", "open syllables, long or stressed", "71", "From [e], above all before a syllable with i, to [ɛ].")
if __name__ == "__main__":
    b.dec("himmelmann2001-inventories", "Himmelmann gives no phoneme tables. How are the inventories entered?",
          "Compiled for this database from §3.4 (graphemes, labial fricatives, glottal stops) and from the letters of the word lists. Sounds he calls rare or found in loans only (w, ɲ, c, h) are left out. No correspondences are entered, because he states none.",
          "Leave the languages without inventories; or take them from Himmelmann (1991), which has the phonology.", "68-76")
    b.dec("himmelmann2001-tree", "Where do Tomini and Tolitoli go?", "Tomini under Proto-Greater Eastern Celebic (as in Glottolog), Tolitoli directly under Proto-Celebic; the groups north and south as Himmelmann has them, tentatively.", "One group Tomini-Tolitoli under Proto-Celebic.", "19-20")
    write("himmelmann2001-tomini-tolitoli", b.t, """# himmelmann2001-tomini-tolitoli

**Source.** Himmelmann, Nikolaus P. 2001. *Sourcebook on Tomini-Tolitoli languages: General information and word lists* (Pacific Linguistics 511). Read directly (§§1-3).

**Entered.** Two groups with two subgroups; eleven languages and the two varieties of Taje, with segment inventories compiled from §3.4 and the word lists, and the allophones he describes.

**Not entered.** Correspondences: the book has none. The word lists (a core of about 700 items) would allow them to be worked out. Dampal, which is nearly extinct, has no list.
""")
