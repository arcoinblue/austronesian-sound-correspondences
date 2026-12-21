"""Decisions ross1988-adm (reverted: 'PEAd and PWAd as nodes') and ross1988-adm-lects (confirmed: 'accept St.
Matthias group; state the Admiralty lects under either EAdm or WAdm within Adm').

    python3 tools/batch_scripts/decisions_2026_12_20/apply4_adm.py cldf /tmp/out   # then copy /tmp/out/*.csv to cldf/

Ross (1988), Table 36 (pp. 321-325), as transcribed in tools/batch_scripts/ross1988_2026_11_26b/ross1988_t36.py:
nothing is read again. Proto-Western Admiralty (pwad) and Proto-Eastern Admiralty (pead) become nodes under
Proto-Admiralty with the rows PAd > PWAd and PAd > PEAd of the table's own lines, and the cell of each language is
restated against the phoneme that Ross's PWAd or PEAd line has for that column and position. Where his PWAd or PEAd
has zero and the language has a reflex, or where he gives no PWAd or PEAd value (POC *d), the row stays against
Proto-Admiralty and names it in parent_lect_id (POC *R: against POc, as before, since padm has no *R).
"""
import hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "reverts_2026_11_23"))
sys.path.insert(0, str(HERE.parent / "five_sources_2026_11_24"))
sys.path.insert(0, str(HERE.parent / "ross1988_2026_11_26b"))
from lib import Tables  # noqa: E402
from ross1988_lib import cells, to_ipa, POS_ENV, ROUND, RAISE, LOW  # noqa: E402
import ross1988_t36 as R  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
T = Tables(SRC)
C, L, D = "correspondences", "lects", "decisions"
S, DEC, LOC = "ross1988", "ross1988-adm", "Table 36"
NAS = R.NAS
LOST, UNK = "LOST", "UNK"   # the intermediate line has zero / gives no value
SYM = {"mʷ": "mw", "ɡ": "g", "ᵐp": "mp-", "ⁿt": "nt-", "ⁿs": "ns-", "ᵑk": "ŋk-"}


def A(x, **kw):
    return dict(i=x, m=x, f=x, **kw)


# column -> the phoneme of the intermediate line by position. only: the one position the POC phoneme has (*-c-), so
# that a reflex printed without hyphens is read as that position. cond: a condition of the cell that names another
# phoneme; nonzero: the phoneme of every reflex that is not zero (PWAd h between a's, from *R, *k and *q).
WEST = {0: A("f"), 1: A("p", cond={"_u": "f"}), 2: A("b"), 3: A("m"), 4: A("w"), 5: A("mʷ"), 6: A("t"), 7: A("t"),
        8: A("x"), 9: A("r"), 10: A("r"), 11: A(UNK), 12: A(LOST, nonzero="h"), 13: A(UNK), 14: A(UNK), 15: A("l"),
        16: A("n"), 17: A("ñ"), 18: A("s"), 19: A("ⁿs"), 20: A("z"), 21: A("c", only="m"), 22: A("s"), 23: A("y"),
        24: A(LOST, nonzero="h"), 25: A(LOST), 26: dict(i=LOST, m=LOST, f="k"), 27: A("ŋ"), 28: A(LOST, nonzero="h")}
EAST = {0: dict(i="p", m="f", f="p"), 1: A("p"), 2: A("p"), 3: A("m"), 4: A("w"), 5: A("mʷ"), 6: A("t"), 7: A("ⁿt"),
        8: A("r"), 9: A("dr"), 10: A("dr"), 11: A(UNK), 12: A("R"), 13: A("R"), 14: A(LOST), 15: A("l"), 16: A("n"),
        17: A("ñ"), 18: A("s"), 19: A("c"), 20: A(UNK), 21: A("r", only="m"), 22: A("c"), 23: dict(i=LOST, m="y", f="y"),
        24: dict(i=LOST, m=LOST, f="k"), 25: A("k"), 26: A("ɡ"), 27: A("ŋ"), 28: dict(i="q", m=LOST, f="q")}
