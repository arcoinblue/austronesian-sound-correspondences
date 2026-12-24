#!/usr/bin/env python3
"""Edits of existing rows that follow the ten batches of 24 December 2026. Run after they are in the sheet.

    python3 tools/batch_scripts/ten_sources_2026_12_24/apply_edits.py cldf /tmp/out   # then copy /tmp/out/*.csv to cldf/

and bring the sheet to it with Actions > Apply a migration to the sheet (allow_append on, archive empty; the dry run
prints the number of deletions: 1, the group `manobo`).

1. sources: clark2009, himes2002, adelaar1992 were read directly; mead2003 too.
2. Proto-Manobo replaces the group `manobo`; Western Bukidnon Manobo goes under it with Elkins's reflexes.
3. Saluan goes under Proto-Saluanic with Mead's changes; Zobel's rows name Proto-Celebic as their predecessor.
4. Umiray Dumaget: the rows read via Lobel get their page in Himes (2002).
5. Proto-North-Central Vanuatu and Proto-Malayic: default system, so that a mere spelling gets no tab.
6. Proto-Malayic: the rows read via Adelaar (2004) get their page in Adelaar (1992).
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "reverts_2026_11_23"))
import elkins1974  # noqa: E402
import mead2003  # noqa: E402
from common import B  # noqa: E402
from lib import Tables  # noqa: E402

T = Tables(sys.argv[1])
C, L, S = "correspondences", "lects", "sources"
DAY = "24 December 2026"

for sid, note in (("clark2009", f"Consulted directly on {DAY} (pp. 1-52); earlier rows cite it via François (2011)."),
                  ("himes2002", f"Consulted directly on {DAY} (§3)."),
                  ("mead2003", f"Consulted directly on {DAY} (tree of fig. 3, p. 135); its six Celebic changes were entered earlier via Zobel (2020) and Grimes & Edwards (2026)."),
                  ("adelaar1992", f"A revised version of the author's 1985 Leiden dissertation. Consulted directly on {DAY} (chapters 2, 3 and 7).")):
    T.set(T.one(S, id=sid), notes=note)


def extra(builder_source, lect, chunks, locator=""):
    b = B(builder_source)
    for page, text in chunks:
        b.rows(lect, page, text, locator=locator)
    for r in b.t[C]:
        T.add(C, **r)


# 2. Manobo
T.delete(T.one(L, id="manobo"))
T.set(T.lect("pmanobo"), tree_parent="", glottocode="mano1276")
for r in T.rows(L, tree_parent="manobo"):
    T.set(r, tree_parent="")
w = T.lect("west2555")
T.set(w, parent_id="pmanobo", tree_parent="")
for r in T.rows(C, child_lect_id="west2555"):
    T.set(r, parent_lect_id="pgcph")
extra("elkins1974", "west2555", elkins1974.WBM_ROWS, "§3.2")

# 3. Saluan
s = T.lect("salu1253")
T.set(s, parent_id="psaluanic", subgroup_path="")
for r in T.rows(C, child_lect_id="salu1253"):
    T.set(r, parent_lect_id="pcel")
extra("mead2003a", "salu1253", [("77-81, 83", mead2003.SALUAN)], "fig. 2")

# 4. Umiray Dumaget
for r in T.rows(C, child_lect_id="umir1236", source_id="himes2002"):
    if r["via_source_id"] == "lobel2013" and r["parent_phoneme"] in ("h", "ʔ", "d", "ɡ"):
        T.set(r, page="279-280", via_source_id="", via_page="", via_note="")

# notation systems that differ from the symbols in use by spelling only get no tab of their own
T.set(T.lect("pncv"), default_system="Clark", systems="Clark")
T.set(T.lect("pmalayic"), default_system="Smith", systems="Smith")

# 5. Proto-Malayic
for r in T.rows(C, child_lect_id="pmalayic", source_id="adelaar1992"):
    if r["via_source_id"] in ("adelaar2004", "adelaar1995"):
        T.set(r, page="195-200", via_source_id="", via_page="", via_note="")
d = T.one("decisions", id="adelaar1992-pm")
T.append_note(d, f"{DAY}: Adelaar (1992) has been read (batch adelaar1992-malayic, decision adelaar1992-symbols); the 1994a PML column is still not entered.")

print(T.write(sys.argv[2]))
