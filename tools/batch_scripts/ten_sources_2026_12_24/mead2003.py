#!/usr/bin/env python3
"""Mead (2003), The Saluan-Banggai microgroup of eastern Sulawesi (PL 550: 65-86)."""
from common import B, write
from pl550 import chapter

b = B("mead2003a")
b.source(**chapter("mead2003a", "Mead, David", "The Saluan-Banggai microgroup of eastern Sulawesi", "65-86",
                   "Consulted directly on 24 December 2026. The tree of fig. 2 (p. 83) read from the page image.", "a"))
P, W, E, S = "psaluanbanggai", "pwsaluanbanggai", "pesaluanbanggai", "psaluanic"
for i, n, g, par, note in (
        (P, "Proto-Saluan-Banggai", "salu1251", "pecel", "Of Mead's twelve changes from PMP, those that Proto-Celebic and Proto-Eastern Celebic already carry (*h > ∅, *d > *r, *-ay, *-aw, *j > *y, *ə > *o, *-iq > *-eq, antepenultimate *a > *o) are not repeated. Mead's *Z is the Proto-Celebic *j. Final *-ɡ > *-k (p. 83) is not a row, since Proto-Eastern Celebic has no *ɡ in the data."),
        (W, "Proto-Western Saluan-Banggai", "west2571", P, ""), (E, "Proto-Eastern Saluan-Banggai", "east2491", P, ""),
        (S, "Proto-Saluanic", "salu1252", W, "Saluan and Bobongko.")):
    b.lect(id=i, name=n, type="proto-language", glottocode=g, parent_id=par, clade=n[6:].replace("Western Saluan-Banggai", "Western Saluan-Banggai"),
           inherit="assumed-unchanged", inherit_source_id="mead2003a", inherit_page="83", notes=note,
           region="Eastern Sulawesi, Banggai and Togian Islands" if i == P else "")
    b.canon(i, "83", "Mead's symbols; *j for his *Z, as in Proto-Celebic.")
b.rows(P, "72-76, 83", """
q > ʔ
b > p / _#
a > o / _wa # *-awa- > *-oa-.
w > 0 / a_a
""", locator="§§3.10-3.12", derivation="composed")
b.rows(W, "76-80, 83", """
R > 0 / #_
R > 0 / V_V
R > y / _# # Then lost with length of the vowel.
y > 0 / V_V
u > i / _Ci # Four sets: *kulit > kilit 'skin'.
""", locator="fig. 2")
b.rows(E, "76-77, 83", "R > r\nu > o / _ʔ#", locator="fig. 2")
b.rows(S, "79-81, 83", "ñ > n / _i\nb > w / V_V, near another labial\nb > 0 / V_V, near another labial # The figure: *-b- > *b, *w, ∅.\nb > b", locator="fig. 2")
AN, BO, BA, BG = "andi1257", "bobo1255", "bala1315", "bang1368"
for i, n, iso, par in ((AN, "Andio", "bzb", W), (BO, "Bobongko", "bgb", S), (BA, "Balantak", "blz", E), (BG, "Banggai", "bgz", E)):
    b.lect(id=i, name=n, type="language", glottocode=i, iso639_3=iso, parent_id=par, inherit="assumed-unchanged",
           inherit_source_id="mead2003a", inherit_page="83")
b.rows(AN, "77-81, 83", "j > d\nñ > n\ny > 0 / _# # Without length.", locator="fig. 2")
b.rows(BO, "77-81, 83", "y > 0 / _# # Without length.\nw > ɸ / V_V # Written l by Mead: a voiceless bilabial fricative with allophones [p͡ɸ] and [h].\nj > d͡ʒ\nñ > ɲ", locator="fig. 2")
b.rows(BA, "77-81, 83", "b > w\nj > s\nñ > n\no > e / _+y\ny > e / o+_\ny > 0", locator="fig. 2")
b.rows(BG, "77-83", "r > l\nʔ > 0\nj > d\nñ > n\ny > j\np > 0 / #_ @sporadic # Morpheme-initially, most often before u; no condition can be stated (p. 81).", locator="fig. 2")
SALUAN = """
r > h / #_
r > h / V_V
r > 0 / _#
y > 0 / _# # With length of the vowel in some dialects.
j > d͡ʒ
ñ > ɲ
"""
if __name__ == "__main__":
    b.dec("mead2003a-saluan", "Saluan (salu1253) is under Proto-Celebic with five rows from Zobel (2020). Where does it go now?",
          "Under Proto-Saluanic, through apply_edits.py: Zobel's five rows then name Proto-Celebic as their predecessor, and Mead's changes are added.",
          "Leave Saluan under Proto-Celebic.", "83")
    b.dec("mead2003a-nodes", "Mead's tree in 'Evidence for a Celebic supergroup' (fig. 3, p. 135) and his fig. 2 give a chain of nodes. Which are entered?",
          "Proto-Saluan-Banggai with its western and eastern branches and Proto-Saluanic, under the Proto-Eastern Celebic of Grimes & Edwards; Proto-Muna-Buton also goes directly under Proto-Eastern Celebic. Proto-Southeastern Celebic and Proto-Bungku-Tolaki are not entered.",
          "Add Proto-Southeastern Celebic (sout2928) above Muna-Buton and Bungku-Tolaki.", "83, 135")
    write("mead2003a-saluan-banggai", b.t, """# mead2003a-saluan-banggai

**Source.** Mead, David. 2003a. The Saluan-Banggai microgroup of eastern Sulawesi. In John Lynch (ed.), *Issues in Austronesian historical phonology*, 65-86. Read directly.

**Entered.** Four proto-languages and four languages (Andio, Bobongko, Balantak, Banggai) with the changes of §§3-4 and fig. 2 (p. 83). Saluan's rows wait for the sheet edit that moves it (`apply_edits.py`).

**Not entered.** Loss of the first member of a cluster (§3.1); borrowed *R > g in Bobongko; Banggai final-consonant and first-syllable changes that Mead mentions in passing.
""")
