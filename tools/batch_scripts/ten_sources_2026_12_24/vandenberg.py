#!/usr/bin/env python3
"""Van den Berg (2003), Tukang Besi and the Muna-Buton languages (PL 550: 87-114), and van den Berg (1991), Muna historical phonology."""
from common import B, write
from pl550 import chapter

b = B("vandenberg2003")
b.source(**chapter("vandenberg2003", "van den Berg, René", "The place of Tukang Besi and the Muna-Buton languages", "87-113",
                   "Consulted directly on 24 December 2026; Table 4 (p. 94) read from the page image."))
P, N = "pmunabuton", "pnucmunabuton"
b.lect(id=P, name="Proto-Muna-Buton", alt_names="PMB", type="proto-language", glottocode="muna1246", parent_id="pecel", clade="Muna-Buton",
       region="Muna, Buton and the Tukang Besi Islands, Southeast Sulawesi", inherit="assumed-unchanged",
       orthography_note="Van den Berg's symbols. *w was probably [β], *R [ʁ] or [ɣ], *q a voiceless uvular plosive (p. 95).",
       notes="Van den Berg states the changes from PMP (Table 4, p. 94); those that Proto-Celebic or Proto-Eastern Celebic already carry (*ə > *o, *-ay, *-aw, *h, *d > *r) are not repeated. PMP *z is the *j of Proto-Celebic. Mead (2003: 135) has a Southeastern Celebic node above it (decision mead2003a-nodes).")
b.canon(P, "95", "Van den Berg's symbols.")
b.inv(P, "95", "p t k q ɓ ɗ ɡ s R h m n ŋ l r w y i e a o u", proto=True,
      notes={"R": "Probably [ʁ] or [ɣ].", "w": "Probably [β].", "q": "Assumed to be a voiceless uvular plosive."})
for x, y in (("ᵐp", "mp"), ("ⁿt", "nt"), ("ᵑk", "ŋk"), ("ᵐb", "mb"), ("ⁿd", "nd"), ("ᵑɡ", "ŋg"), ("ⁿs", "ns")):
    pl = {"m": "bilabial", "n": "alveolar", "ŋ": "velar"}[y[0]]
    b.ph(P, x, "C", pl, "prenasalized-fricative" if x == "ⁿs" else "prenasalized-plosive", "voiced" if x[-1] in "bdɡ" else "voiceless", "", sym=y, page="95", notes="Functions as a unit (p. 95).")
b.rows(P, "94-95", """
k > k
k > s / ? # 'Widespread in Nuclear Muna-Buton'; in Tukang Besi only in suffixes (p. 96).
b > ɓ / ?
b > w / ?
r > r / ?
r > ɗ / ?
j > s # PMP *z.
j > ɗ / ? @sporadic # PMP *z.
y > y / o_# # PMP *-ej > *-oy.
y > y / u_#
y > 0
ñ > n
R > R / ?
R > 0 / ?
s > s / ?
s > h / ?
w > 0
p > p
t > t
q > q
m > m
n > n
ŋ > ŋ
l > l
i > i
u > u
e > e
a > a
o > o
""", locator="Table 4", derivation="composed")
b.lect(id=N, name="Proto-Nuclear Muna-Buton", alt_names="PNMB", type="proto-language", glottocode="nucl1573", parent_id=P, clade="Nuclear Muna-Buton",
       inherit="assumed-unchanged", inherit_source_id="vandenberg2003", inherit_page="94")
b.canon(N, "94", "Van den Berg's symbols.")
b.rows(N, "92-94", "u > i / _+y\ny > i / u+_\no > e / _+y\ny > e / o+_\nR > 0", locator="Table 4", derivation="composed",
       notes="The reflex of all five Nuclear Muna-Buton languages of the table.")
b.t["lects"].append(dict(id="munic", name="Munic", type="group", glottocode="muni1256", parent_id=N, notes="Van den Berg (2003: 88-90): Muna, Busoa, Kaimbulawa, Pancana, Liabuku, Kioko. No proto-language is reconstructed."))
b.t["lects"].append(dict(id="butonic", name="Butonic", type="group", glottocode="buto1237", parent_id=N, notes="Van den Berg (2003: 88-90): Cia-Cia, Kumbewaha, Lasalimu. No proto-language is reconstructed."))
TB, MU, BU, KA, CI, LA = "tuka1248", "muna1247", "buso1238", "kaim1241", "ciac1237", "lasa1237"
for i, n, iso, par, tr, alt, note in (
        (TB, "Tukang Besi North", "khc", P, "", "Tukang Besi", "Entered under the northern language, which Donohue (1999), van den Berg's source, describes; van den Berg writes only 'Tukang Besi'."),
        (MU, "Muna", "mnb", N, "munic", "Wuna", ""), (BU, "Busoa", "bup", N, "munic", "", ""), (KA, "Kaimbulawa", "zka", N, "munic", "", ""),
        (CI, "Cia-Cia", "cia", N, "butonic", "", ""), (LA, "Lasalimu", "llm", N, "butonic", "", "")):
    b.lect(id=i, name=n, alt_names=alt, type="language", glottocode=i, iso639_3=iso, parent_id=par, tree_parent=tr, notes=note)
