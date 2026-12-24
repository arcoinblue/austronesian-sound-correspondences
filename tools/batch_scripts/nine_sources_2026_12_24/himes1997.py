#!/usr/bin/env python3
"""Himes (1997), Reconstructions in Kalinga-Itneg (§2, pp. 106-110)."""
from common import B, DAY, write

b = B("himes1997")
b.source(id="himes1997", author="Himes, Ronald S.", year="1997", title="Reconstructions in Kalinga-Itneg", kind="comparative",
         pub_type="article", container_title="Oceanic Linguistics", volume="36", issue="1", pages="102-134", url_or_doi="https://www.jstor.org/stable/3623072",
         notes=f"Consulted directly on {DAY} (JSTOR scan; §2, pp. 106-110, read from the page images).")
CC, KI, KA = "pcc", "pki", "pkalinga"
INV = "p t k ʔ b d ɡ s m n ŋ l w y i ɨ u a"
b.lect(id=CC, name="Proto-Central Cordilleran", alt_names="PCC", type="proto-language", glottocode="cent2296", parent_id="pscc", clade="Central Cordilleran", region="Northern Luzon",
       inherit="stated-unchanged", inherit_source_id="himes1997", inherit_page="106", inherit_note="The inventory is that of Proto-South-Central Cordilleran in Himes (1998: 121); no segmental change is stated.",
       notes="Himes (1997: 102), after Reid 1974: Isinai beside North Central Cordilleran (Kalinga-Itneg and Nuclear Central Cordilleran: Bontok-Kankanaey, Balangaw, Ifugaw). The glottal stop was syllable-initial only, and *iy and *uw did not occur (p. 107).")
b.canon(CC, "106", "Himes's symbols.")
b.inv(CC, "106", INV, sym={"ɡ": "g"}, proto=True)
b.lect(id=KI, name="Proto-Kalinga-Itneg", alt_names="PKI", type="proto-language", glottocode="kali1310", parent_id=CC, clade="Kalinga-Itneg", region="Abra and Kalinga, Luzon",
       inherit="stated-unchanged", inherit_source_id="himes1997", inherit_page="106", inherit_note="Proto-Kalinga-Itneg 'inherited the Proto-Central Cordilleran (PCC) phonemic inventory intact'.",
       notes="Himes's North Central Cordilleran, between this node and Proto-Central Cordilleran (p. 102), has no stated change and is not entered.")
b.canon(KI, "106", "Himes's symbols.")
b.inv(KI, "106", INV, sym={"ɡ": "g"}, proto=True)
ITG = "itne1252"
b.lect(id=ITG, name="Itneg", alt_names="ITG", type="language", glottocode="itne1252", parent_id=KI, region="Abra, Luzon", inherit="stated-unchanged", inherit_source_id="himes1997", inherit_page="107",
       inherit_note="Himes: the inventory continues with only minor deviation, and the consonants with one change (*l).",
       orthography_note="Himes writes y for j, barred i for ɨ and o for the back vowel.", notes="Two dialects, Binongan and Inlaod (p. 103); Glottolog treats Itneg as a family of two languages. The rows hold for both.")
b.rows(ITG, "107-108", """
ɨ > a / _w# # One apparent exception, 'bad'.
ɨ > a / _y# # Three apparent exceptions ('rice', 'rice wine', 'taro').
ɨ > ɨ
l > 0 / a_a, in a word that begins with a voiced stop and ends in a voiced consonant # The initial CV is reduplicated if a disyllable is needed: *balay > babay 'house', *da:lan > dadan 'path'.
l > w / u:_[ɨ,a] # Through loss: *ku:lap > ko:wap 'blind', *ʔu:lɨɡ > ʔo:wɨɡ 'snake'.
l > l
u > o # Represented as o, following Reid.
y > j
""", locator="§2.2")
b.lect(id=KA, name="Proto-Kalinga", alt_names="KLA", type="proto-language", glottocode="kali1311", parent_id=KI, clade="Kalinga", region="Kalinga and Abra, Luzon", inherit="stated-unchanged",
       inherit_source_id="himes1997", inherit_page="108", inherit_note="Not among the changes that all varieties of Kalinga share (p. 108).",
       notes="Himes finds 'no solid phonological developments' that subgroup the Kalinga dialects (p. 104); his groups (Masadiit, Northern, Central-South; fig. 3, p. 106) rest on the lexicon, and the communities of the paper are listed directly here. Glottolog puts Masadiit under Kalinga too.")
