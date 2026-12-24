#!/usr/bin/env python3
"""Anderbeck (2007), An initial reconstruction of Proto-Lampungic."""
from common import B, DAY, same, write

b = B("anderbeck2007")
b.source(id="anderbeck2007", author="Anderbeck, Karl", year="2007", title="An initial reconstruction of Proto-Lampungic: Phonology and basic vocabulary", kind="comparative", pub_type="other",
         notes=f"Unpublished manuscript. Consulted directly on {DAY} (§§2, 3 and 5). Data: lists by Walker and the SIL survey lists.")
P = "plampungic"
SY = {"ɡ": "g", "ɲ": "ɲ"}
b.lect(id=P, name="Proto-Lampungic", alt_names="PLP;Proto-Lampung", type="proto-language", glottocode="lamp1241", parent_id="pmp", clade="Lampungic", region="Southern Sumatra",
       orthography_note="c and j are the palatal affricates; r is a velar or uvular fricative, voiced by default (p. 24).",
       notes="Inventory: Table 14 (p. 24) and Table 4 (p. 16), with the diphthongs *ay, *aw and *uy. Glottal stops at the end of many reconstructed words may be debuccalised stops.")
b.canon(P, "24", "Anderbeck's symbols, with ɡ for his g.")
b.inv(P, "16, 24", "p b t d k ɡ ʔ c j m n ɲ ŋ s r h l w y i u ə a", sym=SY, proto=True, notes={"r": "Velar or uvular fricative.", "ʔ": "Final only."})
for r in b.t["phonemes"]:   # his values (Table 14)
    if r["ipa"] == "r":
        r.update(place="velar", manner="fricative")
    elif r["ipa"] in "cj":
        r.update(manner="affricate")
b.rows(P, "95-103", """
q > h # Initially, medially and finally (Tables 27-28).
h > 0 # Before *q > *h; one exception, 'yawn'.
w > w # Some words vary between w and b in the lects, without a clear condition (Tables 16, 29).
R > r / #_ # Merges with *r; the examples could be loans.
R > i / _# # Table 34.
R > i / e_ # The sequence *eR gives *i (Table 33).
R > y # Table 32; four counterexamples, which may be Malay loans.
e > 0 / _R # The sequence *eR gives *i (Table 33).
d > d / #_ # In *danaw, *deŋi, *dada, *debu.
d > r / #_ # In *rua, *ratəŋ and others.
d > r # Through a flap, which then merged with *r (p. 103).
j > r / V_V
j > r / _# # About half the cases.
j > t / _# # About half the cases.
z > j
""", locator="§§5.1.1-5.1.10")
b.rows(P, "95-97, 103", "ñ > ɲ\nr > r\n" + same("p b t k ɡ s m n ŋ l i u a") + "\ne > ə\n", locator="§5", notes="Not discussed by Anderbeck: taken as unchanged from his list of changes.", derivation="implied-retention")
b.rows(P, "95, 103-106", "i > 0 / _w # *-iw > *-(y)u.\nw > u / i_ # *-iw > *-(y)u.", locator="§§5, 5.2")
LG = [("kome1238", "Komering", "kge", "7 of the 23 varieties of Table 1 have an entry here with their own changes."), ("lamp1243", "Lampung Api", "ljp", "Walker's Pesisir group."), ("lamp1242", "Lampung Nyo", "abl", "Also Abung.")]
OR = "Anderbeck writes c, j and y for t͡ʃ, d͡ʒ and j; r stands for the velar or uvular fricative."
CL = "Anderbeck finds three clusters (Api, Komering, Nyo) in a dialect network without strict subgroups (p. 24)."
for i, n, iso, note in LG:
    b.lect(id=i, name=n, type="language", glottocode=i, iso639_3=iso, parent_id=P, region="Southern Sumatra", orthography_note=OR, notes=(CL if i != "kome1238" else CL))
