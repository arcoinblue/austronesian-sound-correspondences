#!/usr/bin/env python3
"""Lynch (2016), Malakula internal subgrouping: phonological evidence."""
import re

from common import B, DAY, write

b = B("lynch2016")
b.source(id="lynch2016", author="Lynch, John", year="2016", title="Malakula internal subgrouping: Phonological evidence", kind="comparative",
         pub_type="article", container_title="Oceanic Linguistics", volume="55", issue="2", pages="399-431", url_or_doi="https://www.jstor.org/stable/26408422",
         notes=f"Consulted directly on {DAY} (JSTOR scan; pp. 402-427 read from the page images).")
G = [  # id, name, type, glottocode, tree parent, note
    ("malakula", "Malakula", "group", "mala1539", "central-vanuatu", "Lynch (2016: 399, 426-428): the evidence for one Malakula subgroup is thin (three irregular lexical developments); no proto-language is reconstructed."),
    ("northern-malakula", "Northern Malakula", "group", "nort3223", "malakula", "Lynch (2016: 407-411, fig. 2): Malua Bay and the North Coast subgroup share *i > u before *Co and the merger of *d (before nonfront vowels), *dr and *r."),
    ("north-coast-malakula", "North Coast Malakula", "group", "nort3230", "northern-malakula", "Lynch (2016: 408-411): Nese, Vovo, Botovro and Vao, which lose final vowels under conditions of vowel height."),
    ("eastern-malakula", "Eastern Malakula Linkage", "linkage", "east2753", "malakula", "Lynch (2016: 411-418, fig. 3). All members merge *d (before nonfront vowels) and *dr, as distinct from *r."),
    ("southeastern-malakula", "Southeastern Malakula", "group", "sout3239", "eastern-malakula", "Lynch (2016: 417-418, fig. 3): the languages from Bwenelang south; 'some evidence'."),
    ("western-malakula", "Western Malakula Linkage", "linkage", "west2871", "malakula", "Lynch (2016: 418-427, fig. 4)."),
    ("peripheral-western-malakula", "Peripheral Western Malakula Linkage", "linkage", "peri1262", "western-malakula", "Lynch (2016: 426-427, fig. 4). Ninde and Näti link the Northwestern and Southwestern groups."),
    ("northwestern-malakula", "Northwestern Malakula", "group", "nort3261", "peripheral-western-malakula", "Lynch (2016: 426-427): V'ënen Taut, Tape and Tirax."),
    ("southwestern-malakula", "Southwestern Malakula Linkage", "linkage", "sout3240", "peripheral-western-malakula", "Lynch (2016: 426-427): Lendamboi, Aveteian, Navwien, Avava, Nasarian, Naha'ai and Nahavaq. Glottolog's clade also has Nitita and Vivti, for which Lynch has no data."),
    ("southwest-coastal-malakula", "Southwest Coastal Malakula", "group", "sout3197", "southwestern-malakula", "Lynch (2016: 426): Naha'ai and Nahavaq."),
    ("central-western-malakula", "Central-Western Malakula Linkage", "linkage", "cent2316", "western-malakula", "Lynch (2016: 426-427): Neve'ei, Larëvat, Naman and Neverver; 'a fairly loose one'."),
]
for i, n, ty, gc, tr, note in G:
    b.lect(id=i, name=n, type=ty, glottocode=gc, parent_id="pncv", tree_parent=tr, notes=note)
