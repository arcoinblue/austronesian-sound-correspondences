#!/usr/bin/env python3
"""Sneddon (1984), Proto-Sangiric and the Sangiric languages."""
from common import B, write

b = B("sneddon1984")
b.source(id="sneddon1984", author="Sneddon, J. N.", year="1984", title="Proto-Sangiric and the Sangiric languages", kind="comparative",
         pub_type="book", place="Canberra", publisher="Pacific Linguistics", series="Pacific Linguistics B-91",
         url_or_doi="https://doi.org/10.15144/PL-B91.cover",
         notes="Consulted directly on 24 December 2026 (pp. 1-57; the inventories and the table of p. 45 read from the page images).")
P, N, S = "psangiric", "pnsangiric", "pssangiric"
SAN, SNL, TAL, BAN, RTH = "mang1409", "sang1337", "tala1285", "bant1286", "rata1244"
b.lect(id=P, name="Proto-Sangiric", alt_names="PSan", type="proto-language", glottocode="sang1335", parent_id="pmp", clade="Sangiric",
       region="Sangihe, Talaud, northern Sulawesi, southern Mindanao", inherit="assumed-unchanged",
       orthography_note="Sneddon's symbols; g is written ɡ. t is dental, d alveolar.",
       notes="Sneddon starts from Proto-Philippines; the changes are restated against PMP (decision ph-no-pph). Glottolog 5.4 joins Sangiric and Minahasan (sang1348); no such node is entered.")
b.canon(P, "26", "Sneddon's symbols.")
b.inv(P, "26", "p t k ʔ b d ɡ m n ŋ s R l w y i u e ə o a", proto=True,
      notes={"ʔ": "Word-finally only (p. 27).", "R": "Phonetic value not stated."})
for l, n, g, note in ((N, "Proto-North-Sangiric", "nort3174", "Established by the metathesis of final *s with a preceding *t (pp. 32-33) and by lexicostatistics (§2.4)."),
                      (S, "Proto-South-Sangiric", "sout3155", "'The limited number of exclusively shared features' (p. 4); no segmental change is entered for it, since the changes to *ə in Bantik and Ratahan were independent (p. 31).")):
    b.lect(id=l, name=n, type="proto-language", glottocode=g, parent_id=P, clade=n[6:].replace("-", " "), inherit="assumed-unchanged",
           inherit_source_id="sneddon1984", inherit_page="54", notes=note)
b.lect(id="sang1336", name="Sangir", alt_names="Sangihe;Sangirese", type="language", glottocode="sang1336", iso639_3="sxn", parent_id=N, representative=SAN)
b.lect(id=SAN, name="Manganitu Sangir", type="dialect", glottocode=SAN, parent_id=N, language_id="sang1336", notes="The dialect Sneddon describes (p. 19).")
b.lect(id=SNL, name="Sangil", type="language", glottocode=SNL, iso639_3="snl", parent_id=N, notes="Sarangani dialect; the Mindanao dialect has r where Sarangani has the retroflex flap (p. 45).")
b.lect(id=TAL, name="Talaud", type="language", glottocode=TAL, iso639_3="tld", parent_id=N, notes="Salibabu dialect (p. 21).")
b.lect(id=BAN, name="Bantik", type="language", glottocode=BAN, iso639_3="bnq", parent_id=S)
b.lect(id=RTH, name="Ratahan", alt_names="Toratan", type="language", glottocode=RTH, iso639_3="rth", parent_id=S)
b.canon(N, "31-54", "Sneddon's symbols.")
b.canon(S, "54", "Sneddon's symbols.")
FL = "𝼈"
def flap(l, page):
    b.ph(l, FL, "C", "retroflex", "tap", "voiced", "", sym="ḷ", page=page, notes="Retroflexed lateral flap.")
