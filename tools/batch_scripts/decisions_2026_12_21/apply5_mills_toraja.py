"""Decision grimes1987-tree, the comment 'see if Mills can be kept as alternative grouping': Mills's Toraja.

    python3 tools/batch_scripts/decisions_2026_12_21/apply5_mills_toraja.py cldf /tmp/out   # then copy to cldf/

ONLY AFTER PR #87 IS MERGED: before it the build refuses a group in alt_parents, and the sync on main would fail.

Mills (1975: 217-218): 'Toraja, in the broadest sense, including PUS-Seko and Sa'dan'. A group with no members of its
own under pss; Pitu Ulunna Salu, Seko and Toraja-Sa'dan name it in alt_parents, so it is an alternative node (in
italics, 'proposed grouping (Mills 1975)') beside the groups of Grimes & Grimes (1987).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dlib import Work, L, D  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
W = Work(SRC)
T = W.T
G = "mills-toraja"
assert not T.rows(L, id=G)
T.add(L, id=G, name="Toraja (in the broadest sense)", alt_names="Toraja", type="group", parent_id="pss",
      notes="Mills (1975: 217-218): 'Toraja, in the broadest sense, including PUS-Seko and Sa'dan'; Massenrempulu' "
            "'stayed in the homeland, close to Sa'dan'. It cuts across the Northern South Sulawesi Family of Grimes "
            "& Grimes (1987), which has Mandar, Pitu Ulunna Salu, Toraja-Sa'dan and Masenrempulu but not Seko, so it "
            "is entered as an alternative grouping: its members name it in alt_parents and hang elsewhere in the tree "
            "(decision grimes1987-tree, the user's comment: 'see if Mills can be kept as alternative grouping').")
for lid in ("pitu1237", "seko1241", "tora1261"):
    l = T.lect(lid)
    assert not l["alt_parents"], lid
    T.set(l, alt_parents=f"{G}:mills1975")
d = T.one(D, id="grimes1987-tree")
assert "apply5_mills_toraja.py and wait for the merge" in d["applied"]
T.set(d, applied=d["applied"].replace("Mills's Toraja as an alternative grouping: possible with PR #87 (a group may be "
                                      "named in alt_parents); its rows are in apply5_mills_toraja.py and wait for the "
                                      "merge.", "Mills's Toraja (Pitu Ulunna Salu, Seko, Toraja-Sa'dan) is the "
                                      "alternative group mills-toraja, named in their alt_parents (PR #87)."))
W.finish(OUT)
