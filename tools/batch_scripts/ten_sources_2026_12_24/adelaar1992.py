#!/usr/bin/env python3
"""Adelaar (1992), Proto-Malayic: the reflexes in his six isolects, and the changes from PMP that are not yet rows."""
from common import B, write

b = B("adelaar1992")
P = "pmalayic"
b.spell(P, "Adelaar", "100-102, 195-198", {"R": "r", "z": "j"}, "Adelaar's Proto-Malayic symbol.")
b.rows(P, "195-198", """
a > a
e > ə
e > a / _q# # Merged with *a before PM *h: *DaReq > *darah 'blood'.
i > i
u > u
p > p
t > t
k > k
d > r / ? # Dempwolff's *D, word-finally: *bayaD > *bayar 'pay'. PMP has one *d here.
r > R / ? # Adelaar's *r continues PMP *R and *r.
m > m
n > n
ñ > ñ
ŋ > ŋ
l > l
s > s
w > w / a_a # *sawah > *sawaʔ 'python'.
y > y / [a,u]_[a,u]
""".replace("d > r / ?", "d > r / _#").replace("r > R / ? # Adelaar's *r continues PMP *R and *r.", "r > r # Adelaar has one PM *r for PMP *R and *r."), locator="§7.1", derivation="composed")
SM, MIN, BHL, BH, SWY, IBN, JKT = "stan1306", "mina1268", "banj1239", "banjar-hulu", "sera1272", "iban-sarawak", "beta1252"
b.lect(id=SM, name="Standard Malay", type="language", glottocode=SM, iso639_3="zsm", parent_id=P)
b.lect(id=MIN, name="Minangkabau", type="language", glottocode=MIN, iso639_3="min", parent_id=P, notes="Mainly the dialect of Van der Toorn (1891), Thaib and Moussay.")
b.lect(id=BHL, name="Banjar", type="language", glottocode=BHL, iso639_3="bjn", parent_id=P, representative=BH)
b.lect(id=BH, name="Banjar Hulu", type="dialect", glottocode=BHL, parent_id=P, language_id=BHL, notes="Glottolog 5.4 has no separate code for the dialect.")
b.lect(id=SWY, name="Seraway", alt_names="Serawai", type="language", glottocode=SWY, iso639_3="srj", parent_id=P, notes="A Middle Malay isolect; Helfrich (1904). A dialect of Musi in Glottolog 5.4.")
b.lect(id=IBN, name="Iban (Sarawak)", type="dialect", glottocode="iban1264", parent_id=P, notes="The Iban of Sarawak (Scott 1956, Richards 1981). Smith's (2017a) Iban of the Upper Kapuas is a separate lect with the same Glottocode.")
V5 = "i u e ə o a"
SY = {"j": "y", "d͡ʒ": "j", "t͡ʃ": "c", "ɲ": "ñ", "ɡ": "g"}
CC = "p t t͡ʃ k b d d͡ʒ ɡ m n ɲ ŋ s h l r w j "
b.inv(SM, "8", CC + V5, sym=SY)
b.inv(MIN, "12", CC + "ʔ i u e o a", sym=SY)
b.inv(BH, "15", CC + "i u a", sym=SY)
b.inv(SWY, "17", CC + "ʔ x " + V5, sym=SY, notes={"r": "In loans; the inherited reflex is x (pp. 83-85).", "h": "Word-finally only; optional.", "x": "A fricative, uvular or velar; some words have both x and r."})
b.inv(IBN, "22", CC + "ʔ " + V5, sym=SY, notes={"ʔ": "Word-finally only.", "h": "Word-finally only."})
b.inv(JKT, "26", CC + "ʔ i u e ɛ o ɔ ə a", sym=SY, notes={"e": "Adelaar has two e-like and two o-like vowels; the values close and open are read from his accents."})
for l, pg, ds in ((MIN, "12", "iə uə uj aj aw"), (SWY, "17", "iə uə aj aw")):
    for d in ds.split():
        b.ph(l, d, "V", page=pg, notes="Diphthong.")
