#!/usr/bin/env python3
"""Himes (1998), The Southern Cordilleran group of Philippine languages (§2, pp. 120-139)."""
from common import B, DAY, same, write

b = B("himes1998")
b.source(id="himes1998", author="Himes, Ronald S.", year="1998", title="The Southern Cordilleran group of Philippine languages", kind="comparative",
         pub_type="article", container_title="Oceanic Linguistics", volume="37", issue="1", pages="120-177", url_or_doi="https://www.jstor.org/stable/3623282",
         notes=f"Consulted directly on {DAY} (JSTOR scan; §2, pp. 120-139, read from the page images).")
CC, SC, WSC, NSC = "pscc", "psc", "pwsc", "pnusc"
INV = "p t k ʔ b d ɡ s m n ŋ l w y i ɨ u a"
b.lect(id=CC, name="Proto-South-Central Cordilleran", alt_names="PSCC", type="proto-language", glottocode="sout3211", parent_id="pnl", clade="South-Central Cordilleran",
       region="Northern Luzon", orthography_note="Himes writes the high central vowel as barred i (ɨ). Vowel length (*V:) is distinctive in open syllables.",
       notes="Table 2 (p. 121): 14 consonants, four vowels and vowel length. Neither *ʔ nor *ɨ was word-final, and a glide did not share a syllable with its homorganic vowel (p. 122). Himes gives no list of changes from Proto-Cordilleran; those entered are read from his reconstructions (decision himes1998-pscc).")
b.canon(CC, "121", "Himes's symbols.")
b.inv(CC, "121", INV, sym={"ɡ": "g"}, proto=True)
b.rows(CC, "121-127", """
R > l # Read from the forms: PMP *daRaq, *qiteluR and the like have *l in the Cordilleran reconstructions (Himes 1997: 107-109: *baRat 'banana' > *ba:lat, *beRek 'pig' > *bilik).
j > ɡ # Read from the forms: *pajey 'rice' > *pa:gɨy (Himes 1997: 107).
ə > ɨ # Only the symbol differs from Reid's *ə, apart from its height.
""", derivation="composed", decision="himes1998-pscc")
b.rows(CC, "121", same("p t k ʔ b d ɡ s m n ŋ l w y i u a"), derivation="implied-retention", notes="In Table 2; no change is stated.")
b.lect(id=SC, name="Proto-Southern Cordilleran", alt_names="PSC", type="proto-language", glottocode="sout2907", parent_id=CC, clade="Southern Cordilleran", region="Northern Luzon",
       inherit="stated-unchanged", inherit_source_id="himes1998", inherit_page="120-122", inherit_note="The inventory of Table 2 is the one inherited (p. 120); no segmental change is stated for this stage.",
       notes="Vowel length was lost and stress moved to the first syllable of a word if that syllable was open and had a vowel other than *ɨ (p. 122); this is not a segment correspondence. Table 1 (p. 121) is the tree used here.")
b.canon(SC, "120-122", "Himes's symbols.")
b.lect(id=WSC, name="Proto-West Southern Cordilleran", alt_names="PWSC", type="proto-language", glottocode="west2550", parent_id=SC, clade="West Southern Cordilleran", region="Northern Luzon",
       inherit="stated-unchanged", inherit_source_id="himes1998", inherit_page="121-123", inherit_note="No segmental change is stated for this stage; its innovation is the gemination of intervocalic consonants under affixation and in plural nouns (p. 123).")
b.canon(WSC, "121-123", "Himes's symbols.")
b.lect(id=NSC, name="Proto-Nuclear Southern Cordilleran", alt_names="PNuSC", type="proto-language", glottocode="nucl1542", parent_id=WSC, clade="Nuclear Southern Cordilleran", region="Northern Luzon",
       inherit="stated-unchanged", inherit_source_id="himes1998", inherit_page="121, 125-135", inherit_note="No segmental change is stated for this stage; Himes derives Ibaloy, Karaw and Kalanguya from its forms.")
b.canon(NSC, "121, 125-135", "Himes's symbols.")

