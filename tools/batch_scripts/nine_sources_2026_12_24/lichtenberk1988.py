#!/usr/bin/env python3
"""Lichtenberk (1988), The Cristobal-Malaitan subgroup of Southeast Solomonic."""
from common import B, DAY, write

b = B("lichtenberk1988")
b.source(id="lichtenberk1988", author="Lichtenberk, Frantisek", year="1988", title="The Cristobal-Malaitan subgroup of Southeast Solomonic", kind="comparative",
         pub_type="article", container_title="Oceanic Linguistics", volume="27", issue="1/2", pages="24-62", url_or_doi="https://www.jstor.org/stable/3623148",
         notes=f"Consulted directly on {DAY} (JSTOR scan with a text layer whose right edge is cut off on some pages; §§2-7).")
CM, CNM, SMC, PAM, SU, PCR, GN = "pcristmal", "pcnmal", "psmalcrist", "pareare", "psaaugi", "pcristobal", "pguadnggelic"
ORTH = "Lichtenberk's f and v are bilabial; he does not mark prenasalisation (b is POc *b, his *mp)."
b.rows("pses", "28-29, 52-55", """
q > 0 # 'The simplest hypothesis is that q-loss had already taken place' here (p. 54); reflected as lost in both branches.
j > s # His *ns, merged with *s (pp. 53-55).
""", locator="§6.2", derivation="as-stated")
b.lect(id=CM, name="Proto-Cristobal-Malaitan", alt_names="PCM;Proto-Longgu-Malaita-Makira", type="proto-language", glottocode="mala1485", parent_id="pses", clade="Cristobal-Malaitan", region="Malaita, San Cristobal (Makira) and Longgu, Solomon Islands",
       inherit="assumed-unchanged", inherit_source_id="lichtenberk1988", inherit_page="28-42", orthography_note=ORTH,
       notes="Three ordered changes define it (p. 41): theta-prothesis (Early PCM), loss of *t (Middle PCM), split of *s (Late PCM); the rows give Late PCM. Theta-prothesis spread gradually and died out: it is regular in Malaita, Ulawa, Ugi, Marau and Longgu and sporadic in the Cristobal languages (p. 39).")
b.canon(CM, "28-42", "Lichtenberk's symbols, with pʷ, mʷ for his pw, mw.")
b.rows(CM, "28-42", """
t > 0 # After theta-prothesis and before the split of *s (pp. 40-41).
s > s / _[i,u]
s > t
0 > θ / #_a # Theta-prothesis, before *a that was initial after the loss of *q; exceptions on p. 37. *θ 'did not continue any POC phoneme' (p. 33).
p > f # Bilabial (p. 28).
r > r # His POC *d.
l > l # From POc *l and *R.
ñ > n
bʷ > pʷ # His POC *pw.
b > b # His POC *mp.
""", locator="§§2-4")
b.lect(id=CNM, name="Proto-Central and North Malaitan", alt_names="PCNM", type="proto-language", parent_id=CM, clade="Central and North Malaitan", region="Malaita, Solomon Islands", inherit="assumed-unchanged",
       orthography_note=ORTH, notes="Three innovations (pp. 43-45). No Glottocode: Glottolog's Central-Northern Malaita (nort2833) lacks Dori'o. There is 'some evidence' for a subgroup of Kwai, Langalanga, Kwaio and Dori'o and for one of Lau, To'aba'ita, Baelelea, Baegu and Fataleka (p. 45); neither is entered.")
b.canon(CNM, "43-45", "Lichtenberk's symbols.")
b.rows(CNM, "43-45", "w > kʷ # Before the change of *mw.\nmʷ > w\npʷ > ɡʷ", locator="§5.3")
b.lect(id=SMC, name="Proto-South Malaitan-Cristobal", alt_names="PSMC", type="proto-language", parent_id=CM, clade="South Malaitan-Cristobal", region="Southern Malaita, San Cristobal", inherit="assumed-unchanged",
       orthography_note=ORTH, notes="Defined by one innovation (pp. 45-46), so the evidence is weaker than for Central and North Malaitan. No Glottocode: Glottolog has no such clade.")