NODE = {"W": ("pwad", "PWAd", WEST), "E": ("pead", "PEAd", EAST)}

new = {}      # id -> row
bykey = {}    # (lect, parent, reflex, environment, predecessor) -> row: two columns that merged in PWAd or PEAd


def cid(lect, par, child, env, page, printed):
    key = "|".join([lect, par, child, env, "regular", S, page, printed])
    return "c" + hashlib.sha1(key.encode()).hexdigest()[:10]


def put(lect, par, child, env, page, printed, notes="", sf="", derivation="", plect="", conditioning=""):
    i = cid(lect, par, child, env, page, printed)
    k = (lect, par, child, env, plect)
    if k in bykey:      # the same row from another column (PEAd *r from *r and *-c-): one row, both cells printed
        r = bykey[k]
        if printed not in r["as_printed"]:
            r["as_printed"] += "; " + printed
            if page not in r["page"]:
                r["page"] += ", " + page
        if notes and notes not in r["notes"]:
            r["notes"] = (r["notes"] + " " + notes).strip()
        return
    new[i] = dict(id=i, child_lect_id=lect, parent_phoneme=par, child_phoneme=child, environment=env,
                  status="regular", source_id=S, page=page, notes=notes.strip(), derivation=derivation,
                  as_printed=printed, source_form=sf, locator=LOC, decision=DEC, parent_lect_id=plect,
                  conditioning=conditioning or ("unknown" if env == "conditions unknown" else ""))
    bykey[k] = new[i]


def env_of(item, positions=None, penv=None):
    """The environment of a reflex: its own, or limited to some positions (an unmarked reflex that covers two
    phonemes of the intermediate line)."""
    if positions is None:
        env = item["env"]
    else:
        base = ", ".join(POS_ENV[p] for p in "imf" if p in positions)
        env = base if not item["cond"] else f"{base}, {item['cond']}"
    if item["unknown"]:
        env = env + ", conditions unknown" if env != "elsewhere" else "conditions unknown"
    if penv:
        env = penv if env == "elsewhere" else f"{env} ({penv})"
    return env


