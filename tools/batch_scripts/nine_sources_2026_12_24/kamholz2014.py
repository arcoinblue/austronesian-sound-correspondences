#!/usr/bin/env python3
"""Kamholz (2014), Austronesians in Papua, chapter 4 (Tables 4.76, 4.77 and the list of changes, pp. 87-92)."""
from common import B, DAY, write

b = B("kamholz2014")
b.source(id="kamholz2014", author="Kamholz, David Christopher", year="2014", title="Austronesians in Papua: Diversification and change in South Halmahera–West New Guinea", kind="comparative",
         pub_type="thesis", place="Berkeley", publisher="University of California, Berkeley dissertation",
         notes=f"Consulted directly on {DAY} (chapters 4 and 7; Tables 4.76-4.77, pp. 88-89).")
S = "pshwng"
b.rows(S, "90", """
d > d / n_ # *d, *D > *l unless following *n. The cluster is simplified later.
k > k / ŋ_ # *k is lost unless following *ŋ.
""", locator="§4.3")
BI, YA, YW, YC, SW, YY, RA, SH, CE, SS, MM = "pbiakic", "pyapen", "pwyapen", "pcyapen", "pswcb", "pyy", "prash", "psouthhalm", "pcesh", "pssh", "pmayamatbat"
PASS = dict(inherit="assumed-unchanged", inherit_source_id="kamholz2014")
b.lect(id=BI, name="Proto-Biakic", type="proto-language", glottocode="biak1249", parent_id="pncb", clade="Biakic", region="Cenderawasih Bay", inherit_page="138", **PASS,
       notes="Defined by *u, *i, *ə > e ~ ə in final closed syllables of polysyllables and by paradigmatic innovations in subject and possessive marking (Kamholz 2014: 138; 2024: 184).")
b.canon(BI, "138", "Kamholz gives no inventory; the symbols are those of the parent.")
b.rows(BI, "92, 138", "i > e / _C# # In words of more than one syllable; ə ~ e in Biak.\nu > e / _C# # In words of more than one syllable; ə ~ e in Biak.\na > e / _C# # In words of more than one syllable, from *a and from *ə (*tanəm); evidence for *a comes from Biak only (p. 76).", locator="§§4.3, 7.3.1")
b.lect(id=SS, name="Proto-Southern South Halmahera", type="proto-language", glottocode="east2439", parent_id=SH, clade="Southern South Halmahera", region="South Halmahera", inherit_page="137", **PASS,
       notes="Defined by the loss of inalienable possessive marking (Kamholz 2014: 137); no sound change is stated.")
b.canon(SS, "137", "No symbols are given; those of the parent.")
b.lect(id=MM, name="Proto-Ma'ya-Matbat", type="proto-language", parent_id=RA, clade="Ma'ya-Matbat", region="Raja Ampat", inherit_page="137", **PASS,
       notes="Defined by tonal and possessive innovations (Kamholz 2014: 137; 2024: 184); no segmental change is stated. No Glottocode: Glottolog's clade maya1288 also has Salawati (Fiawat).")
