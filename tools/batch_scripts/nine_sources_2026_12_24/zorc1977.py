#!/usr/bin/env python3
"""Zorc (1977), The Bisayan dialects of the Philippines (chapters 3 and 8; Table 55)."""
from common import B, DAY, same, write

b = B("zorc1977")
b.source(id="zorc1977", author="Zorc, R. David Paul", year="1977", title="The Bisayan dialects of the Philippines: Subgrouping and reconstruction", kind="comparative", pub_type="book",
         place="Canberra", publisher="The Australian National University", series="Pacific Linguistics C-44",
         notes=f"Consulted directly on {DAY} (chapters 3 and 8, tree diagrams 1-2; Tables 53-56 read from the page images).")
P = "pbisayan"
b.lect(id=P, name="Proto-Bisayan", alt_names="PBS", type="proto-language", glottocode="bisa1268", parent_id="pgcph", tree_parent="central-philippines", clade="Bisayan", region="Central Philippines",
       orthography_note="Zorc writes q for the glottal stop and y for the palatal glide.", inherit="stated-unchanged", inherit_source_id="zorc1977", inherit_page="201-202",
       inherit_note="Table 54 carries the phoneme unchanged from Proto-Philippine to Proto-Bisayan.",
       notes="Table 53 (p. 201). Proto-Bisayan and Proto-Central Philippine 'appear to have had the same sound system' (p. 223). *r cannot be reconstructed (pp. 214-216). Accent (length and stress) is reconstructed (§8.10) and not entered. Glottolog's Bisayan also has Negrosanon and Ata, which Zorc does not treat.")
b.canon(P, "201", "Zorc's symbols, with ʔ for his q.")
b.inv(P, "201", "p t k ʔ b d ɡ m n ŋ s h w l y i ə a u", sym={"ʔ": "q", "ɡ": "g"}, proto=True)
b.t["notation_map"].append(dict(lect_id=P, phoneme="ʔ", system="Zorc", symbol="q", source_id="zorc1977", page="201", notes=""))
b.rows(P, "202", "ñ > n # Already in Proto-Philippine.", locator="Table 54")
b.corr(P, "r", "", page="202, 214-216", blank_type="disputed", derivation="as-stated", locator="Table 54, §8.9", notes="'Cannot reconstruct backwards' from Bisayan (Table 54).")
G = [("south-bisayan", "South Bisayan", "sout3175", P), ("butuan-tausug", "Butuan-Tausug", "butu1243", "south-bisayan"), ("surigao", "Surigao", "suri1274", "south-bisayan"),
     ("central-bisayan", "Central Bisayan", "cent2263", P), ("warayan", "Warayan", "wara1304", "central-bisayan"), ("peripheral-bisayan", "Peripheral Central Bisayan", "peri1261", "central-bisayan"),
     ("west-bisayan", "West Bisayan", "west2820", P), ("kinarayan", "Kinarayan", "kina1255", "west-bisayan"), ("kuyan", "Kuyan", "kuya1251", "west-bisayan")]
for i, n, gc, tr in G:
    b.lect(id=i, name=n, type="group", glottocode=gc, parent_id=P, tree_parent=tr if tr != P else "", notes="Zorc (1977: 32), tree diagram 1. Zorc posits innovations for the subgroup but no sound system of its own.")