V = "i > i\nu > u\ne > e\na > a\no > o\nm > m\nn > n\nl > l\nɓ > ɓ\ns > s"
b.rows(TB, "94", V + """
u > u / _+y
y > u / u+_
o > o / _+y
y > o / o+_
p > p / ?
p > h / ?
t > t
k > k
q > ʔ / ? # Medially ʔ, with one exception; initially ʔ or ∅ (p. 96).
q > 0 / #_ @sporadic
w > w
r > r
ɗ > ɗ
ŋ > ŋ
R > h
h > h
""", locator="Table 4")
b.rows(BU, "94", V + "\np > p / ?\np > f / ?\nt > t\nk > ʔ\nq > h\nw > w\nr > ɣ\nŋ > ŋ / ?\nŋ > n / ?\nh > h", locator="Table 4")
b.rows(KA, "94", V + "\np > p\nt > t\nk > k\nq > h\nw > w\nr > ʕ\nŋ > n\nh > 0", locator="Table 4")
b.rows(CI, "94", V + "\ns > 0 / ? # PMP *z is ∅ here, where PMB has *s.\np > p\nt > t͡ʃ / _[i,u]\nt > t\nk > k\nq > h / ?\nq > k / ? @sporadic\nw > w\nr > r\nɗ > ɗ\nŋ > ŋ\nh > 0", locator="Table 4")
b.rows(LA, "94", V + "\ns > 0 / ? # PMP *z is ∅ here, where PMB has *s.\np > p\nt > t͡ʃ / _[i,u]\nt > t\nk > k\nq > 0 / ?\nq > k / ? @sporadic\nw > w\nr > r\nŋ > ŋ\nh > 0", locator="Table 4")
b.dec("vandenberg2003-ambiguous", "PMP *k and *z give PMB *s, and PMP *s gives PMB *s or *h; Table 4 lists the languages against PMP only. How are the daughters stated?",
      "Against Proto-Muna-Buton: the language's reflex of PMP *k other than s is entered as that of PMB *k, ∅ from PMP *s (Kaimbulawa, Cia-Cia, Lasalimu) as that of PMB *h, and ∅ from PMP *z as a second reflex of PMB *s in Cia-Cia and Lasalimu. Cells with '?' and 'v.c.' (vowel coalescence) are left out.",
      "Enter the table against PMP with `parent_lect_id`.", "94-97")

# ---- Muna in detail
b.S = "vandenberg1991"
b.source(id="vandenberg1991", author="van den Berg, René", year="1991", title="Muna historical phonology", kind="comparative", pub_type="chapter",
         container_title="Studies in Sulawesi linguistics, part II", editors="Sneddon, James N.", pages="1-28", place="Jakarta",
         publisher="Universitas Katolik Indonesia Atma Jaya", series="NUSA 33",
         notes="Consulted directly on 24 December 2026 (the second half through OCR). Container, series and publisher are not printed on the PDF and were supplied from general knowledge; to be checked.")
b.inv(MU, "4", "p b t d k ɡ ɓ m n ŋ f s ʁ h l r w i e a o u", sym={"ɓ": "bh", "ʁ": "gh", "ɡ": "g", "ŋ": "ng"})
b.ph(MU, "d̪", "C", "dental", "plosive", "voiced", "", sym="dh", page="4", notes="In loans only.", status="marginal")
for x, y in (("ᵐp", "mp"), ("ᵐb", "mb"), ("ⁿt", "nt"), ("ⁿd", "nd"), ("ᵑk", "ngk"), ("ᵑɡ", "ngg"), ("ⁿs", "ns")):
    pl = {"m": "bilabial", "n": "velar" if y.startswith("ng") else "alveolar"}[y[0]]
    b.ph(MU, x, "C", pl, "prenasalized-fricative" if x == "ⁿs" else "prenasalized-plosive", "voiced" if x[-1] in "bdɡ" else "voiceless", "", sym=y, page="4")
b.rows(MU, "7-17", """
p > f / _V#
p > f / #_ in words of three or more syllables
p > p # With exceptions to both conditions.
t > t
k > s / _a, stressed
k > k
q > ʁ # Written gh.
ɓ > b / _u
ɓ > ɓ
w > w
r > r
ɗ > d # Written d; van den Berg (2003: 94) prints it as an implosive.
s > h / #_a
s > h / V_V @sporadic # Between vowels s and h both occur.
s > s
h > h
l > l
m > m
n > n
ŋ > n
""", derivation="composed", notes="Stated against PMP.")
b.rows(MU, "5-6", """
i > i
u > u
e > e
a > a
o > o
a > e / _Ci @sporadic
a > e / iC_ @sporadic
i > e / _Ca @sporadic
a > e / uC_ @sporadic
i > e / uC_ @sporadic
u > i / ? @sporadic
o > i / ? @sporadic
a > o / antepenultimate syllable @sporadic
a > u / antepenultimate syllable @sporadic
""", derivation="composed")
b.dec("vandenberg1991-muna", "Van den Berg (1991) states Muna from PMP; van den Berg (2003) reconstructs Proto-Muna-Buton between them. How are the 1991 rows entered?",
      "Restated against Proto-Nuclear Muna-Buton (`composed`), with the conditions of 1991. The coalescence of vowels around lost *j and *R (tables pp. 14-15) is not entered.",
      "State them against PMP with `parent_lect_id`.", "4-17")
write("vandenberg-muna-buton", b.t, """# vandenberg-muna-buton

**Sources.** Van den Berg, René. 2003. The place of Tukang Besi and the Muna-Buton languages. In Lynch (ed.), 87-113; and van den Berg, René. 1991. Muna historical phonology (pp. 1-28). Both read directly.

**Entered.** Proto-Muna-Buton (inventory p. 95, changes Table 4 and §3.4) and Proto-Nuclear Muna-Buton; the groups Munic and Butonic; Tukang Besi, Muna, Busoa, Kaimbulawa, Cia-Cia and Lasalimu with the reflexes of Table 4; the Muna inventory and the conditions of 1991.

**Not entered.** The Table 4 cells with `?` or `v.c.`; the irregular developments of §3.7; sporadic changes of §3.6 beyond the lenitions; vowel coalescence around *j and *R in Muna; the loan phonemes c j y of Muna.
""")