PNG, IBL, KAR, KLN, ILT = "pang1290", "ibal1244", "kara1487", "pkalanguya", "ilon1239"
b.lect(id=PNG, name="Pangasinan", type="language", glottocode=PNG, iso639_3="pag", parent_id=WSC, region="Pangasinan, Luzon", notes="Data from Lingayen and Labrador (p. 175).",
       orthography_note="Himes writes y for j and barred i for ɨ. Table 3 (p. 122) prints the inventory with asterisks.")
b.inv(PNG, "122", "p t k ʔ b d ɡ s m n ŋ l r w j i ɨ u a", sym={"ɡ": "g", "j": "y"}, notes={"r": "From *d after a vowel; a separate phoneme because of loans (pp. 124-125)."})
b.rows(PNG, "123-125", """
ʔ > 0 / V_C # Lost with compensatory length of the preceding vowel: *ku'gip > ku:gip 'dream'.
ʔ > 0 / C_ # The glottal changes places with the consonant first, then gives length to the vowel before it: *biti'win > biti:win 'star', *da'pul > da:pul 'ashes'.
ʔ > ʔ / V_V
ʔ > 0 / #_ # 'Appears to have lost' it, as prefixed forms show.
d > r / V_
d > d
ɨ > ɨ / _Cɨ # *binɨg > binɨg 'back'; also where a prefix protects the vowel.
ɨ > a / initial syllable # In words of the form Ci.CV(C) with stress on the second syllable: *tɨlu > talu 'three'.
ɨ > ɨ
a > i / ? @sporadic # *baʔal > biʔil 'G-string', *kitlab > kitlib 'to bite'.
a > a
u > i / ? @sporadic # *bukliw > bikliw 'neck'.
u > u
i > i
""", locator="§2.1")
b.rows(PNG, "122", same("p t k b ɡ s m n ŋ l w") + "\ny > j", locator="Table 3", notes="Only *d and *ʔ show more than one reflex (p. 124).")

b.lect(id=IBL, name="Ibaloy", alt_names="Ibaloi;Inibaloi", type="language", glottocode=IBL, iso639_3="ibl", parent_id=NSC, region="Benguet, Luzon",
       orthography_note="Himes writes č (š) for t͡ʃ (ʃ), y for j, ǰ for d͡ʒ, a dotted k for the backed velar stop of *k and a k with a subscript breve for the fronted one of *ɡ.",
       notes="Twelve locales (p. 175); the rows give what all share, and the local differences are in their notes (decision himes1998-ibaloy).")
b.inv(IBL, "125", "p t k ʔ b d ɡ t͡ʃ m n ŋ l w j i ɨ o a", sym={"k": "ḳ", "ɡ": "g", "t͡ʃ": "č (š)", "j": "y"},
      notes={"k": "Noticeably backed [k̠] (p. 128); Table 4 also has the fronted voiceless velar from *ɡ, entered with *ɡ.", "t͡ʃ": "The northern reflex of *d (Kabayan, Atok, Natubleng); the other locales have ʃ (p. 127).", "o": "From *u."})
