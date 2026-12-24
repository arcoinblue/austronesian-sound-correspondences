// node tests/changes_check.js SITE CHANGES.json QUERIES.json: run the Changes page's own search
// (site/js/changes.js, with the scripts it leans on) over the built file and print, for each
// query, how many rows, entries and lects it leaves and its first entry. Run by tests/test_changes.py,
// which counts the same from the file by itself.
const fs = require("fs"), vm = require("vm");
const [site, file, queries] = process.argv.slice(2);
const ctx = { console, URLSearchParams, location: { hash: "" }, history: {},
  document: { getElementById: () => null, querySelector: () => null, addEventListener() {} } };
vm.createContext(ctx);
for (const f of ["data.js", "common.js", "segments.js", "changes.js"])
  vm.runInContext(fs.readFileSync(`${site}/js/${f}`, "utf8"), ctx, { filename: f });
ctx.RAW = JSON.parse(fs.readFileSync(file, "utf8"));
ctx.QUERIES = JSON.parse(fs.readFileSync(queries, "utf8"));
const out = vm.runInContext(`(() => {
  const data = changeData(RAW);
  return QUERIES.map(q => {
    const S = { from: "", to: "", env: "", kind: "all", status: "any", ...q };
    const rows = changeRows(data, S), groups = changeGroups(rows, "count");
    return { rows: rows.length, groups: groups.length, lects: new Set(rows.map(r => r.c)).size,
      first: groups.length ? [groups[0].from, groups[0].to, groups[0].lects.size] : null };
  });
})()`, ctx);
console.log(JSON.stringify(out));
