# Working on ASC: rules for every session

Read this before touching the sheet, the code or the site. It lists the user's standing rules and the mistakes earlier sessions made more than once. `README.md` documents the tables; `STATUS.md` has the counts and open decisions; the handoffs in the claude.ai Project say what each session did.

## 1. Before saying something is done

- **Done means live.** A fix counts when it shows on https://arcoinblue.github.io/austronesian-sound-correspondences/, not when a PR is merged or a cell is written. After a merge or a sheet edit, check the Actions runs: a queued *Build and deploy site* run has been cancelled three times, and each time the site stayed one commit behind while the handoff said the work was live. If the last deploy of `main`'s head did not succeed, run the workflow again (`gh api -X POST repos/arcoinblue/austronesian-sound-correspondences/actions/workflows/pages.yml/dispatches -f ref=main`).
- **The data files are packed.** A page that reads a new field of a lect or phoneme file gets it through `lectData`/`phonemeData` (`site/js/common.js`), which unpack it; a file read with `json()` directly has row references (`$r`) in it, not rows. After changing `asc/export.py` or `site/js/data.js`, run `tests.test_audit_2026_12_06`: it unpacks every file and compares.
- **Look at the page.** Open the changed pages in a browser (the built-in browser, or headless Chrome on a local `python3 build.py --out build`), at about 800 px and at full width, and read the console. Most layout and display bugs so far were invisible to `build.py --check` and the unit tests.
- **Check what a note promises.** If a note says "has its own page, linked from the table", open the page and find the link. The PAn *s note said this about Blust's *c for two days while no link existed.
- **Re-test the old bug after a neighbouring change.** "Tetun does not appear" was fixed twice and came back in a new form when sourced inventories were added. After touching inventories, `inherit` or the Lects filters, search the Lects page for a lect of each kind: no rows, inventory only, changes only, node only.
- Stamp handoffs with the real time (ask the clock tool), and say which checks ran and which did not.

## 2. Where the data lives

- The Google Sheet is the only source of truth. An edit to `cldf/*.csv` is overwritten by the next sync (scheduled three times an hour, but GitHub often delays or skips scheduled runs: after a sheet edit, run *Sync from Google Sheets* by hand and check that it ran). Small edits go into the sheet; bulk rows go through `data/incoming/<batch>/` in a PR.
- A new column or tab: merge the code that accepts it first, then change the sheet. In the other order the hourly sync fails until the PR is merged.
- Read the `decisions` tab before starting. The user confirms or reverts decisions there; a reverted decision is an instruction, an open one is not permission to act.
- Never retype IPA by hand into a tool call for more than a few cells. Generate the rows in Python, NFC-normalised.
- The Google Sheets connector writes values as if typed: a page range such as `1-4` or `2, 4` becomes a date, and a leading `'` is swallowed. Prefix such cells with `'` (`'1-4`, `''quoted text'`), then diff the next sync against what you meant to write (25 Nov 2026: 30 page cells became dates).
- Before writing a cell, find its row by key with `python3 tools/sheet_row.py <tab> column=value …` (it reads `cldf/`; sheet row = CSV line number, header = row 1) and read column A of that row in the sheet first. On 24 Nov 2026 an edit meant for PMc (row 19) went into Kosraean (row 20).

## 3. Access (do not report these as blockers before trying)

- GitHub: call `add_repo` with `access: "push"`. If it is refused, try once more; it has worked on the second call every time. Use `env -u GH_TOKEN gh api …` (REST only; GraphQL is blocked).
- Merging a PR may be refused to the session (25 Nov 2026). Then leave the PR open, say so, and do no sheet edit that depends on its rows.
- Source PDFs: `~/Downloads/austdic` and `~/Downloads` on the user's Mac (ask for folder access). `pdftotext` works there, but it drops or garbles IPA and subscripts in tables: read symbol tables from a page image. Put scratch files in the session's scratch folder, not in Downloads (the session cannot delete them afterwards).
- The sheet: Google Sheets connector, spreadsheet id in `README.md`.

## 4. The user's standing rules

**Symbols**
- Never capitalise a (proto)phoneme symbol, in data, headings or CSS (`text-transform`). *s and *S are different phonemes; searches on symbols are case-sensitive.
- /g/ is always ɡ (U+0261).

