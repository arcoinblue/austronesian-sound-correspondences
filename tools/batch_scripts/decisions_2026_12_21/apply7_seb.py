"""Decision adelaar2012-pseb (reverted; 'move Ma'anyan etc. under PSEB and restate the changes').

    python3 tools/batch_scripts/decisions_2026_12_21/apply7_seb.py cldf /tmp/out   # then copy to cldf/

Ma'anyan and Dusun Witu (the Southeast Barito lects of the database; Samihim is not a lect) move from Proto-Barito
to Proto-Southeast Barito. Their rows are Smith's (2017a: 170-171, Tables 56-57), stated from PMP. Restated against
PSEB as the database has it (Mahdi 1988, Adelaar 1995, 2012):
- a reflex that PSEB already has for the same PMP phoneme and position is PSEB's change, not the language's: the row
  goes (archived), and the PSEB row gets a note that Smith states it from PMP for the two languages;
- *q- > Ø is the loss of PSEB *ʔ; *-ay > ey is stated on PSEB *e + *y (Adelaar's *-ay > *-ey);
- rows of phonemes PSEB does not change stand as they are.
Nothing was read again: the tables are in the rows.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dlib import Work, C  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
W = Work(SRC)
T = W.T
DEC, PS = "adelaar2012-pseb", "pseb"
ARCH = Path(__file__).resolve().parents[3] / "data" / "migrations" / "decisions_2026_12_21_seb_removed.csv"
pseb = T.rows(C, child_lect_id=PS)
NAMES = {"maan1238": "Ma'anyan", "dusu1267": "Dusun Witu"}


def at_pseb(par, child, env):
    """The PSEB rows that make the same statement (same PMP phoneme and reflex, a position that covers env)."""
    ch = {"j": "y"}.get(child, child)
    pos = {"#_", "V_V", "_#"} & {e.strip() for e in env.split(",")}
    out = []
    for r in pseb:
        if r["parent_phoneme"] != par or r["child_phoneme"] != ch:
            continue
        e = r["environment"]
        covers = {"elsewhere": {"#_", "V_V", "_#"}, "#_, V_V": {"#_", "V_V"}, "V_V": {"V_V"}, "_#": {"_#"}}.get(e, set())
        if e == "elsewhere" and pos == {"_#"} and any(x["parent_phoneme"] == par and x["environment"] == "_#" and
                                                     x["child_phoneme"] != ch for x in pseb):
            continue        # the final position has another reflex at PSEB
        if not pos or pos <= covers:
            out.append(r)
    return out


stats = {}
noted = {}
for lid, name in NAMES.items():
    l = T.lect(lid)
    assert l["parent_id"] == "pbarito" and l["inherit"] == "stated-unchanged"
    rows = T.rows(C, child_lect_id=lid)
    dropped = restated = kept = 0
    for r in rows:
        par, ch, env = r["parent_phoneme"], r["child_phoneme"], r["environment"]
        if r["derivation"] == "stated-retention":
            kept += 1
            continue
        if par == "q" and ch == "∅" and env == "#_":
            T.set(r, parent_phoneme="ʔ")
            T.append_note(r, "Stated against PSEB *ʔ (PMP *q; Mahdi 1988) since 21 December 2026.")
            restated += 1
        elif par in ("a", "y") and ch == "ej":
            T.set(r, parent_phoneme="e" if par == "a" else "y", environment="_+y" if par == "a" else "e+_")
            T.append_note(r, "Stated against PSEB *-ey (PMP *-ay; Adelaar 2012: 136) since 21 December 2026.")
            restated += 1
        elif par in ("q", "b", "d", "j", "z", "s", "R") or (par == "l" and ch == "n") or (par == "ə" and ch == "e"):
            m = at_pseb("a" if par == "ə" else par, ch if ch else "∅", env) if par != "ə" else \
                [x for x in pseb if x["parent_phoneme"] == "ə" and x["child_phoneme"] == "e"]
            assert m, (lid, par, ch, env)
            for x in m:
                noted.setdefault(x["id"], (x, set()))[1].add(name)
            W.drop(r)
            dropped += 1
        else:
            kept += 1
    stats[lid] = (dropped, restated, kept)
    T.set(l, parent_id=PS, inherit="assumed-unchanged", inherit_source_id="", inherit_page="",
          inherit_note="Smith's (2017a) Tables 56-57 state this language's reflexes from PMP. Since it stands under "
                       "Proto-Southeast Barito, the reflexes PSEB already has are inherited from it and only the "
                       "further changes are rows; the other PSEB phonemes are taken as kept.")
    T.append_note(l, "Under Proto-Southeast Barito since 21 December 2026 (decision adelaar2012-pseb, reverted by the "
                     f"user: 'move Ma'anyan etc. under PSEB and restate the changes'): {dropped} of Smith's rows "
                     "repeated a PSEB change and were removed, "
                     f"{restated} are restated against PSEB *ʔ and *-ey.")
for x, names in noted.values():
    T.append_note(x, "Smith (2017a: 170-171, Tables 56-57) states the same from PMP for "
                     + " and ".join(sorted(names)) + ".")
assert stats["maan1238"] == stats["dusu1267"] == (23, 3, 11), stats
p = T.lect(PS)
old = "Ma'anyan and Dusun Witu stay under Proto-Barito with Smith's (2017a) rows"
assert old in p["notes"]
T.set(p, notes=p["notes"].replace(old, "Since 21 December 2026 Ma'anyan and Dusun Witu are under this node, with "
                                       "Smith's (2017a) rows restated (decision adelaar2012-pseb, reverted). Before "
                                       "that they stood under Proto-Barito with Smith's (2017a) rows"))
W.applied(DEC, "Ma'anyan and Dusun Witu are under pseb. Of Smith's 37 rows on each, 23 repeated a change PSEB already "
               f"has and were removed (the {len(noted)} PSEB rows concerned cite Smith in their notes), 3 are restated "
               "(*q- > Ø as the loss of PSEB *ʔ; *-ay > ey on PSEB *-ey) and 11 stand. Their inheritance is now "
               "assumed-unchanged from PSEB.")
W.finish(OUT, ARCH)
print(stats, len(noted))