b.ph(IBL, "s", "C", "alveolar", "fricative", "voiceless", "", sym="s", page="127", notes="Missing from Table 4, but in the text ('no appreciable variation ... *s') and in the forms.")
b.ph(IBL, "ɾ", "C", "alveolar", "tap", "voiced", "", sym="r", page="127-128", notes="From *d; not in Table 4. Himes treats the variants of the voiced stops as phonemes, because of overlaps and loans (p. 128).")
UNSTR = "after an unstressed vowel"
b.rows(IBL, "125-129", f"""
l > d / #_
l > d / C_
l > d / {UNSTR}
l > l # *wálu > gʷálo 'eight', *ʔúlat > ʔólat 'vein'.
y > j
d > t͡ʃ / #_ # Kabayan, Atok, Natubleng; ʃ in all other locales.
d > t͡ʃ / C_ # Kabayan, Atok, Natubleng; ʃ in all other locales.
d > t͡ʃ / {UNSTR} # Kabayan, Atok, Natubleng; ʃ in all other locales.
d > ɾ / after a stressed vowel, before a vowel # Written r.
d > d / syllable-final
ɡ > k / #_ # A fronted voiceless velar, distinct from the backed reflex of *k; not in Natubleng.
ɡ > k / C_ # A fronted voiceless velar; not in Natubleng.
ɡ > k / {UNSTR} # A fronted voiceless velar; not in Natubleng.
ɡ > ɡ
w > w
a > ɨ / unstressed syllable # In the first syllable, when an affix moves the stress: tába, matɨbá 'fat'.
a > a
ɨ > a / initial syllable @sporadic # More often in Itogon (Tinungdan) and I-wak.
ɨ > i / before a geminate @sporadic # Natubleng.
ɨ > ɨ
u > o
i > i
k > k # Backed.
""", locator="§2.2")
b.rows(IBL, "127-128", same("p t ʔ s m n ŋ b"), locator="§2.2.4")
b.allo(IBL, "b", "v", "V_V, after a stressed vowel", "128", "Not in Kabayan, Bokod, I-wak and Natubleng.")
for e in ("#_", "C_", UNSTR):
    b.allo(IBL, "j", "d͡ʒ", e, "127", "The environments in which *l gives d; not immediately after i. Himes writes ǰ.")
    b.allo(IBL, "w", "ɡʷ", e, "128", "Tuba, Bokod, I-wak and (with v) Itogon in the text; v in Sablan, La Trinidad and Tublay, vʷ in Atok, bʷ in Kabayan; no variation in Natubleng. The table gives Tuba v and Itogon gʷ, v. The environments are taken to be those of *y (p. 128: the examples are initial or after an unstressed vowel).")
b.allo(IBL, "p", "f", "V_V, after a stressed vowel", "128", "Sablan, La Trinidad, Tuba, Itogon, Tublay.")
b.allo(IBL, "k", "h", "V_V, after a stressed vowel", "128", "Sablan, La Trinidad, Tuba, Itogon, Atok; written h.")

b.lect(id=KAR, name="Karaw", alt_names="Karao", type="language", glottocode=KAR, iso639_3="kyj", parent_id=NSC, region="Bokod, Benguet, Luzon",
       orthography_note="Himes writes č for t͡ʃ, ǰ for d͡ʒ, y for j; ʌ is his symbol for the lowered *ɨ.", notes="Table 5 (p. 129), after Sherri Brainard: 22 consonants and four vowels.")
b.inv(KAR, "129", "p t k ʔ b d ɡ ɸ θ x t͡ʃ d͡ʒ m n ŋ l ɾ s w j i ʌ o a", sym={"k": "ḳ", "ɡ": "g", "x": "x̣", "t͡ʃ": "č", "d͡ʒ": "ǰ", "ɾ": "ř", "j": "y"},
      notes={"k": "Table 5 also has a fronted k, the reflex of *ɡ."})
b.ph(KAR, "ɡʷ", "C", "velar", "plosive", "voiced", "", sym="gʷ", page="129")
b.rows(KAR, "129-131", f"""
p > ɸ / after a stressed vowel
p > p
t > θ / after a stressed vowel
t > t
k > x / after a stressed vowel
k > k
b > ɡ / after stressed *u
b > ɡʷ / after stressed *a
b > w / after stressed *a @sporadic # One instance: *lábi > ʔadáwi 'night'.
b > b
d > t͡ʃ / #_
d > t͡ʃ / C_
d > t͡ʃ / {UNSTR}
d > ɾ / after a stressed vowel, before a vowel
d > d / syllable-final
ɡ > k / #_ # A fronted voiceless velar.
ɡ > k / C_ # A fronted voiceless velar.
ɡ > k / {UNSTR} # A fronted voiceless velar.
ɡ > x / after stressed *a # Merges with *k here.
ɡ > j / after stressed *i
m > w / after a stressed nonback vowel, before a nonback vowel
m > m
l > d / #_
l > d / C_
l > d / {UNSTR}
l > l
w > ɡʷ / #_
w > ɡʷ / C_
w > w
y > d͡ʒ / #_
y > d͡ʒ / {UNSTR} # Not after i.
y > j
ɨ > o / _w#
ɨ > i / _y#
ɨ > a / initial syllable # Frequent in disyllables, preferentially after a voiceless segment.
ɨ > ʌ
u > o
""", locator="§2.3")
b.rows(KAR, "129-131", same("ʔ s n ŋ i a"), locator="§2.3")