**Names and tree**
- Proto-languages are written Proto-X with a hyphen, whatever the source prints. Pre-X is an earlier stage of X (type `earlier-stage`), not a proto-language.
- Groups in the Lects tree are named after the clade (Malayo-Polynesian), not the proto-language.
- Every dialect sits under its language node. A language with a representative dialect and no proto-language is a node that redirects to that dialect (Tsou to Duhtu). Identifiable sub-dialects get their own lects; if Glottolog has no code for them they share the dialect's code.
- The tree is the classification; `parent_id` is the predecessor of a lect's rows. A lect whose rows are stated against a higher stage than its subgroup's proto-language keeps that stage as `parent_id` and takes the subgroup as `tree_parent` (Nese: `poc`, listed under Central Vanuatu under North and Central Vanuatu). A single row with another predecessor (a loan stratum against its donor) names it in `correspondences.parent_lect_id`. (26 Nov 2026.)
- A language split into dialects with an earlier stage above them hangs the dialects straight under the stage, which then carries the language's Glottocode (Pre-Gayo, Pre-Enggano, Pre-Basap); no language node in between. (26 Nov 2026.)
- Linkages are groups with no proto-language. A subgroup that every competing classification contains goes into the main tree; the rest stay as "Proposed parents/daughters".
- In the Lects tree, italics and "proposed grouping (source)" mark an alternative node only (one whose members are there through `alt_parents`: Atayalic, Coastal Formosan); it comes after the attested lects and established subgroups beside it, its members are in ordinary type, and the *Alternative nodes* switch hides it. Linkages are not italic. Sisters are listed by geography (Taiwan to Polynesia, north to south, west to east: `asc/geo.py`), not by name. (24 Nov 2026.) Under Malayo-Polynesian, after Celebic and South Sulawesi come Bima-Lembata, Central Timor and Timor-Babar (west to east), then Maluku from Sula-Buru to Aru, then SHWNG and Oceanic; under Oceanic, Yapese, Admiralty and Mussau come first. (26 Nov 2026.)
- Glottocodes: a proto-language takes the code of the Glottolog clade with the same membership (never its name); leave it blank and record a decision when the membership differs. Oceanic codes come from Ross et al. (2023), `reference/oceanic_metadata.csv`.

**Reconstructions**
- A protophoneme gets separate pages by source only when the stated descent differs. Differences of spelling or phonetic value are notation rows and notes.
- A system-only phoneme with its own descent (Blust's *c) still needs `notation_map.phoneme` set to the default-system phoneme that covers it; otherwise nothing links to its page.
- Competing reconstructions B1, B2 of one stage: both listed under A; their daughters only on the B pages (`competes_with`).
- Lobel (2013), Smith (2017 and later): enter correspondence tables and established microgroups; hold back the intermediate nodes above them.

**Inventories and inheritance**
- Place every phoneme in the chart when place and manner can be inferred; list the rest as unclassified consonants or vowels under the chart, never in it.
- Phonemes untouched by any stated change are inherited. An unexplained i e ə a u system keeps the PAN/PMP vowels; an unexplained i e a o u system keeps the POc vowels.
- An attested lect (language, dialect) is written in IPA. A phoneme that is only implied into one (`assumed-unchanged`, no sourced inventory) is respelled with the IPA symbol for its value (*y > j, *ñ > ɲ, schwa *e > ə), and *q, *R, *z and *N are never implied into one: they appear there only when a source's row or inventory states them. Where the lect's own rows already have that IPA symbol for the same sound, the implied phoneme joins it. The lect's page lists what was not carried down. (23 Nov 2026; `IMPLIED_IPA` and `NOT_IMPLIED_IN_ATTESTED` in `asc/schema.py`.)
- Every lect needs a way to be shown: rows, or `inherit` with `inherit_source_id` and `inherit_page`, or a sourced inventory. A lect with none of these is hidden by "Hide lects with no data".
- If a source describes allophones, they go in the `allophones` tab for that phoneme. `build.py --check` warns when a note describes realisations and no row exists.

**Citations**
- Unified Style Sheet for Linguistics. Three or more authors: first author et al.; two: "&".
- Cite the original work in `source_id`; record where it was read in `via_source_id`/`via_page` and what the secondary source changed in `via_note`. Prefer reading the original when the PDF is at hand.

**Wording**
- "Proposed parents", "Proposed daughters" (not "in other classifications").
- Answer the user in English; memory notes are kept in Korean.

## 5. Checks to run before a PR

```
python3 build.py --check          # 0 errors; compare the warning count with STATUS.md
python3 -m unittest discover tests   # about three minutes; let it finish
python3 tools/batches.py check    # when a batch is in data/incoming
python3 tools/check_glottolog.py  # after lect changes
```

Add a test for every bug fixed in the build, and a line in `README.md` for every new column, mark or page element.
