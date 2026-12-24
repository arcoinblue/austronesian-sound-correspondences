#!/usr/bin/env python3
"""Himes (2006), The Kalamian microgroup of Philippine languages."""
from common import B, write

b = B("himes2006")
b.source(id="himes2006", author="Himes, Ronald S.", year="2006", title="The Kalamian microgroup of Philippine languages", kind="comparative",
         pub_type="presentation",
         notes="Consulted directly on 24 December 2026 (PDF of the paper; no venue or date is printed on it, and 2006 is taken from the file name).")
P = "pkalamian"
b.lect(id=P, name="Proto-Kalamian", alt_names="PKlm", type="proto-language", glottocode="kala1389", parent_id="pmp", clade="Kalamian",
       region="Northern Palawan", inherit="assumed-unchanged",
       orthography_note="Himes writes I for the raised central vowel (ɨ here) and N for ŋ; stress was lost.",
       notes="Himes derives it from Proto-Philippines, which is not a node here (decision ph-no-pph); his changes are restated against PMP. The microgroup is 'not particularly closer to one other microgroup' (abstract). Glottolog 5.4 puts Kalamian with Palawanic in Greater Central Philippine; since *R > l here, against the *ɡ of Proto-Greater Central Philippine, it is entered under PMP (decision himes2006-kalamian).")
b.canon(P, "2-7", "Himes's symbols, with ɨ for I and ŋ for N.")
b.inv(P, "2-7", "p t k q b d ɡ m n ŋ s l r w y i ɨ u a", proto=True, sym={"ɨ": "I", "ŋ": "N"},
      notes={"q": "Kept in Proto-Kalamian: the languages differ in *q before a consonant (Table 1, rule 3)."})
b.rows(P, "7", """
h > 0
z > d
j > d
ñ > n
R > l
d > r / V_V # In all three languages; *j and *z take part.
e > i / _Ci
e > u / _Cu
e > u / uC_[b,d,ɡ,m,n,ŋ,l,r]# # Before a final voiced consonant.
e > a / _[p,t,k,q,s]# # Before a final voiceless consonant.
e > a / _y# # *-ey reinterpreted as *-ay (p. 6).
e > ɨ
""", derivation="composed", locator="Table 1")
AG, KT, KR, CO = "agut1237", "cala1258", "karamiananen", "coron-tagbanwa"
b.lect(id=AG, name="Agutaynen", type="language", glottocode=AG, iso639_3="agn", parent_id=P, region="Agutaya and nearby islands; Palawan")
b.lect(id=KT, name="Kalamian Tagbanwa", type="language", glottocode=KT, iso639_3="tbk", parent_id=P, representative=CO,
       notes="Two coordinate dialects in Himes (2006: 2): Tagbanwa of Coron and Karamiananen.")
b.lect(id=CO, name="Coron Tagbanwa", type="dialect", glottocode=KT, parent_id=P, language_id=KT, notes="Himes's TbwK: the dialect of Coron (Reid 1977).")
b.lect(id=KR, name="Karamiananen", type="dialect", glottocode=KT, parent_id=P, language_id=KT,
       notes="Busuanga and Dipalengged Island. The Glottocode is that of the language: Glottolog 5.4 has no dialect of this name.")
C = "locator"
b.rows(AG, "5-7", """
p > ʔ / _C
t > ʔ / _C
k > ʔ / _C
q > ʔ / _C
s > ʔ / _C
t > s / _i
s > s / _i
s > t
k > 0
q > k
p > p
t > t
b > b
ɡ > ɡ
""", locator="Table 1")
b.rows(KR, "5-7", """
t > ʔ / _C
k > ʔ / _C
s > ʔ / _C
q > k
t > t͡ʃ / _i
s > t͡ʃ / _i
s > t
k > 0
p > p
t > t
b > w / [i,u]_a
b > β / V_V
b > b
ɡ > h / V_V
ɡ > ɡ
""", locator="Table 1")
b.rows(CO, "5-7", """
t > k / _C
s > k / _C
k > k / _C
q > k
k > 0
t > t
s > s
p > p
b > β / V_V
b > b
ɡ > ɣ / V_V
ɡ > ɡ
""", locator="Table 1")
for l in (AG, KR, CO):
    b.rows(l, "2-7", """
a > i / _i # In vowel sequences left by the loss of a consonant.
a > ɨ / _ɨ # In vowel sequences left by the loss of a consonant.
a > a
i > i
ɨ > ɨ
u > u
d > d
m > m
n > n
ŋ > ŋ
l > l
r > r
w > w
y > j
0 > ʔ / #_V # Non-phonemic.
0 > ʔ / V_# # Non-phonemic.
""", locator="Table 1")
b.dec("himes2006-kalamian", "Where does Proto-Kalamian go?", "Under PMP, with Himes's Proto-Philippines changes restated against PMP.",
      "Under Proto-Greater Central Philippine as in Glottolog 5.4 (Palawanic-Kalamian); *R > l would then have to come before the PGCPh merger of *R with *ɡ.", "1-7")
write("himes2006-kalamian", b.t, """# himes2006-kalamian

**Source.** Himes, Ronald S. [2006]. The Kalamian microgroup of Philippine languages. Conference paper, San Diego State University. Read directly.

**Entered.** Proto-Kalamian with its inventory; the changes of §2 and Table 1 for Proto-Kalamian, Agutaynen, Karamiananen and Coron Tagbanwa. PPh changes are restated against PMP (`composed`).

**Not entered.** Pronouns and lexical innovations (§§3-5); loans with *R > g or y; the single items Himes treats as exceptions.
""")
