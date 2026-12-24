// node tests/unpack_check.js NEW OLD: every file under OLD/data (the files in full, as build.site_files()
// gives them) must equal the file of the same name under NEW/data (as build.py writes them, packed)
// once NEW/js/data.js has unpacked it. Run by tests/test_audit_2026_12_06.py.
const fs=require("fs"),path=require("path");
const D=require(process.argv[2]+"/js/data.js");
const OLD=process.argv[3]+"/data", NEW=process.argv[2]+"/data";
const rd=f=>JSON.parse(fs.readFileSync(f,"utf8"));
const all=rd(NEW+"/rows.json");
const eq=(a,b)=>{ if(a===b)return true; if(typeof a!==typeof b||a===null||b===null)return false; if(Array.isArray(a)){ if(!Array.isArray(b)||a.length!==b.length)return false; return a.every((x,i)=>eq(x,b[i])); } if(typeof a!=="object")return false; const ka=Object.keys(a),kb=Object.keys(b); if(ka.length!==kb.length)return false; return ka.every(k=>k in b&&eq(a[k],b[k])); };
let n=0,bad=0,perlect=0,global=0,rowfiles=0;
const shared=new Set(["index.json","sources.json","sources_full.json","segments.json","map.json","changes.json"]);
function walk(dir,rel=""){ for(const e of fs.readdirSync(dir,{withFileTypes:true})){ const r=rel?rel+"/"+e.name:e.name; if(e.isDirectory())walk(dir+"/"+e.name,r); else check(r);} }
function check(rel){
  n++; const o=rd(OLD+"/"+rel), p=rd(NEW+"/"+rel);
  if(shared.has(rel)){ if(!eq(o,p)){bad++;console.log("DIFF shared",rel);} return; }
  const need=[...D.rowLects(p)], rows={};
  if(need.length>D.ROWS_ALL_ABOVE){ Object.assign(rows,all); global++; } else { for(const l of need){ rows[l]=rd(NEW+"/"+l+"/rows.json"); if(!eq(rows[l],all[l])){bad++;console.log("rows file differs",l);} } perlect++; }
  let u=D.unpackRows(p,rows); if(!rel.includes("/"))u=D.unpackLect(u);
  if(!eq(o,u)){ bad++; if(bad<6)console.log("DIFF",rel); }
}
walk(OLD);
// new files that the old build lacks must be rows files only
function walkNew(dir,rel=""){ for(const e of fs.readdirSync(dir,{withFileTypes:true})){ const r=rel?rel+"/"+e.name:e.name; if(e.isDirectory())walkNew(dir+"/"+e.name,r); else if(!fs.existsSync(OLD+"/"+r)){ if(path.basename(r)==="rows.json")rowfiles++; else {bad++;console.log("EXTRA",r);} } } }
walkNew(NEW);
console.log(`${n} old files compared, ${bad} differ; ${perlect} read per-lect rows, ${global} the file of all rows; ${rowfiles} rows files added`);
process.exit(bad?1:0);