b.canon(MM, "137", "No symbols are given; those of the parent.")
LANG = [  # name, alt, glottocode, iso, parent, type, language id
    ("Buli", "", "buli1255", "bzq", CE, "", ""), ("Gane", "Gimán", "gane1237", "gzn", SS, "", ""), ("Sawai", "", "sawa1247", "szw", CE, "", ""), ("Taba", "East Makian", "east2440", "mky", SS, "", ""),
    ("Ambel", "Waigeo", "waig1244", "wgo", RA, "", ""), ("As", "", "asss1237", "asz", RA, "", ""), ("Biga", "", "biga1238", "bhc", RA, "", ""),
    ("Fiawat", "Salawati;Maden", "fiaw1234", "", RA, "", ""), ("Gebe", "", "gebe1237", "gei", SH, "", ""), ("Matbat", "", "matb1237", "xmt", MM, "", ""), ("Ma'ya", "", "maya1282", "slz", MM, "", ""),
    ("Kawe", "", "kawe1240", "kgb", MM, "dialect", "maya1282"), ("Laganyan", "Legenyem", "lege1241", "lcc", MM, "dialect", "maya1282"), ("Wauyai", "", "wauy1237", "wuy", MM, "dialect", "maya1282"),
    ("Ambai", "", "amba1265", "amk", YW, "", ""), ("Ansus", "", "ansu1237", "and", YW, "", ""), ("Biak", "Numfor", "biak1248", "bhw", BI, "", ""), ("Dusner", "", "dusn1237", "dsn", BI, "", ""),
    ("Moor", "Mor", "morm1235", "mhz", S, "", ""), ("Serui-Laut", "", "seru1244", "seu", YC, "", ""), ("Umar", "Yeretuar", "yere1243", "gop", SW, "", ""), ("Wandamen", "Wamesa;Windesi", "wand1267", "wad", YW, "", ""),
    ("Waropen", "", "waro1242", "wrp", S, "", ""), ("Yerisiam", "Iresim", "ires1239", "ire", YY, "", ""), ("Warembori", "", "ware1253", "wsa", S, "", ""),
]
C = {n: gc for n, _, gc, *_ in LANG}
C["Yaur"] = "yaur1239"
NOTE = {"Fiawat": "A dialect of Maden (Salawati), the only one with data; listed as 'Salawati' in Kamholz (2024: Table 14.1).", "Ma'ya": "Kawe is a dialect of the same language (p. 134, n.); Laganyan and Wauyai are listed with it (Glottolog: Raja Ampat Maya).",
        "Biga": "Kamholz (2014: 137) groups it with Ambel; Kamholz (2024: 183, n. 3) gave that group up.", "Umar": "Kamholz's name for Yeretuar.", "Moor": "Rows for the Hirom dialect (Table 4.76); the Ayombai dialect tends to ʔ where Hirom has k (pp. 46, 50)."}
for n, alt, gc, iso, par, ty, lang in LANG:
    b.lect(id=gc, name=n, alt_names=alt, type=ty or "language", glottocode=gc, iso639_3=iso, parent_id=par, language_id=lang, region="South Halmahera" if par in (CE, SS, SH) else "Raja Ampat" if par in (RA, MM) else "Cenderawasih Bay and Mamberamo", notes=NOTE.get(n, ""))
# Tables 4.76-4.77, stated against Proto-SHWNG: * p b t s l R m n ŋ | i u(penult) u(final) a(penult) a(final) o e
T76 = {
    "Buli": "f p t s l - m n ŋ", "Gane": "f p t s l - m n ŋ", "Sawai": "f p t s l - m n ŋ", "Taba": "h p t s l - m n ŋ",
    "Ambel": "f b/p t s l - m n n", "As": "f p t s l - m n n", "Biga": "f b/p t s l - m n n", "Fiawat": "f b/p t h l - m n n", "Gebe": "f p t s l - m n n", "Kawe": "f p/b t s l - m n n",
    "Laganyan": "f p/b t h l - m n n", "Matbat": "f b t s l - m n n", "Ma'ya": "f p/b t s l - m n n", "Wauyai": "f p/b t s l - m n n",
    "Ambai": "0 b/β/w t 0 r r m n -", "Ansus": "0 b/w t 0 r r m n -", "Biak": "f b k s r r m n n", "Dusner": "p β t s r r m n -", "Moor": "0/h β ʔ/k t r r m n n", "Serui-Laut": "0 β/w t s r r m n -",
    "Umar": "0 0/β t h r r m n n", "Wandamen": "0 b/β t s r r m n n", "Waropen": "0 β/b k s r r m n n", "Yerisiam": "0/p 0/b k h r r m n 0", "Warembori": "0 b k t d r m n n",
}
FINAL = {"Ambai": "t > 0 / _#\nm > n / _#\nR > 0 / _# @sporadic # A tendency (p. 59).", "Ansus": "t > 0 / _#\nm > ŋ / _#\nn > ŋ / _#", "Serui-Laut": "t > 0 / _#\nm > 0 / _#", "Umar": "m > n / _#\nR > 0 / _# @sporadic # A tendency (p. 59).",
         "Wandamen": "m > 0 / _#\nn > 0 / _# @sporadic # A tendency (p. 63).", "Waropen": "m > 0 / _#\nR > 0 / _# @sporadic # A tendency (p. 59).", "Yerisiam": "n > 0 / _# @sporadic # A tendency (p. 63).\nR > 0 / _# @sporadic # A tendency (p. 59).",
         "Warembori": "l > n / syllable-final # Printed as a regular change of r in this position (p. 56).\nR > n / syllable-final # As for *l (p. 59)."}