b.inv(SAN, "19-20", "p t k ʔ b d ɡ β ɣ m n ŋ s h l r i u e ə o a", sym={"β": "b̶", "ɣ": "g̶"}, notes={"r": "Alveolar flap or trill; initially in a handful of words, mainly loans."})
flap(SAN, "20")
b.inv(SNL, "20", "p t k ʔ b d ɡ β h m n ŋ s l r w j i u e ə o a", sym={"β": "b̶", "j": "y"}); flap(SNL, "20")
b.inv(TAL, "21-22", "p t k ʔ b d ɡ β h m n ŋ s ʐ l r i u e o a", sym={"β": "b̶", "ʐ": "z"}, notes={"ʐ": "Voiced retroflex fricative."}); flap(TAL, "21")
b.inv(BAN, "22", "p t k ʔ b d ɡ m n ŋ s h w j i u e o a", sym={"j": "y"}); flap(BAN, "22")
b.inv(RTH, "23-24", "p t k ʔ b d ɡ β r h m n ŋ s ɦ l w j i u e o a", sym={"β": "b̶", "ɦ": "¯", "j": "y"}, notes={"ɦ": "The breathy onset, which Sneddon treats as a phoneme."})
for x in "mnŋl":
    b.allo(SAN, x, x + "ː", "ə_", "20")
b.allo(RTH, "β", "ɸ", "_#", "46"); b.allo(RTH, "h", "x", "_#", "46")
for x, c in (("b", "β"), ("d", "r"), ("ɡ", "ɣ")):
    b.allo(P, x, c, "V_V, except after ə", "45", "'It is most likely that continuant allophones also occurred in PSan.'")

b.rows(P, "5-9", """
h > 0
q > 0 / #_
q > 0 / V_V
q > ʔ / _# @sporadic # In some words; usually lost.
q > 0 / _#
i > e / _q# # Lowering before the lost laryngeal.
u > o / _q#
e > u / _[p,m]#
e > a / final syllable, conditions unknown
e > e / final syllable, conditions unknown
e > i / final syllable, conditions unknown
e > ə
a > e / aC_[t,d,n,s,l]# # Not across a nasal cluster.
j > d
z > d
R > R
""", derivation="composed", locator="§1.4.1")
b.rows(N, "31-33", """
t > s / _V(N)s# # Metathesis of final *s with a preceding *t: *taŋis > saŋiʔ, Talaud saŋitta 'to cry'.
s > t / tV_#
""".replace("_V(N)s#", "_Vs#"), locator="§2.3.2")
W2 = ("a > o / _+w\nw > o / a+_", "a > e / _+y\ny > e / a+_")
FINAL = "p > ʔ / _#\nt > ʔ / _#\nk > ʔ / _#"
b.rows(SAN, "31", "ə > ə", locator="§2.3.1")
b.rows(SAN, "32", "t > s / _..s # Assimilation to a later non-final *s: *tasik > sasiʔ 'sea'.", locator="§2.3.2")
b.rows(SAN, "33-36", FINAL + "\np > p\nt > t\nk > k\n0 > ə / C_# # The paragoge əʔ, after some final consonants; others are reduced to ʔ.\n0 > ʔ / C(ə)_#", locator="§2.3.3")
b.rows(SAN, "37", "m > ŋ / _#\nn > ŋ / _#\nm > m\nn > n\nŋ > ŋ", locator="§2.3.5")
b.rows(SAN, "37-38", "\n".join(W2), locator="§2.3.6", notes="Word-final diphthong.")
b.rows(SAN, "39-41", "R > h", locator="§2.3.9")
b.rows(SAN, "41-43", f"l > l / #_\nl > l / [i,e]_\nl > l / ə_\nl > {FL} / [u,o,a]_", locator="§2.3.10")
b.rows(SAN, "43", "y > l / V_V", locator="§2.3.11")
b.rows(SAN, "45-47", "b > β / V_V\nb > b\nd > r / V_V\nd > d\nɡ > ɣ / V_V\nɡ > ɡ", locator="§2.3.13", notes="The continuant does not follow *ə.")
b.rows(SAN, "48", "w > β / V_V", locator="§2.3.16")
b.rows(SAN, "26-31", "i > i\nu > u\ne > e\no > o\na > a\ns > s\nʔ > ʔ")

