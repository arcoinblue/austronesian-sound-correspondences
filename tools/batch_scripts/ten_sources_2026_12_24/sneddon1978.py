#!/usr/bin/env python3
"""Sneddon (1978), Proto-Minahasan: phonology, morphology and wordlist."""
from common import B, write

b = B("sneddon1978")
b.source(id="sneddon1978", author="Sneddon, James N.", year="1978", title="Proto-Minahasan: Phonology, morphology and wordlist", kind="comparative",
         pub_type="book", place="Canberra", publisher="Pacific Linguistics", series="Pacific Linguistics B-54",
         url_or_doi="https://doi.org/10.15144/PL-B54.cover",
         notes="Consulted directly on 24 December 2026 (pp. 19-79, through OCR of a scan whose text layer is damaged).")
P, N, E = "pminahasan", "pnminahasan", "pneminahasan"
TBL, TSE, TDN, TTB, TSW = "tomb1243", "tons1240", "tond1251", "tont1239", "tons1239"
b.lect(id=P, name="Proto-Minahasan", alt_names="PMin", type="proto-language", glottocode="mina1272", parent_id="pmp", clade="Minahasan",
       region="Minahasa, northern Sulawesi", inherit="assumed-unchanged",
       orthography_note="Sneddon's symbols; g is written ɡ.",
       notes="Sneddon does not list the changes from Proto-Philippines; *R > *h is the one he states (pp. 67-69), restated here against PMP.")
b.lect(id=N, name="Proto-North-Minahasan", alt_names="PNM", type="proto-language", glottocode="nort2886", parent_id=P, clade="North Minahasan", inherit="assumed-unchanged")
b.lect(id=E, name="Proto-North-East-Minahasan", alt_names="PNE", type="proto-language", glottocode="nort2887", parent_id=N, clade="Northeast Minahasan", inherit="assumed-unchanged")
b.canon(P, "57", "Sneddon's symbols."); b.canon(N, "42", "Sneddon's symbols."); b.canon(E, "25", "Sneddon's symbols.")
V = "i u e ə o a"
b.inv(P, "57", "p t k ʔ b d ɡ m n ŋ s h l w y " + V, proto=True)
b.ph(P, "r₁", "C", "alveolar", "trill", "voiced", "", page="57, 65-67", notes="Phonetic value not stated; r in the northern languages, d or r in Tonsawang.")
b.ph(P, "r₂", "C", "alveolar", "trill", "voiced", "", page="57, 65-67", notes="Phonetic value not stated; r in the northern languages, l in Tonsawang.")
b.inv(N, "42", "p t k ʔ b d ɡ m n ŋ s h r l w y " + V, proto=True)
b.inv(E, "25", "p t k ʔ b d ɡ m n ŋ s h r l y " + V, proto=True)
for x, c in (("b", "β"), ("ɡ", "ɣ")):
    b.allo(E, x, c, "elsewhere", "28-31"); b.allo(E, x, x, "N_", "28-31")
b.rows(P, "67-69", "R > 0 / #_ # *Rumaq, *Ratus: no h initially (Tombulu atus 'hundred').\nR > h", derivation="composed", locator="§2.3.2.3(f)")
b.rows(N, "65-67", "r₁ > r\nr₂ > r", locator="§2.3.2.3(e)")
b.rows(N, "62-65", "d > l / #_V..l # *dalan > *lalan 'path'.", locator="§2.3.2.3(d)")
b.rows(E, "48", "w > u / _#\nw > b", locator="§2.2.2.3(h)")
for l, n, iso, par, note in ((TBL, "Tombulu", "tom", E, "Kinilow dialect; Tomohon has ʔ for h (p. 20)."), (TSE, "Tonsea", "txs", E, ""), (TDN, "Tondano", "tdn", E, "The Kakas dialect has h between vowels."),
                             (TTB, "Tontemboan", "tnt", N, "Two dialects, Matanai (Mtn) and Makelai (Mkl), from Schwarz and Adriani; Sneddon warns that the sources do not always separate them (p. 44)."),
                             (TSW, "Tonsawang", "tnw", P, "")):
    b.lect(id=l, name=n, type="language", glottocode=l, iso639_3=iso, parent_id=par, notes=note)
SY = {"j": "y", "ɡ": "g"}
b.inv(TBL, "20", "p t k ʔ b d ɡ m n ŋ s h r l j " + V, sym=SY)
b.inv(TSE, "21", "p t k ʔ b d ɡ m n ŋ s r l j " + V, sym=SY)
b.inv(TDN, "22-23", "p t k ʔ b d ɡ ɣ m n ŋ s r l w j " + V, sym=SY)
b.inv(TTB, "38-41", "p t k ʔ b d ɡ ɣ m n ŋ s r l w j " + V, sym=SY)
b.inv(TSW, "54-55", "p t t͡s k ʔ b d ɡ m n ŋ s h r l w j " + V, sym={**SY, "t͡s": "c"}, notes={"t͡s": "c, a voiceless dental affricate."})
for l in (TBL,):
    for x, c in (("b", "β"), ("d", "ʐ"), ("ɡ", "ɣ")):
        b.allo(l, x, x, "N_", "20"); b.allo(l, x, c, "elsewhere", "20")
    b.allo(l, "l", "ɮ", "elsewhere", "20", "A fricative lateral.")
