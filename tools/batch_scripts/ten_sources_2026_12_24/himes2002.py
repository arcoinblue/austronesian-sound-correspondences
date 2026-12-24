#!/usr/bin/env python3
"""Himes (2002), Umiray Dumaget: the changes that are not yet rows (the others come via Lobel 2013; see apply_edits.py)."""
from common import B, write

b = B("himes2002")
U = "umir1236"
b.rows(U, "278-280", """
a > e / [b,d,ɡ]_ # *batu > beto 'stone', *ɡayat > ɡeyet 'slice'. In some communities of Rizal a palatalised stop + a.
a > e / [w,j]_ # *kawayan > kaweyen 'bamboo'.
i > i
i > e @sporadic / ?
u > u
d > d / #_
d > d / _#
d > l / V_V # Also from PPh *j, merged with *d; d is kept between i and a.
""".replace("i > e @sporadic / ?\n", ""), derivation="composed", locator="§§3.2-3.3")
b.rows(U, "278-280", """
0 > w / u_a # A glide separates a high and a low vowel: *luhaq > luwe 'tear'.
0 > j / i_a # *bihaR > biyeɡ 'sated'.
""", locator="§3.2.4")
write("himes2002-umiray", b.t, """# himes2002-umiray

**Source.** Himes, Ronald S. 2002. The relationship of Umiray Dumaget to other Philippine languages. *Oceanic Linguistics* 41(2): 275-294. Read directly (§3, pp. 277-280).

**Entered.** The changes Lobel (2013) does not report: *a > e after voiced stops and glides, *d > l between vowels, glide insertion, the retention of *i and *u. The rows entered earlier via Lobel agree with Himes's text; `apply_edits.py` gives them their page in Himes.

**Not entered.** Vowel reduction in sequences; the lexical comparisons of §4.
""")
