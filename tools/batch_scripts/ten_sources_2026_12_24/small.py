#!/usr/bin/env python3
"""Three short ones: Charles (1974), McGinn (2003) and Blust (2003, Selau)."""
from common import B, write
from pl550 import chapter

# ---------------- Charles 1974
b = B("charles1974")
b.source(id="charles1974", author="Charles, Mathew", year="1974", title="Problems in the reconstruction of Proto-Philippine phonology and the subgrouping of the Philippine languages",
         kind="comparative", pub_type="article", container_title="Oceanic Linguistics", volume="13", issue="1/2", pages="457-509",
         url_or_doi="https://www.jstor.org/stable/3622751", notes="Consulted directly on 24 December 2026.")
b.rows("taga1270", "473", "d > l / V_V # Stated for *(d,j), which Proto-Greater Central Philippine has merged.\nd > r / l_ # The cluster *l(d,j); the *l is lost.", locator="§3.2.2", derivation="composed")
b.rows("mong1342", "459, 473", "d > j / V_V # Stated for *(d,j).\na > o / first syllable of reduplicated monosyllables", derivation="composed")
write("charles1974-philippine", b.t, """# charles1974-philippine

**Source.** Charles, Mathew. 1974. Problems in the reconstruction of Proto-Philippine phonology and the subgrouping of the Philippine languages. *Oceanic Linguistics* 13(1/2): 457-509. Read directly.

**Entered.** Four rows for Tagalog and Bolaang Mongondow, restated against Proto-Greater Central Philippine.

**Not entered.** Charles's Proto-Philippine phonemes *p t s k b d j R m n ñ ŋ l q h y w, *i u e a (no Proto-Philippines node: decisions `ph-no-pph`, `blust1991-pph`); the *R and *j reflexes by language (§6, pp. 479-480), most of whose languages are not lects and which Blust (1991) covers; the cluster etyma of §2; Sangirese *a, *i, *u > ə in reduplicated monosyllables (p. 459), a rule about word shape.
""")

# ---------------- McGinn 2003
b = B("mcginn2003")
b.source(**chapter("mcginn2003", "McGinn, Richard", "Raising of PMP *a in Bukar-Sadong Land Dayak and Rejang", "37-64",
                   "Consulted directly on 24 December 2026 (pp. 37-49; the appendix, pp. 52-64, only for examples)."))
R, S = "prejang", "pbukarsadong"
b.lect(id=R, name="Proto-Rejang", alt_names="PR", type="proto-language", glottocode="reja1240", parent_id="pmp", clade="Rejang", region="Bengkulu and South Sumatra",
       inherit="assumed-unchanged", notes="Reconstructed from five dialects (p. 43). McGinn finds no close relative with certainty and proposes Land Dayak (§4), against which he gives two objections (p. 48); entered directly under PMP. Glottocode of the language, whose dialects it covers.")
b.lect(id=S, name="Proto-Bukar-Sadong", alt_names="PBS", type="proto-language", glottocode="buka1257", parent_id="pmp", tree_parent="pbsld", clade="Bukar-Sadong", region="Serian District, Sarawak",
       inherit="assumed-unchanged", notes="A Bidayuh (Land Dayak) dialect group. McGinn states its changes from PMP, which is therefore the predecessor of its rows; it is listed under Proto-Bidayuh-Southern Land Dayak.")
b.canon(R, "39-41, 52-64", "McGinn's symbols."); b.canon(S, "43-45, 52-64", "McGinn's symbols; his ʌ is kept.")
b.rows(R, "39-41", """
a > ə / antepenultimate syllable
a > o / _Cu
a > u / _Cu, open final syllable # *sapu > *supu 'broom', against *manuk > *monok 'chicken'.
a > ə / _Ci(C)#, closed final syllable # *laŋit > *ləŋət 'sky'.
a > i / _Ci, open final syllable # *tali > *tili 'rope'.
a > i / uC_# # *duha > *dui 'two'.
a > o / eC_# # *depa > *dəpo 'fathom'.
a > i / _# # *mata > *mati 'eye'; ə in pronouns: *kita > *itə.
a > ə / _[w,y]# # *Danaw > *danəw 'lake'.
a > ə / _C#, after a vowel other than *e, C not velar or *q # *bulan > *bulən 'moon'.
a > a
e > ə
z > j
q > h / _# # *hasaq > *asah 'sharpen'.
h > 0
""".replace("_Ci(C)#, closed final syllable", "_Ci, closed final syllable"), locator="§2.2")
b.rows(S, "38, 43-45, 48", """
a > ə / antepenultimate syllable
a > ə / _# # *mata > *batəh, with a final h.
0 > h / _#, after ə from *a
a > ʌ / _C#, after a vowel other than *e, C not velar or *q # *bulan > *burʌn 'moon'.
a > u / _+w # *Danaw > *danu 'lake'.
w > u / a+_
a > i / _+y # *punay > *puni 'dove'.
y > i / a+_
a > a
e > ə
l > r
q > ʔ / _#
z > j
h > 0
""", locator="§4.3")
b.dec("mcginn2003-rejang", "McGinn proposes that Rejang subgroups with Bukar-Sadong (Land Dayak). Is a node entered?",
      "No: he calls it far from proven (p. 47) and gives two objections (p. 48). Proto-Rejang is directly under PMP, with Land Dayak not even as an alternative parent.",
      "Give Proto-Rejang `alt_parents` pld:mcginn2003.", "42-49")