E_, SE, NW, PW, SW, SWC, CW = "eastern-malakula", "southeastern-malakula", "northwestern-malakula", "peripheral-western-malakula", "southwestern-malakula", "southwest-coastal-malakula", "central-western-malakula"
NEW = [  # name, alt, glottocode, iso, tree parent, note
    ("Unua", "", "unua1237", "onu", E_, "l occurs only in borrowings (p. 401, n. 3)."), ("Aulua", "", "aulu1238", "aul", E_, "The only Malakula language with verb-initial mutation in its realis/irrealis use (p. 403)."),
    ("Banam Bay", "Burmbar;Vartavo", "burm1263", "vrt", E_, ""), ("Bwenelang", "Mbwenelang", "bwen1239", "", SE, ""),
    ("Nasvang", "Nasveng", "nasv1234", "", SE, ""), ("Nisvai", "", "nisv1234", "", SE, ""), ("Avok", "", "avok1244", "", SE, ""), ("Axamb", "", "axam1237", "ahb", SE, ""),
    ("Maskelynes", "Kuliviu", "mask1242", "klv", SE, ""), ("Tape", "Maragus", "mara1399", "mrs", NW, "*d and *dr merge, distinct from *r (p. 411); *s and *j stay distinct (p. 419)."),
    ("Näti", "Nati", "nati1244", "", PW, "*d, *dr and *r stay distinct (p. 411)."), ("Lendamboi", "Letemboi", "lete1242", "", SW, "*d, *dr and *r stay distinct (p. 411)."),
    ("Aveteian", "Dixon Reef", "dixo1238", "dix", SW, "*d, *dr and *r stay distinct (p. 411)."), ("Navwien", "", "navw1234", "", SW, ""),
    ("Nasarian", "", "nasa1240", "nvh", SW, "*d, *dr and *r stay distinct (p. 411)."), ("Naha'ai", "Na'ahai;Malfaxal", "malf1237", "mlx", SWC, "*d and *dr merge, distinct from *r (p. 411)."),
    ("Nahavaq", "South West Bay;Sinesip", "sout2857", "sns", SWC, "*d and *dr merge, distinct from *r (p. 411)."), ("Larëvat", "Larevat", "lare1249", "lrv", CW, "*d and *dr merge, distinct from *r (p. 411); *s and *j stay distinct (p. 419)."),
    ("Neverver", "Lingarak", "ling1265", "lgk", CW, "*s and *j stay distinct (p. 419)."),
]
ORTH = "Lynch writes the prenasalised stops b d g (ᵐb ⁿd ᵑɡ here), bb for the prenasalised bilabial trill, dr for the prenasalised alveolar trill, rr for the trill beside r for the flap, j and c for the palatal affricates and x for the velar fricative (p. 401)."
for n, alt, gc, iso, tr, note in NEW:
    b.lect(id=gc, name=n, alt_names=alt, type="dialect" if gc == "lete1242" else "language", glottocode=gc, iso639_3=iso, parent_id="poc", tree_parent=tr, region="Malakula, Vanuatu", orthography_note=ORTH, notes=note)
C = {n: gc for n, _, gc, *_ in NEW}
C.update({"Uripiv": "urip1240", "Port Sandwich": "port1285", "Ninde": "labo1244", "Avava": "katb1237", "Neve'ei": "vinm1237",   # stated against PNCV in the sheet
          "Malua Bay": "malu1254", "Vovo": "vovo1240", "Botovro": "mpot1241", "Vao": "vaoo1237", "Tirax": "maee1241", "V'ënen Taut": "bign1238"})
UNDER_PNCV = {"Uripiv", "Port Sandwich", "Ninde", "Avava", "Neve'ei"}
SEEN = set()
# These two have a sourced inventory (Clark 2009), whose symbols are used.
SYM = {"Uripiv": {"ⁿr": "d", "ⁿd͡ʒ": "d͡ʒ", "ᵐʙ": "ʙ"}, "Port Sandwich": {"ⁿr": "d", "ɾ": "r"}}


def R(names, page, text, loc=""):
    for n in names.split("|"):
        out = []
        for line in text.strip().splitlines():
            key = (n, line.split(" # ")[0].strip())
            if key not in SEEN:
                SEEN.add(key)
                for x, y in SYM.get(n, {}).items():
                    line = re.sub(rf"> {x}(?= |$)", f"> {y}", line, count=1)
                out.append(line)
        if out:
            b.rows(C[n], page, "\n".join(out), locator=loc, derivation="as-stated", parent="poc" if n in UNDER_PNCV else "")


NF = "_[a,o,u]"
# §4.1, Table 5: *d before nonfront vowels, *dr, *r (and *R where it is kept)
T5 = {"Uripiv": ("ⁿr / #_|r", "ⁿr / #_|r", "ɾ"), "Unua": ("r", "r", "ɾ"), "Aulua": ("ⁿr", "ⁿr", "ɾ"), "Banam Bay": ("ⁿr", "ⁿr", "ɾ"), "Bwenelang": ("ⁿr", "ⁿr", "ɾ"),
      "Nisvai": ("ⁿr", "ⁿr", "ɾ"), "Port Sandwich": ("ⁿr", "ⁿr", ""), "Maskelynes": ("ⁿd", "ⁿd", ""), "Avok": ("ⁿr", "ⁿr", ""), "Nasvang": ("ⁿr", "ⁿr", "ɾ"), "Axamb": ("ⁿr", "ⁿr", "ɾ")}