D_ = [  # name, abbreviation, glottocode, iso, tree parent, language, table row
    ("Kuyonon", "Kuy", "cuyo1237", "cyo", "kuyan", "", "Kuy"), ("Semirara", "Sem", "semi1263", "", "kuyan", "calu1238", "Sem"), ("Santa Teresa", "Snt", "sant1420", "", "kuyan", "rata1245", "Sem"), ("Datagnon", "Dtg", "nucl1545", "", "kuyan", "rata1245", "Dtg"),
    ("Bulalakawnon", "Blk", "bula1256", "", "west-bisayan", "inon1237", "Blk"), ("Dispoholnon", "Dsp", "disp1238", "", "west-bisayan", "inon1237", "Blk"), ("Looknon", "Lok", "look1237", "", "west-bisayan", "inon1237", "Blk"),
    ("Kinaray-a", "Kin", "kina1250", "krj", "kinarayan", "", "Kin"), ("Pandan", "Pan", "pand1266", "", "kinarayan", "kina1250", "Kin"), ("Gimaras", "Gim", "guim1241", "", "kinarayan", "kina1250", "Kin"),
    ("Aklanon", "Akl", "akla1240", "akl", "west-bisayan", "", "Akl"),
    ("Odionganon", "Odg", "odio1237", "", "", "bant1288", "Odg"), ("Banton", "Ban", "bant1289", "", "", "bant1288", "Odg"), ("Sibale", "Sib", "siba1241", "", "", "bant1288", "Odg"),
    ("Romblomanon", "Rom", "romb1245", "rol", "central-bisayan", "", "Rom"), ("Kawayan", "Kaw", "", "", "peripheral-bisayan", "", "Rom"),
    ("Hiligaynon", "Hil", "hili1240", "hil", "peripheral-bisayan", "", "Hil"), ("Capiznon", "Cap", "capi1239", "cps", "peripheral-bisayan", "", "Hil"),
    ("Masbateño", "Mas", "masb1238", "msb", "peripheral-bisayan", "", "Mas"), ("Sorsogon", "Sor", "masb1237", "bks", "peripheral-bisayan", "", "Mas"), ("Gubat", "Gub", "wara1299", "srv", "warayan", "", "Mas"),
    ("Waray", "War", "wara1300", "war", "warayan", "", "War"), ("Samar-Leyte", "S-L", "", "", "warayan", "wara1300", "S-L"), ("Northern Samar", "N-S", "", "", "warayan", "wara1300", "S-L"),
    ("Camotes", "Cam", "poro1253", "prh", "peripheral-bisayan", "", "Cam"),
    ("Surigaonon", "Sur", "suri1273", "sgd", "surigao", "", "Sur"), ("Jaun-Jaun", "Jau", "jaun1245", "", "surigao", "suri1273", "Jau"), ("Kantilan", "Kan", "cant1244", "", "surigao", "suri1273", "Jau"), ("Naturalis", "Nat", "natu1247", "", "surigao", "tand1258", "But"),
    ("Boholano", "Boh", "boho1237", "", "", "cebu1242", "Boh"), ("Leyte", "Ley", "leyt1237", "", "", "cebu1242", "Boh"),
    ("Butuanon", "But", "butu1244", "btw", "butuan-tausug", "", "But"), ("Tausug", "Tsg", "taus1251", "tsg", "butuan-tausug", "", "Tsg"),
]
b.lect(id="calu1238", name="Caluyanun", type="language", glottocode="calu1238", iso639_3="clu", parent_id=P, tree_parent="kuyan", representative="semi1263", notes="Language of Zorc's Semirara (Glottolog).")
b.lect(id="rata1245", name="Ratagnon", type="language", glottocode="rata1245", iso639_3="btn", parent_id=P, tree_parent="kuyan", representative="nucl1545", notes="Language of Zorc's Datagnon and Santa Teresa (Glottolog).")
b.lect(id="inon1237", name="Inonhan", alt_names="North-Central Bisayan", type="language", glottocode="inon1237", iso639_3="loc", parent_id=P, tree_parent="west-bisayan", notes="Zorc's North-Central subgroup (tree diagram 1): Bulalakaw, Dispoholnon, Looknon, Alcantaranon.")
b.lect(id="bant1288", name="Bantoanon", alt_names="Asi;Banton", type="language", glottocode="bant1288", iso639_3="bno", parent_id=P, notes="Zorc's Banton subgroup (tree diagram 1), a primary branch: Banton, Odionganon, Sibale.")
b.lect(id="tand1258", name="Tandaganon", type="language", glottocode="tand1258", iso639_3="tgn", parent_id=P, tree_parent="surigao", representative="natu1247", notes="Language of Zorc's Naturalis (Glottolog).")
HOM = "w beside u, y beside i, ʔ elsewhere (Table 56)."
HI = "0 > w / between vowels, one of them u # Zorc's *-Ø-: a homorganic semivowel.\n0 > j / between vowels, one of them i # Zorc's *-Ø-: a homorganic semivowel.\n0 > ʔ / between other unlike vowels # Zorc's *-Ø-."
Q = "0 > ʔ / between unlike vowels # Zorc's *-Ø-."
KEEP_H = "ʔ > ʔ\nh > h"
APIC = "l > l / next to i, *y or an apical consonant # In most cases (p. 209)."
U = {"u": "ə > u", "ə": "ə > ə # A high back unrounded vowel (p. 208).", "o": "ə > u / ?\nə > o / ? # o by the conditions of the height of u (p. 208: high to mid back rounded).",
     "|": "ə > ə / ? # In some of its dialects.\nə > u / ? # In the others."}
