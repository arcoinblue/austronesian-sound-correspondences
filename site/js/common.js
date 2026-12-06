"use strict";
// Shared by every page: data loading, links, citations, and how a correspondence row is shown.
// The site's scripts are plain (no modules); index.html loads them in order, main.js last.

const app = document.getElementById("app");

const cache = {};

let INDEX, SOURCES, LECTS;

// A velarised series (Kosraean pˠ tˠ) and a labialised one (pʷ bʷ mʷ, kʷ) each have a column of their
// own, right after the plain place.
const PLACES = ["bilabial", "labiodental", "labial-velar", "dental", "alveolar", "postalveolar",
  "alveolo-palatal", "retroflex", "palatal", "velar", "uvular", "pharyngeal", "glottal"]
  .flatMap(p => [p, "velarized-" + p, "labialized-" + p]);

const MANNERS = ["plosive", "prenasalized-plosive", "implosive", "affricate", "prenasalized-affricate",
  "nasal", "trill", "prenasalized-trill", "tap", "fricative", "prenasalized-fricative", "lateral-fricative", "approximant",
  "lateral-approximant"];

const BACKNESS = ["front", "central", "back"];

const HEIGHTS = ["close", "near-close", "close-mid", "mid", "open-mid", "near-open", "open"];

const esc = s => String(s ?? "").replace(/[&<>"']/g, c =>
  ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

const label = s => esc(String(s || "").replace(/-/g, " "));

// A lect type as written in prose: "proto-language" keeps its hyphen, "earlier-stage" is "earlier stage".
const typeLabel = t => t === "proto-language" ? "proto-language" : label(t);

// A correspondence found only in loanwords is stored as loan-stratum and shown as "borrowed".
const statusLabel = s => s === "loan-stratum" ? "borrowed" : String(s || "").replace(/-/g, " ");

// A mark beside a row or a name says only what is out of the ordinary: a regular reflex and a
// sourced inventory are the expected case and get none. The words are the reader's, not the
// sheet's; the data's own value stays in the class.
const QUIET = new Set(["regular", "sourced"]);
const BADGE_WORDS = { "outside-inventory": "not in the inventory", "reverse-generated": "inferred",
  generated: "inferred", edited: "corrected by hand", "manual-add": "added by hand",
  "placed-by-hand": "placed by hand", suppressed: "removed by hand", "changes-only": "changes only" };
const badge = s => s && !QUIET.has(s) ? `<span class="mark m-${esc(s)}">${esc(BADGE_WORDS[s] || statusLabel(s))}</span>` : "";

// Notes are written for the people who keep the sheet. What only they need (the name of the
// decision a row rests on, the column a printed form is kept in) is left out of the page.
const DECISION = /[;,]?\s*\bdecisions? [a-z0-9]+(?:-[a-z0-9]+)+(?:, [a-z0-9]+(?:-[a-z0-9]+)+)*(?:, reverted[^;)]*)?(?:, \d+ \w+ \d{4})?/g;
function tidy(text) {
  return String(text ?? "").replace(DECISION, "").replace(/;? ?the rime as printed is in as_printed\./g, ".")
    .replace(/\(\s*[;,]?\s*\)/g, "").replace(/\(\s*[;,]\s*/g, "(").replace(/\s+([.,;)])/g, "$1").replace(/\s{2,}/g, " ").trim();
}

// A long note is cut at a word boundary and opened with a "more" button.
function fold(text, limit = 180) {
  const t = tidy(text);
  if (t.length <= limit + 40) return esc(t);
  let cut = t.lastIndexOf(" ", limit);
  if (cut < limit * 0.6) cut = limit;
  return `<span class="fold"><span class="short">${esc(t.slice(0, cut))}… </span><span class="full" hidden>${esc(t)} </span><button type="button" class="foldbtn" aria-expanded="false">more</button></span>`;
}

document.addEventListener("click", e => {
  const b = e.target.closest(".foldbtn");
  if (!b) return;
  const box = b.parentElement, openNow = b.getAttribute("aria-expanded") === "true";
  box.querySelector(".short").hidden = !openNow;
  box.querySelector(".full").hidden = openNow;
  b.setAttribute("aria-expanded", String(!openNow));
  b.textContent = openNow ? "more" : "less";
});

// The build stamp (written into index.html by build.py) makes a browser fetch
// the data again after each deploy instead of using its cached copy.
const BUILD = document.querySelector('meta[name="asc-build"]')?.content || "";
async function json(path) {
  // A request that fails is not kept: the next visit asks again. A file the site does not
  // have (404) is "not found"; anything else (the network, a server error) is "not loaded".
  if (!cache[path]) cache[path] = fetch(BUILD ? `${path}?v=${BUILD}` : path).then(r => {
    if (!r.ok) throw Object.assign(new Error(`${path}: ${r.status}`), { missing: r.status === 404 });
    return r.json();
  }, e => { throw new Error(`${path} could not be loaded (${e.message})`); })
    .catch(e => { delete cache[path]; throw e; });
  return cache[path];
}

// For matching what a reader types: case and diacritics do not count (aiwoo finds Äiwoo).
const foldText = s => String(s ?? "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();

// A lect's own file: its record and inventory. A phoneme's history (notation,
// ancestry, descent) is in a file of its own, named on the phoneme as "file".
// Each call of route() (main.js) has a number. A page that was still waiting for its data when
// the reader moved on must not draw over the page opened after it: the data a page asks for
// through pageJson() arrives only while that page is still the one wanted; otherwise the page
// stops there (STALE), and route() says nothing about it.
let routeNo = 0;
const STALE = new Error("the reader has moved to another page");
function pageJson(path) {
  const no = routeNo;
  return json(path).then(d => { if (no !== routeNo) throw STALE; return d; },
    e => { if (no !== routeNo) throw STALE; throw e; });
}

// A lect's or a phoneme's file as the pages read it. The files are packed (data.js): a row is a
// reference to the rows file of its lect, fetched here (one file per lect, or the file of all rows
// when the page draws on many lects), and a phoneme record has no blank fields.
const unpacked = {};
function unpackedJson(path, lect) {
  if (!unpacked[path]) unpacked[path] = json(path).then(async d => {
    const need = [...rowLects(d)], rows = {};
    if (need.length > ROWS_ALL_ABOVE) Object.assign(rows, await json("data/rows.json"));
    else await Promise.all(need.map(async l => { rows[l] = await json(`data/${encodeURIComponent(l)}/rows.json`); }));
    d = unpackRows(d, rows);
    return lect ? unpackLect(d) : d;
  }).catch(e => { delete unpacked[path]; throw e; });
  return unpacked[path];
}
function pageData(path, lect) {
  const no = routeNo;
  return unpackedJson(path, lect).then(d => { if (no !== routeNo) throw STALE; return d; },
    e => { if (no !== routeNo) throw STALE; throw e; });
}

const lectData = id => pageData(`data/${encodeURIComponent(id)}.json`, true);

const phonemeData = p => pageData(`data/${p.file}`);

// A phoneme id is "lect:symbol", or "lect:symbol@System" for a phoneme of a
// reconstruction system other than the lect's default one.
function splitPid(pid) { const i = pid.indexOf(":"); return [pid.slice(0, i), pid.slice(i + 1)]; }

function parsePid(pid) {
  const [lect, rest] = splitPid(pid);
  const at = rest.lastIndexOf("@");
  return at > 0 ? { lect, s: rest.slice(0, at), system: rest.slice(at + 1) } : { lect, s: rest, system: null };
}

// Reconstructed lects (a proto-language, or an earlier stage of one language) have starred symbols.
const RECONSTRUCTED = ["proto-language", "earlier-stage"];

function isProto(lectId) { return RECONSTRUCTED.includes(LECTS[lectId]?.type); }

function sym(pid) {
  const { lect, s } = parsePid(pid);
  if (s === "∅") return "∅";   // nothing: the source of an inserted sound, or a deletion
  return isProto(lect) ? `*${s}` : s;
}

function urlId(lectId, s) {
  return encodeURIComponent(isProto(lectId) ? "_" + s : s);
}

function phLink(pid, text) {
  const { lect, s, system } = parsePid(pid);
  if (s === "∅") return `<span class="ipa" title="zero reflex (deletion)">∅</span>`;
  const tail = system ? "@" + encodeURIComponent(system) : "";
  return `<a class="ipa" href="#/lects/${esc(lect)}/${urlId(lect, s)}${tail}/">${esc(text ?? sym(pid))}</a>`
    + (system ? `<span class="sys">${esc(system)}</span>` : "");
}

// Where a lect's page is: its own, its representative dialect's (Tsou opens Duhtu), or none
// for a tree node with no page (a group such as a linkage; Babuza, whose dialects have the rows).
function lectHref(id) {
  const l = LECTS[id];
  if (l?.node_only && l.representative) return `#/lects/${encodeURIComponent(l.representative)}/`;
  return `#/lects/${esc(id)}/`;
}

function lectLink(id) {
  const href = lectHref(id), name = esc(LECTS[id]?.name || id);
  return href ? `<a href="${href}">${name}</a>` : `<span class="node" title="a node of the tree, with no page of its own">${name}</span>`;
}

// A long list (Proto-Oceanic has some 180 daughters) shows its first items; the rest open in place.
function foldList(items, keep = 12) {
  if (items.length <= keep + 3) return items.join(", ");
  return `${items.slice(0, keep).join(", ")}<details class="morelects"><summary>and ${items.length - keep} more</summary>${items.slice(keep).join(", ")}</details>`;
}

// The node the lect list draws a lect under: its tree parent (a group, a language for a
// dialect, a dialect for a sub-dialect), else its nearest reconstructed ancestor.
const treeParent = l => l.tree_parent || l.parent_id;

function srcLink(id, page) {
  if (!id) return "";
  const s = SOURCES[id];
  const name = s ? esc(s.label || `${s.author.split(",")[0]} ${s.year}`) : esc(id);
  return `<a href="#/sources/${esc(id)}/">${name}</a>${page ? `: ${esc(page)}` : ""}`;
}

// A citation, direct ("Li 1981: 240") or indirect ("Li 1981, via Shibata 2025: 55").
// What the secondary source changed is on hover and marked with a dagger.
function cite(r) {
  const orig = srcLink(r.source_id, r.page) + (r.locator ? `, ${esc(r.locator)}` : "");
  if (!r.via_source_id) return orig;
  return `${orig}<span class="via">, via ${srcLink(r.via_source_id, r.via_page)}${r.via_note
    ? `<span class="vianote"> † ${fold(r.via_note, 90)}</span>` : ""}</span>`;
}

// A correspondence row's notes, with the source's own statement first when it was kept.
// A row restated against the lect's immediate parent says so in a sentence that is the same on
// every such row; the "restated" mark carries it, so the sentence is not printed again.
const RESTATED = [/Stated in the source against [^;]*; restated here against [^.]*\.\s*/g,
  /Stated against [^;]*; restated against the immediate parent through the rows of .*?\(\d{4}[a-z]?\)\.\s*/g];
function rowNote(r, limit = 200) {
  let notes = r.notes || "";
  if (r.derivation === "composed") for (const re of RESTATED) notes = notes.replace(re, "");
  const printed = r.as_printed ? `<span class="printed" title="the source's statement as printed">As printed: ${esc(r.as_printed)}.</span>` : "";
  return printed + (printed && notes.trim() ? " " : "") + (notes.trim() ? fold(notes, limit) : "");
}

// Keep a page's own state (a filter, a view, a tab) in the address, so the page can be linked
// and reloaded as it stands. The address is replaced, not added to history, and the page is
// not drawn again. An empty value drops the key.
function setQuery(pairs) {
  const [path, query] = location.hash.replace(/^#/, "").split("?");
  const p = new URLSearchParams(query || "");
  for (const [k, v] of Object.entries(pairs)) v ? p.set(k, v) : p.delete(k);
  const s = p.toString(), h = (path || "/lects/") + (s ? "?" + s : "");
  if ("#" + h === location.hash) return;
  history.replaceState(null, "", "#" + h);
  if (typeof shownHash !== "undefined" && shownHash !== null) shownHash = h;
}

function tabsHtml(names, on) {
  return `<div class="tabs" role="tablist">${names.map(n =>
    `<button role="tab" data-tab="${esc(n.key)}" aria-selected="${n.key === on}" class="${n.key === on ? "on" : ""}">${esc(n.label)}</button>`).join("")}</div>`;
}

function ancestorsOf(id) {
  const out = []; let cur = LECTS[id]?.parent_id;
  while (cur && LECTS[cur] && !out.includes(cur)) { out.unshift(cur); cur = LECTS[cur].parent_id; }
  return out;
}

// How many of the parent's phonemes have an outcome here: stated by the source, or
// implied (a changes-only source does not mention what stays the same).
function coverage(c, status) {
  if (!c) return `<span class="muted">root</span>`;
  // An inventory from a source, with nothing yet stated about where its phonemes come from.
  if (!c.stated && !c.implied && status === "sourced") return `<span class="muted" title="the source gives an inventory; no correspondences entered yet">inventory only</span>`;
  if (!c.stated && !c.implied) return `<span class="muted" title="no correspondences entered">no data</span>`;
  return `<span title="${c.stated} of the parent's ${c.parent_size} phonemes ${c.stated === 1 ? "has" : "have"} an outcome stated by the source${c.implied ? `; ${c.implied} more ${c.implied === 1 ? "is" : "are"} taken as unchanged, because the source lists only the changes` : ""}">${c.stated} of ${c.parent_size}${c.implied ? ` <span class="muted">· ${c.implied} implied</span>` : ""}</span>`;
}

function coverageText(d) {
  const c = d.coverage;
  if (!c) return "root proto-language";
  const P = LECTS[d.parent_id]?.name || d.parent_id;
  if (!c.stated && !c.implied && d.inventory_status === "sourced") return `no correspondences entered yet: the inventory below is from its source, but nothing is stated about how it derives from ${esc(P)}`;
  if (!c.stated && !c.implied) return `no correspondences entered (the sources used give no data for ${esc(d.name)})`;
  return `${c.stated} of the ${c.parent_size} phonemes of ${esc(P)} ${c.stated === 1 ? "has" : "have"} an outcome stated by the source`
    + (c.implied ? `; the other ${c.implied} ${c.implied === 1 ? "is" : "are"} taken as retained, because the source lists only the changes` : "");
}

// What the build filled in because the source did not state it.
function inferredNote(p) {
  const f = (p.inferred_fields || []).filter(k => k === "place" || k === "manner");
  const open = ["place", "manner"].filter(k => p[k] === "unknown");
  return [f.length && `${f.join(" and ")} inferred from the symbol, not stated by the source`,
    open.length && `${open.join(" and ")} left open by the source`].filter(Boolean).join(" · ");
}

// "*m + *b": the members of a fused cluster.
function fusionLabel(f) {
  return f.members.map(m => `<span class="ipa">${esc(sym(m))}</span>`).join(" + ");
}

// How a phoneme is realised, as its sources describe it: one line per allophone.
function allophonesHtml(p) {
  const rows = p.allophones || [];
  if (!rows.length) return "";
  const notes = rows.some(a => a.notes);
  return `<h3>Allophones</h3>
    <div class="scroll"><table class="allo"><tr><th>Allophone</th><th>Where</th><th>Source</th>${notes ? "<th>Notes</th>" : ""}</tr>
    ${rows.map(a => `<tr><td class="ipa">[${esc(a.allophone)}]</td>
      <td>${a.environment ? esc(a.environment) : '<span class="muted">not stated</span>'}</td>
      <td>${cite(a)}</td>${notes ? `<td>${a.notes ? fold(a.notes, 200) : ""}</td>` : ""}</tr>`).join("")}</table></div>`;
}

// The same, as one line for a tooltip.
function allophonesText(p) {
  return (p.allophones || []).map(a => `[${a.allophone}]${a.environment ? " " + a.environment : ""}`).join("; ");
}

function describe(p) {
  // Vowels read height, backness, rounding ("close back rounded"); consonants voicing, place, manner.
  const parts = p.class === "V" ? [p.manner, p.place, p.rounding] : [p.voicing, p.rounding, p.place, p.manner];
  return label(parts.filter(x => x && x !== "unknown").join(" "));
}

// A reflex that is a lect's only one from its source needs no "elsewhere": with
// nothing else to be elsewhere from, the word says nothing. Returns the rows whose
// environment is left blank. `key` says which rows belong to the same lect.
const ELSEWHERE = new Set(["elsewhere", "unconditioned"]);
function soleRows(rows, key = r => r.child_lect_id) {
  const n = {};
  for (const r of rows) { const k = key(r) + "\u0001" + r.source_id; n[k] = (n[k] || 0) + 1; }
  return new Set(rows.filter(r => !r.fusion && ELSEWHERE.has(r.environment) && n[key(r) + "\u0001" + r.source_id] === 1));
}

function envHtml(r, sole) {
  const env = r.fusion
    ? `<span class="fusion" title="entered as ${esc(r.environment)}">${fusionLabel(r.fusion)} fuse</span>`
    : sole && sole.has(r) ? ""
    : r.environment === "conditions unknown" ? `<span class="muted">conditions unknown</span>` : `<span class="env">${esc(r.environment)}</span>`;
  const tags = [
    r.variety && `<span class="tag" title="variety">${esc(r.variety)}</span>`,
    r.stratum && `<span class="tag" title="stratum">${esc(r.stratum)}</span>`,
    r.other_predecessor && `<span class="tag der" title="stated against ${esc(LECTS[splitPid(r.parent)[0]]?.name || "another lect")}, which is not the stage this lect inherits from (a loan stratum against its donor, or a reflex the source states against another stage)">against another stage</span>`,
    r.lexical_scope && `<span class="tag" title="lexically restricted">${esc(r.lexical_scope)}</span>`,
    r.conditioning === "lexical" && !r.lexical_scope && `<span class="tag">lexically restricted</span>`,
    r.split && `<span class="tag" title="the source gives ${r.split} regular reflexes in this environment and no condition that tells them apart">one of ${r.split}, no condition stated</span>`,
    r.derivation === "composed" && `<span class="tag der" title="The source states this against an earlier stage; it is restated here against the stage this lect inherits from">restated</span>`,
    r.derivation === "implied-retention" && `<span class="tag der" title="not mentioned by a source that lists only the changes: taken as retained">implied</span>`,
    r.derivation === "stated-retention" && `<span class="tag der" title="the source says that what it does not list is unchanged">unchanged, as the source says</span>`,
    r.source_form && `<span class="muted" title="as printed in the source">printed ${esc(r.source_form)}</span>`,
  ].filter(Boolean);
  return env + (tags.length ? (env ? " " : "") + tags.join(" ") : "");
}

// The condition of a row with everything that qualifies it: the environment, a mark when the
// reflex is not regular, the number of supporting cognate sets, and the note on a line under it.
// A blank reflex says why in the reflex cell, so it gets no mark here.
function condCell(r, sole, note = "") {
  const ev = evidence(r);
  const bits = [envHtml(r, sole), badge(r.child ? r.status : ""),
    ev && `<span class="muted ev" title="supporting cognate sets">${ev} ${ev === "1" ? "set" : "sets"}</span>`].filter(Boolean).join(" ");
  return bits + (note ? `<div class="rownote">${note}</div>` : "");
}

// "12 of 94" where the source gives both numbers.
function evidence(r) {
  if (r.evidence_count == null) return "";
  return r.evidence_total != null ? `${r.evidence_count} of ${r.evidence_total}` : String(r.evidence_count);
}