b.canon(SMC, "45-46", "Lichtenberk's symbols.")
b.rows(SMC, "45-46", "θ > s", locator="§5.4.1")
b.lect(id=PAM, name="Proto-'Are'are-Marau", alt_names="PAM", type="proto-language", parent_id=SMC, clade="'Are'are-Marau", region="Southern Malaita and Marau Sound", inherit="assumed-unchanged",
       orthography_note=ORTH, notes="'Are'are, Oroha and Marau (pp. 43, 46-48). No Glottocode: Glottolog's Southern Malaita (sout3198) also has Dori'o.")
b.canon(PAM, "46-48", "Lichtenberk's symbols.")
b.rows(PAM, "46-48", "mʷ > m\npʷ > p\nb > p\nŋ > n\nl > r # Also in the Cristobal languages; best taken as independent (p. 46).\nf > h # Read from the forms: *ropok > *roho 'to fly' (p. 48).", locator="§5.4.2")
b.lect(id=SU, name="Proto-Sa'a-Ugi", type="proto-language", glottocode="saaa1240", parent_id=SMC, clade="Sa'a-Ugi", region="Small Malaita, Ulawa and Ugi", inherit="assumed-unchanged",
       notes="Sa'a, Ulawa and Ugi, 'three very similar languages/dialects', which take part in none of the innovations of the other two subgroups (p. 47). Lichtenberk names the subgroup, not a proto-language; Glottolog has it as the language Sa'a.")
b.canon(SU, "47", "No symbols are given; those of the parent.")
b.rows(SU, "28-48", "f > h # Read from the forms: Sa'a hote 'paddle', loho 'to fly', Ulawa haolu 'new' (pp. 28-29).", locator="examples")
b.lect(id=PCR, name="Proto-Cristobal", alt_names="PCR", type="proto-language", glottocode="sanc1243", parent_id=SMC, clade="Cristobal", region="San Cristobal (Makira), Santa Ana and Santa Catalina", inherit="assumed-unchanged",
       orthography_note=ORTH, notes="The merger of *l and *r is the only innovation shared by all its languages (p. 46).")
b.canon(PCR, "46-48", "Lichtenberk's symbols.")
b.rows(PCR, "46-48", "l > r", locator="§5.4.2")
b.lect(id=GN, name="Proto-Guadalcanal-Nggelic", alt_names="PGN", type="proto-language", glottocode="guad1241", parent_id="pses", clade="Guadalcanal-Nggelic", region="Guadalcanal, Florida and Santa Ysabel", inherit="assumed-unchanged",
       orthography_note=ORTH, notes="Lichtenberk treats only a few developments of this branch (pp. 46, 52-53).")
b.canon(GN, "52-53", "Lichtenberk's symbols.")
b.rows(GN, "46, 52-53", "s > s\nmʷ > m # In Bugotu, Nggela and the languages of Guadalcanal other than Longgu and Marau (p. 46, after Tryon & Hackman).", locator="§§5.4.2, 6.2")