VAR = {"Unua": "Also r, unexplained (p. 411).", "Aulua": "Also d.", "Bwenelang": "Also d.", "Nisvai": "Also d (?).", "Maskelynes": "Word-finally dr.", "Avok": "Also d.", "Nasvang": "Also d.", "Axamb": "Also d."}
for n, (d, dr, r) in T5.items():
    if n == "Uripiv":
        R(n, "412", f"d > ⁿr / #_{'[a,o,u]'}\nd > r / V{NF}\ndr > ⁿr / #_\ndr > r", "Table 5")
    else:
        R(n, "412", f"d > {d} / {NF} # {VAR.get(n, 'Merged with *dr.')}\ndr > {dr}", "Table 5")
    if r:
        R(n, "412", f"r > {r}\nR > {r} / ? # Where *R is kept, it merges with *r (p. 402, n. 4).", "Table 5")
# §4.2, Table 6: palatalisation
J, CH = "ⁿd͡ʒ", "t͡ʃ"
R("Uripiv|Unua", "412-413", f"t > {J} / _[i,e] # Merges with *j, not with *s.\nd > {J} / _[i,e]\ns > s\nj > {J}\nt > t", "Table 6")
R("Port Sandwich|Avok", "412-413", f"t > {CH} / _[i,e] # Merges with *j, not with *s.\nd > {CH} / _[i,e]\ns > s\nj > {CH}\nt > ɾ", "Table 6")
R("Bwenelang|Nisvai|Nasvang|Axamb", "413, 417", f"t > {CH} / _[i,e] # Merges with *j, not with *s; the symbol is read from the forms in (23), 'penis'.", "§4.2")
R("Banam Bay|Maskelynes", "413", "t > t # No palatalisation: *tiana 'pregnant' > tian.\nd > s / _[i,e]\ns > s\nj > s", "§4.2")
R("Aulua", "414", "t > s / _[i,e]\nd > ⁿt͡ʃ / _[i,e] # One example, *kadik 'fire ant'.\ns > s\nj > s", "§4.2")
R("Nisvai|Nasvang|Axamb", "414", "t > ɾ # The default reflex.", "(15)")
R("Aulua|Bwenelang", "414", "t > t # Implied: *t > r is listed for five other Eastern languages only.", "§4.3")
# §4.4: *l and *r
R("Aulua|Bwenelang|Nasvang|Nisvai|Uripiv", "414", "l > l", "(16)")
R("Unua|Banam Bay", "415", "l > ɾ\nr > ɾ", "(17)")
R("Maskelynes", "415", "l > ɾ / _[i,u]\nl > l\nr > ɾ / _[i,u]\nr > l\nR > l / ? # Where *R is kept, it goes with *r.", "(18)")
R("Avok", "415", "l > ɾ / _[i,u]\nl > l / #_\nl > l / [i,u]_\nl > i / [e,a,o]_[e,a,o] # Or zero with raising of the vowel.\nr > ɾ / _[i,u]\nr > l / #_\nr > l / [i,u]_\nr > i / [e,a,o]_[e,a,o] # Or zero with raising of the vowel.", "(19)")
R("Port Sandwich", "416", "l > ɾ / _i\nl > l / #_\nl > i / ? # In other environments i or zero, with fronting of a neighbouring vowel.\nl > 0 / ?\nr > ɾ / _i\nr > l / #_\nr > i / ? # In other environments i or zero, with fronting of a neighbouring vowel.\nr > 0 / ?", "(20)")
R("Axamb", "416", "l > ɾ / _[i,u]\nl > l / _[e,a,o] # A change in progress: l and r both occur.\nl > ɾ / _[e,a,o] # A change in progress: l and r both occur.", "(22)")
# §2.4.2: bilabial trill
R("Uripiv|Unua|Avava|Neverver", "407", "b > ᵐʙ / _u # Sometimes also before *o; Lynch writes bb.", "(5)-(6)")
# §3: Northern Malakula
R("Malua Bay|Vovo|Botovro|Vao", "410", f"i > u / _Co\nd > ɾ / {NF}\ndr > ɾ\nr > ɾ\nR > ɾ / ? # Where *R is kept.", "(12)-(13)")
R("Vovo|Botovro|Vao", "409", "s > h # Unconditioned.", "(11)")
for v in "iu":
    R("Vovo|Botovro|Vao", "408", f"{v} > 0 / [i,u]C_#", "(7a)")