start = 0
stats = dict(node=0, kept=0, skipped=0)
for (n, page), block in zip(R.PAGES, R.BLOCKS):
    rows = {}
    for line in block.splitlines():
        parts = [x.strip() for x in line.split("|")]
        assert len(parts) == n + 1, (page, parts[0])
        rows[parts[0]] = parts[1:]
    for name, cellrow in rows.items():
        g = R.GROUP[name]
        if g == "SM":
            continue
        lid = R.LECTS[name][0]
        node, abbr, imap = NODE[g]
        for k, cell in enumerate(cellrow):
            i = start + k
            label, poc, nph, grade, penv, pad, pwad, pead = R.SPEC[i]
            if i == R.R_A and g == "E":
                penv = "before *a"
            sub = {"W": f"PWAd {pwad}" if pwad else "", "E": f"PEAd {pead}" if pead else ""}[g]
            direct = nph is not None
            if direct:
                head = f"PAd {pad if pad.startswith('*') else '*' + SYM.get(nph, nph)} ({label})"
            else:
                head = f"{label} > PAd {pad}"
            printed = " > ".join(x for x in (head, sub) if x) + f" > {name} {cell}"
            # what the row falls back on when the intermediate line has no phoneme for it
            back = dict(par=nph, plect="padm", derivation="") if direct else dict(par=poc[0], plect="poc",
                                                                                  derivation="composed")
            items = cells(cell)
            listed = {it["pos"] for it in items if it["pos"]}
            spec = imap[i]
            for it in items:
                child = to_ipa(it["letters"])
                notes = []
                if ROUND in it["marks"]:
                    notes.append("Superscript o: with rounding of the adjacent vowel.")
                if RAISE in it["marks"]:
                    notes.append("Superscript i: with raising of the following vowel.")
                if LOW in it["marks"]:
                    notes.append("Low tone on the following vowel.")
                alts = []
                for a in it["alts"]:
                    x = to_ipa(a)
                    if x != child and x not in alts:
                        alts.append(x)
                if alts:
                    notes.append("Alternates with " + ", ".join(alts) + " in the same environments (Ross's comma).")
                sf = it["letters"] if it["letters"] not in (child, "0") else ""
                # the phoneme(s) of the intermediate line that this reflex continues
                over = next((v for c, v in spec.get("cond", {}).items() if c in it["cond"]), None)
                if over:
                    targets = {over: None}
                elif spec.get("nonzero") and child != "∅":
                    targets = {spec["nonzero"]: None}
                elif it["pos"]:
                    targets = {spec[it["pos"]]: None}
                elif spec.get("only"):
                    targets = {spec[spec["only"]]: [spec["only"]]}
                else:
                    rest = [p for p in "imf" if p not in listed] or list("imf")
                    targets = {}
                    for p in rest:
                        targets.setdefault(spec[p], []).append(p)
                    for x, ps in list(targets.items()):
                        own = [p for p in "imf" if spec[p] == x]
                        if len(targets) == 1 or (x not in (LOST, UNK) and set(own) <= set(ps)
                                                 and not any(spec[p] not in (x, LOST, UNK) for p in ps)):
                            pass
                        if set(own) <= set(ps) and x not in (LOST, UNK):
                            targets[x] = None     # every position this phoneme has: no need to name them
                        elif len(targets) == 1:
                            targets[x] = None
                for x, ps in targets.items():
                    env = env_of(it, ps, penv)
                    if x in (LOST, UNK):
                        if x == LOST and child == "∅" and not it["marks"]:
                            stats["skipped"] += 1     # lost in the intermediate stage already: nothing to state
                            continue
                        why = (f"Ross's {abbr} line has zero here" if x == LOST else f"Ross gives no {abbr} value")
                        put(lid, back["par"], child, env, page, printed,
                            " ".join(notes + [f"{why}: stated against "
                                              f"{'Proto-Admiralty' if back['plect'] == 'padm' else 'POC'}."]),
                            sf, back["derivation"], back["plect"])
                        stats["kept"] += 1
                    else:
                        put(lid, x, child, env, page, printed, " ".join(notes), sf)
                        stats["node"] += 1
    start += n
assert start == len(R.SPEC)

# ---------------------------------------------------------------- PAd > PWAd, PAd > PEAd (the table's own lines)
P = {i: R.SPEC[i] for i in range(len(R.SPEC))}


def line(node, col, par, child, env="elsewhere", note="", plect="", derivation=""):
    label, poc, nph, grade, penv, pad, pwad, pead = P[col]
    val = pwad if node == "pwad" else pead
    abbr = "PWAd" if node == "pwad" else "PEAd"
    head = (f"PAd {pad if pad.startswith('*') else '*' + SYM.get(nph, nph)} ({label})" if nph is not None
            else f"{label} > PAd {pad}")
    page = next(pg for (n, pg), lo in zip(R.PAGES, [0, 6, 11, 18, 23]) if lo <= col < lo + n)
    put(node, par, child, env, page, f"{head} > {abbr} {val}", note, "", derivation, plect)


