"""PWAd *z in the chart: the notation row of apply5.py does not move a symbol that the proto-orthography knows
(z = the palatal affricate of PAn), so it is replaced by an override row in phonemes.

    python3 tools/batch_scripts/decisions_2026_12_20/apply6.py cldf /tmp/out
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "reverts_2026_11_23"))
from lib import Tables  # noqa: E402

T = Tables(sys.argv[1])
T.delete(T.one("notation_map", lect_id="pwad", phoneme="z", system="canonical"))
T.add("phonemes", lect_id="pwad", ipa="z", source_symbol="-z-", **{"class": "C"}, place="alveolar", manner="fricative",
      voicing="voiced", origin="override", source_id="ross1988", page="324",
      reason="Ross's PWAd *-z- is the lenis grade of POC *s (Table 36); he does not describe it, and it is charted as "
             "the voiced counterpart of *s, not as the palatal affricate that z is in the PAn orthography.")
for tab, s in T.write(sys.argv[2]).items():
    if any(s.values()):
        print(f"{tab}: {s['modified']} modified in place, {s['deleted']} deleted, {s['appended']} appended")
