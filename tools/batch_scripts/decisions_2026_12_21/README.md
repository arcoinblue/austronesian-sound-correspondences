# Decisions of 21 December 2026: the reverted decisions that were ready to do

Each script edits a copy of the tables (row numbers kept) and was applied through **Actions → Apply a migration to
the sheet** on branch `decisions-2026-12-21` (`allow_append` on, `archive` empty), in this order:

    python3 tools/batch_scripts/decisions_2026_12_21/applyN_*.py cldf /tmp/out   # then copy /tmp/out/*.csv to cldf/

| Script | Decisions | Deleted rows (archive in `data/migrations/`) |
|---|---|---|
| `apply1_smith2017a.py` | `landdayak-tables`, `malayic-glottal`, `malayic-phonetic`, `malayic-r`, `kayanic-held`, `audit-unused-columns` | 29 (`decisions_2026_12_21_smith2017a_removed.csv`) |
| `apply2_tomoip.py` | `barlowross2025-tree` | 4 (`…_tomoip_removed.csv`) |
| `apply3_gcp.py` | `blust1991-gcp` | 0 |
| `apply4_ss.py` | `grimes1987-tree`, `adelaar1994a-tamanic` | 14 (`…_tamanic_removed.csv`) |
| `apply5_mills_toraja.py` | `grimes1987-tree`, Mills's Toraja as an alternative group | **not applied: run it after PR #87 is merged** |
| `apply6_mayer.py` | `mayer2025-pck-vowels` | 0 |
| `apply7_seb.py` | `adelaar2012-pseb` | 46 (`…_seb_removed.csv`) |
| `apply8_malagasy.py` | `adelaar2012-dialects` | 0 |
| `apply9_song.py` | `song2025-ch7` | 31 (`…_song_removed.csv`) |
| `apply10_th56.py` | `thurgood1999-table58` | 0 |

`dlib.py` has the helpers. Each script's docstring says what was read and how it was entered; the handoff of 21
December 2026 in the claude.ai Project lists what is still owed.