b.rows(SNL, "31", "ə > 0 / #_\nə > ə", locator="§2.3.1")
b.rows(SNL, "32", "t > s / _..s", locator="§2.3.2")
b.rows(SNL, "33-36", FINAL + "\np > p\nt > t\nk > k\n0 > ə / C_# # The paragoge əʔ, after some final consonants.\n0 > ʔ / C(ə)_#", locator="§2.3.3")
b.rows(SNL, "37", "m > ŋ / _#\nn > ŋ / _#\nm > m\nn > n\nŋ > ŋ", locator="§2.3.5")
b.rows(SNL, "37-38", "\n".join(W2), locator="§2.3.6", notes="Only when the preceding syllable has *a; otherwise aw, ay remain.")
b.rows(SNL, "39-41", "R > r", locator="§2.3.9")
b.rows(SNL, "41-43", f"l > l / #_\nl > l / [i,e]_\nl > {FL} / [u,o,a,ə]_[i,e]\nl > 0 / [u,o,a,ə]_[u,o,a]\nl > 0 / [u,o,a]_#", locator="§2.3.10")
b.rows(SNL, "43", "y > 0 / between like vowels\ny > j", locator="§2.3.11")
b.rows(SNL, "45-47", f"b > β / #_ @sporadic # Initial stops and continuants both occur.\nb > β / V_V\nb > b\nd > {FL} / V_V # r in the Mindanao dialect.\nd > d\nɡ > h / V_V\nɡ > ɡ", locator="§2.3.13", notes="The continuant does not follow *ə.")
b.rows(SNL, "48", "w > β / V_V", locator="§2.3.16")
b.rows(SNL, "26-31", "i > i\nu > u\ne > e\no > o\na > a\ns > s\nʔ > ʔ")

b.rows(TAL, "31", "ə > 0 / V_\nə > a", locator="§2.3.1")
b.rows(TAL, "33-36", "0 > a / C_# # The paragoge, usually with doubling of the consonant.", locator="§2.3.3")
b.rows(TAL, "37-38", "\n".join(W2), locator="§2.3.6", notes="Word-final diphthong.")
b.rows(TAL, "38", "ʔ > 0", locator="§2.3.7")
b.rows(TAL, "39", "k > 0 / #_\nk > ʔ / V_\nk > k / N_", locator="§2.3.8")
b.rows(TAL, "39-41", "R > k / ə_\nR > k / _# # t in the Rainis dialect.\nR > ʐ", locator="§2.3.9")
b.rows(TAL, "41-43", f"l > l / #_\nl > l / [i,e]_\nl > l / ə_\nl > {FL} / [u,o,a]_", locator="§2.3.10")
b.rows(TAL, "43", "y > l / V_V", locator="§2.3.11")
b.rows(TAL, "44", "e > a / aC_C#\ne > e", locator="§2.3.12")
b.rows(TAL, "45-47", "b > β / #_ @sporadic # Initial stops and continuants both occur.\nb > β / V_V\nb > b\nd > r / #_ @sporadic\nd > r / V_V\nd > d\nɡ > h / #_ @sporadic\nɡ > h / V_V\nɡ > ɡ", locator="§2.3.13", notes="The continuant does not follow *ə.")
b.rows(TAL, "48", "w > β / V_V", locator="§2.3.16")
b.rows(TAL, "49", "a > e / _+i @sporadic\ni > e / a+_ @sporadic\na > o / _+u @sporadic\nu > o / a+_ @sporadic", locator="§2.3.17")
b.rows(TAL, "26-31", "i > i\nu > u\no > o\na > a\ns > s\np > p\nt > t\nm > m\nn > n\nŋ > ŋ")

