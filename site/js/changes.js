"use strict";
// The Changes page (#/changes/): a catalogue of sound changes. Every step a source states between a
// lect and the stage it comes from, grouped by change (*p > f) and searchable by the sound that
// changes, what it becomes, and the environment. A search word is a segment (ɡ, *R, ∅) or a feature
// word (voiceless plosive, nasal, vowel).
//
// What is listed (data/changes.json, asc/export.py: changes_json): rows as the source states them,
// regular or not, and the retentions a source states. Not listed: retentions the build only assumes,
// and rows restated against another stage (both are on the lects' own pages).

const CH_STATE = { from: "", to: "", env: "", kind: "all", status: "any", sort: "count" };
// Groups drawn before "show the rest"; lects named in a group's row before its table is opened.
const CH_SHOWN = 300, CH_LECTS = 8;
const CH_ZERO = new Set(["∅", "0", "zero", "nothing", "deletion", "loss", "insertion"]);
const CH_ALIAS = { stop: "plosive", glide: "approximant", semivowel: "approximant", lateral: "lateral" };
const CH_STATUS = { sporadic: "s", borrowed: "b", disputed: "d" };
let CH_DATA = null, CH_RAW = null;

// A phoneme in words, as it is read aloud: voiceless bilabial plosive; close back rounded.
function chDescribe(p) {
  const [, , cls, place, manner, voicing, rounding] = p;
  const parts = cls === "V" ? [manner, place, rounding] : [voicing, place, manner];
  return parts.filter(x => x && x !== "unknown").join(" ").replace(/-/g, " ");
}

// The file as the page uses it: each segment with its search words, each row with its strings.
function changeData(raw) {
  const seg = raw.seg.map(s => {
    const p = [s[0], null, s[1], s[2], s[3], s[4], s[5]];   // the layout segFeatures() and byKey() read
    return { p, sym: s[0], u: untied(s[0]), w: new Set(segFeatures(p).split(" ").filter(Boolean)), text: chDescribe(p) };
  });
  const vocab = new Set(["consonant", "vowel"]);
  for (const s of seg) for (const w of s.w) vocab.add(w);
  const rows = raw.rows.map(r => ({ f: seg[r[0]], t: seg[r[1]], c: raw.lects[r[2]], p: raw.lects[r[3]],
    e: raw.env[r[4]], s: raw.src[r[5]], pg: r[6], fl: r[7], sys: r[8] || "" }));
  const n = {};
  for (const r of rows) if (r.e && !r.fl.includes("r")) n[r.e] = (n[r.e] || 0) + 1;
  const envs = Object.keys(n).sort((a, b) => n[b] - n[a]).slice(0, 40);
  return { seg, vocab, rows, envs };
}

// What a reader typed in From or To: symbols (any one of them) and feature words (all of them).
// Symbols are matched as typed (s and S are different phonemes); feature words ignore case.
function changeQuery(text, vocab) {
  const q = { syms: [], feats: [] };
  for (const w of String(text || "").trim().split(/[\s,]+/).filter(Boolean)) {
    let f = w.toLowerCase();
    if (CH_ZERO.has(f)) { q.syms.push("∅"); continue; }
    f = CH_ALIAS[f] || f;
    if (!vocab.has(f) && f.endsWith("s")) { const one = f.slice(0, -1); if (vocab.has(CH_ALIAS[one] || one)) f = CH_ALIAS[one] || one; }
    if (vocab.has(f)) q.feats.push(f);
    else q.syms.push(untied(normSeg(w)));
  }
  return q;
}
const changeHit = (q, s) => (!q.syms.length || q.syms.includes(s.u)) && q.feats.every(w => s.w.has(w));

// An environment is matched as typed, anywhere in the entered one (_# finds a_#); "unconditioned"
// finds the changes with no condition.
function envHit(q, e) {
  if (!q) return true;
  if (/^(unconditioned|none|no condition)$/i.test(q)) return e === "";
  return e.includes(q);
}

