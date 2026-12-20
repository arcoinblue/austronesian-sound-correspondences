"""Decision audit-dialects-under-proto, option 1, in the scope the user chose on 20 December 2026:
classification-tree nodes only. Run after apply.py has reached the sheet.

    python3 tools/batch_scripts/decisions_2026_12_20/apply2.py cldf /tmp/out   # then copy /tmp/out/*.csv to cldf/

Ten nodes of the classification trees of Grimes & Edwards (2026) that stand above the dialects of one
language (in their terms) become earlier stages Pre-X. Cells only: no row is added or deleted.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "reverts_2026_11_23"))
from lib import Tables  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
T = Tables(SRC)
NODES = ["pmanggarai", "pmaderi", "pmeto", "pnmeto", "pcmeto", "pncmeto", "pnmeto2", "pamfotimaus", "pwtetun",
         "pmanusela"]
for i in NODES:
    l = T.lect(i)
    assert l["type"] == "proto-language" and l["name"].startswith("Proto-") and l["clade"], i
    assert "Grimes & Edwards (2026" in l["notes"], i
    old = l["name"]
    T.set(l, name="Pre-" + old[len("Proto-"):], type="earlier-stage", clade="",   # clade is for proto-languages
          alt_names=";".join([a for a in l["alt_names"].split(";") if a] + [old]))
    T.append_note(l, f"An earlier stage, {old} until 20 December 2026: a node of a classification tree above the "
                     "dialects of one language, not a reconstruction with its own literature (decision "
                     "audit-dialects-under-proto, option 1).")
d = T.one("decisions", id="audit-dialects-under-proto")
assert d["status"] == "reverted"
T.set(d, applied="2026-12-20: ten classification-tree nodes of Grimes & Edwards (2026) are earlier stages Pre-X "
                 "(Manggarai, Maderi-Praiwatana, the six Meto nodes, West Tetun, Manusela); the user's answer of "
                 "20 December 2026 limits option 1 to such nodes, so reconstructions with their own literature "
                 "(Proto-Rukai, Proto-Paiwan, Proto-Bunun and the like) keep Proto-")
T.append_note(d, "20 December 2026, issues found: (1) Glottocodes are unchanged. Pre-Manggarai and Pre-Manusela "
                 "keep Glottolog's clades mang1436 and manu1263, which also hold Riung and Huaulu, languages in "
                 "Glottolog and lects here, so they do not carry one language's code; Pre-Meto keeps uabm1238, "
                 "Glottolog's family of Uab Meto, Amarasi and Baikeno. (2) The Meto nodes are a chain of six "
                 "stages, all Pre-X now, with dialects at four levels; only the top one can stand for the "
                 "language. (3) 30 other proto-languages still have dialects directly under them: the Formosan "
                 "reconstructions and their sub-nodes, Smith's Bornean nodes (Murik-Merap, Segai-Modang, Melanau, "
                 "Müller-Schwaner, Kelabit, Barito, Dusunic, Murutic, North Sarawak), Proto-Tahitic and "
                 "Proto-Southern Kaili-Wolio. (4) Notes that name these nodes in prose still say Proto-X.")
for tab, s in T.write(OUT).items():
    if any(s.values()):
        print(f"{tab}: {s['modified']} modified in place, {s['deleted']} deleted, {s['appended']} appended")