for v in "ieaou":
    R("Vovo|Botovro|Vao", "408", f"{v} > 0 / [e,a,o]C_#", "(7b)")
    if v in "eao":
        R("Vovo|Botovro|Vao", "408", f"{v} > {v} / [i,u]C_# # Kept after a high penultimate vowel.", "(7c)")
    R("Malua Bay|Tirax|V'ënen Taut|" + "|".join(n for n, *_ in NEW), "408", f"{v} > 0 / C_# # In nearly all Malakula languages, whatever the vowel; also before a lost final consonant.", "§3.1.1")
R("Ninde", "408", "i > 0 / C_# # Usually (n. 8).\nu > 0 / C_# # Usually (n. 8).\ne > e / C_# @sporadic # Kept in about 60 per cent of cases (with *o).\no > o / C_# @sporadic # Kept in about 60 per cent of cases (with *e).\na > a / C_# # Almost always.", "n. 8")
# §5: Western Malakula
R("Tape", "418", "p > 0 / _[o,u] # Usually lost even where the vowel itself is gone.\nj > d͡ʒ # Read from the forms: *voza > uje 'slap', *mazi > nəmej 'fish'.\ns > s # Read from the forms: *qusan > nuis 'rain' (p. 409).", "(24)")
R("Ninde", "418", "p > 0 / _[o,u]\np > p / _[o,u] # Where the back vowel was lost: *lavo > lap 'to plant'.", "(24)")
R("Lendamboi|Aveteian|Navwien", "419", "s > s\nj > s", "(25)")
R("Avava", "419", "s > h / _#\ns > s\nj > h / _#\nj > s", "(25)")
R("Näti", "419-420", "j > s\ns > s / _[i,e] # Some exceptions.\ns > h", "(26)")
R("Tirax", "420", "j > s\ns > s / _[i,e]\ns > h / _[i,e] @sporadic # s may be shifting to h.\ns > h", "(27)")
R("Naha'ai|Nahavaq", "420-421", "s > s / _[i,e]\ns > h\nj > h / _[i,e] # The mirror image of the split of *s.\nj > s", "(28)-(29)")
R("V'ënen Taut", "421-423", "j > s\ns > s / #_ # Only if it is still initial.\ns > s / _i\ns > 0 / _i# @sporadic\ns > 0", "(30)-(32)")
R("Ninde", "421-424", "j > s\ns > s / #_ # Only if it is still initial.\ns > s / _i\ns > i / ? @sporadic # For expected s and for expected zero (34).\ns > 0", "(30), (33)-(34)")
R("Nasarian", "421-425", "j > s\ns > i / #_a\ns > 0 / _[i,u] # Many words keep s (36).\ns > 0 / [i,u]_ # Many words keep s (36).\ns > s", "(30), (35)-(36)")
R("Neve'ei", "413", "j > ⁿs\nd > ⁿs / _[i,e]\nt > s / _[i,e]\ns > s", "(14)")
R("Larëvat", "413, 419", "j > ⁿs # Read from the form nəmens 'fish' (n. 22).", "n. 22")
if __name__ == "__main__":
    b.dec("lynch2016-tree", "Where do Lynch's (2016) Malakula groups go in the tree?",
          "Under a group Malakula under Central Vanuatu, with his three divisions and their linkages; the rows stay against POc, as Lynch states them. apply_edits.py lists the Malakula lects already in the sheet under them.",
          "Leave all Malakula languages directly under Central Vanuatu, and give his linkages as proposed groupings.", "407-428")
    b.dec("lynch2016-merge-no-symbol", "Lynch says of twelve western languages only that *d, *dr and *r stay distinct, or which of them merge (p. 411), without giving the reflexes.",
          "Written in the notes of the lects; no rows.", "Read the reflexes from his example forms.", "411")
    write("lynch2016-malakula", b.t, """# lynch2016-malakula

**Source.** Lynch, John. 2016. Malakula internal subgrouping: Phonological evidence. *Oceanic Linguistics* 55(2): 399-431. Read directly; the tables and examples from the page images.

**Entered.** Eleven groups and linkages (figs. 2-4); nineteen new languages; the reflexes stated for them and for eleven lects in the sheet, against POc.

**After the merge.** `apply_edits.py` lists the Malakula lects that were in the sheet under the new groups.

**Not entered.** The apicolabial shift (Table 3), which is in the sheet from Lynch & Brotchie (2010); rows for Nese and Naman, which have Lynch's own full accounts; the lexical irregularities (§§4.5, 5.3, 6); final vowels of the lects stated against PNCV other than Ninde.
""")
