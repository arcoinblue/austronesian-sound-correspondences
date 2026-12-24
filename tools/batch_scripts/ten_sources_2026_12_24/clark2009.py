#!/usr/bin/env python3
"""Clark (2009), Leo Tuai: the PNCV consonants, POc > PNCV, and the reflexes in the 15 sample languages."""
from common import B, write

b = B("clark2009")
P = "pncv"
b.inv(P, "10", "b bʷ d ɡ t k ʔ v vʷ s z m mʷ n ŋ l r R w y i e a o u".replace("z ", "").replace("R ", "").replace("y ", ""),
      sym={"bʷ": "bw", "ɡ": "q", "vʷ": "vw", "mʷ": "mw", "ŋ": "g"},
      notes={"b": "Prenasalised [mb].", "bʷ": "Prenasalised. Not in contrast with *b before rounded vowels, where Clark writes the plain labial (p. 11).",
             "d": "Prenasalised. Covers POc *d and *dr, which South Efate and some Malakula languages may still distinguish (pp. 11-12).",
             "ɡ": "Prenasalised [ŋɡ]; Clark's *q (p. 17: the change from POc *g is 'purely notational').",
             "ʔ": "Kept only in Namakir and reconstructed only where a Namakir cognate attests it (pp. 11, 17).",
             "vʷ": "The least securely based of the labiovelars: 'only a handful of items' (p. 11).",
             "s": "Fricative, against the affricate *z.", "ŋ": "Clark's *g."})
b.ph(P, "z", "C", "alveolar", "affricate", "", "", page="10-11", notes="An affricate, against the fricative *s; the contrast is kept in several languages of Santo and Malakula (p. 11).")
b.ph(P, "R", "C", "unknown", "unknown", "", "", page="11", notes="Reconstructed only where Mota r corresponds to ∅ in all the other sample languages (p. 11).")
b.ph(P, "y", "C", "palatal", "approximant", "voiced", "", page="11", notes="Rare; still s in some Efate dialects (p. 11).")
b.spell(P, "Clark", "10, 17", {"ŋ": "ɡ", "ɡ": "q"}, "Clark's spelling; q and g are written ɡ and ŋ here.")

b.rows(P, "16", """
b > b
bʷ > bʷ
d > d
dr > d
j > s / ?
j > z / ?
ɡ > ɡ # Clark writes PNCV *q; 'purely notational' (p. 17).
p > v
t > t
c > s
s > s / ?
s > z / ?
k > k
q > ʔ # Kept as *ʔ where Namakir shows it; Clark thinks it very likely that PNCV kept it regularly (p. 17).
m > m
mʷ > mʷ
n > n
ñ > n # Some languages of Epi appear to keep a reflex distinct from that of *n (Blust 1978, cited p. 11).
ŋ > ŋ
l > l
r > r
R > r / ? # Kept as *r in all NCV languages (p. 17).
R > R / ? # Kept only in the Banks and Torres languages (p. 17).
R > 0 / ? # Lost in all NCV languages (p. 17).
w > w / #_
y > y / ?
y > 0 / ?
i > i
e > e
a > a
o > o
u > u
""", locator="§2.2")



def lect(id, name, glotto=None, iso="", tp="central-vanuatu", page="", notes="", orth="", type="language", lang="", **kw):
    b.lect(id=id, name=name, type=type, glottocode=glotto or id, iso639_3=iso, parent_id=P, tree_parent=tp,
           language_id=lang, orthography_note=orth, notes=notes, **kw)


# ---- lects that are not in the sheet
lect("noku1237", "Nokuku", iso="nkk", tp="santo", alt_names="Nogugu",
     notes="Northern west coast of Espiritu Santo, about 500 speakers. The data are the weakest of Clark's sample: "
           "Mackenzie's translations (1906-1918), Ray (1926), Gordon's vocabulary and Clark's own notes of 2005-2007 "
           "(p. 25). The early sources keep final vowels that are now lost.",
     orth="No published phonology; the inventory is Clark's provisional one (p. 26). j is an alveolo-palatal affricate, entered t͡ɕ.")
lect("fort1240", "Kiai", iso="frt", tp="santo", alt_names="Vara Kiai;Fortsenal",
     notes="Southern interior of Espiritu Santo, about 450 speakers; Ludvigson (1989 and p.c.) (p. 27).",
     orth="Clark writes ts as z, ŋɡ as ngg, ŋ as ng (p. 27). Voiced stops are prenasalised.")