b.lect(id=KLN, name="Proto-Kalanguya", alt_names="PKln;Kalanguya;Kallahan", type="proto-language", glottocode="kall1244", parent_id=NSC, clade="Kalanguya", region="Ifugao, Nueva Vizcaya, Benguet",
       inherit="stated-unchanged", inherit_source_id="himes1998", inherit_page="131-135", inherit_note="Himes writes Proto-Kalanguya forms with the segments of Proto-Nuclear Southern Cordilleran; Kalanguya has undergone few consonant changes (p. 134).",
       notes="The six dialects of the paper are listed under it. *s is kept because Mandek-ey has s; it may have been restored there under Kankanaey and Ibaloy influence (pp. 134-135).")
b.canon(KLN, "131-135", "Himes's symbols.")
KD = [("ahin1234", "Ahin Kalanguya", "AHN", "ahin1234", "Ahin, Tinoc, Ifugao"), ("kalanguya-mandekey", "Mandek-ey Kalanguya", "DKY", "", "Amlimay, Buguias, Benguet"),
      ("kalanguya-hanglulaw", "Hanglulaw Kalanguya", "HNG", "", "Amduntog, Asipolo, Ifugao"), ("kaya1320", "Kayapa Kalanguya", "KAY", "kaya1320", "Kayapa Proper, Nueva Vizcaya"),
      ("kalanguya-mankehang", "Mankehang Kalanguya", "KEH", "", "Tinudan, Kabayan, Benguet"), ("kele1259", "Keley-i Kalanguya", "KEL", "kele1259", "Antipolo, Asipolo, Ifugao")]
RK = {
    "AHN": "ɨ > e / _Cɨ\nɨ > a / initial syllable # Before a stressed vowel other than a reflex of *ɨ.\nɨ > e\ns > h",
    "DKY": "ɨ > ɨ / _w#\nɨ > a / initial syllable # Before a stressed vowel; not in affixed verb forms.\nɨ > ɨ\ns > s\na > ɨ / after a voiced stop, before *ɨ in the next syllable # Only in nonverbal prefixed forms: *bálɨg > ʔabɨllɨ́g 'big'.\na > a\n0 > ʔ / V_# # Nonphonemic.",
    "HNG": "ɨ > u / _w#\nɨ > i / _y#\nw > 0 / ɨ_#\ny > 0 / ɨ_#\nɨ > o\ns > h\na > o / _Cʔ # First syllable of a disyllabic root.\na > 0 / _w # Unstressed second syllable of a trisyllable: *ʔásawá > ʔahwáʔ 'spouse'.\na > o / unstressed syllable # Open second syllable of a trisyllable; also in the prefix before a closed first syllable.\na > a\n0 > ʔ / V_# # Nonphonemic.",
    "KAY": "ɨ > ə\ns > h",
    "KEH": "ɨ > ɨ / b_\nɨ > ɨ / _ɡ\nɨ > a / initial syllable # Before a stressed vowel; not in reduplicated syllables.\nɨ > ɨ\ns > h",
    "KEL": "u > e / _wV́\ni > e / _yV́\nɨ > e\ns > h\na > e / _Cʔ # First syllable of a disyllabic root.\na > 0 / _w # Unstressed second syllable of a trisyllable.\na > e / unstressed syllable # Open second syllable of a trisyllable; also in the prefix before a closed first syllable.\na > a\n0 > ʔ / V_# # Nonphonemic.",
}
for i, n, ab, gc, reg in KD:
    b.lect(id=i, name=n, alt_names=ab, type="language" if ab in ("KEL",) else "dialect", glottocode=gc, iso639_3={"KEL": "ify", "AHN": "kak"}.get(ab, ""), parent_id=KLN, region=reg,
           orthography_note="Himes writes y for j and barred i for ɨ.", inherit="stated-unchanged", inherit_source_id="himes1998", inherit_page="132-135",
           inherit_note="Himes describes the reflexes that differ from Proto-Kalanguya; the rest is unchanged.",
           notes={"HNG": "Glottolog has no code for this dialect.", "DKY": "Glottolog has no code for this dialect.", "KEH": "Glottolog has no code for this dialect."}.get(ab, ""))
    if ab in ("KEL", "HNG"):
        b.allo(i, "t", "s", "_i", "135", "Always [s] in Keley-i; in Hanglulaw [s] or [ç], apparently in free variation.")
    b.rows(i, "132-135", RK[ab] + "\ny > j", locator="§2.4")