V = [  # Table 1 (p. 12): name, alternative, language, glottocode, map abbreviation
    ("Kayu Agung Asli", "kome1238", "", "KAAsli"), ("Adumanis", "kome1238", "", "Kom-Adu"), ("Pulau Gemantung", "kome1238", "", "KomIlir"), ("Perjaya", "kome1238", "", "Kom-Jaya"), ("Damarpura", "kome1238", "", "Kom-Dpur"),
    ("Kayu Agung Pendatang", "kome1238", "", "KAPend"),
    ("Daya", "lamp1243", "", "Daya"), ("Ranau", "lamp1243", "", "Ranau"), ("Sukau", "lamp1243", "", "Sukau"), ("Krui", "lamp1243", "krui1237", "Krui"), ("Belalau", "lamp1243", "", "Belalau"), ("Way Kanan", "lamp1243", "", "WayKanan"),
    ("Kota Agung", "lamp1243", "", "KotAgung"), ("Talang Padang", "lamp1243", "", "TalaPada"), ("Way Lima", "lamp1243", "", "WayLima"), ("Sungkai", "lamp1243", "", "Sungkai"), ("Pubian", "lamp1243", "pubi1237", "Pubian"), ("Kalianda", "lamp1243", "", "Kalianda"),
    ("Jabung", "lamp1243", "jabu1248", "Jabung"),
    ("Melinting", "lamp1242", "", "Melintin"), ("Sukadana", "lamp1242", "", "Sukadana"), ("Kota Bumi", "lamp1242", "kota1277", "KotaBumi"), ("Menggala", "lamp1242", "meng1269", "Menggala"),
]
NT = {"Jabung": "Geographically among the Nyo varieties (so Glottolog), but it has *ə > o as the Api varieties do (pp. 17-18, 24).", "Kota Bumi": "The SIL list is from Blambangan Pagar; Walker's Kota Bumi list has the split of Sukadana (p. 17).", "Kayu Agung Pendatang": "The village of Paku. The only variety without debuccalisation of final stops.",
      "Way Lima": "From Walker's list, not from the SIL survey."}