lect("urip1239", "Northeast Malakula", iso="upv", alt_names="Uripiv-Wala-Rano-Atchin", representative="urip1240",
     notes="The dialect chain along the north and northeast coast of Malakula, about 9000 speakers (p. 33). Clark's data are from Uripiv.")
lect("urip1240", "Uripiv", iso="", tp="", type="dialect", lang="urip1239",
     notes="MacKerras (p.c.) (p. 33).", orth="Clark writes the bilabial trill ʙ as bb and the alveolar trill r as rr; his plain r is a flap here entered ɾ (p. 33: the page lists r and rr without naming their values; read as in Sakao, p. 30).")
lect("labo1244", "Ninde", iso="mwi", alt_names="Labo;Mewun",
     notes="Labo, Lawa and Windua, southwest Malakula, about 1100 speakers; Charpentier (1982) (p. 39).",
     orth="No published phonemic analysis; the inventory is what Clark infers (p. 39). lh is Charpentier's retroflex lateral, Tryon's <ð>, which Clark describes as interdental (p. 41); entered ɭ. Charpentier's ö, ü and ə are of doubtful phonemic status (p. 40).")
lect("lonw1238", "West Ambrym", iso="crc", alt_names="Lonwolwol",
     notes="West end of Ambrym, about 1200 speakers; Paton (1973) (p. 42).",
     orth="Paton gives no phonemic statement; Clark's provisional inventory (p. 42). ñ is written nj, ŋ ng, ü entered y.")
lect("nama1268", "Namakir", iso="nmk", alt_names="Namakura;Makura",
     notes="Mataso, Makura, Emwae, Buninga, Tongariki and Tongoa, north of Efate, about 3750 speakers; Sperlich (1989) (p. 48). The only language of the sample that keeps PNCV *ʔ.",
     orth="Clark writes the prenasalised g as q and ŋ as g (p. 49).")
lect("nort2836", "North Efate", iso="llp", alt_names="Nakanamanga", representative="ngun1274",
     notes="Northern Efate, the offshore islands, northwest Tongoa and north Emwae, about 9500 speakers (p. 50). Clark's data are from Nguna.")
lect("ngun1274", "Nguna", tp="", type="dialect", lang="nort2836",
     notes="Nguna island; a dialect of North Efate (Nakanamanga). Schütz, Facey and Clark's own notes (p. 50).",
     orth="ŋ is written g, pʷ and mʷ with a tilde in the standard orthography, pw and mw by Clark (p. 51).")

b.ph("mota1237", "k͡pʷ", "C", "labial-velar", "plosive", "voiceless", "", sym="q", page="22", notes="pw in Clark's table of phonemes, q in his and Codrington's spelling; k͡pʷ is the symbol of the lect's other rows.")
b.inv("mota1237", "22", "p t k v s ɣ m mʷ n ŋ l r w i u e o a", sym={"ɣ": "g", "mʷ": "mw", "ŋ": "ng"})
b.inv("noku1237", "26", "p pʷ t k ʔ t͡ɕ v s m mʷ n l r w i u e o a ɔ", sym={"pʷ": "pw", "t͡ɕ": "j", "mʷ": "mw"})
b.inv("fort1240", "27", "p t k d ɡ t͡s v s h m n ŋ l r i u e o a", sym={"t͡s": "ts", "ɡ": "g"},
      notes={"d": "Prenasalised.", "ɡ": "Prenasalised.", "p": "Variably voiced.", "k": "Variably voiced."})
b.inv("urip1240", "33", "b bʷ d d͡ʒ ɡ ʙ p pʷ t k v s m mʷ n ŋ ɾ r l w i u e ø o a",
      sym={"bʷ": "bw", "d͡ʒ": "j", "ʙ": "bb", "pʷ": "pw", "mʷ": "mw", "ɾ": "r", "r": "rr", "ø": "ö", "ɡ": "g"},
      notes={"b": "Voiced stops are the prenasalised counterparts of the voiceless ones (p. 33)."})
b.inv("labo1244", "39", "b bʷ d ɡ p pʷ t k ʔ v s x m mʷ n ŋ l ɭ r w i u e o a", sym={"ɭ": "lh", "bʷ": "bw", "pʷ": "pw", "mʷ": "mw", "ɡ": "ŋg"},
      notes={"b": "Prenasalised.", "d": "Prenasalised.", "ɡ": "Prenasalised.", "bʷ": "In one or two items only; perhaps a cluster (p. 39).",
             "pʷ": "In one or two items only; perhaps a cluster (p. 39)."}, status={"bʷ": "marginal", "pʷ": "marginal"})