b.rows(BAN, "31", "ə > 0 / #_\nə > 0 / V_\nə > a / _Ca\nə > i / _Ci\nə > u / _Cu\nə > e / _Ce\nə > o / _Co", locator="§2.3.1", notes="*ə takes the quality of the following vowel.")
b.rows(BAN, "33-36", FINAL + "\np > p\nt > t\nk > k\n0 > ʔ / C(V)_# # The paragoge Vʔ, with a copy of the preceding vowel, after some final consonants.", locator="§2.3.3")
b.rows(BAN, "37", "m > ŋ / _#\nn > ŋ / _#\nm > m\nn > n\nŋ > ŋ", locator="§2.3.5")
b.rows(BAN, "37-38", "a > o / _w#\na > e / _y#", locator="§2.3.6")
b.rows(BAN, "39-41", "R > h", locator="§2.3.9")
b.rows(BAN, "41-43, 52", f"l > h / _uh @sporadic # §2.3.22: h or ∅ before a syllable with *R.\nl > {FL}", locator="§2.3.10")
b.rows(BAN, "43", "y > j", locator="§2.3.11")
b.rows(BAN, "45-47", "ɡ > k / ŋ_\nb > b\nd > d\nɡ > ɡ", locator="§§2.3.13-14")
b.rows(BAN, "48", "w > w", locator="§2.3.16")
b.rows(BAN, "26-31", "i > i\nu > u\ne > e\no > o\na > a\ns > s\nʔ > ʔ")

b.rows(RTH, "31", "ə > 0 / #_\nə > a / _ha\nə > a / ah_\nə > i / _Ci\nə > u", locator="§2.3.1")
b.rows(RTH, "36", "t > ʔ / _#\nt > t", locator="§2.3.4")
b.rows(RTH, "37-38", "a > o / _w# @sporadic # ow varies with aw.\na > e / _y# @sporadic # ey varies with ay.", locator="§2.3.6")
b.rows(RTH, "39-41", "R > ɦ / #_ # The breathy onset.\nR > 0", locator="§2.3.9")
b.rows(RTH, "41-43, 52", "l > 0 / _uR @sporadic # §2.3.22.\nl > l", locator="§2.3.10")
b.rows(RTH, "43", "y > j", locator="§2.3.11")
b.rows(RTH, "45-47", "b > b / N_\nb > β\nd > d / N_\nd > r\nɡ > k / ŋ_\nɡ > h", locator="§§2.3.13-14")
b.rows(RTH, "48", "w > β / V_V\nw > w", locator="§2.3.16")
b.rows(RTH, "26-31", "i > i\nu > u\ne > e\no > o\na > a\np > p\nk > k\nm > m\nn > n\nŋ > ŋ\ns > s\nʔ > ʔ")
b.dec("sneddon1984-schwa", "How is PPh *e (schwa) in final syllables entered for Proto-Sangiric?",
      "*u before final *p and *m; *a, *e or *i elsewhere in final syllables, with the conditions unknown; *ə in other syllables.",
      "Enter the final-syllable outcomes as sporadic.", "5-9")
write("sneddon1984-sangiric", b.t, """# sneddon1984-sangiric

**Source.** Sneddon, J. N. 1984. *Proto-Sangiric and the Sangiric languages*. Pacific Linguistics B-91. Read directly: pp. 1-57.

**Entered.** Proto-Sangiric, Proto-North-Sangiric and Proto-South-Sangiric; the inventories of Sangir (Manganitu), Sangil, Talaud, Bantik and Ratahan (§2.1); the changes from Proto-Philippines (§1.4.1, restated against PMP); the changes of §2.3 in each language.

**Method.** Changes are stated by Sneddon from Proto-Sangiric; the two intermediate nodes carry only what he assigns to them and inherit the rest.

**Not entered.** Stress shifts (§2.3.23), gemination in Talaud (§2.3.15), loss of the first syllable and prenasalisation in Ratahan (§§2.3.18-19), the irregular *d : *l set (§2.3.20), changes in reduplicated monosyllables (p. 6) and in pronouns, and the wordlist.
""")