// The rows a search leaves. S: from, to, env, kind (all | change | retention),
// status (any | regular | sporadic | borrowed | disputed).
function changeRows(data, S) {
  const from = changeQuery(S.from, data.vocab), to = changeQuery(S.to, data.vocab), env = (S.env || "").trim();
  return data.rows.filter(r => {
    const ret = r.fl.includes("r");
    if (S.kind === "change" ? ret : S.kind === "retention" ? !ret : false) return false;
    if (S.status === "regular" ? /[sbd]/.test(r.fl) : CH_STATUS[S.status] ? !r.fl.includes(CH_STATUS[S.status]) : false) return false;
    return changeHit(from, r.f) && changeHit(to, r.t) && envHit(env, r.e);
  });
}

// One entry per change: the same symbols on both sides, a retention apart from a change (the
// reconstruction's *e is a schwa; a lect that keeps it as e [e] has changed it). Each side is
// described by the reading most of the entry's rows give it.
function changeGroups(rows, order) {
  const groups = new Map();
  for (const r of rows) {
    const ret = r.fl.includes("r"), key = r.f.sym + "\u0001" + r.t.sym + (ret ? "\u0001r" : "");
    let g = groups.get(key);
    if (!g) groups.set(key, g = { from: r.f.sym, to: r.t.sym, ret, rows: [], lects: new Set() });
    g.rows.push(r); g.lects.add(r.c);
  }
  const top = (g, side) => {
    const n = new Map();
    for (const r of g.rows) n.set(r[side], (n.get(r[side]) || 0) + 1);
    return [...n].sort((a, b) => b[1] - a[1])[0][0];
  };
  const list = [...groups.values()];
  for (const g of list) { g.fp = top(g, "f"); g.tp = top(g, "t"); }
  const chart = (a, b) => byKey(a.fp.p, b.fp.p) || byKey(a.tp.p, b.tp.p) || a.ret - b.ret;
  list.sort(order === "chart" ? chart : (a, b) => b.lects.size - a.lects.size || chart(a, b));
  return list;
}

const chStar = s => s === "∅" ? "∅" : "*" + s;

function changeWords(g) {
  const a = g.fp.text, b = g.tp.text;
  if (g.ret) return `<span class="mark">retention</span> <span class="muted">${esc(a || b || "unclassified")}${
    g.from !== g.to ? " · the reconstruction’s letter, written in IPA" : ""}</span>`;
  if (g.from === "∅") return `<span class="muted">inserted: ${esc(b || "unclassified")}</span>`;
  if (g.to === "∅") return `<span class="muted">${esc(a || "unclassified")}, lost</span>`;
  return `<span class="muted">${esc(a || "unclassified")} → ${esc(b || "unclassified")}</span>`;
}

const chOrder = id => LECTS[id]?.o ?? 1e9;
const chEnv = e => e === "" ? "" : e === "conditions unknown" ? `<span class="muted">conditions unknown</span>` : `<span class="env">${esc(e)}</span>`;

// The lects of an entry, each once with its environments, in the order of the lect list.
function changeLects(g) {
  const by = new Map();
  for (const r of g.rows) { if (!by.has(r.c)) by.set(r.c, new Set()); if (r.e) by.get(r.c).add(r.e); }
  return [...by].sort((a, b) => chOrder(a[0]) - chOrder(b[0])).map(([L, envs]) => {
    const href = g.to === "∅" ? lectHref(L) : `#/lects/${esc(L)}/${urlId(L, g.to)}/`;
    return `<a href="${href}">${esc(LECTS[L]?.name || L)}</a>${envs.size ? ` <span class="chenv">${[...envs].map(esc).join(", ")}</span>` : ""}`;
  });
}

