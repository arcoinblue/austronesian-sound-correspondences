#!/usr/bin/env python3
"""Elkins (1974), A Proto-Manobo word list: Proto-Manobo and its reflexes in twelve languages (§3.2)."""
from common import B, write

b = B("elkins1974")
b.source(id="elkins1974", author="Elkins, Richard E.", year="1974", title="A Proto-Manobo word list", kind="comparative",
         pub_type="article", container_title="Oceanic Linguistics", volume="13", issue="1/2", pages="601-641",
         url_or_doi="https://www.jstor.org/stable/3622754",
         notes="Consulted directly on 24 December 2026 (JSTOR scan; the rules of §3.2 read from the page images).")
P = "pmanobo"
b.lect(id=P, name="Proto-Manobo", alt_names="PMb", type="proto-language", parent_id="pgcph", tree_parent="manobo", clade="Manobo",
       region="Mindanao, Cagayancillo, Camiguin", default_system="Elkins", systems="Elkins", inherit="assumed-unchanged",
       orthography_note="Elkins writes the schwa as e and the velar nasal as ng (ə and ŋ here).",
       notes="Reconstructed from twelve languages (pp. 601-616). Elkins states no changes from Proto-Philippines; none is entered. His subgrouping (figs. 2-3, pp. 636-637): Northern (Binukid, Cagayano, Kinamigin), Southern (Cotabato, Tasaday, Sarangani, Tagabawa), Western (Western Bukidnon, Ilianen, Obo), Eastern (Dibabawon), Central (Tigwa); the languages are listed directly under Proto-Manobo.")
b.canon(P, "601-616", "Elkins's symbols, with ə for his e and ŋ for ng.")
b.spell(P, "Elkins", "601-616", {"ə": "e"})
b.inv(P, "616", "p t k ʔ b d ɡ m n ŋ l r s h w y i u ə a", sym={"ə": "e", "ŋ": "ng", "ɡ": "g"}, proto=True)
LG = [("tigw1237", "Tigwa", "", "dialect", "mati1250"), ("binu1244", "Binukid", "bkd", "", ""),
      ("sara1327", "Sarangani Manobo", "mbs", "", ""), ("ilia1236", "Ilianen Manobo", "mbi", "", ""),
      ("diba1242", "Dibabawon Manobo", "mbd", "", ""), ("cota1241", "Cotabato Manobo", "mta", "", ""),
      ("tasa1241", "Tasaday", "", "dialect", "cota1241"), ("kaga1256", "Kagayanen", "cgc", "", ""),
      ("cina1236", "Kinamigin", "mkx", "", ""), ("taga1272", "Tagabawa", "bgs", "", ""), ("obom1235", "Obo Manobo", "obo", "", "")]
ALT = {"kaga1256": "Cagayano", "cina1236": "Cinamiguin Manobo"}
b.lect(id="mati1250", name="Matigsalug Manobo", type="language", glottocode="mati1250", iso639_3="mbt", parent_id=P, representative="tigw1237",
       notes="Language of Elkins's Tigwa (Glottolog 5.4 lists Tigwa as its dialect).")
for i, n, iso, tp, lang in LG:
    b.lect(id=i, name=n, alt_names=ALT.get(i, ""), type=tp or "language", glottocode=i, iso639_3=iso, parent_id=P, language_id=lang,
           notes={"cota1241": "p is a bilabial fricative [ɸ] (n. 3).", "tasa1241": "p is a bilabial fricative [ɸ] (n. 3).",
                  "kaga1256": "ɫ is l with the tongue tip between the teeth."}.get(i, ""),
           orthography_note="Elkins writes e for ə, y for j and ng for ŋ.")
TIG, BKD, SAR, ILN, DIB, CTM, TSY, CAG, KIN, TAG, OBO = [x[0] for x in LG]
WBM = "west2555"
ALL = [TIG, BKD, SAR, WBM, ILN, DIB, CTM, TSY, CAG, KIN, TAG, OBO]
R = {l: [] for l in ALL}


def add(ls, page, text):
    for l in ls:
        R[l].append((page, text))