b.inv("lonw1238", "42", "b d ɡ t k f s h v m n ɲ ŋ l r w j i y u e o a", sym={"ɲ": "ñ", "j": "y", "y": "ü", "ɡ": "g"})
b.inv("paam1238", "44", "b d ɡ p t k vʷ v s h m mʷ n ŋ l r w j i u e o a", sym={"vʷ": "vw", "mʷ": "mw", "j": "y", "ɡ": "g"},
      notes={"b": "Mainly southern dialect, for northern v.", "d": "Mainly southern dialect, for northern r.", "ɡ": "Mainly southern dialect, for northern k.",
             "vʷ": "Recessive: northern dialect, older speakers (p. 45).", "mʷ": "Recessive: northern dialect, older speakers (p. 45).",
             "v": "Voiceless initially, voiced medially."}, status={"vʷ": "marginal", "mʷ": "marginal"})
b.inv("lewo1242", "47", "p pʷ t k v s m mʷ n ŋ l r w j i u e o a", sym={"pʷ": "pw", "mʷ": "mw", "ŋ": "g", "j": "y"})
b.inv("nama1268", "49", "b bʷ d ɡ p pʷ t k ʔ v s h m mʷ n ŋ l r w i u e o a", sym={"ɡ": "q", "ŋ": "g", "bʷ": "bw", "pʷ": "pw", "mʷ": "mw"},
      notes={"b": "Voiced stops are prenasalised."})
b.inv("ngun1274", "50", "p pʷ t k d v s m mʷ n ŋ l r w i u e o a", sym={"pʷ": "pw", "mʷ": "mw", "ŋ": "g"},
      notes={"d": "Schütz (1969a) does not separate it from t; the contrast is clear in the northern dialects (p. 51).", "ŋ": "Written g."})
b.allo("paam1238", "v", "f", "#_", "45", "'v is voiceless initially and voiced medially.'")
b.allo("paam1238", "v", "v", "V_V", "45")