INH = dict(inherit="assumed-unchanged", inherit_source_id="lichtenberk1988")
th = {"θ": "The prothetic consonant (Table 1, p. 31)."}
L = [  # id, name, alt, glottocode, iso, parent, language_id, type, page, rows
    ("lauu1247", "Lau", "", "lauu1247", "llu", CNM, "", "", "31, 33, 43-45", "θ > s # Table 1. h in some areas is a later development.\nl > s / ? @sporadic # Through *θ, shared by five languages (p. 33): *bolo > boso 'pig'.\nl > l"),
    ("baeg1237", "Baegu", "Baeggu", "baeg1237", "bvd", CNM, "", "", "31, 33", "θ > s # Table 1.\nl > s / ? @sporadic # Through *θ (p. 33): *fakalo > fakaso 'hibiscus'.\nl > l"),
    ("fata1245", "Fataleka", "", "fata1245", "far", CNM, "", "", "31, 33", "θ > s # Table 1.\nl > s / ? @sporadic # Through *θ (p. 33).\nl > l"),
    ("bael1237", "Baelelea", "", "bael1237", "bvc", CNM, "", "", "31, 33", "θ > θ # Table 1.\nl > θ / ? @sporadic # *bolo > boθo 'pig' (p. 33).\nl > l"),
    ("toab1237", "To'aba'ita", "To'abaita", "toab1237", "mlu", CNM, "", "", "31-33", "θ > θ # Table 1; voiced between vowels.\nl > θ / ? @sporadic # *bolo > boθo 'pig' (p. 33).\nl > l"),
    ("kwar1239", "Kwara'ae", "", "kwar1239", "kwf", CNM, "", "", "28-31, 43-44", "θ > s # Table 1."),
    ("gula1270", "Kwai", "Gula'alaa", "gula1270", "gmb", CNM, "", "", "31, 45", "θ > r # Table 1; perhaps a merger with *r in the ancestor of Kwai, Langalanga, Kwaio and Dori'o (p. 45)."),
    ("wala1266", "Langalanga", "Wala", "wala1266", "lgl", CNM, "", "", "31, 45", "θ > r # Table 1; see Kwai."),
    ("kwai1243", "Kwaio", "", "kwai1243", "kwd", CNM, "", "", "31, 45", "θ > l # Table 1; perhaps through *r.\nr > l # *l and *r merged; [r] before high vowels, l elsewhere, both written l by Lichtenberk (p. 45).\nl > l"),
    ("dori1246", "Dori'o", "", "dori1246", "dor", CNM, "", "", "31, 45", "θ > l # Table 1; perhaps through *r.\nr > l\nl > l"),
    ("area1240", "'Are'are", "", "area1240", "alu", PAM, "", "", "31, 45-46", "s > r / #_a # The reflex of the prothetic consonant, in one of the two varieties that Tryon & Hackman distinguish; s in the other (Table 1; pp. 45-46).\ns > s"),
    ("oroh1237", "Oroha", "", "oroh1237", "ora", PAM, "", "", "31, 45-46", "s > s # Also for the prothetic consonant (Table 1)."),
    ("mara1398", "Marau", "Marau Sound", "mara1398", "", PAM, "area1240", "dialect", "31, 45-46", "s > r / #_a # The reflex of the prothetic consonant (p. 46).\ns > s"),
    ("saaa1240", "Sa'a", "", "saaa1240", "apb", SU, "", "", "31, 47", "s > s # Also for the prothetic consonant (Table 1)."),
    ("ulaw1237", "Ulawa", "", "ulaw1237", "", SU, "saaa1240", "dialect", "31, 47", "s > s # Also for the prothetic consonant (Table 1)."),
    ("ukin1237", "Ugi", "Uki Ni Masi", "ukin1237", "", SU, "saaa1240", "dialect", "31, 47", "s > s # Also for the prothetic consonant (Table 1)."),
    ("baur1252", "Bauro", "", "baur1252", "bxa", PCR, "", "", "31, 39, 45-46", "s > s # Also for the prothetic consonant, which is sporadic here (Table 1)."),
    ("rawo1242", "Rawo", "", "rawo1242", "", PCR, "baur1252", "dialect", "46", "mʷ > m # Independent of the same merger in 'Are'are-Marau."),
    ("kahu1241", "Kahua", "", "kahu1241", "agw", PCR, "", "", "46", "mʷ > m # Independent of the same merger in 'Are'are-Marau."),
    ("bugh1239", "Bugotu", "Bughotu", "bugh1239", "bgt", GN, "", "", "52-53", "s > h\ns > s / ? @sporadic # susuu 'breast', asi 'wild'."),
    ("leng1259", "Lengo", "", "leng1259", "lgr", GN, "", "", "52-53", "s > ð"),
    ("pari1257", "Paripao", "", "pari1257", "", GN, "leng1259", "dialect", "52-53", "s > ð"),
    ("mala1484", "Malango", "", "mala1484", "mln", GN, "", "", "52", "s > s"),
    ("ghar1239", "Ghari", "", "ghar1239", "gri", GN, "", "", "", ""),
    ("ndii1241", "Ndi", "", "ndii1241", "", GN, "ghar1239", "dialect", "52", "s > s"),
    ("tand1254", "Tandai", "Tandai-Nggaria", "tand1254", "", GN, "ghar1239", "dialect", "52", "s > t͡ʃ / _[i,u] @sporadic # In some items only, a later development of s; written c.\ns > s"),
    ("tali1259", "Talise", "", "tali1259", "tlr", GN, "", "", "52", "s > t͡ʃ / _[i,u] @sporadic # In some items only, a later development of s; written c.\ns > s"),
]
for i, n, alt, gc, iso, par, lang, ty, page, tx in L:
    kw = dict(INH, inherit_page=page) if tx else dict(representative="ndii1241", notes="Language of the dialects Ndi and Tandai (Glottolog).")
    b.lect(id=i, name=n, alt_names=alt, type=ty or "language", glottocode=gc, iso639_3=iso, parent_id=par, language_id=lang, region="Solomon Islands", **kw)
    if tx:
        b.rows(i, page, tx)