PAREN = "Ross puts the value in parentheses."
GR = "Ross marks this line '{}'."
for node, rows in (("pwad", [
        (0, "p", "f", "elsewhere", GR.format("secondary oral")), (1, "ᵐp", "p", f"#_ ({NAS})", ""),
        (1, "ᵐp", "f", f"#_u ({NAS})", ""), (2, "b", "b"), (3, "m", "m"), (4, "w", "w"), (5, "mʷ", "mʷ"),
        (6, "t", "t"), (7, "ⁿt", "t", f"#_ ({NAS})", PAREN), (8, "r", "x", "elsewhere", GR.format("secondary oral")),
        (9, "dr", "r", f"#_ ({NAS})", "The secondary nasal grade of POC *r, which merged with PAd *dr."),
        (10, "dr", "r"), (15, "l", "l"), (16, "n", "n"), (17, "ñ", "ñ"), (18, "s", "s", "fortis grade", ""),
        (19, "ⁿs", "ⁿs", f"#_ ({NAS})", ""), (20, "s", "z", "V_V (lenis grade)", ""), (21, "c", "c", "V_V", ""),
        (22, "j", "s"), (23, "y", "y"), (24, "k", "∅"), (24, "k", "h", "a_a", ""),
        (25, "ᵑk", "∅", f"#_ ({NAS})", PAREN), (26, "ɡ", "∅"), (26, "ɡ", "k", "_#", ""), (27, "ŋ", "ŋ"),
        (28, "q", "∅"), (28, "q", "h", "a_a", ""),
        (12, "R", "∅", "#_", "", "poc", "composed"), (12, "R", "h", "a_a", "", "poc", "composed")]),
                   ("pead", [
        (0, "p", "p", "#_", ""), (0, "p", "f", "V_V", ""), (0, "p", "p", "_#", ""),
        (1, "ᵐp", "p", f"#_ ({NAS})", PAREN), (2, "b", "p"), (3, "m", "m"), (4, "w", "w"), (5, "mʷ", "mʷ"),
        (6, "t", "t", "elsewhere", GR.format("secondary oral")), (7, "ⁿt", "ⁿt", f"#_ ({NAS})", ""),
        (8, "r", "r", "elsewhere", GR.format("secondary oral")),
        (9, "dr", "dr", f"#_ ({NAS})", "The secondary nasal grade of POC *r, which merged with PAd *dr."),
        (10, "dr", "dr"), (15, "l", "l"), (16, "n", "n"), (17, "ñ", "ñ"),
        (18, "s", "s", "elsewhere", GR.format("secondary oral")), (19, "ⁿs", "c", f"#_ ({NAS})", ""),
        (21, "c", "r", "V_V", ""), (22, "j", "c"), (23, "y", "∅", "#_", ""), (23, "y", "y", "V_V", ""),
        (24, "k", "∅"), (24, "k", "k", "_#", GR.format("secondary oral")), (25, "ᵑk", "k", f"#_ ({NAS})", ""),
        (26, "ɡ", "ɡ", "V_V", ""), (27, "ŋ", "ŋ"), (28, "q", "q", "#_", ""), (28, "q", "∅", "V_V", ""),
        (12, "R", "R", "_a", "", "poc", "composed"), (13, "R", "R", "_o", "", "poc", "composed"),
        (14, "R", "∅", "_[i,u]", "", "poc", "composed")])):
    for r in rows:
        line(node, *r)

# ---------------------------------------------------------------- replace the rows
lids = {v[0]: R.GROUP[n] for n, v in R.LECTS.items() if R.GROUP[n] != "SM"}
old = [r for r in T.rows(C, decision=DEC) if r["child_lect_id"] in lids]
assert len(old) == 985 + 99 - len([r for r in T.rows(C, decision=DEC) if r["child_lect_id"] in ("muss1246", "teni1244")]), len(old)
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
T.add(L, id="pwad", name="Proto-Western Admiralty", alt_names="PWAd;Proto Western Admiralties", type="proto-language",
      glottocode="west2532", parent_id="padm",
      notes="Ross's (1988: 321-325, Table 36) PWAd, the ancestor of Wuvulu-Aua, Seimat and Kaniet (his Western "
            "Admiralties family, pp. 315-320; Glottolog's Western Admiralty Islands). Its consonants are the "
            "reflexes of his PWAd line; no vowels are tabulated. A node since 20 December 2026 (decision "
            "ross1988-adm, reverted by the user: 'PEAd and PWAd as nodes').")
T.add(L, id="pead", name="Proto-Eastern Admiralty", alt_names="PEAd;Proto Eastern Admiralties", type="proto-language",
      glottocode="east2459", parent_id="padm",
      notes="Ross's (1988: 321-325, Table 36) PEAd, the ancestor of the languages of Manus and the islands to its "
            "south-east (his Eastern Admiralties family, pp. 315-320; Glottolog's Eastern Admiralty Islands). Its "
            "consonants are the reflexes of his PEAd line; no vowels are tabulated. A node since 20 December 2026 "
            "(decision ross1988-adm, reverted by the user: 'PEAd and PWAd as nodes').")