b.allo(TSE, "b", "β", "elsewhere", "21"); b.allo(TSE, "ɡ", "ɣ", "elsewhere", "21")
b.allo(TSW, "h", "x", "free variation", "54-55"); b.allo(TSW, "l", "l", "[i,e]_", "54-55"); b.allo(TSW, "l", "𝼈", "elsewhere", "54-55")
SAME = "\n".join(f"{x} > {x}" for x in "p t k ʔ m n ŋ s i u e ə o a".split()) + "\ny > j"
b.rows(TBL, "25-32", SAME + "\nr > d / _# # When another r precedes: *raɡar > raɡad 'boar'.\nr > r\nh > h\nl > l\nb > b\nd > d\nɡ > ɡ", locator="§2.1.4")
b.rows(TSE, "25-32", SAME + "\nh > 0 / V_# # The final vowel is lengthened.\nh > 0\nl > l / ?\nl > d / ?\nr > r\nb > b\nd > d\nɡ > ɡ", locator="§2.1.4")
b.rows(TDN, "25-32", "\n".join(x for x in SAME.splitlines()) + "\nb > b / N_\nb > w\nd > d / N_\nd > r\nɡ > ɡ / N_\nɡ > ɣ\nh > 0\nl > l\nr > r\na > e / _(ʔ)i @sporadic\na > o / _(ʔ)u @sporadic\nm > 0 / _b # Medially.\nn > 0 / _d # Medially.\nŋ > 0 / _ɡ # Medially.", locator="§2.1.4")
b.rows(TTB, "43", "a > o / _wa # *tawaR > towa 'call'.\na > a", locator="§2.2.2.3(a)")
b.rows(TTB, "43-46", """
b > w / #_
b > b / N_
d > r / #_
d > d / N_
ɡ > ɣ
""", locator="§2.2.2.3(b)")
for var, t in (("Matanai dialect", "b > w / V_ # 'No firm rules': ʔb also occurs.\nd > r / V_"), ("Makelai dialect", "b > ʔb / V_ # 'No firm rules': b also occurs.\nd > d / V_V\nd > ʔd / _# # Or d.")):
    n0 = len(b.t["correspondences"])
    b.rows(TTB, "43-45", t, locator="§2.2.2.3(b)")
    for r in b.t["correspondences"][n0:]:
        r["variety"] = var
b.rows(TTB, "42-48", "h > ʔ / V_V\nh > 0 / _# # Matanai; ʔ in Makelai.\nr > r\nk > k\nŋ > ŋ\np > p\nt > t\nʔ > ʔ\nm > m\nn > n\ns > s\nl > l\nw > w\ny > j\ni > i\nu > u\ne > e\nə > ə\no > o", locator="§2.2.2.3(c)-(h)")
n0 = len(b.t["correspondences"])
b.rows(TTB, "47-48", "t > s / _i @sporadic\nn > ŋ / _# @sporadic", locator="§2.2.2.3(e)-(f)")
for r in b.t["correspondences"][n0:]:
    r["variety"] = "Makelai dialect"
b.rows(TSW, "61-62", """
p > w / [i,u,e,o,a]_
p > p
t > t͡s / [i,u,e,o,a]_ # Written c.
t > t
k > h / [i,u,e,o,a]_
k > k
""", locator="§2.3.2.3(c)", notes="Stops initially, after *ə and after a lost member of a cluster.")
b.rows(TSW, "62-65", """
b > 0 / #_ @sporadic
b > b
d > d
ɡ > ɡ
""", locator="§2.3.2.3(d)", notes="Preglottalised between vowels, preglottalised and devoiced finally.")
for x in "bdɡ":
    b.allo(TSW, x, "ʔ" + x, "V_V", "54-55"); b.allo(TSW, x, "ʔ" + {"b": "p", "d": "t", "ɡ": "k"}[x], "_#", "54-55")
b.rows(TSW, "65-67", "r₁ > d / #_\nr₁ > r\nr₂ > l\nl > l", locator="§2.3.2.3(e)")
b.rows(TSW, "67-70", "h > 0 / _C\nh > h\nʔ > 0 / _C # Not in reduplicated monosyllables.\nʔ > d / _# @sporadic # 'Sufficiently frequently' to count both ʔ and d as regular.\nʔ > ʔ", locator="§2.3.2.3(f)-(g)")
b.rows(TSW, "71-73", "m > 0 / _p\nn > 0 / _t\nn > 0 / _s\nŋ > 0 / _k\nm > m\nn > n\nŋ > ŋ", locator="§2.3.2.3(h)-(i)")
b.rows(TSW, "58", "s > s\nw > w\ny > j\ni > i\nu > u\ne > e\nə > ə\no > o\na > a", locator="§2.3.2.2")
b.dec("sneddon1978-pmp", "Sneddon gives no list of changes from Proto-Philippines to Proto-Minahasan. What is entered above it?",
      "*R > *h, which he states, and *R > ∅ word-initially from his examples; everything else is an implied retention where Proto-Minahasan has the same phoneme, and open where it has not (*q, *j, *z, *ñ, *e as *ə).",
      "Read the changes off the wordlist (pp. 80-214), which cites Proto-Philippines forms.", "68-69")
write("sneddon1978-minahasan", b.t, """# sneddon1978-minahasan

**Source.** Sneddon, James N. 1978. *Proto-Minahasan: Phonology, morphology and wordlist*. Pacific Linguistics B-54. Read directly: chapter 2 (pp. 19-79). The scan's text layer is unusable and was replaced by OCR.

**Entered.** Proto-Minahasan, Proto-North-Minahasan and Proto-North-East-Minahasan with their inventories; the inventories and reflexes of Tombulu, Tonsea, Tondano, Tontemboan and Tonsawang.

**Not entered.** The rules for clusters in reduplicated monosyllables; centring of first-syllable vowels (§2.1.4.3(b)); Tontemboan ʔmb and ʔnd; doublets with two r (§2.3.2.3(l)); changes above Proto-Minahasan other than *R (decision `sneddon1978-pmp`); morphology and wordlist.
""")