b.allo("toab1237", "θ", "ð", "V_V", "32")
b.allo("kwai1243", "l", "ɾ", "_[i,u]", "45", "Written r by Lichtenberk's source; the contrast is not phonemic.")
# Longgu, Arosi and Gela are in the sheet under pses with inventories only: rows wait for apply_edits.py, which moves them.
LATER = {"long1395": (CM, "31-33, 48", "θ > z # Written ð by Lichtenberk (Table 1), with θ in one item; Hill (2002) has a laminal z.\nf > β # Voiced bilabial (p. 33).\nmʷ > mʷ\npʷ > bʷ # bʷau 'head' (p. 45)."),
         "aros1241": (PCR, "31, 39, 45-46", "s > s # Also for the prothetic consonant, which is sporadic here (Table 1).\nf > h # Read from the forms: *ropok > roho 'to fly' (p. 29).\npʷ > bʷ # bʷau 'head' (p. 45)."),
         "gela1263": (GN, "52-53", "s > h\ns > s / ? @sporadic # susu 'breast' in the Small Nggela dialect, asi 'wild'.")}
if __name__ == "__main__":
    b.dec("lichtenberk1988-nodes", "Lichtenberk divides Cristobal-Malaitan into three branches (fig. 1, p. 43); Glottolog has Longgu against Malaita-Makira, with Makira, Malaita and Sa'a. Which tree is entered?",
          "Lichtenberk's: Central and North Malaitan, South Malaitan-Cristobal ('Are'are-Marau, Sa'a-Ugi, Cristobal) and Longgu. The three stages of Proto-Cristobal-Malaitan are in its note. Dori'o goes with Central and North Malaitan, against Glottolog.",
          "Glottolog's tree, with Lichtenberk's nodes as alternative parents.", "42-48")
    b.dec("lichtenberk1988-s", "Lichtenberk merges POC *s and *ns in Proto-Southeast Solomonic; his *ns is *j here. Proto-Southeast Solomonic had only *R > *l.",
          "*j > *s and *q > ∅ are added to Proto-Southeast Solomonic, both as his preferred hypothesis (pp. 53-55).", "Put both changes on Proto-Cristobal-Malaitan and on Proto-Guadalcanal-Nggelic.", "52-55")
    write("lichtenberk1988-cristobal-malaitan", b.t, """# lichtenberk1988-cristobal-malaitan

**Source.** Lichtenberk, Frantisek. 1988. The Cristobal-Malaitan subgroup of Southeast Solomonic. *Oceanic Linguistics* 27(1/2): 24-62. Read directly (§§2-7).

**Entered.** Proto-Cristobal-Malaitan, its branches and Proto-Guadalcanal-Nggelic, with the changes stated for them; 25 languages and dialects with the reflexes the paper states (Table 1, pp. 45-46, 52-53). Two changes on Proto-Southeast Solomonic.

**After the merge.** `apply_edits.py` moves Longgu, Arosi and Gela, which are in the sheet, and adds their rows.

**Not entered.** Reflexes that occur only in example forms, except where a note says 'read from the forms'; the languages of San Cristobal for which no change of their own is given (Fagani, Haununu, Agufi, Mami, Tawaroga, Santa Ana, Santa Catalina); the reconstructed items of the appendix.
""")