PB = "Varies word by word, without phonological conditioning (p. 44)."
VNOTE = {("Moor", "t"): "k is commoner in the Hirom dialect (p. 46).", ("Moor", "p"): "No obvious conditioning (p. 43).", ("Yerisiam", "p"): "No obvious conditioning (p. 43)."}
for n, line in T76.items():
    for ph, v in zip("p b t s l R m n ŋ".split(), line.split()):
        if v == "-" or (n, ph) == ("Yerisiam", "ŋ"):   # *ŋ is lost in Proto-Yaur-Yerisiam already
            continue
        par = "pshwng"
        if ph == "p" and n == "Ambel":
            b.rows(C[n], "43, 88", "p > f # f, ɸ and h are variants of one phoneme (p. 43, n. 1).", locator="Table 4.76")
            continue
        opts = v.split("/")
        for o in opts:
            b.rows(C[n], "88", f"{ph} > {o}" + (" / ?" if len(opts) > 1 else "") + (" # " + (VNOTE.get((n, ph)) or PB) if len(opts) > 1 else ""), locator="Table 4.76")
    if n in FINAL:
        b.rows(C[n], "56-63, 91", FINAL[n], locator="§4.3")
V = {  # i, u final, a, o (from *ə in the penult and *o), e; blank = plain retention
    "Buli": "i u a o e", "Gane": "i u/i a/o o e", "Sawai": "i/ɛ u/ɛ a/ɔ/ɛ o ɛ", "Taba": "i u/i a/o o e", "Ambel": "i u/i a - -", "As": "i u/i a - -", "Biga": "i u/i a ɔ e", "Fiawat": "i u/i a - e", "Gebe": "i u/i a ɔ e",
    "Kawe": "i u/i a ɔ -", "Laganyan": "i u/i a o -", "Matbat": "i u/i a o e", "Ma'ya": "i u/i a o e", "Wauyai": "i u/i a - e", "Ambai": "i u/i a o e", "Ansus": "i u/i a o e", "Biak": "i u a o e", "Dusner": "i u a o e",
    "Moor": "i u/i a o e", "Serui-Laut": "i u/i a o e", "Umar": "i u/i a o -", "Wandamen": "i u/i a o e", "Waropen": "i u/i a o e", "Yerisiam": "i u/i a o e", "Warembori": "i u/i a o -"}
for n, line in V.items():
    for ph, v in zip("i u a o e".split(), line.split()):
        if v == "-":
            continue
        opts = v.split("/")
        if ph == "u":
            b.rows(C[n], "73, 89", "u > u" + ("" if len(opts) == 1 else "\nu > u / final syllable"), locator="Table 4.77")
            if len(opts) > 1:
                env = "final syllable"
                b.rows(C[n], "73, 89", f"u > {opts[1]} / {env} # Word by word; the same words tend to be affected across the group (p. 74)." + ("" if n not in ("Matbat", "Moor", "Umar", "Fiawat") else " Printed with a question mark."), locator="Table 4.77")
        elif n == "Sawai" and ph == "i":
            b.rows(C[n], "71, 89", "i > ɛ / final syllable # Unstressed, in words of more than one syllable.\ni > i", locator="Table 4.77")
        elif len(opts) > 1:
            for o in opts:
                b.rows(C[n], "75-76, 89", f"{ph} > {o} / ? # The conditions are unclear; the raising probably spread by diffusion (p. 76).", locator="Table 4.77")
        else:
            b.rows(C[n], "89", f"{ph} > {v}" + (" # Also from *ə in the penult." if ph == "o" and v == "o" and n not in ("Biga", "Laganyan", "Ma'ya") else ""), locator="Table 4.77")
b.rows(C["Serui-Laut"], "74, 89", "u > i / penultimate syllable @sporadic # In 'louse'.", locator="Table 4.77")
b.rows(C["Warembori"], "74, 89", "u > i / penultimate syllable @sporadic # In 'louse'.", locator="Table 4.77")
b.rows(C["Yerisiam"], "73, 89", "u > i / penultimate syllable @sporadic # In 'banana', shared with Umar and Yaur.", locator="Table 4.77")
b.rows(C["Umar"], "73, 89", "u > i / penultimate syllable @sporadic # In 'banana', shared with Yaur and Yerisiam.", locator="Table 4.77")
# *ə in Raja Ampat: stated against PMP, because Proto-SHWNG has *ə > *o, *a already
for n in ("Ambel", "As", "Biga", "Fiawat", "Gebe", "Kawe", "Laganyan", "Ma'ya", "Wauyai"):
    o = {"Ambel": ("a", "o"), "As": ("a", "ɔ")}.get(n, ("o", "o"))
    p89 = "Where the other vowel of the word is not a full vowel to harmonise with; otherwise *ə takes the quality of that vowel (pp. 79, 92). PMP *e is the schwa."
    b.rows(C[n], "79, 89", f"e > {o[0]} / penultimate syllable # {p89}\ne > {o[1]} / final syllable # {p89}" + (" Gebe also ɔ, a difference of transcription." if n == "Gebe" else ""), locator="Table 4.77", parent="pmp")
