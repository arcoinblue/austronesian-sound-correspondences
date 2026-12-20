"""Decision ross1988-mm-lects (reverted): the South New Ireland and Tabar languages of Ross (1988), Table 34, are
listed under Proto-New Ireland, like Patpatar. Cells only, plus one notation row for PWAd *z.

    python3 tools/batch_scripts/decisions_2026_12_20/apply5.py cldf /tmp/out   # then copy /tmp/out/*.csv to cldf/
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "reverts_2026_11_23"))
from lib import Tables  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
T = Tables(SRC)
TABAR = ["nots1237", "mand1440", "lihi1237"]
SNI = ["surs1246", "tang1348", "kono1269", "mini1251", "kuan1248", "labe1239", "bilu1244", "kand1301", "ramo1244",
       "siar1238"]
for i in TABAR + SNI:
    l = T.lect(i)
    assert l["parent_id"] == "poc" and l["tree_parent"] == "mm", i
    assert i == "siar1238" or "New Ireland network" in l["notes"], i
    T.set(l, tree_parent="pni")
    T.append_note(l, "Listed under Proto-New Ireland since 20 December 2026 (decision ross1988-mm-lects, reverted by "
                     "the user); its rows are still composed from POC, because no POC > Proto-New Ireland rows are "
                     "entered.")
d = T.one("decisions", id="ross1988-mm-lects")
assert d["status"] == "reverted"
T.set(d, applied="2026-12-20: the three Tabar and nine South New Ireland lects of Table 34, and Siar, are listed under "
                 "Proto-New Ireland (tree_parent pni); parent_id stays poc and the rows stay composed from POC until "
                 "POC > PNI rows exist")
# PWAd *z: the proto-orthography reads z as the palatal affricate of PAn; Ross's *-z- is the lenis grade of *s.
T.add("notation_map", lect_id="pwad", phoneme="z", system="canonical", symbol="z", source_id="ross1988", page="324",
      place="alveolar", manner="fricative", voicing="voiced",
      notes="Ross's PWAd *-z-, the lenis grade of POC *s (Table 36); he does not describe it, and it is charted as "
            "the voiced counterpart of *s.")
for tab, s in T.write(OUT).items():
    if any(s.values()):
        print(f"{tab}: {s['modified']} modified in place, {s['deleted']} deleted, {s['appended']} appended")
