"""Decision ross1988-ppt (reverted; the user's comment: 'add all intermediate nodes unless contradictory; same with
North New Guinea; accept Central Papuan node under Papuan Tip'): Ross (1988), Table 30 (pp. 205-206).

    python3 tools/batch_scripts/decisions_2026_12_20/apply8_pcp.py cldf /tmp/out   # then copy /tmp/out/*.csv to cldf/

The table is in tools/batch_scripts/ross1988_2026_11_26/ross1988_pt_data.py. Proto-Central Papuan (pcpap; pcp is Proto-Central Pacific) becomes a
node under Proto-Papuan Tip with the rows PPT > PCP of the table's heading, and the sixteen Central Papuan varieties
are restated against it. Tables 28 and 29 print no line between PPT and the languages, so the Papuan Tip rows
outside Central Papuan stand as they are.
"""
import csv, hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "reverts_2026_11_23"))
sys.path.insert(0, str(HERE.parent / "five_sources_2026_11_24"))
sys.path.insert(0, str(HERE.parent / "ross1988_2026_11_26"))
from lib import Tables  # noqa: E402
from ross1988_lib import cells, to_ipa, ROUND, RAISE  # noqa: E402
import ross1988_pt_data as R  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
T = Tables(SRC)
C, L, D = "correspondences", "lects", "decisions"
S, DEC, LOC = "ross1988", "ross1988-ppt", "Table 30"
EXTRA = {"ɣw": "ɣʷ", "?w": "ʔʷ", "?o": "ʔo"}
LECT_EXTRA = {"lala1268": {"v": "v"}}
SYM = {"ɡ": "g", "mʷ": "mw", "kʷ": "kw", "ɡʷ": "gw"}
PCP = {"*p": "p", "*v": "v", "*b": "b", "*m": "m", "*mw": "mʷ", "*w": "w", "*t": "t", "*l": "l", "*d": "d",
       "*y": "y", "*n": "n", "*ñ": "ñ", "*r": "r", "*k": "k", "*ɣ": "ɣ", "*g": "ɡ", "*ŋ": "ŋ", "*kw": "kʷ",
       "*gw": "ɡʷ",
       "*i": None}   # PPT *l > PCP *i before *i, *u: a vowel; these cells stay against PPT

new, bykey = {}, {}


def put(lect, par, child, env, page, printed, notes="", sf="", derivation="", plect="", unknown=False):
    k = (lect, par, child, env, plect)
    if k in bykey:
        r = bykey[k]
        if printed not in r["as_printed"]:
            r["as_printed"] += " | " + printed
        if notes and notes not in r["notes"]:
            r["notes"] = (r["notes"] + " " + notes).strip()
        return
    i = "c" + hashlib.sha1("|".join([lect, par, child, env, "regular", S, page, printed]).encode()).hexdigest()[:10]
    assert i not in new, i
    new[i] = bykey[k] = dict(
        id=i, child_lect_id=lect, parent_phoneme=par, child_phoneme=child, environment=env, status="regular",
        source_id=S, page=page, notes=notes.strip(), derivation=derivation, as_printed=printed, source_form=sf,
        locator=LOC, decision=DEC, parent_lect_id=plect, conditioning="unknown" if unknown else "")


lids, stats = [], dict(node=0, kept=0)
for specs, page, block in R.T30_BLOCKS:
    for line in block.strip().split("\n"):
        f = [x.strip() for x in line.split("|")]
        assert len(f) == len(specs) + 1, f[0]
        name, row = f[0], f[1:]
        lid = R.LECTS[name]["id"]
        if lid not in lids:
            lids.append(lid)
        EX = {**EXTRA, **LECT_EXTRA.get(lid, {})}
        for spec, cell in zip(specs, row):
            pars = spec[0].split()
            penv = spec[2] if len(spec) > 2 else None
            label = "PPT " + ", ".join("*" + SYM.get(p, p) for p in pars)
            printed = f"{label} > PCP {spec[1]} > {name} {cell}"
            target = PCP[spec[1]]
            for it in cells(cell):
                child = to_ipa(it["letters"], EX)
                notes = []
                if ROUND in it["marks"]:
                    notes.append("Superscript o: with rounding of the adjacent vowel.")
                if RAISE in it["marks"]:
                    notes.append("Superscript i: with raising of the following vowel.")
                alts = [x for x in dict.fromkeys(to_ipa(a, EX) for a in it["alts"]) if x != child]
                if alts:
                    notes.append("Alternates with " + ", ".join(alts) + " in the same environments (Ross's comma).")
                env = it["env"]
                if it["unknown"]:
                    env = "conditions unknown" if env == "elsewhere" else env + ", conditions unknown"
                sf = it["letters"] if it["letters"] not in (child, "0") else ""
                if target is None:      # PCP *i, a vowel: against PPT, as before
                    e = penv if env == "elsewhere" else f"{env} ({penv})"
                    for par in pars:
                        put(lid, par, child, e, page, printed,
                            " ".join(notes + ["Ross's PCP has the vowel *i here: stated against Proto-Papuan Tip."]),
                            sf, "composed", "ppt", it["unknown"])
                    stats["kept"] += 1
                else:
                    put(lid, target, child, env, page, printed, " ".join(notes), sf, "", "", it["unknown"])
                    stats["node"] += 1