b.rows("mota1237", "22-23", """
b > k͡pʷ / _o # *boe > qoe 'pig'.
b > p
bʷ > k͡pʷ
t > t
d > n
k > w / _u # *kutu > wut 'louse'. Mostly g where the *u is lost finally or fronted (Maligo dialect).
k > ɣ
k > 0 / ? @sporadic # The Veverau reflex in the transitive suffix *-aki.
ɡ > k
v > w / _o # *vose > wose 'paddle'.
v > w / u_ @sporadic # *kasuve > gasuwe 'rat'; also lost: *tuva > tua.
v > 0 / _u @sporadic # Before *u kept or lost with no apparent condition (p. 23): *vunu > un 'finish', *vuru > vur 'cough'.
v > v
vʷ > w
s > s
z > s
m > mʷ / _o # *moli > mwol 'orange'.
m > m
mʷ > mʷ
n > n
ŋ > ŋ
l > l
r > r
R > r
w > w / ?
w > 0 / ?
y > 0
ʔ > 0
i > 0 / C_# # Final high vowels after a consonant; variable, above all for *u (p. 23).
u > 0 / C_# # *ʔasu > asu, as 'smoke'.
u > i / _Cu @sporadic # *ruru > rir 'earthquake'; frequent in the Maligo dialect.
""", locator="§3.2")
b.rows("hano1246", "24-25", """
b > b
bʷ > bʷ
t > s / _i # *kaRati > gasi 'bite'.
t > t
d > s / _i # *madidi > masisi 'cold'.
d > d
k > x # Clark's g, the velar fricative.
ɡ > ɡ # Written ngg.
v > v
vʷ > vʷ
s > h
z > h
m > m
mʷ > mʷ
n > n
ŋ > ŋ
l > l
r > r
R > 0
w > w
y > j
ʔ > 0
a > i / pretonic syllable @sporadic # 'Often reflected as i': *tasí-na > tihi-na 'his/her younger sibling'.
""", locator="§3.3")
b.rows("noku1237", "26-27", """
b > p
bʷ > p / _[o,u] (secondary) # *bwatu-na > potu-n 'his head'.
bʷ > pʷ
t > t
d > ʔ
k > k
ɡ > ʔ
v > w / _[o,u] # *vula > wula 'moon'.
v > v
vʷ > w
s > s
z > t͡ɕ
m > m
mʷ > m / _[o,u] (secondary) # *mwalue > molu 'come out'.
mʷ > mʷ
n > n
ŋ > n
l > l
r > r
R > 0
w > w / #_
w > 0 / V_V
y > 0
ʔ > 0
a > ɔ / _C[i,u]# # Stressed: *avi > ɔv 'fire'.
a > e / _Ci, antepenultimate # *kani-a > kenia 'eat'.
a > e / [p,v,m]_Cu, antepenultimate # *vanua > venu 'house'.
a > o / _Cu, antepenultimate # *natu-na > notuna 'his/her child'.
a > e / _Ca, antepenultimate # Dissimilation: *mata-na > metana 'his/her eye'.
i > 0 / C_# # Final vowels after a consonant are lost today, kept in the sources of the 1860s-1900s.
e > 0 / C_#
a > 0 / C_#
o > 0 / C_#
u > 0 / C_#
""", locator="§3.4")
b.rows("fort1240", "28", """
b > p
bʷ > p
t > t
d > k
k > 0
ɡ > k
v > v
vʷ > v
s > s
z > t͡s
m > m
mʷ > m
n > n
ŋ > n
l > l
r > r
R > 0
w > 0
y > 0
ʔ > 0
a > e / #_, unstressed # *abé-na > epe-na 'body'.
i > 0 / _# @sporadic # 'Some final high vowels are lost, without obvious system': *bogi > pon 'night'.
u > 0 / _# @sporadic # *damu > kam 'yam'.
""", locator="§3.5")
b.rows("malo1243", "29", """
b > b
bʷ > bʷ / ?
bʷ > b / ?
t > t
d > d
k > x # The velar fricative, written h.
ɡ > k
v > β
v > βʷ / ? @sporadic # *v > vu 'in a few items'.
vʷ > βʷ / ?
vʷ > w / ?
s > s
z > ɟ # Written j.
m > m
mʷ > mʷ / ?
mʷ > m / ?
n > n
ŋ > ŋ
l > l
r > r
R > 0
w > w / ?
w > u / ?
w > 0 / ?
y > 0
ʔ > 0
i > i
e > e
a > a
o > o
u > u
""", locator="§3.6")
b.rows("port1296", "31-32", """
b > ð / _[i,e,a] # Through a linguo-labial: *na-baqa > a-dag 'banyan'.
b > β # Written v.
bʷ > β
t > t / #_, in some verbs @sporadic # p. 15: stops 'mainly in initial position in verbal stems' resisted the shift (Guy 1978: 790).
t > ð # Written d.
d > r
k > 0 / _V, unstressed
k > ɣ / _V, stressed # Clark writes h or ∅ in the summary of the weakening (p. 31) and g/k/∅ in the table: read as ɣ, as in *káru > ger 'swim'.
ɡ > k / #_, in some verbs @sporadic
ɡ > ɣ
v > 0 / _V, unstressed
v > j / _[i,e,a], stressed # *na-vátu > a-yed 'stone'.
v > w / _[o,u], stressed # *na-vóse > a-wé 'paddle'.
v > ð / ? @sporadic # The fourth reflex of the table, d.
vʷ > w / ?
vʷ > 0 / ?
s > 0 / _V, unstressed # *na-tási > e-de 'sea'.
s > h / _V, stressed # *na-sála > a-hal 'road'.
s > s / #_, in some verbs @sporadic # p. 15.
z > s
m > n / _[i,e,a] # *lima > løn 'five'.
m > m
mʷ > m
n > n
ŋ > ɣ / _# # Denasalised.
ŋ > ŋ
l > l
r > r
R > 0
w > w / ?
w > 0 / ?
y > 0
ʔ > 0
i > y / _C[i,u], stressed # Written ü.
u > y / _C[i,u], stressed
i > œ / _C[e,a,o], stressed # Written ö.
u > œ / _C[e,a,o], stressed
e > œ / _C[i,u], stressed
o > œ / _C[i,u], stressed
e > ɒ / _C[e,a,o], stressed # Written å: *na-léba > ö-låd 'earth'.
o > ɔ / _C[e,a,o], stressed # Written o.
a > ɛ / _C[i,u], stressed # Written e: *káru > ger 'swim'.
a > a / _C[e,a,o], stressed
i > 0 / _#, unstressed # Apocope; pre-stress vowels between consonants are lost as well.
e > 0 / _#, unstressed
a > 0 / _#, unstressed
o > 0 / _#, unstressed
u > 0 / _#, unstressed
""", locator="§3.7")
b.rows("urip1240", "33-34", """
b > ʙ / _u # *na-kabu > nabb 'fire'.
b > b / #_ (nouns)
b > p
bʷ > bʷ / #_ (nouns)
bʷ > pʷ
t > d͡ʒ / _i # *tiana > e-jien 'pregnant'.
t > d / #_ (nouns)
t > t
d > d͡ʒ / _i # *na-kadi > naj 'black ant'.
d > d / #_ (nouns) # Printed dr.
d > r # The trill, printed rr.
k > 0
ɡ > ɡ / #_ (nouns)
ɡ > k
v > w / _[o,u]
v > v
vʷ > w
s > s
z > d͡ʒ
m > m
mʷ > mʷ
n > n
ŋ > ŋ
l > l
r > ɾ
R > 0
w > 0 / a_a # *na-lawa > nila 'spider web'.
w > w
y > 0
ʔ > 0
a > e / _Ca, stressed # *na-báqa > nu-bek 'banyan'.
a > i / _Ci, stressed # Total assimilation: *na-kabáni > nabin 'sail'.
a > u / _Cu, stressed # *ʔásu > o-us 'it smokes'.
e > i / _C[i,u], stressed
o > u / _C[i,u], stressed
u > ø / [p,b,v,m]_ # Written ö: *vula > na-völ 'moon'. Not complete.
i > 0 / _#, unstressed
e > 0 / _#, unstressed
a > 0 / _#, unstressed
o > 0 / _#, unstressed
u > 0 / _#, unstressed
""", locator="§3.8")
b.rows("bign1238", "36-37", """
b > t̼ / _[i,e,a] # Written p˝: *bito-na > p˝tn 'navel'.
b > p
bʷ > p
t > s / _i # *tivu > si 'grow'.
t > t
d > d
k > 0 / a_aC # *vakalo > v˝l=v˝al 'quarrel'.
k > ɣ # Written h.
ɡ > k
v > ð̼ / _[i,e,a] # *vatu > v˝et 'stone'.
v > 0 / _[o,u] # *na-vulu > nil 'hair'.
vʷ > β
s > 0 / V_V # *na-tasi > nata 'sea'.
s > s
z > s
m > n̼ / _[i,e,a]
m > m
mʷ > m
n > n
ŋ > n
l > l
r > r
R > 0
w > w / #_
w > u / _#
w > 0 / V_V
y > i / ?
y > 0 / V_V
ʔ > 0
i > ə / C_C # The non-low vowels between consonants are reduced to a neutral transitional vowel, often not written.
u > ə / C_C
e > ə / C_C
o > ə / C_C
a > e / between dentals or linguo-labials, stressed # *tali > ni-tel 'sling'.
i > 0 / C_#
e > 0 / C_#
a > 0 / C_#
o > 0 / C_#
u > 0 / C_#
""", locator="§3.9", parent=P, notes="Stated against PNCV, while the lect's other rows are Lynch's, against POc.")
b.rows("port1285", "38", """
b > b # Prenasalised, written mb.
bʷ > b / _a, _#
bʷ > bʷ
t > t / #_, in verbs # *tago=tago > tongo=tang 'grope about'.
t > t͡ʃ / _[i,e]
t > r
d > t͡ʃ / _[i,e]
d > d # Prenasalised trill, written ndr.
k > k / #_, in verbs
k > x
ɡ > ɡ # Prenasalised, written ngg.
v > p / #_, in verbs
v > v
vʷ > v / _a, _#
vʷ > vʷ
s > s
z > t͡ʃ # Written c.
m > m
mʷ > m / _a, _#
mʷ > mʷ
n > n
ŋ > ŋ
l > r / _i # *lima > erim 'five'.
l > l / #_, in verbs
l > 0
r > r / _i # *na-biri > namber 'seed'.
r > l / #_, in verbs # *rogo > l(o)ngoni 'hear'.
r > 0
R > 0
w > 0
y > 0
ʔ > 0
i > e / _r
i > 0 / C_#
e > 0 / C_#
a > 0 / C_#
o > 0 / C_#
u > 0 / C_#
o > ø / between dentals, stressed # Fronting under conditions 'only partly clear'.
o > ø / between a dental and a labial, stressed
u > y / between dentals, stressed
u > y / between a labial and a dental, stressed
""", locator="§3.10")
b.rows("labo1244", "40-41", """
b > b / ? # Prenasalised; 'strongly associated with initial position in nouns'.
b > p / ?
bʷ > bʷ / _[i,e]
bʷ > b / ?
bʷ > p / ?
t > s / _i
t > t
d > d # Prenasalised.
k > 0 / a_a
k > ʔ / V_V @sporadic # Frequently ʔ or ∅ between vowels, usually kept between high vowels.
k > k
ɡ > ɡ # Prenasalised.
v > p / _# # *lavo > lap 'plant yams'.
v > v / ?
v > w / ?
v > 0 / ?
vʷ > w / _[i,e]
vʷ > v
s > 0 / #_[a,o,u] # Verbs.
s > s / V_i
s > 0 / V_V
z > s
m > m
mʷ > mʷ / _[i,e]
mʷ > m
n > n
ŋ > 0 / _V# @sporadic # In a few words; doublets exist.
ŋ > ŋ
l > ɭ / [a,o]_[a,o] # Clark's lh.
l > l
r > x
R > 0
w > w / ?
w > 0 / ?
y > 0
ʔ > 0
i > 0 / C_#
u > 0 / C_#
a > e / C_# # The final non-high vowels merge, most often as e.
o > e / C_#
""", locator="§3.11")
b.rows("lonw1238", "43-44", """
b > 0 / _#
b > b
bʷ > 0 / _#
bʷ > bw / _[i,e] @sporadic # One or two examples: *bwili > bwil 'blind'.
bʷ > b
t > r / _#
t > s / _o (raised to u) # 'All examples are before raised *o': *tovu > su 'sugarcane'.
t > t
d > r
d > d / #_ @sporadic # Variants with d, mostly initial: rem ~ dem 'yam'; perhaps dialect mixture.
k > k / #_, in verbs
k > 0
ɡ > k / _#
ɡ > k / #_, in verbs
ɡ > ɡ
v > f / #_, in verbs
v > 0 / #_[o,u]
v > 0 / V_V, unstressed # *sava > ha 'what?'.
v > v
vʷ > f / #_, in verbs
vʷ > w / #_
vʷ > 0 / V_V
s > h
z > h
m > m
mʷ > m
n > n
ŋ > ŋ
l > l
r > 0 / _#
r > r
R > 0
w > w / #_
w > 0 / V_V
y > j / #_
y > 0 / V_V
ʔ > 0
i > e / _C[e,a,o], stressed
u > o / _C[e,a,o], stressed
e > i / _C[i,u], stressed
a > e / _C[i,u], stressed
o > u / _C[i,u], stressed
u > y / _Cu # Written ü.
a > e / _Cá, unstressed
i > 0 / _#
e > 0 / _#
a > 0 / _#
o > 0 / _#
u > 0 / _#
""".replace("bʷ > bw /", "bʷ > bʷ /"), locator="§3.12")
b.rows("paam1238", "45-46", """
b > v
bʷ > v
t > t
d > r
k > 0
ɡ > k
v > h
vʷ > h
s > s
z > s
m > m
mʷ > m
n > n
ŋ > ŋ
l > 0 / [e,a,o]_[e,a,o] # *malo > mai=mai 'tired'.
l > l
r > 0 / [e,a,o]_[e,a,o]
r > l
R > 0
w > 0
y > 0
ʔ > 0
o > e / between dentals, stressed # *tolu > telu 'three'.
o > e / _[p,v,m,h], stressed
u > i / between dentals, stressed # *usuri > usili 'follow'.
u > i / after a labial @sporadic # Conditions impossible to define (p. 45).
a > e / _Ca
a > e / _# # *na-vila > a-hile 'lightning'.
i > u / uC_# # *uvi > uhu=uhu 'blow'.
""", locator="§3.13")
b.rows("lewo1242", "47-48", """
b > p
bʷ > p / _a
bʷ > pʷ
t > r / V_V
t > s / _[i,u]
t > t
d > s / _[i,u]
d > t
k > 0 / [a,o,u]_ # Medially after non-front vowels.
k > k
ɡ > 0 / [a,o,u]_
ɡ > k
v > w / _[o,u]
v > w / u_
v > 0 / ? @sporadic # The third reflex of the table.
v > v
vʷ > w
s > 0
z > 0
m > m
mʷ > m / _a
mʷ > mʷ
n > n
ŋ > ŋ
l > 0 / [e,a,o]_[e,a,o], post-stress
l > l
r > 0 / [e,a,o]_[e,a,o], post-stress
r > l
R > 0
w > w
y > 0
ʔ > 0
u > i / [p,v]_# # *kabu > kapi 'fire'.
""", locator="§3.14")
b.rows("nama1268", "49-50", """
b > m / _#
b > b
bʷ > mʷ / _#
bʷ > bʷ
t > t
d > n / _#
d > d
k > k
ɡ > ŋ / _#
ɡ > ɡ
v > w / _o
v > w / u_
v > v
vʷ > w
s > h
z > h
m > m
mʷ > mʷ
n > n
ŋ > ŋ
l > l
r > r
R > 0
w > w
y > 0
ʔ > ʔ
u > i / C_C # Most: *kutu > kit 'louse'; not next to w, mʷ.
i > 0 / _#
e > 0 / _#
a > 0 / _#
o > 0 / _#
u > 0 / _#
""", locator="§3.15")
b.rows("ngun1274", "51-52", """
b > p
bʷ > pʷ
t > t
d > d
k > k
ɡ > ŋ # Written g; still a prenasalised stop in Sesake (Emae).
v > w / _o # *lavo > lawo 'to plant'.
v > 0 / _u # *baravu > parau 'long'.
v > 0 / u_ # *kasuve > kusue 'rat'.
v > v
vʷ > w / ?
vʷ > v / ?
s > s
z > s
m > m
mʷ > mʷ
n > n
ŋ > ŋ
l > l
r > r
R > 0
w > w / ?
w > 0 / ?
y > s / a_u # *kayua > kasua 'strong'.
y > 0
ʔ > 0
""", locator="§3.16")
b.dec("clark2009-tree", "Clark's sample languages are entered under Proto-North-Central Vanuatu. The comment on `ncv-tree` asks for Lynch's arrangement (Northern Vanuatu, Central Vanuatu and Southern Melanesian side by side under Southern Oceanic, with North and Central Vanuatu as an alternative node). Has the tree been changed with this batch?",
      "No. The PNCV inventory is entered as asked; the languages are listed under the existing groups (Santo, Central Vanuatu), which still stand under PNCV, and their rows are stated against PNCV, as Clark states them.",
      "Move Northern Vanuatu and Central Vanuatu under Southern Oceanic, add Southern Melanesian (Southern Vanuatu and New Caledonia), and make PNCV an alternative parent; the rows would then need POc or Proto-Southern Oceanic as their predecessor.", "10-17")