b.canon(KA, "108", "Himes's symbols.")
b.rows(KA, "108", "ɨ > a / _w# # 'Uniformly'.\nɨ > ɨ", locator="§2.3")
K = [  # id, name, glottocode, type, region, rows
    ("masadiit-manabo", "Masadiit Kalinga (Manabo and Sal-lapadan)", "", "Abra", "ɨ > a / _Cɨ\nɨ > a / _Ca\nɨ > a / _CC[ɨ,a]\nɨ > o"),
    ("guba1246", "Gubang", "guba1246", "Malibcong, Abra", "ɨ > a / _Cɨ\nɨ > a / _Ca\nɨ > a / _CC[ɨ,a]\nɨ > u"),
    ("ammacian", "Ammacian Kalinga", "", "Quirino, Kalinga",
     "ɨ > o\nk > k / _k\nk > ʔ / syllable-final\nk > k\nl > l / #_\nl > l / i_\nl > l / geminate\nl > 0 # Leaving ∅, w, or length of the preceding vowel or consonant: *kɨlaŋ > kowaŋ 'worm', *piklat > pikkat 'scar'."),
    ("guin1255", "Guinaang Kalinga", "guin1255", "Pasil, Kalinga", "ɨ > o\nk > k / ?\nk > ʔ / ? # Free alternation, an ongoing process; also in Galdang."),
    ("lubu1244", "Lubuagan Kalinga", "lubu1244", "Lubuagan, Kalinga",
     "ɨ > o\nl > l\nl > 0 / syllable-final # Through the variant [ɨ̯], which becomes length, often with fronting of the preceding vowel: *nalʔum > ne:ʔum 'ripe'.\nn > l / _V # Not in the infix -in-: *ʔina > ʔila 'mother'."),
    ("kolayo-tulgao", "Kolayo and Tulgao Kalinga", "", "Pasil and Tinglayan, Kalinga", "ɨ > o\nʔ > ʔ / #_ # 'Except perhaps word-initially'.\nʔ > 0 # Vowel clusters result: *buʔuk > buuʔ 'hair'.\nk > ʔ"),
    ("butb1235", "Butbut Kalinga", "butb1235", "Tinglayan, Kalinga", "ɨ > o\nk > ʔ"),
    ("bang1366", "Bangad Kalinga", "bang1366", "Tinglayan, Kalinga", "ɨ > o\nk > ʔ\nl > n / i_# # *su:bil > su:bin 'lip'.\nl > l"),
    ("lubo-kalinga", "Lubo Kalinga", "", "Tanudan, Kalinga", "ɨ > o\nk > ʔ"),
    ("madu1248", "Madukayong Kalinga", "madu1248", "Natonin, Mountain Province", "a > o / _w#\nw > 0 / a_# # *-iw of Proto-Central Cordilleran, reduced from -aw to -o: payo 'rice field'.\nɨ > o"),
]
ISO = {"butb1235": "kyb", "madu1248": "kmd"}
for i, n, gc, reg, tx in K:
    lang = i in ISO
    b.lect(id=i, name=n, type="language" if lang else "dialect", glottocode=gc, iso639_3=ISO.get(i, ""), parent_id=KA, region=reg, inherit="stated-unchanged", inherit_source_id="himes1997", inherit_page="108-110",
           inherit_note="Himes states the changes by community; what he does not list is unchanged.", orthography_note="Himes writes y for j.",
           notes="" if gc else "Glottolog has no code for exactly this community.")
    b.rows(i, "108-110", tx + "\ny > j", locator="§2.3")
LAT = "Generally not word-initially nor next to i (p. 109)."
b.allo("guin1255", "l", "ɨ̯", "conditions unknown", "109", LAT + " Himes's barred i is 'a central resonant oral'.")
b.allo("lubu1244", "l", "ɨ̯", "conditions unknown", "109", "Everywhere except word-initially, next to i and in a geminate.")
for i in ("bang1366", "kolayo-tulgao", "lubo-kalinga", "madu1248"):
    b.allo(i, "l", "ɽ", "conditions unknown", "109", LAT + " A retroflexed r.")
for p, a in (("m", "β"), ("n", "ɾ"), ("ŋ", "ɣ")):
    b.allo("kolayo-tulgao", p, a, "V_V", "110", "The fricative variant.")
if __name__ == "__main__":
    b.dec("himes1997-kalinga", "Which of the Kalinga groups of Himes's figure 3 are entered?",
          "None below Proto-Kalinga, because he says that no sound change supports them. The communities for which he states changes are lects directly under Proto-Kalinga.",
          "Enter Masadiit, Northern, Central-South and Southern Kalinga as groups (Glottolog has masa1325, nort3226, cent2282, sout3203).", "104-110")
    write("himes1997-kalinga-itneg", b.t, """# himes1997-kalinga-itneg

**Source.** Himes, Ronald S. 1997. Reconstructions in Kalinga-Itneg. *Oceanic Linguistics* 36(1): 102-134. Read directly; §2 from the page images.

**Entered.** Proto-Central Cordilleran and Proto-Kalinga-Itneg with their inventory, Itneg, Proto-Kalinga and ten Kalinga communities.

**Not entered.** The spirant allophones of the voiced stops, whose values Himes does not give (p. 110); pronouns and lexical innovations (§§3-4).
""")