# ---------------------------------------------------------------- PPT > PCP, from the headings of Table 30
for specs, page, block in R.T30_BLOCKS:
    for spec in specs:
        pars = spec[0].split()
        penv = spec[2] if len(spec) > 2 else None
        label = "PPT " + ", ".join("*" + SYM.get(p, p) for p in pars)
        child = PCP[spec[1]] or "i"
        for par in pars:
            put("pcpap", par, child, penv or "elsewhere", page, f"{label} > PCP {spec[1]}")

# ---------------------------------------------------------------- replace the rows
old = [r for r in T.rows(C, decision=DEC, locator=LOC)]
assert len(old) == 460 and {r["child_lect_id"] for r in old} == set(lids), len(old)
removed, same, changed = [], 0, 0
for r in old:
    if r["id"] in new:
        nr = new.pop(r["id"])
        if any(r[k] != v for k, v in nr.items()):
            T.set(r, **nr)
            changed += 1
        else:
            same += 1
    else:
        removed.append({k: v for k, v in r.items() if not k.startswith("_")})
        T.delete(r)
ids = {r["id"] for r in T.rows(C)}
for i, nr in new.items():
    assert i not in ids, i
    T.add(C, **nr)

# ---------------------------------------------------------------- lects
assert not T.rows(L, id="pcpap")
T.add(L, id="pcpap", name="Proto-Central Papuan", alt_names="PCP;Proto Central Papuan", type="proto-language",
      glottocode="cent2070", parent_id="ppt",
      notes="Ross's (1988: 205-206, Table 30) PCP, the ancestor of the Central Papuan family (pp. 190-192): Mekeo, "
            "Kuni, Roro, Lala, Gabadi, Doura, Motu, Sinagoro, Keapara, Ouma, Magori, Yoba and Bina. Its consonants "
            "are the PCP values of the table's heading; no vowels are tabulated, but PPT *l is the vowel *i before "
            "*i and *u. Glottocode of Glottolog's Central Papuan Oceanic. A node since 20 December 2026 (decision "
            "ross1988-ppt, reverted by the user: 'accept Central Papuan node under Papuan Tip').")
T.add("notation_map", lect_id="pcpap", system="canonical", source_id=S, page="205-206",
      notes="Ross's symbols in the sheet's Oceanic spelling (mw as mʷ, kw as kʷ, gw as ɡʷ, g as ɡ).")
nodes = [l["id"] for l in T.rows(L) if l["id"] in ("sina1266", "keap1239")]
for i in lids + nodes:
    l = T.lect(i)
    assert l["parent_id"] == "ppt" and not l["tree_parent"], i
    T.set(l, parent_id="pcpap")
    if i in lids:
        T.append_note(l, "Since 20 December 2026 the rows are stated against Proto-Central Papuan, Ross's "
                         "intermediate reconstruction (decision ross1988-ppt).")
d = T.one(D, id=DEC)
assert d["status"] == "reverted"
T.set(d, applied=f"2026-12-20: pcpap is a node under ppt with {sum(1 for r in bykey.values() if r['child_lect_id'] == 'pcpap')} "
                 f"rows from the heading of Table 30; the sixteen Central Papuan varieties are restated against it "
                 f"({stats['node']} reflexes), and {stats['kept']} reflexes of PPT *l before *i, *u, where PCP has "
                 "the vowel *i, stay against PPT. Tables 28 and 29 print no other line between PPT and the "
                 "languages, so nothing else changes in Papuan Tip; North New Guinea is decision ross1988-composition")
arch = Path(__file__).resolve().parents[3] / "data" / "migrations" / "decisions_2026_12_20_pcp_removed.csv"
with open(arch, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=T.header[C], lineterminator="\n")
    w.writeheader()
    w.writerows(removed)
for tab, s in T.write(OUT).items():
    if any(s.values()):
        print(f"{tab}: {s['modified']} modified in place, {s['deleted']} deleted, {s['appended']} appended")
print(f"rows: {same} unchanged, {changed} changed in place, {len(removed)} removed, {len(new)} new", stats)