minus = lambda *x: [l for l in ALL if l not in x]
GEM = [CAG, TAG, OBO]
add(GEM, "617-618", "p > pː / ə_V\nt > tː / ə_V\nk > kː / ə_V")
add(ALL, "617-618", "p > p\nt > t\nk > k")
add([ILN, WBM], "618", "b > v / [V,l,r]_")
add(GEM, "618", "b > bː / ə_V")
add(ALL, "618", "b > b")
add([WBM], "618-619", "d > z / [V,l]_")
add([ILN], "618-619", "d > r / [V,l]_")
add([CAG], "618-619", "d > r / [i,u,a]_V")
add([KIN], "618-619", "d > r / V_V")
add(GEM, "618-619", "d > dː / ə_V")
add([OBO], "618-619", "d > r / [i,u,a]_V")
add(ALL, "618-619", "d > d")
add([WBM], "620", "ɡ > ɣ / [V,l,r]_ # Printed as a barred g.")
add([ILN], "620", "ɡ > h / [V,l,r]_")
add([WBM, ILN], "620", "ɡ > b / _[p,b,m]\nɡ > d / _[t,d,n,s,l]")
add([TAG, OBO], "620", "ɡ > ɡː / ə_V")
add([OBO], "620", "ɡ > h / [i,u,a]_V")
add(ALL, "620", "ɡ > ɡ")
add([ILN, WBM], "620-621", "ʔ > 0 / _l")
add([TAG, OBO], "620-621", "ʔ > 0 / _l\nʔ > 0 / after the prefix *ma-")
add([TAG], "620-621", "ʔ > 0 / #_\nʔ > 0 / CV_əC")
add(ALL, "620-621", "ʔ > ʔ")
add([CTM, TSY], "621-622", "m > ɡ / _[b,d]\nn > ɡ / _d")
add(GEM, "621-622", "m > mː / ə_V\nn > nː / ə_V")
add(ALL, "621-622", "m > m\nn > n\nŋ > ŋ")
add([DIB], "622-624", "l > 0 / between like vowels, not i\nl > V / _# # Becomes a copy of the preceding vowel.")
add([CAG], "622-624", "l > lː / ə_V\nl > l / _i\nl > l / i_\nl > l / #_\nl > ɫ")
add([KIN], "622-624", "l > 0 / [ə,u,a]_[ə,u,a]")
add([TAG], "622-624", "l > lː / ə_#\nl > lː / ə_V")
add([OBO], "622-624", "l > lː / ə_V\nl > 0 / [u,a]_#\nl > 0 / [u,a]_[ə,u,a]")
add(minus(CAG), "622-624", "l > l")
add([WBM, TAG, ILN], "624-625", "r > r")
add([TIG, BKD, SAR, CTM, TSY], "624-625", "r > l")
add([DIB], "624-625", "r > 0 / between like vowels, not i\nr > V / _# # Becomes a copy of the preceding vowel.\nr > l")
add([CAG], "624-625", "r > l / _i\nr > l / i_\nr > ɫ")
add([KIN, OBO], "624-625", "r > l / _i\nr > l / i_\nr > 0")
add(ALL, "625", "s > s")
add([BKD, WBM, KIN, DIB], "625-626", "h > h")
add([SAR, ILN], "625-626", "h > w / V_u\nh > j / V_i\nh > ʔ")
add([TIG], "625-626", "h > 0 / V_V\nh > h")
add([CTM, TSY], "625-626", "h > 0 / V_u\nh > j / V_i\nh > h")
add([TAG], "625-626", "h > 0")
add([OBO], "625-626", "h > ʔ")
add([CAG], "625-626", "h > h / a_i\nh > 0 / V_V\nh > ʔ")
add([DIB], "626-627", "w > 0 / u_")
add([TAG], "626-627", "w > 0 / a_#\ny > 0 / a_")
add([TIG, DIB], "626-627", "y > 0 / i_")
add([KIN], "626-627", "y > d͡z / V_V")
add(ALL, "626-627", "w > w\ny > j")
add([TIG], "627-629", "a > ə / _[w,j] in a closed syllable\na > ə / _[ʔ,h][i,u]\na > ə / _ʔ (syllable-final, not prepenultimate)\na > ə / _ʔə")
add([SAR, CTM, TSY], "627-629", "a > ə / antepenultimate syllable # Printed: prepenultimate syllables.")
add([WBM, ILN], "627-629", "a > ə / antepenultimate syllable # Printed: prepenultimate syllables.\na > ə / _[w,j] (syllable-final)")
add([DIB], "627-629", "a > ə / _[w,j] (syllable-final)\na > ə / _[ʔ,h][i,u]\na > ə / _ʔə\na > 0 / al_ (words of more than two syllables)\na > aː / _l#")
add([TAG], "627-629", "a > ɛ / _hi\na > ɛ / _y\na > o / _w#")
add([OBO], "627-629", "a > ə / _[w,j] (syllable-final)")
add(ALL, "627-629", "a > a")
add([WBM, ILN], "629-631", "ə > a / _[ʔ,h]a\nə > a / a[ʔ,h]_")
add([DIB], "629-631", "ə > 0 / əl_ (words of more than two syllables)\nə > əː / _l#")
add([CAG], "629-631", "ə > a / _[l,m,n,ŋ]V")
add([KIN], "629-631", "ə > u")
add([TAG], "629-631", "ə > a / CVʔ_C\nə > 0 / after the prefix *ma-")
add([OBO], "629-631", "ə > a / _[l,m,n,ŋ]V\nə > a / aʔ_\nə > 0 / after the prefix *ma-")
add(minus(KIN), "629-631", "ə > ə")
add([DIB], "631-632", "i > iː / _l#\nu > 0 / ul_ (words of more than two syllables)\nu > uː / _l#")
add([TAG], "632", "i > 0 / a_")
add(ALL, "631-632", "i > i\nu > u")
for l in ALL:
    if l == WBM:
        continue   # stated against pmanobo only after the sheet edit (apply_edits.py)
    for page, text in R[l]:
        text = "\n".join(t for t in text.splitlines() if " > V /" not in t)
        b.rows(l, page, text, locator="§3.2")
    if l == DIB:
        b.rows(l, "622-625", "l > 0 / V_# # Printed as a copy of the preceding vowel: the vowel is lengthened.\nr > 0 / V_# # Printed as a copy of the preceding vowel.", locator="§3.2")