// An entry's rows in full: lect, the step with its predecessor, environment and marks, source.
function changeTable(g) {
  const rows = [...g.rows].sort((a, b) => chOrder(a.c) - chOrder(b.c) || a.e.localeCompare(b.e));
  const marks = r => [
    r.fl.includes("s") && `<span class="mark m-sporadic">sporadic</span>`,
    r.fl.includes("b") && `<span class="mark m-loan-stratum">borrowed</span>`,
    r.fl.includes("d") && `<span class="mark m-disputed">disputed</span>`,
    r.fl.includes("l") && `<span class="tag">lexically restricted</span>`,
    r.fl.includes("k") && r.e !== "conditions unknown" && `<span class="tag">conditions unknown</span>`,
    r.fl.includes("f") && `<span class="tag" title="one member of a cluster that gives a single sound">cluster fused</span>`,
    r.fl.includes("o") && `<span class="tag der" title="stated against a stage that is not the one this lect inherits from (a loan stratum against its donor, or a reflex the source states against another stage)">against another stage</span>`,
    r.fl.includes("u") && `<span class="tag der" title="the source says that what it does not list is unchanged">unchanged, as the source says</span>`,
  ].filter(Boolean).join(" ");
  return `<div class="scroll"><table class="rows chrows"><tr><th>Lect</th><th>Step</th><th>Environment</th><th>Source</th></tr>${
    rows.map(r => {
      const m = marks(r), e = chEnv(r.e);
      return `<tr><td>${lectLink(r.c)}</td>
        <td><span class="chfrom">${lectLink(r.p)}</span> ${phLink(`${r.p}:${r.f.sym}${r.sys ? "@" + r.sys : ""}`)} &gt; ${phLink(`${r.c}:${r.t.sym}`)}</td>
        <td>${e}${e && m ? " " : ""}${m}</td><td>${srcLink(r.s, r.pg)}</td></tr>`;
    }).join("")}</table></div>`;
}