T = {
    "Kuy": "ʔ > 0 / V_V\nʔ > 0 / _C # Doubled monosyllables (p. 205).\nʔ > ʔ\nh > ʔ / #_\nh > 0\nd > ɾ / V_V\nd > d\nl > l\ny > j\n" + U["ə"],
    "Sem": Q + "\nʔ > 0 / _C # Doubled monosyllables (p. 205).\nʔ > ʔ\nh > 0 / next to a consonant\nh > ʔ\nd > ɾ / V_V\nd > d\nl > l\ny > j\n",
    "Dtg": HI + "\nʔ > w / next to u, between vowels\nʔ > j / next to i, between vowels\nʔ > 0 / _C # Doubled monosyllables (p. 205).\nʔ > ʔ\nh > w / next to u, between vowels\nh > j / next to i, between vowels\nh > 0 / next to a consonant\nh > ʔ\nd > ɾ / V_V\nd > d\nl > l\ny > j\n" + U["u"],
    "Blk": HI + "\n" + KEEP_H + "\nd > ɾ / V_V\nd > d\nl > l\ny > j\n" + U["o"],
    "Kin": HI + "\n" + KEEP_H + "\nd > ɾ / V_V\nd > d\nl > l\ny > j\n" + U["ə"],
    "Akl": HI + "\n" + KEEP_H + "\nd > ɣ / V_V # Merges with *l; a velar spirant, printed as barred l.\nd > d\n" + APIC + "\nl > ɣ # A velar spirant, printed as barred l.\ny > j\n" + U["o"],
    "Odg": HI + "\n" + KEEP_H + "\nd > j / V_V # Merges with *l.\nd > ɾ # Written r.\n" + APIC + "\nl > j\ny > j / _#\ny > d\n" + U["o"],
    "Rom": HI + "\n" + KEEP_H + "\nd > j / V_V # Merges with *l.\nd > d\nl > l / #_\n" + APIC + "\nl > j\ny > j\n" + U["o"],
    "Hil": HI + "\n" + KEEP_H + "\nd > l / V_V # Merges with *l.\nd > d\nl > l\ny > j\n" + U["o"],
    "Mas": HI + "\n" + KEEP_H + "\nd > ɾ / V_V\nd > d\nl > l\ny > j\n" + U["u"],
    "S-L": HI + "\n" + KEEP_H + "\nd > ɾ / V_V\nd > d\nl > l\ny > j\n" + U["|"],
    "War": HI + "\n" + KEEP_H + "\nd > ɾ / V_V\nd > d\nl > l\ny > j\n" + U["|"].replace("In some of its dialects.", "Table 55 gives ə|u for S-L, N-S and War together.").replace("In the others.", "Table 6 (p. 47) counts Waray among the three-vowel dialects."),
    "Sur": HI + "\n" + KEEP_H + "\nd > j / V_V # Merges with *l.\nd > d\nl > l / #_\n" + APIC + "\nl > j\ny > j / _#\ny > d͡ʒ\n" + U["|"].replace("In some of its dialects.", "Inland dialects (p. 208)."),
    "Jau": HI + "\n" + KEEP_H + "\nd > j / V_V # Merges with *l.\nd > d\nl > l / #_\n" + APIC + "\nl > j\ny > j / _#\ny > d͡ʒ\n" + U["u"],
    "Boh": HI + "\n" + KEEP_H + "\nd > 0 / V_V # Merges with *l; a homorganic semivowel may follow u or i.\nd > d\nl > l / #_\nl > l / _#\n" + APIC + "\nl > l / next to *ə # In dialects that keep *ə (p. 210, after Wolff).\nl > 0 / V_V # Or a homorganic semivowel.\nl > l\ny > j / _#\ny > d͡ʒ\n" + U["|"],
    "But": Q + "\n" + KEEP_H + "\nd > 0 / V_V # Merges with *l; a homorganic semivowel may follow u or i.\nd > d\nl > l / #_\n" + APIC + "\nl > 0 / V_V # Or a homorganic semivowel.\nl > 0 / _# # With compensatory length (p. 210).\nl > l\ny > j\n" + U["u"],
    "Cam": Q + "\n" + KEEP_H + "\nd > 0 / V_V # Merges with *l; a homorganic semivowel may follow u or i.\nd > d\nl > l / #_\n" + APIC + "\nl > 0 / V_V\nl > 0 / _#\nl > l\ny > j / _#\ny > z\n" + U["u"],
    "Tsg": Q + "\n" + KEEP_H + "\nd > 0 / between like vowels\nd > l / V_V # Merges with *l.\nd > d\nl > 0 / between like vowels # Also between two i (p. 210).\nl > l\ny > j\nə > u # Table 55 prints 'ə u', without a sign between them; the three-vowel system of Tausug is stated on p. 47.",
}
T["Sem1"] = T["Sem"] + U["ə"]
T["Snt1"] = T["Sem"] + U["u"]
CEB = HI + "\n" + KEEP_H + "\nd > l / V_V # Or zero, by dialect.\nd > 0 / V_V # Or l, by dialect.\nd > d\nl > l / #_\nl > l / _#\n" + APIC + "\nl > l / V_V # Or zero, by dialect.\nl > 0 / V_V # Or l, by dialect; with a homorganic semivowel.\nl > l\ny > j\n" + U["|"]
IDENT = same("p t k b ɡ m n ŋ s w i a u")
LOC = {"Kaw": "Glottolog has no code for this dialect; its clade Capiznon-Ilonggo-Kawayan (capi1240) puts it with Hiligaynon and Capiznon, as Zorc does.", "S-L": "Glottolog has no code for this dialect.", "N-S": "Glottolog has no code for this dialect.", "Gub": "Zorc puts Gubat in Warayan on shared innovations, though its lexicon is close to Sorsogon (p. 30).",
       "Cam": "Also called Porohanon. Its reflexes are those of Butuanon and Naturalis except for *y (p. 204).", "Sor": "Glottolog's Masbate Sorsogon."}