b.dec("clark2009-symbols", "Clark writes PNCV *q for the prenasalised velar stop and *g for the velar nasal, which clash with POc *q and with ɡ elsewhere in the database.",
      "Entered as *ɡ and *ŋ; Clark's letters are the notation system 'Clark'.", "Keep Clark's *q and *g as the symbols of the proto-phonemes.", "10, 17")
write("clark2009-ncv", b.t, """# clark2009-ncv

**Source.** Clark, Ross. 2009. *\\*Leo Tuai: A comparative lexical study of North and Central Vanuatu languages*. Pacific Linguistics. Read directly: pp. 1-52 (chapters 2 and 3).

**Entered.** The PNCV inventory (p. 10); POc > PNCV (§2.2, pp. 16-17); PNCV > each of the 15 sample languages (Tables 2.1-2.4 and §§3.2-3.16), consonants with the conditions of the text, vowels where a regular change is stated; inventories of the languages that had none. Nine new lects, two of them language nodes over the dialect Clark used (Uripiv, Nguna).

**Method.** In Clark's tables a slash separates conditioned reflexes and a comma unexplained ones; the latter are `conditions unknown`. Raga, Tamambo, Sakao and Port Sandwich keep the inventories of Lynch et al. (2002), so Clark's reflexes are respelled with those symbols. V'ënen Taut keeps POc as its parent (Lynch's rows) and its rows here name PNCV as their predecessor.

**Not entered.** The cognate sets (chapter 4 on); developments of vowel sequences; the noun prefix *na-; the verb-initial alternations as such (§2.1.2, Table p. 15); sporadic crossover between the oral and nasal grades; the V'ënen Taut inventory (Lynch's symbols are in use).
""")