b.allo(IBN, "k", "ʔ", "_#", "22"); b.allo(MIN, "k", "ʔ", "_#", "12")
CORE = """
p > p
t > t
c > t͡ʃ
k > k
b > w / a_a
b > b
d > d
z > d͡ʒ
ɡ > ɡ
m > m
n > n
ñ > ɲ
ŋ > ŋ
s > s
l > l
w > w
y > j
a > a
"""
b.rows(SM, "32-98", CORE + """
ə > a / _C#
ə > ə
i > i / ?
i > e / ?
u > u / ?
u > o / ?
R > r
r > r
q > h / between like vowels
q > h / ?
q > 0 / ?
h > h
ʔ > 0
""", locator="ch. 3")
b.rows(MIN, "32-98", CORE.replace("p > p\nt > t\n", "p > ʔ / _#\np > p\nt > ʔ / _#\nt > t\n").replace("\nm > m\n", "\nm > n / [i,u]_#\nm > m\n").replace("k > k\n", "k > ʔ / _#\nk > k\n").replace("s > s\nl > l\n", "s > h / _#\ns > s\nl > 0 / _# # Kept before the suffixes -i and -an.\nl > l\n").replace("a > a\n", "a > o / _#\na > o / _p#\na > e / _t#\na > e / _s#\na > a\n") + """
ə > a / non-final syllable
ə > o / _p#
ə > e / _t#
ə > e / _s#
ə > a
i > iə / _[k,ŋ,h,R,l]# # Conditions read from the examples of pp. 47-48.
i > e / ? @sporadic # Mostly loans from Standard Malay.
i > i
u > uə / _[k,ŋ,h,R,l]# # Conditions read from the examples of pp. 47-48.
u > uj / _[p,t,s]#
u > o / ? @sporadic # Mostly loans from Standard Malay.
u > u
R > 0 / _# # Kept before the suffixes -i and -an.
R > r
r > 0 / _#
r > r
q > h / between like vowels
q > 0
h > h
ʔ > 0
""", locator="ch. 3")
b.rows(BH, "32-98", CORE + "ə > a\ni > i\nu > u\nR > r\nr > r\nq > h\nh > h\nʔ > 0", locator="ch. 3")
b.rows(SWY, "32-98", CORE.replace("k > k\n", "k > ʔ / _#\nk > k\n").replace("a > a\n", "a > o / _#\na > a\n") + """
ə > a / _C#
ə > ə
i > iə / _[k,h]# # Conditions read from the examples of pp. 47-48.
i > i
u > uə / _[k,h]# # Conditions read from the examples of pp. 47-48.
u > o / penultimate syllable @sporadic # *ubat > obat 'medicine'.
u > u
R > x
r > x
R > r @loan-stratum # r is not inherited: more than 135 known loanwords have it (pp. 84-85).
q > 0
h > h / ?
h > 0 / ?
ʔ > 0
""".replace("R > r @loan-stratum #", "R > r / ? @loan-stratum #"), locator="ch. 3")
b.rows(IBN, "32-98", CORE.replace("b > w / a_a\n", "") + "ə > a / _C#\nə > ə\ni > i\nu > u\nR > r\nr > r\nq > 0\nh > h\nʔ > ʔ", locator="ch. 3")
b.rows(JKT, "32-98", CORE.replace("a > a\n", "a > e / _#\na > e / _h#\na > e / _+y\ny > e / a+_\na > o / _+w\nw > o / a+_\na > a\n") + """
ə > ə # In final closed syllables too, where the other isolects have a.
i > i / ?
i > e / ?
i > ɛ / ?
u > u / ?
u > o / ?
u > ɔ / ?
R > r
r > r
q > h / between like vowels
q > 0
h > 0
ʔ > 0
""", locator="ch. 3")
b.dec("adelaar1992-symbols", "Adelaar's Proto-Malayic *r, *j and *h are *R, *z and *q (*h word-finally) of the Proto-Malayic in the sheet, which follows Smith (2017a). How are his isolects entered?",
      "Against the symbols in use, with Adelaar's spellings as a notation system. Smith's daughters stay as they are; Adelaar's *q > *h outside final position is therefore stated on the daughters.",
      "Adopt Adelaar's inventory (*p t c k ʔ b d j ɡ m n ñ ŋ s h l r w y, *i u ə a) as the inventory of Proto-Malayic and restate Smith's seven lects.", "100-102")
b.dec("adelaar1992-schwa", "Now that Adelaar (1992) has been read: did Proto-Malayic keep *ə in final closed syllables?",
      "Yes in Adelaar: Jakartanese keeps ə there and the loss is a separate change of the other isolects (pp. 32-42). Entered as *ə > a / _C# on Standard Malay, Seraway and Iban. Smith's PMP *e > *a / _C# on Proto-Malayic is left beside it.",
      "Remove Smith's row from Proto-Malayic and state the change on his seven lects.", "32-42")
write("adelaar1992-malayic", b.t, """# adelaar1992-malayic

**Source.** Adelaar, K. Alexander. 1992. *Proto Malayic: The reconstruction of its phonology and parts of its lexicon and morphology*. Pacific Linguistics C-119. Read directly: chapters 2, 3 and 7 (pp. 8-102, 195-200). Carries out the reverted decision `adelaar1992-pm` as far as the changes from PMP and the isolects go.

**Entered.** The changes from PMP (§7.1) that were not yet rows; inventories and reflexes of Standard Malay, Minangkabau, Banjar Hulu, Seraway, Iban (Sarawak) and Jakartanese.

**Not entered.** Antepenultimate vowels (§3.1.3); irregular correspondences listed under each phoneme; clusters (§7.2.2) and contraction; the reconstruction of *-ʔ, which Adelaar calls uncertain; the 1994a table as a separate column.
""")