T.add(L, id="st-matthias", name="St Matthias", alt_names="St. Matthias;St Matthias family", type="group",
      glottocode="stma1240", parent_id="poc",
      notes="Ross's (1988: 315-320) St Matthias family: Mussau and Tench (Tenis). A group with no proto-language: "
            "their rows are composed from POC (the user's comment on decision ross1988-adm-lects: 'accept St. "
            "Matthias group').")
for i in ("muss1246", "teni1244"):
    l = T.lect(i)
    assert l["parent_id"] == "poc" and not l["tree_parent"]
    T.set(l, tree_parent="st-matthias")
moved = 0
for l in T.rows(L, parent_id="padm"):
    if l["id"] in ("pwad", "pead"):
        continue
    g = lids.get(l["id"]) or ("W" if l["id"] == "wuvu1239" else "E" if l["id"] in R.NODES else None)
    assert g, l["id"]
    T.set(l, parent_id=NODE[g][0])
    if l["id"] in lids:
        T.append_note(l, f"Since 20 December 2026 the rows are stated against {'Proto-Western' if g == 'W' else 'Proto-Eastern'} "
                         "Admiralty, Ross's intermediate reconstruction (decision ross1988-adm).")
    moved += 1
for r in T.rows(C, child_lect_id="loni1238", source_id="lynch2002h"):
    assert not r["parent_lect_id"]
    T.set(r, parent_lect_id="padm")
    T.append_note(r, "Stated against Proto-Admiralty (parent_lect_id): Loniu's parent is Proto-Eastern Admiralty "
                     "since 20 December 2026.")
for node in ("pwad", "pead"):
    T.add("notation_map", lect_id=node, system="canonical", source_id=S, page="321-325",
          notes="Ross's symbols in the sheet's Oceanic spelling (mw as mʷ, g as ɡ, nt- as ⁿt, ns- as ⁿs).")
pa = T.lect("padm")
T.append_note(pa, "Its daughters are Proto-Western Admiralty and Proto-Eastern Admiralty, with the rows of the "
                  "PWAd and PEAd lines of Ross's (1988) Table 36 (decision ross1988-adm).")

# ---------------------------------------------------------------- decisions
d = T.one(D, id="ross1988-adm")
assert d["status"] == "reverted"
T.set(d, applied=f"2026-12-20: pwad and pead are nodes under padm with {sum(1 for r in new.values() if r['child_lect_id'] in ('pwad', 'pead'))} "
                 f"rows from Ross's PWAd and PEAd lines; the 31 Admiralties varieties are restated against them "
                 f"({stats['node']} reflexes), {stats['kept']} reflexes stay against Proto-Admiralty or POC where "
                 f"the intermediate line has zero or no value, and {stats['skipped']} zero reflexes of a phoneme "
                 "already lost in PWAd or PEAd are no longer rows")
d2 = T.one(D, id="ross1988-adm-lects")
T.append_note(d2, "20 December 2026: the user's comment carried out. Group St Matthias (stma1240) holds Mussau and "
                  "Tenis; the Admiralties lects are under Proto-Western Admiralty (west2532) or Proto-Eastern "
                  "Admiralty (east2459), both under Proto-Admiralty.")

import csv  # noqa: E402
arch = Path(__file__).resolve().parents[3] / "data" / "migrations" / "decisions_2026_12_20_adm_removed.csv"
with open(arch, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=T.header[C], lineterminator="\n")
    w.writeheader()
    w.writerows(removed)
for tab, s in T.write(OUT).items():
    if any(s.values()):
        print(f"{tab}: {s['modified']} modified in place, {s['deleted']} deleted, {s['appended']} appended")
print(f"rows: {same} unchanged, {changed} changed in place, {len(removed)} removed, {len(new)} new; lects moved {moved}")
print(stats)