for l in (CTM, TSY):
    b.allo(l, "p", "ɸ", "elsewhere", "616", "Note 3.")
WBM_ROWS = R[WBM]
if __name__ == "__main__":
    b.dec("elkins1974-manobo", "Where does Proto-Manobo go, and what happens to the group `manobo` made on 21 December 2026 from Blust (1991)?",
          "Proto-Manobo is under Proto-Greater Central Philippine, listed under the group `manobo`. tools/batch_scripts/ten_sources_2026_12_24/apply_edits.py then replaces the group by the proto-language (Glottocode mano1276) and moves Western Bukidnon Manobo under it with Elkins's reflexes.",
          "Keep the group and state Western Bukidnon Manobo against PGCPh; add Elkins's five subgroups as nodes.", "601-641")
    write("elkins1974-manobo", b.t, """# elkins1974-manobo

**Source.** Elkins, Richard E. 1974. A Proto-Manobo word list. *Oceanic Linguistics* 13(1/2): 601-641. Read directly; the rules of §3.2 (pp. 616-632) from the page images.

**Entered.** Proto-Manobo with its inventory, and the reflexes of every phoneme in eleven of the twelve languages. Western Bukidnon Manobo is a lect under PGCPh already, so its rows wait for the sheet edit (`apply_edits.py`).

**Not entered.** Changes from Proto-Philippines (Elkins states none); accretion and metathesis in single words (§§3.2.3-3.2.4); geminates and cluster rules of Tagabawa and Obo that concern *l clusters; the listed discrepancies; the subgroups of figs. 2-3 (decision `elkins1974-manobo`).
""")
