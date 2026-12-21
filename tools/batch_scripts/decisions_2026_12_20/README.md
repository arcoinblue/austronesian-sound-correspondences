# Decisions of 19-20 December 2026: the part that needs no source

The user settled every open decision in the `decisions` tab on 19-20 December 2026 (55 on the first two
syncs, the last 33 by 20:15 KST on the 20th). `apply.py` carries out the ones that can be done from the
tables alone and edits a copy of them (row numbers kept):

    python3 tools/batch_scripts/decisions_2026_12_20/apply.py cldf /tmp/out   # then copy /tmp/out/*.csv to cldf/

They reach the sheet through **Actions → Apply a migration to the sheet** (`allow_append` on, `archive`
`data/migrations/decisions_2026_12_20_removed.csv`, `max_deletions` as the dry run prints; dry run first).

| Decision | What was done |
|---|---|
| `bender2016-ipa`, `roddy2007-symbols`, `vandenberg2014-symbols`, `mayer2025-woleaian`, `chung2020-chamorro`, `dougherty2024-vowels` (confirmed) | The 208 cells of `eight_sources_2026_11_25/sheet_edits.py`, held since 25 November: Marshallese, Satawalese and Sonsorolese rows respelled to the sourced inventories, orthography notes, Woleaian and Chamorro notes. Chamorro b and d keep their borrowed status (the user's comment). |
| `jensen1977-vowels` (confirmed, comment) | Yapese ä, ae = a, aː (were æ, æː). |
| `sakiyama1982-symbols` (confirmed, comment) | Nguluwan ä, ää = a, aː (were ɐ, ɐː). |
| `goodenoughsugita1980-symbols` (reverted, 'keep the retroflex affricate') | Chuukese w, pw, mw = β̞, pˠ, mˠ; ch stays ʈ͡ʂ. |
| `ellis2012-symbols` (confirmed, comment) | Carolinian ʈ͡ʂː: a note and a realisation row for the palatalization. |
| `jacksonmarck1991-dialects` (reverted) | Tanapag is a language; Glottocode kept. |
| `tryon2010-santo` (reverted) | Group Santo under Northern Vanuatu. |
| `mills1975-lects` (reverted) | Mills's Mass. is Massenrempulu, `maiw1250` (Glottolog's Maiwa); the lect `duri1242` is renamed. |
| `goodenough1995-l` (reverted) | PMc *L is in the main inventory, status dubious. |
| `jackson1986-nauruan` (reverted) | Jackson's 30 Nauruan rows are deleted; Table 4 is a note of Nauruan. |
| `shibata2020-dialects` (confirmed, 'as inheritance') | 75 retention rows deleted; the five Bunun dialects are stated-unchanged from Shibata (2020). Takibakha *a, *i, *u stay rows (it has e and o beside them). |
| `adelaar2013-classification` (reverted) | Six groups after Glottolog 5.4 under Proto-Malagasy. |

The decisions that need a source PDF, code, or a choice by the user are listed in the handoff of 20 December 2026.

## Second step: `apply2.py` (cells only)

`audit-dialects-under-proto`, option 1, in the scope the user chose on 20 December 2026 (classification-tree nodes
only): Proto-Manggarai, Proto-Maderi-Praiwatana, the six Meto nodes, Proto-West Tetun and Proto-Manusela of Grimes &
Edwards (2026) are earlier stages Pre-X (name, type, old name in `alt_names`, `clade` cleared). Glottocodes unchanged;
the issues are in the decision's notes.

## Third step: `apply3.py` (appends rows; no deletion)

From the PDFs in `Downloads/austdic`, read on 20 December 2026:

- `jackson1986-composition` (confirmed, 'add Mapian as a lect'): Mapian (`mapi1250`) under Proto-Chuukic with the 24
  rows of the MAP row of Jackson (1986: 202-203, Table 1), read from the page images.
- `audit-s1-not-entered` (reverted), first half: ten rows of Marck (2000) carry Walworth's (2014) objection and page
  in their notes. Their status stays `sporadic`: `disputed` would stop the stated-unchanged retention of
  Proto-Marquesic *a and Proto-Tahitic *u. Li's (1985) Table 2 is still owed.