ALLO = "Anderbeck takes most cases of o as allophones of /ə/ (p. 16)."
for n, lang, gc, ab in V:
    i = gc or "lampungic-" + n.lower().replace(" ", "-")
    b.lect(id=i, name=n, alt_names=ab if ab.lower() != n.lower() else "", type="dialect", glottocode=gc or lang, parent_id=P, language_id=lang, region="Southern Sumatra", orthography_note=OR, notes=" ".join(x for x in (NT.get(n, ""), "" if gc else "Glottolog has no code for this variety; the code is that of the language.") if x))
    R = lambda pg, t, loc="": b.rows(i, pg, t, locator=loc)
    nyo = lang == "lamp1242"
    # *ə
    if not nyo:
        R("16-19", f"ə > o / final syllable # {ALLO}", "§2.3.1")
    elif n == "Menggala":
        R("17", f"ə > o / _[h,ʔ]# # {ALLO}\nə > ə", "§2.3.1, Table 6")
    elif n == "Sukadana":
        R("17", "ə > a / _[h,ʔ]#\nə > ə", "§2.3.1, Table 6")
    elif n == "Kota Bumi":
        R("17", "ə > a / _[h,ʔ]#, after a syllable with *ə # Blambangan Pagar.\nə > ə", "§2.3.1, Table 7")
    if n in ("Adumanis", "Pulau Gemantung", "Kayu Agung Asli", "Kayu Agung Pendatang"):
        R("18-19", f"ə > o / penultimate syllable # {ALLO}", "§2.3.1, Table 8")
    elif not nyo or n == "Melinting":
        R("17-19", "ə > ə", "§2.3.1")
    # *h
    if nyo or n == "Jabung":
        R("20", "h > 0 / #_", "§2.3.4")
    elif n in ("Ranau", "Sukau", "Krui"):
        R("20-22", "h > 0 / #_ @sporadic # Part of the time, but in the same words in the three varieties.\nh > x / _#", "§§2.3.4-2.3.5")
    R("20-22", "h > h", "§2.3.4") 
    # final stops
    DB = "Irregular but very frequent (p. 15)."
    if n != "Kayu Agung Pendatang":
        R("15", f"p > ʔ / _# @sporadic # {DB}\nt > ʔ / _# @sporadic # {DB}\nk > ʔ / _# @sporadic # Attested less consistently than for *p and *t (p. 15).", "§2.2.1, Table 3")
    R("14-15", same("p t k") , "§2.2.1")
    # final vowels
    if n == "Menggala":
        R("22-24", "a > ow / _# # Not in bound forms: matow 'eye', mato-matow; probably not phonemic.\ni > əj / _# # Not in bound forms; probably not phonemic.\nu > ew / _# # Not in bound forms; probably not phonemic.", "§2.3.6, Tables 12-13")
        R("20", "u > o / closed syllable @sporadic # Frequent.\ni > e / closed syllable @sporadic # Frequent; the symbol is implied by 'lowered'.", "§2.3.2")
    elif n == "Sukadana":
        R("22", "a > əɔ / _# # A single falling diphthong, written with a tie.\ni > əj / _#\nu > əo / _#", "§2.3.6, Table 12")
    elif n == "Kota Bumi":
        R("22, 26", "u > əo / _# # batə̯o 'stone'.", "§2.3.6")
    elif n == "Kayu Agung Asli":
        R("20", "u > o / final closed syllable @sporadic # Frequent; the symbol is implied by 'lowered'.", "§2.3.2")
    elif n == "Ranau":
        R("25-26", "a > ɜ # Read from the forms: bɜwɜʔ 'skin'.", "§3.1.1")
    # *r
    r = "ɣ" if n in ("Ranau", "Sukau", "Krui") else "ʁ"
    if n == "Kayu Agung Pendatang":
        R("24", "r > 0 / ? @sporadic # Elided or turned into a glide: sowop < *sərəp 'needle'.", "§3.1")
    elif n == "Menggala":
        R("24", "r > 0 / _# @sporadic # Elided or turned into a diphthong.", "§3.1")
    R("14-15, 24", f"r > {r} # Devoiced word-finally in most varieties. The symbol is that of the examples.", "§2.2.1, §3.1")
    R("14", same("b d ɡ m n ɲ ŋ s l w a i u" if n != "Ranau" else "b d ɡ m n ɲ ŋ s l w i u") + "\nc > t͡ʃ\nj > d͡ʒ\ny > j", "§2.2.1, Table 2")
if __name__ == "__main__":
    b.dec("anderbeck2007-parent", "Proto-Lampungic: which predecessor?", "Proto-Malayo-Polynesian, against which Anderbeck states the changes; he finds no closer relative (pp. 106-115).", "A Western Indonesian or Sumatran node of a later classification.", "95-103")
    b.dec("anderbeck2007-varieties", "The 23 survey varieties: which get a lect?", "All of them, as dialects of Komering, Lampung Api and Lampung Nyo. Those without a Glottocode of their own share the code of their language.",
          "Only the varieties with changes of their own; Way Kanan, Belalau, Kota Agung, Talang Padang, Way Lima, Sungkai, Pubian, Kalianda and Daya have the same rows.", "12-24")
    write("anderbeck2007-lampungic", b.t, """# anderbeck2007-lampungic

**Source.** Anderbeck, Karl. 2007. *An initial reconstruction of Proto-Lampungic: Phonology and basic vocabulary*. Unpublished manuscript. Read directly: §§2, 3 and 5.

**Entered.** Proto-Lampungic with its inventory and the changes from PMP; Komering, Lampung Api and Lampung Nyo with the 23 varieties of the survey and the changes of §2.3.

**Not entered.** Reduction of nasal-stop clusters and gemination (§§2.2.1, 2.3.3), which vary from word to word; the final diphthongs of Melinting, for which §2.3.6 gives no form; the *-ay, *-aw doublets (§5.2.2).
""")