def rows_for(lect, text, ab):
    b.rows(lect, "203-211", text, locator="Table 55")
    b.rows(lect, "201, 204-205", IDENT if ab != "But0" else IDENT, locator="§8.1", notes="An identity correspondence of all Bisayan dialects.")


for n, ab, gc, iso, tr, lang, key in D_:
    i = gc or {"Kaw": "kawayan-bisayan", "S-L": "samar-leyte", "N-S": "northern-samar"}[ab]
    b.lect(id=i, name=n, alt_names=ab, type="dialect" if lang or not gc else "language", glottocode=gc, iso639_3=iso, parent_id=("" if ab in ("Boh", "Ley") else "") or P, tree_parent="" if lang else tr, language_id=lang, region="Philippines",
           orthography_note="Zorc writes q for ʔ, y for j and j for d͡ʒ.", notes=LOC.get(ab, ""))
    rows_for(i, T[{"Sem": "Sem1", "Snt": "Snt1"}.get(ab, key)], ab)
b.allo("akla1240", "d", "ɾ", "V_V", "50", "Zorc lists Aklanon among the 17 dialects whose standard intervocalic allophone of d is r.") 
if __name__ == "__main__":
    b.dec("zorc1977-tree", "Zorc's tree of the Bisayan dialects (p. 32) has five branches. Which nodes are entered?",
          "Proto-Bisayan under Central Philippines, with South, Central and West Bisayan and their named subgroups as groups; his Cebuan branch is the language Cebuano with its dialects, his Banton branch the language Bantoanon, his North-Central group the language Inonhan. apply_edits.py moves Cebuano under Proto-Bisayan.",
          "Reconstruct Proto-West, Proto-Central, Proto-Warayan etc. as proto-languages; Zorc uses the labels for innovations in functors and lexicon only.", "30-33")
    b.dec("zorc1977-ceb-variants", "Table 55 separates dialectal variants by a vertical line (ə|u for seven dialect names, l|Ø for Cebuano). How are they entered?",
          "Two rows with unknown conditions, and the distribution in the notes.", "Split the dialects further.", "203-204")
    write("zorc1977-bisayan", b.t, """# zorc1977-bisayan

**Source.** Zorc, R. David Paul. 1977. *The Bisayan dialects of the Philippines: Subgrouping and reconstruction* (Pacific Linguistics C-44). Read directly; Tables 53-56 and chapter 8 from the page images.

**Entered.** Proto-Bisayan with its inventory; nine subgroups; 33 of the 36 dialects, with the reflexes of Table 55 and the conditions of §§8.1-8.8.

**After the merge.** `apply_edits.py` moves Cebuano, which is in the sheet, under Proto-Bisayan and adds its rows.

**Not entered.** Bantayan (no reflexes, p. 204) and Alcantaranon (not in Table 55); accent (§8.10); the problem sets of §8.9.
""")