## Fourth step: `apply4_adm.py` (Ross 1988, Table 36: the Admiralties)

`ross1988-adm` (reverted: 'PEAd and PWAd as nodes') and `ross1988-adm-lects` (confirmed: 'accept St. Matthias group;
state the Admiralty lects under either EAdm or WAdm within Adm'). Nothing is read again: the table is in
`ross1988_2026_11_26b/ross1988_t36.py`.

- New lects: `pwad` Proto-Western Admiralty (west2532), `pead` Proto-Eastern Admiralty (east2459), both under `padm`
  with the rows of Ross's PWAd and PEAd lines (31 and 32 rows), and the group `st-matthias` (stma1240) for Mussau and
  Tenis.
- The 31 Admiralties varieties move under `pwad` or `pead`, and each cell is restated against the phoneme that the
  PWAd or PEAd line has for that column and position (`WEST`, `EAST` in the script). Two columns that merge in the
  intermediate stage give one row with both cells in `as_printed`.
- A zero reflex of a phoneme that PWAd or PEAd has already lost is no longer a row (120 cells). A reflex where the
  intermediate line has zero (medial *k > ʔ in six languages) or no value (POC *d; lenis *s in the east) stays
  against Proto-Admiralty, named in `parent_lect_id` (28 rows).
- 325 rows are deleted (archived in `data/migrations/decisions_2026_12_20_adm_removed.csv`), 303 appended, 104 changed
  in place. Apply with `max_deletions` 325, `archive` empty, `allow_append` on.

## Fifth step: `apply5.py` (cells, one notation row)

`ross1988-mm-lects` (reverted): Notsi, Tabar, Lihir, Sursurunga, Tangga, Konomala, Minigir, Tolai, Label, Bilur, Kandas,
Ramoaaina and Siar are listed under Proto-New Ireland (`tree_parent` pni; `parent_id` stays poc). PWAd *z gets a
notation row that charts it as a voiced alveolar fricative.

## Seventh step: `apply7_nws.py` (Ross 1988, Table 32: North-West Solomonic)

`ross1988-nws` (reverted), with the user's comment on `ross1988-ppt` ('add all intermediate nodes unless
contradictory'). The table is in `ross1988_2026_11_26b/ross1988_t32.py`; p. 221 was looked at again for the PYS line.

- New lects: `pnwsol` Proto-North-West Solomonic (nort3225; `pns` and `pnws` are taken) under POc, listed under the
  Meso-Melanesian linkage, and under it `pnn` Proto-Nehan-North Bougainville (neha1246), `pch` Proto-Choiseul
  (choi1242), `pnge` Proto-New Georgia (newg1239), `pys` Proto-Ysabel (sant1458), each with the rows of Ross's line.
- The 31 varieties are restated against the line printed above them; the Piva/Banoni and Mono-Alu/Torau languages
  against PNS itself. One reflex stays composed from POC (Halia *mw > m: no PNS or PNN value).
- PYS fortis '*s-; *-h-': the Ysabel languages have s in the fortis column and -h- in the lenis one, so their fortis
  cells are stated against PYS *s and their lenis cells against *h. PYS *j from POC *y is kept apart from *j from
  POC *j in the environment ('from POC *y'): Kia has zero for the first and z for the second.
- 421 rows are deleted (archived in `data/migrations/decisions_2026_12_20_nws_removed.csv`), 305 appended, 431 changed
  in place. Apply with `max_deletions` 421, `archive` empty, `allow_append` on.

## Eighth step: `apply8_pcp.py` (Ross 1988, Table 30: Central Papuan)

`ross1988-ppt` (reverted: 'accept Central Papuan node under Papuan Tip'). The table is in
`ross1988_2026_11_26/ross1988_pt_data.py`.

- New lect `pcpap` Proto-Central Papuan (cent2070; `pcp` is Proto-Central Pacific) under `ppt`, with the 22 rows
  PPT > PCP of the table's heading.
- The sixteen Central Papuan varieties (and the language nodes Sinaugoro and Keapara) move under it and are restated
  against PCP. PPT *l before *i, *u is the vowel *i in PCP: those 14 cells stay against PPT (`parent_lect_id` ppt).
- Tables 28 and 29 print no line between PPT and the languages, so the other Papuan Tip rows are unchanged.
- 114 rows are deleted (archived in `data/migrations/decisions_2026_12_20_pcp_removed.csv`), 87 appended, 346 changed
  in place. Apply with `max_deletions` 114, `archive` empty, `allow_append` on.

## Ninth step: `ross_nodes.py` and `apply9_sch.py` (Ross 1988, Table 21: the Schouten chain)

`ross1988-composition` (reverted: 'add intermediate nodes as well'), first of the North New Guinea tables. `ross_nodes.py`
is the method of the earlier steps as a library (class `Restate`), for Tables 22-27.

- New lect `psch` Proto-Schouten (scho1242) under POc, listed under the North New Guinea linkage, with the 34 rows of
  Ross's PSCH line. PSCH *pw, which has no POC source, is a manual-add phoneme, and its column, left out so far, is
  entered; PSCH *z (lenis *s) is charted as a fricative by an override row.
- The thirteen languages are restated against PSCH (489 reflexes). Lenis *p is PSCH *v, but *w before *o and zero
  before *u (and *i medially): a cell's condition decides which (`vowel` in the column spec).
- 176 rows are deleted (archived in `data/migrations/decisions_2026_12_20_sch_removed.csv`), 176 appended, 321 changed
  in place. Apply with `max_deletions` 176, `archive` empty, `allow_append` on.

## Tenth step: `apply10_ngero.py` (Ross 1988, Table 26: the Ngero family)

- New lects `pngv` Proto-Ngero-Vitiaz (nger1241; Ross's PNg/Vitiaz) under POc, listed under
  the North New Guinea linkage, and `png` Proto-Ngero (nger1240) under it. PNg/Vitiaz has the POC consonants with
  their grades; PNg has the rows of Ross's PNg line.
- The eight Ngero varieties are restated against PNg. For *pw, *bw and *mw Ross prints no PNg value (for *bw he
  prints PNg *mw, taken as a slip): those 19 reflexes are stated against PNg/Vitiaz (`parent_lect_id` pngv); the *pw
  column is entered for the first time.
- 172 rows are deleted (archived in `data/migrations/decisions_2026_12_20_ngero_removed.csv`), 162 appended, 151
  changed in place. Apply with `max_deletions` 172, `archive` empty, `allow_append` on.

## Eleventh step: `apply11_vitiaz.py` (Ross 1988, Table 27: the Vitiaz linkage)

- New lects under `pngv`: `pvz` Proto-Vitiaz (viti1243; Ross's PVZ line, which has one *r for POC *r and *R where
  Table 26's PNg/Vitiaz keeps them apart), and under it `pswnb` Proto-South-West New Britain (PSB, sout2874), `pap`
  Proto-Arawe-Pasismanua (PAP, araw1269; rows against PVZ as tabulated, listed under `pswnb`), `pmgn` Proto-Mengen
  (PMGN, meng1266) and `pbel` Proto-Bel (PBEL, bell1262). `pngv`'s note and alternative names are corrected.
- The 37 varieties are restated against their line; the eleven 'residual Vitiaz' languages hang from `pvz`. Six
  reflexes with no value on the group's line are stated against PVZ (`parent_lect_id` pvz). The copies of the *k cells
  that stood for *q in the PSB, PAP, PMGN and PBEL languages are replaced by the merger rows of those lines.
- Mangap's 78 rows from Bugenhagen (1994) name POC in `parent_lect_id` (decision bugenhagen1994-mangap is next).
- 539 rows are deleted (archived in `data/migrations/decisions_2026_12_20_vitiaz_removed.csv`), 349 appended, 709
  changed in place. Apply with `max_deletions` 539, `archive` empty, `allow_append` on.

## Twelfth step: `apply12_hg.py` (Ross 1988, Tables 22 and 23: Huon Gulf, first part)

- New lects `phg` Proto-Huon Gulf (huon1245) under POc, listed under the North New Guinea linkage; `pnhg`
  Proto-North Huon Gulf (nort2858) and `pmk` Proto-Markham (mark1257) under it. The PHG line is Table 22's, with *ñ,
  final *-r and final *-k from *-q added from Table 23; PHG *c (no POC source) is a manual-add phoneme.
- Numbami is restated against PHG, Yabem, Bukawa and Kela against PNHG, the fifteen languages of Table 23 against PMK.
  A PNHG value that holds word-finally only (*-ʔ, *-ŋ) is the parent of a reflex only when the cell prints a final
  reflex (`adapt`). Five PMK columns with no POC source are entered for the first time, read from the page image.
- Labu's 13 rows of Holzknecht (1994) name POC in `parent_lect_id` (decision holzknecht1994-labu is still owed).
- 559 rows are deleted (archived in `data/migrations/decisions_2026_12_20_hg_removed.csv`), 501 appended, 273 changed
  in place. Apply with `max_deletions` 559, `archive` empty, `allow_append` on.

## Thirteenth step: `apply13_shg.py` (Ross 1988, Table 24: Kaiwa and Hote)

- New lects `pshg` Proto-South Huon Gulf (sout2878) under `phg` and `phbu` Proto-Hote-Buang (no Glottocode: Glottolog
  has no clade of this membership) under it. Kaiwa is restated against PSHG; Hote, Misim and Yamap against PHBU.
- **Not done: Proto Buang.** The twelve Buang varieties are listed under `phbu` (`tree_parent`); their rows (Tables 24
  and 25) stay composed from POC. The Proto Buang line of p. 142 is shifted against the PHBU line and eight of its
  columns were never entered; it needs its own careful reading.
- 71 rows are deleted (archived in `data/migrations/decisions_2026_12_20_shg_removed.csv`), 99 appended, 22 changed in
  place. Apply with `max_deletions` 71, `archive` empty, `allow_append` on.

## Fourteenth step: `apply14_buang.py` (Ross 1988, Table 24 pp. 140-143 and Table 25: Proto Buang)

- New lect `pbuang` Proto-Buang (buan1245) under `phbu`, 36 rows; the twelve Buang varieties are restated against it.
- Thirteen columns are entered for the first time, read from 150-260 dpi crops: Proto Buang *k-, *-k-, *-k, *ɣ, *g,
  *gw, *s, *j (pp. 141-142) and the five columns of p. 143, where Table 24 ends (the 24 November transcription
  stopped at p. 142). Kaiwa, Hote, PSHG and PHBU get their *ŋ and *ñ rows from p. 143.
- The readings of the merger lines are in the script's docstring and in the row notes. ŋ̄ is entered as ɴ (ḡ was ɢ).
- `ross1988-composition` is marked applied.
- 490 rows are deleted (archived in `data/migrations/decisions_2026_12_20_buang_removed.csv`), 649 appended. Apply
  with `max_deletions` 490, `archive` empty, `allow_append` on.

## Fifteenth step: `apply15_labu_mangap.py` (decisions holzknecht1994-labu and bugenhagen1994-mangap)

- Holzknecht (1994): groups `upper-markham` (uppe1423) and `watut` (watu1246) and the node `plmk` Proto-Lower Markham
  (lowe1411; 5 rows from §5.1, `inherit` assumed-unchanged) under `pmk`. The Markham lects keep `parent_id` pmk and
  take their subgroup as `tree_parent`. Labu's 13 rows composed from POC become 11 rows against Proto-Markham and one
  loan row against Bukawa (`parent_lect_id` buga1250). `pmk` gets Holzknecht's five vowels (manual-add).
- Bugenhagen (1994): 50 of Mangap's rows are stated against Proto-Vitiaz, 3 rows of POC *R and *ñ are merged into
  those of PVZ *r and *n, and 25 stay against POC (*d and *dr, *c, the vowels).
- 16 rows are deleted (13 archived in `data/migrations/decisions_2026_12_20_labu_removed.csv`), 16 appended. Apply
  with `max_deletions` 16, `archive` empty, `allow_append` on.