async function pageChanges(params) {
  const raw = await pageJson("data/changes.json");
  if (raw !== CH_RAW) { CH_RAW = raw; CH_DATA = changeData(raw); }
  const data = CH_DATA, S = CH_STATE;
  for (const k of ["from", "to", "env", "kind", "status", "sort"]) if (params.get(k)) S[k] = params.get(k);
  app.innerHTML = `<h1>Sound changes</h1>
    <p class="muted">Every step that a source states between a lect and the stage it comes from, grouped by change.
    Search for the sound that changes and for what it becomes: a segment (<span class="ipa">*R</span>,
    <span class="ipa">ɡ</span>, <span class="ipa">∅</span> for loss or insertion; a Latin g is read as IPA ɡ) or
    feature words (<i>voiceless plosive</i>, <i>nasal</i>, <i>front vowel</i>). Several segments find any of them.</p>
    <div class="controls chq">
      <label>From <input id="cfrom" type="search" placeholder="*p, voiced plosive" autocomplete="off"></label>
      <span class="charrow" aria-hidden="true">&gt;</span>
      <label>To <input id="cto" type="search" placeholder="f, fricative, ∅" autocomplete="off"></label>
      <label>Environment <input id="cenv" type="search" list="cenvs" placeholder="_#, V_V, unconditioned" autocomplete="off"></label>
      <datalist id="cenvs"><option value="unconditioned">${data.envs.map(e => `<option value="${esc(e)}">`).join("")}</datalist>
    </div>
    <div class="controls">
      <span class="seg-toggle" id="ckind"><button data-v="all">All</button><button data-v="change">Changes</button><button data-v="retention">Retentions</button></span>
      <select id="cstatus" aria-label="Regularity"><option value="any">regular or not</option><option value="regular">regular only</option>
        <option value="sporadic">sporadic</option><option value="borrowed">borrowed</option><option value="disputed">disputed</option></select>
      <select id="csort" aria-label="Order" title="Order of the changes"><option value="count">most lects first</option><option value="chart">chart order</option></select>
      <span id="ccount" class="muted"></span>
    </div>
    <div class="scroll"><table class="segs changes" id="ct"></table></div>
    <p class="legend">Listed: what a source states, against the stage the source states it against, with sporadic,
      borrowed and disputed reflexes marked, and the retentions that a source states. Not listed: retentions that are
      only assumed because a source lists nothing but the changes, and correspondences restated here against another
      stage; both are on the lects’ own pages. A step is between a lect and its predecessor, so a change that happened
      once in a proto-language is counted once, not in each of its daughters. An environment is matched as it was
      entered from the source (<span class="ipa">_#</span> also finds <span class="ipa">a_#</span>).</p>`;
  const el = id => app.querySelector(id);
  const inputs = { from: el("#cfrom"), to: el("#cto"), env: el("#cenv") };
  for (const k in inputs) inputs[k].value = S[k];
  el("#cstatus").value = S.status; el("#csort").value = S.sort;
  let groups = [], all = false;

  const rowHtml = (g, i) => {
    const lects = changeLects(g), more = lects.length - CH_LECTS;
    return `<tr><td class="ipa big">${esc(chStar(g.from))} &gt; ${esc(g.to)}</td><td>${changeWords(g)}</td>
      <td class="num">${g.lects.size}</td>
      <td>${lects.slice(0, CH_LECTS).join(", ")}${more > 0 ? ` <span class="muted">and ${more} more</span>` : ""}
        <button type="button" class="more chopen" data-g="${i}" aria-expanded="false">sources</button></td></tr>`;
  };
  const draw = () => {
    const rows = changeRows(data, S);
    groups = changeGroups(rows, S.sort);
    el("#ckind").querySelectorAll("button").forEach(b => b.classList.toggle("on", b.dataset.v === S.kind));
    setQuery({ from: S.from, to: S.to, env: S.env, kind: S.kind === "all" ? "" : S.kind,
      status: S.status === "any" ? "" : S.status, sort: S.sort === "count" ? "" : S.sort });
    const lects = new Set(rows.map(r => r.c));
    el("#ccount").textContent = `${groups.length} change${groups.length === 1 ? "" : "s"} · ${rows.length} statement${rows.length === 1 ? "" : "s"} · ${lects.size} lect${lects.size === 1 ? "" : "s"}`;
    const shown = all ? groups : groups.slice(0, CH_SHOWN);
    el("#ct").innerHTML = !groups.length ? `<tr><td class="muted">Nothing matches.</td></tr>`
      : `<tr><th>Change</th><th>What changes</th><th class="num">Lects</th><th>Where</th></tr>${shown.map(rowHtml).join("")}`
        + (shown.length < groups.length ? `<tr><td colspan="4"><button type="button" class="more" id="call">Show the other ${groups.length - shown.length}</button></td></tr>` : "");
  };
  // The table has thousands of links: redraw when the typing pauses, not at every key.
  let wait;
  for (const k in inputs) inputs[k].addEventListener("input", () => {
    S[k] = inputs[k].value; all = false; clearTimeout(wait); wait = setTimeout(draw, 180); });
  el("#cstatus").addEventListener("change", e => { S.status = e.target.value; all = false; draw(); });
  el("#csort").addEventListener("change", e => { S.sort = e.target.value; draw(); });
  el("#ckind").addEventListener("click", e => {
    const b = e.target.closest("button"); if (b) { S.kind = b.dataset.v; all = false; draw(); } });
  // An entry's rows are drawn when it is opened: a row under the entry, the width of the table.
  el("#ct").addEventListener("click", e => {
    if (e.target.closest("#call")) { all = true; draw(); return; }
    const b = e.target.closest(".chopen"); if (!b) return;
    const tr = b.closest("tr"), open = b.getAttribute("aria-expanded") === "true";
    if (open) tr.nextElementSibling?.remove();
    else tr.insertAdjacentHTML("afterend", `<tr class="chdetail"><td colspan="4">${changeTable(groups[+b.dataset.g])}</td></tr>`);
    b.setAttribute("aria-expanded", String(!open));
    b.textContent = open ? "sources" : "hide";
  });
  draw();
}

if (typeof module !== "undefined") module.exports = { changeData, changeQuery, changeHit, envHit, changeRows, changeGroups };
