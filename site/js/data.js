"use strict";
// How the data files are packed, and how to unpack them. No page code here: tests run this file in Node.
//
// A correspondence row is written once, in data/<child lect>/rows.json ({row id: row}); data/rows.json
// has every lect's rows in one file ({lect: {row id: row}}). Wherever else a file would repeat a row
// (a phoneme's ancestry and descent, a lect's changes), it has {"$r": "<child lect>|<row id>"} with
// whatever that place adds to the row (via, conflict, alt_via). Before 6 Dec 2026 every file carried
// its rows in full: a row was written ten times on average, and the data came to 180 MB.
//
// A phoneme of a lect's inventory is written without its blank fields (PHONEME_BLANKS).
const ROW_REF = "$r";

// Above this many lects, one request for data/rows.json is cheaper than one per lect.
const ROWS_ALL_ABOVE = 40;

// The fields every phoneme record of a lect file has, with the value that is left out of the file.
const PHONEME_BLANKS = {
  source_symbol: "", place: "", manner: "", voicing: "", rounding: "", source_id: "", page: "", reason: "",
  notes: "", status: "", via_source_id: "", via_page: "", via_note: "",
};
const PHONEME_LISTS = { absent_from: 1, allophones: 1, inferred_fields: 1 };

// The lects whose rows a packed file refers to.
function rowLects(o, out = new Set()) {
  if (Array.isArray(o)) for (const x of o) rowLects(x, out);
  else if (o && typeof o === "object") {
    if (typeof o[ROW_REF] === "string") out.add(o[ROW_REF].slice(0, o[ROW_REF].indexOf("|")));
    for (const k in o) if (k !== ROW_REF) rowLects(o[k], out);
  }
  return out;
}

// The file with every reference replaced by its row (a copy each time: pages may change what they get).
function unpackRows(o, rows) {
  if (Array.isArray(o)) return o.map(x => unpackRows(x, rows));
  if (!o || typeof o !== "object") return o;
  const out = {};
  const ref = o[ROW_REF];
  if (typeof ref === "string") {
    const i = ref.indexOf("|"), row = rows[ref.slice(0, i)]?.[ref.slice(i + 1)];
    if (!row) throw new Error(`row ${ref} is not in the data`);
    for (const k in row) out[k] = unpackRows(row[k], rows);
  }
  for (const k in o) if (k !== ROW_REF) out[k] = unpackRows(o[k], rows);
  return out;
}

function unpackPhoneme(p) {
  for (const k in PHONEME_BLANKS) if (!(k in p)) p[k] = PHONEME_BLANKS[k];
  for (const k in PHONEME_LISTS) if (!(k in p)) p[k] = [];
  return p;
}

// A lect file as the pages read it: every phoneme record of the inventory with its blank fields back.
// Reflexes outside the inventory and the phonemes of the other systems are written in full.
function unpackLect(d) {
  (d.phonemes || []).forEach(unpackPhoneme);
  return d;
}

if (typeof module !== "undefined") module.exports = { ROW_REF, ROWS_ALL_ABOVE, PHONEME_BLANKS, PHONEME_LISTS, rowLects, unpackRows, unpackPhoneme, unpackLect };