write("mcginn2003-rejang", b.t, """# mcginn2003-rejang

**Source.** McGinn, Richard. 2003. Raising of PMP *a in Bukar-Sadong Land Dayak and Rejang. In Lynch (ed.), 37-64. Read directly.

**Entered.** Proto-Rejang and Proto-Bukar-Sadong with the developments of PMP *a (§§2.2, 4.3) and the consonant changes the paper states (p. 38, §4.4).

**Not entered.** Table 1 (Rejang Musi outcomes of the four vowels, after Blust 1984), which gives no conditions; the Kebanagung reflexes of Table 2 (final syllables: əy, əC); the other vowels and consonants, which the paper only exemplifies; pre-stopped and 'barred' nasals.
""")

# ---------------- Blust 2003, Selau
b = B("blust2003b")
b.source(**chapter("blust2003b", "Blust, Robert", "Vowelless words in Selau", "143-152", "Consulted directly on 24 December 2026.", "b"))
SE = "sela1258"
b.rows(SE, "146-149", """
t > t͡s / _[i,u] # An alveolar affricate, written c; now in contrast with t. Blust: before high front vowels.
p > 0 / V_V # *tupa > tua 'derris root'.
k > 0 / V_V # *ikan > iana 'fish'.
i > 0 / _#
u > 0 / _# # *kutu > wut 'louse'.
i > ə / C_C # In complementary distribution with zero; not phonemic in Blust's analysis. *lima > ləma 'five'.
u > ə / C_C # *qatun > atən 'bonito'.
a > a
e > e
o > o
""".replace("t > t͡s / _[i,u]", "t > t͡s / _i"), parent="poc", notes="Stated against POc.")
b.dec("blust2003b-selau", "Blust gives an inventory of Selau (p t c k b (d) g m n ŋ s l r w, a e i o u and a non-phonemic ə, p. 146), and Ross (1988) supplies the consonant rows. Which inventory does Selau take?",
      "None is entered: the inventory stays generated, because Ross's symbols for the dialect differ. Blust's vowel developments are rows against POc.",
      "Enter Blust's inventory as sourced and respell Ross's reflexes.", "146")
write("blust2003b-selau", b.t, """# blust2003b-selau

**Source.** Blust, Robert. 2003. Vowelless words in Selau. In Lynch (ed.), 143-152. Read directly.

**Entered.** The fate of the POc vowels in Selau, *t > c before *i, and the loss of medial *p and *k, as rows against POc.

**Not entered.** The inventory of p. 146 (decision `blust2003b-selau`); echo vowels; stress; vowel and consonant length.

## The other chapters of Lynch (ed.) 2003

- Wolff, *The sounds of Proto Austronesian* (1-14), Tadmor, *Final /a/ mutation* (15-36), Schmidt, *Rotuman short forms* (175-208), Wolff, *Fijian reflexes* (209-227), and Mead, *Evidence for a Celebic supergroup* (115-141) were skimmed, not read closely; no rows. Wolff's PAn is close to the system he published in 2010; his Fijian reflexes are stated from his PAn past POc and mix Wayan and Bauan forms; Tadmor treats an areal change across languages with different ancestors; Schmidt is synchronic morphophonology. Mead's six Celebic changes are rows already (via Zobel 2020 and Grimes & Edwards 2026).
- Lynch, *The bilabials in Proto Loyalties* (153-173) was entered on 23 November 2026.
""")