b.lect(id=ILT, name="Ilongot", alt_names="Bugkalot", type="language", glottocode=ILT, iso639_3="ilk", parent_id=SC, region="Nueva Vizcaya and Quirino, Luzon",
       orthography_note="Himes writes y for j and barred i for ɨ.", notes="Four locales: Ganao, Payo, Kawayan and Kakiduge:n (p. 175). Table 7 (p. 136). Most cases of l are loans (p. 139).")
b.inv(ILT, "136", "p t k ʔ b d ɡ s ɣ m n ŋ l w j i ɨ o a", sym={"ɡ": "g", "ɣ": "γ", "j": "y"}, notes={"l": "Mostly in loans (p. 139)."}, status={"l": "marginal"})
b.rows(ILT, "136-139", """
a > ɨ / after a voiced stop # *gáyaŋ > gɨyáŋ 'spear'.
a > a
u > ɨ / _wɨ # Kawayan.
u > o
ɨ > o / _w#
ɨ > i / _y#
w > 0 / ɨ_#
y > 0 / ɨ_#
ɨ > a / before a voiced consonant @sporadic # Payo and Ganao.
ɨ > ɨ
ʔ > 0 / C_ # Metathesis with the consonant, then vowel length: *liŋʔɨt > ɣi:ŋɨt 'sweat'.
ʔ > ʔ / _[d,t,n,l] # Before an alveolar.
ʔ > 0 / _C # When the second syllable is closed, with length of the preceding vowel: *ku'gip > ko:gip 'dream'.
ʔ > ʔ
t > s / _i
t > t
s > s / _i
s > t
l > ɣ / #_
l > ɣ / C_
l > 0 / _ʔ # The preceding vowel is lengthened.
l > 0 / ɨ_# # Usually; after *u, *a and *i it is ɣ.
l > ɣ / _#
l > ɣ / ɨ_V
l > ɣ / V_V # ɣ and zero 'with equal frequency' (p. 139).
l > 0 / V_V # ɣ and zero 'with equal frequency' (p. 139).
l > ɣ / _C
""", locator="§2.5")
b.rows(ILT, "136", same("p k b d ɡ m n ŋ w i") + "\ny > j", locator="Table 7")
b.allo(ILT, "w", "v", "_V", "139", "Payo and Ganao.")
b.allo(ILT, "j", "ʒ", "_V", "139", "Payo; [z] in Ganao.")
if __name__ == "__main__":
    b.dec("himes1998-pscc", "Himes gives the inventory of Proto-South-Central Cordilleran but no changes from Proto-Cordilleran (Proto-Northern Luzon here). What stands between them?",
          "*R > *l, *j > *ɡ and *ə > *ɨ, read from the forms of Himes (1997, 1998); the other phonemes of his Table 2 are implied retentions. *r of Reid's Proto-Northern Luzon is left open.",
          "Enter the inventory only.", "121-127")
    b.dec("himes1998-ibaloy", "Himes describes twelve Ibaloy locales, which differ in the reflexes of *d, *ɡ, *w and in allophones. Are they entered as lects?",
          "No: one lect, with the reflex of the first-named or most widespread variant in the row and the local distribution in its note.",
          "Enter the locales as dialects of Ibaloy (Kabayan, Bokod and Daklan have Glottocodes).", "125-129")
    write("himes1998-southern-cordilleran", b.t, """# himes1998-southern-cordilleran

**Source.** Himes, Ronald S. 1998. The Southern Cordilleran group of Philippine languages. *Oceanic Linguistics* 37(1): 120-177. Read directly; §2 from the page images.

**Entered.** Proto-South-Central Cordilleran (Table 2), Proto-Southern, Proto-West Southern and Proto-Nuclear Southern Cordilleran, Proto-Kalanguya; Pangasinan, Ibaloy, Karaw, Ilongot and six Kalanguya dialects.

**Not entered.** Stress rules; gemination under affixation (pp. 123, 129, 135); morphology (§3); lexical reconstructions (§4).
""")