b.rows(C["Matbat"], "79, 89", "e > o # PMP *e is the schwa. No evidence for harmony (p. 79, n. 31).", locator="Table 4.77", parent="pmp")
# reflexes that need PMP because Proto-SHWNG has merged the phonemes
PM = {"Umar": "z > 0 # Proto-SHWNG has *z > *l; this change must have come before that merger.\nk > k / ? @sporadic\nd > d / ? @sporadic # In *duha 'two' and *ma-diŋdiŋ 'cold' (p. 54).", "Yerisiam": "z > 0 # Proto-SHWNG has *z > *l; this change must have come before that merger.", "Yaur": "z > 0 # Proto-SHWNG has *z > *l; this change must have come before that merger.\nd > d / ? @sporadic # In *duha 'two' (p. 54).",
      "Moor": "t > s / _i # Does not feed *s > t: *t‹in›aqi > siné 'belly' (p. 49).\nk > k / ? # k in Hirom, ʔ in Ayombai as a tendency (p. 50).\nk > ʔ / ?",
      "Ambai": "t > s / _i @sporadic # Beside ∅ (Table 4.76).", "Biak": "D > r" , "Gane": "k > k / ? @sporadic\nk > 0 / ?", "Taba": "k > k / ? @sporadic\nk > 0 / ?", "Gebe": "t > h / _i @disputed # One word, *t‹in›aqi 'belly'; printed 'h?'.",
      "Warembori": "k > k / #_ @sporadic # In *kita 'we (incl.)' (p. 50)."}
del PM["Biak"]   # *D is not a phoneme of the PMP in the sheet
for n in ("Ambel", "Biga", "Fiawat", "Kawe", "Laganyan", "Ma'ya", "Wauyai"):
    PM[n] = "t > 0 / _i @disputed # One word, *t‹in›aqi 'belly', perhaps through h; printed '∅?' (pp. 48-49)."
for n, t in PM.items():
    b.rows(C[n], "88", t, locator="Table 4.76", parent="pmp")
# glides and glide insertion
b.rows("pshwng", "69-70", "y > y # 'Generally preserved'; little evidence.\nw > w", locator="§§4.2.22-23", derivation="implied-retention")
for n in ("Buli", "Gane", "Sawai", "Taba", "Ambel", "As", "Biga", "Fiawat", "Gebe", "Kawe", "Laganyan", "Matbat", "Ma'ya", "Wauyai"):
    b.rows(C[n], "70, 92", "w > w", locator="§4.2.23")
for n in ("Ambel", "Biga", "Fiawat", "Kawe", "Laganyan", "Ma'ya", "Wauyai"):
    b.rows(C[n], "78, 92", "0 > l / #_a @sporadic # Through *y, later than the loss of *q and *h.", locator="§4.2.27")
for n in ("Buli", "Gane", "Sawai", "Taba", "As", "Gebe", "Matbat"):
    b.rows(C[n], "78, 92", "0 > j / #_a @sporadic # Later than the loss of *q and *h.", locator="§4.2.27")
for n in ("Moor", "Umar", "Yerisiam", "Yaur"):
    b.rows(C[n], "78, 92", "0 > d͡ʒ / #_a @sporadic # Through *y, later than the loss of *q and *h (and of *z in Umar and Yerisiam).", locator="§4.2.27")
b.rows(C["Moor"], "70, 92", "w > ɡʷ", locator="§4.2.23"); b.rows(C["Yerisiam"], "70, 92", "w > ɡʷ", locator="§4.2.23"); b.rows(C["Yaur"], "70, 92", "w > ɡʷ # ɡ before a high vowel (n. 25).", locator="§4.2.23")
b.rows(C["Waropen"], "70, 92", "w > ɣ / ? # ɣ ~ β in the Waropen Kai dialect, β in the Napan dialect.\nw > β / ?", locator="§4.2.23")
for n in ("Ambai", "Ansus", "Biak", "Dusner", "Serui-Laut", "Umar", "Wandamen", "Warembori"):
    b.rows(C[n], "70", "w > w", locator="§4.2.23")
