#!/usr/bin/env python3
"""Edits of existing rows that follow the nine batches of 24 December 2026. Run after they are in the sheet.

    python3 tools/batch_scripts/nine_sources_2026_12_24/apply_edits.py cldf /tmp/out   # then copy /tmp/out/*.csv to cldf/

and bring the sheet to it with Actions > Apply a migration to the sheet (allow_append on, archive empty, no deletions).

1. Longgu, Arosi and Gela go under Lichtenberk's nodes, with his rows.
2. Padoe goes under Proto-Interior Bungku-Tolaki with Mead's rows; Zobel's rows name Proto-Celebic as their predecessor.
3. Cebuano goes under Proto-Bisayan with Zorc's rows; Blust's row names Proto-Greater Central Philippine.
4. The Malakula lects that were in the sheet are listed under Lynch's groups (tree_parent only; Vovo stays under the language Nese, as in Glottolog).
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "reverts_2026_11_23"))
import lichtenberk1988  # noqa: E402
import mead1998  # noqa: E402
import zorc1977  # noqa: E402
from common import B  # noqa: E402
from lib import Tables  # noqa: E402

T = Tables(sys.argv[1])
C, L = "correspondences", "lects"


def extra(source, lect, page, text, locator=""):
    b = B(source)
    b.rows(lect, page, text, locator=locator)
    for r in b.t[C]:
        T.add(C, **r)


def move(lect, parent, **kw):
    """Give a lect a new predecessor; the rows it has keep the old one."""
    r = T.lect(lect)
    old = r["parent_id"]
    for c in T.rows(C, child_lect_id=lect):
        if not c["parent_lect_id"]:
            T.set(c, parent_lect_id=old)
    T.set(r, parent_id=parent, **kw)


# 1. Southeast Solomonic
for lect, (parent, page, text) in lichtenberk1988.LATER.items():
    move(lect, parent, tree_parent="")
    extra("lichtenberk1988", lect, page, text)

# 2. Padoe
for lect, (parent, page, text) in mead1998.LATER.items():
    move(lect, parent, tree_parent="", inherit="assumed-unchanged", inherit_source_id="mead1998", inherit_page="18, 108-115")
    extra("mead1998", lect, page, text)

# 3. Cebuano
move("cebu1242", "pbisayan", tree_parent="", inherit="", inherit_note="",
     notes="Zorc (1977: 32): the Cebuan branch of Bisayan, with Boholano and Leyte. Blust (1991: 90) has it in Table 2 for *R.")
extra("zorc1977", "cebu1242", "203-211", zorc1977.CEB, "Table 55")
extra("zorc1977", "cebu1242", "201, 204-205", zorc1977.IDENT, "§8.1")

# 4. Malakula
for group, lects in {
    "north-coast-malakula": ("nese1235", "mpot1241", "vaoo1237"), "northern-malakula": ("malu1245",),
    "eastern-malakula": ("urip1239",), "southeastern-malakula": ("port1285",), "northwestern-malakula": ("maee1241", "bign1238"),
    "peripheral-western-malakula": ("labo1244",), "southwestern-malakula": ("katb1237",), "central-western-malakula": ("vinm1237", "litz1237"),
}.items():
    for lect in lects:
        T.set(T.lect(lect), tree_parent=group)

print(T.write(sys.argv[2]))
