"""Decision thurgood1999-table58 (reverted): Table 56 is read by the order and reflexes of its rows.

    python3 tools/batch_scripts/decisions_2026_12_21/apply10_th56.py cldf /tmp/out   # then copy to cldf/

Thurgood (1999: 120), Table 56, 'Reflexes of PC *-i- < PMP *-i-', read from the page image on 21 December 2026 (book
page = PDF page - 15). The table has no Proto-Chamic column; its eight rows are, by their order and reflexes, *-ih,
*-im, *-iʔ, *-it, *-il, *-in, *-iŋ, *-ip. With that reading the cells that differ from the general *i > i of Table
52 are new rows. The breve is not written and the length mark of Chru and Northern Roglai is kept, as in the rows
of Table 58 (the decision thurgood1999-rimes, on writing length, is still owed and will take these rows with it).
The other tables named in the alternative belong to thurgood1999-rimes, -haroi and -tones.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dlib import Work  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
W = Work(SRC)
S, DEC = "thurgood1999", "thurgood1999-table58"
T56 = ("Table 56, 'Reflexes of PC *-i- < PMP *-i-' (p. 120). The table has no Proto-Chamic column: the rime is read "
       "from the order of the rows and the reflexes (decision thurgood1999-table58, reverted by the user). Thurgood's "
       "breve (ĭ) marks a short vowel and is not written here.")
UP = (" 'The upglide developing from PC *-ip in Chru, Northern Roglai, Western Cham, and Phan Rang Cham represents "
      "the fortition of the second formant transition to the final -p ... A parallel change occurs with PC *-ap' "
      "(p. 120). The final *p is ʔ (Table 42).")
CHRU, NR, WC, PR = "chru1239", "nort2994", "west2650", "east2563"
n = 0


def row(lect, par, ch, env, pr, extra=""):
    global n
    r = W.put(lect, par, ch, env, S, 120, pr, T56 + extra, "regular", "", "Table 56", DEC, derivation="as-stated")
    n += 1
    return r


row(CHRU, "i", "iː", "_ʔ", "*-iʔ : -i:ʔ; *-it : -i:ʔ", " Before the glottal stop from *-ʔ and from *-t.")
row(NR, "i", "iː", "_ʔ", "*-iʔ : -i:ʔ; *-it : -i:ʔ", " Before the glottal stop from *-ʔ and from *-t.")
row(CHRU, "i", "iː", "_ŋ", "*-iŋ : -i:ŋ")
row(WC, "i", "ə", "_ŋ", "*-iŋ : -əŋ")
for lect in (CHRU, NR, WC):
    row(lect, "∅", "u", "i_p#", "*-ip : -iuʔ", UP)
row(PR, "∅", "w", "i_p#", "*-ip : -ĭwʔ", UP)
W.applied(DEC, f"Table 56 read as *-ih, *-im, *-iʔ, *-it, *-il, *-in, *-iŋ, *-ip: {n} new rows (Chru and Northern "
               "Roglai i: before ʔ, Chru i: before ŋ, Western Cham *-iŋ > -əŋ, the upglide of *-ip in Chru, Northern "
               "Roglai, Western Cham and Phan Rang Cham). The other tables of the alternative are the decisions "
               "thurgood1999-rimes, -haroi and -tones.")
W.finish(OUT)