# clusters
NC = "The nasal kept the stop from changing and was then lost (p. 68)."
for n in ("Buli", "Gane", "Sawai", "Taba", "Ambel", "As", "Biga", "Fiawat", "Gebe", "Kawe", "Laganyan", "Matbat", "Ma'ya", "Wauyai"):
    b.rows(C[n], "68, 91", f"m > 0 / _b # {NC}\nn > 0 / _[t,d] # {NC}\nŋ > 0 / _k # {NC}\nb > b / m_\nd > d / n_\nk > k / ŋ_", locator="§4.2.21")
b.rows(C["Moor"], "68", f"n > 0 / _t # {NC} One word, *punti 'banana'.\nt > t / n_", locator="§4.2.21")
b.rows(C["Yerisiam"], "68, 91", f"m > 0 / _b # {NC}\nn > 0 / _[t,d] # {NC}\nb > p / m_\nt > t / n_\nd > t / n_", locator="§4.2.21")
for n in ("Ambai", "Ansus", "Biak", "Dusner", "Serui-Laut", "Wandamen", "Waropen", "Warembori"):
    sm = "The cluster was simplified before the stops changed, so its reflex is that of the stop alone (pp. 68, 91)."
    b.rows(C[n], "68, 91", f"m > 0 / _b # {sm}\nn > 0 / _[t,d] # {sm}\nŋ > 0 / _k # {sm}\nd > {'d' if n == 'Warembori' else 'r'} / n_ # {sm}", locator="§4.2.21")
for n in ("Umar", "Yaur"):
    b.rows(C[n], "68, 91", f"m > 0 / _b # {NC}\nn > 0 / _[t,d] # {NC}\nb > b / m_\nt > d / n_\nd > d / n_", locator="§4.2.21")
# Yaur, beside Kamholz (2024)
b.rows(C["Yaur"], "67, 88", """
R > r
s > h
m > ɡ / _# # Nouns, before the suffix -re; through *ŋr > *ŋɡr > ɡr.
m > n / _# # Unsuffixed nouns, by analogy with the suffixed form.
m > m
n > ɡ / _# # Nouns, before the suffix -re.
n > n / _# # Unsuffixed nouns.
n > ʔ / _# @sporadic # One case (p. 63).
n > n
""", locator="§4.2.20")
if __name__ == "__main__":
    b.dec("kamholz2014-pmp", "Kamholz (2014) tabulates 25 languages against PMP; the sheet has Proto-SHWNG and its subgroups from Kamholz (2024). How are the reflexes stated?",
          "Against the immediate node, with Proto-SHWNG's mergers already made. Where the languages show a distinction that Proto-SHWNG has lost there (*z in Umar, Yaur and Yerisiam, *ə in Raja Ampat, *t before *i, *k in Moor, Gane and Taba), the row names PMP as its predecessor.",
          "Take these mergers out of Proto-SHWNG, as Kamholz (2014: 92-93) considers.", "87-93")
    b.dec("kamholz2014-tree", "Kamholz (2014: 141) and Kamholz (2024: Table 14.1) differ. Which tree is followed?",
          "That of 2024: no Proto-Ambel-Biga; Proto-Nuclear Cenderawasih Bay is the 2014 Proto-Cenderawasih Bay. Added now: Proto-Biakic, Proto-Southern South Halmahera and Proto-Ma'ya-Matbat, because they have daughters. Gebe is under Proto-South Halmahera.",
          "Add Proto-Eastern Yapen (Kurudu, Wabo), for which 2014 has one or two words.", "136-141")
    write("kamholz2014-shwng", b.t, """# kamholz2014-shwng

**Source.** Kamholz, David Christopher. 2014. *Austronesians in Papua: Diversification and change in South Halmahera–West New Guinea*. University of California, Berkeley dissertation. Read directly: chapter 4 and chapter 7.

**Entered.** Tables 4.76-4.77 with the conditions of §§4.2-4.3 for 25 languages; more rows for Yaur; two rows for Proto-SHWNG; three nodes.

**Not entered.** Tone (chapter 5); lexically conditioned syncope (§4.2.31) and final vowel loss (§4.2.32); *D (Biak only) and *r (six possible reflexes); scattered data on Munggui, Kurudu, Roon and Yoke.
""")
