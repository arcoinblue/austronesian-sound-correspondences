"""Decision ross1988-nws (reverted) with the user's comment on ross1988-ppt ('add all intermediate nodes unless
contradictory'): Ross (1988), Table 32 (pp. 219-222), the North-West Solomonic group.

    python3 tools/batch_scripts/decisions_2026_12_20/apply7_nws.py cldf /tmp/out   # then copy /tmp/out/*.csv to cldf/

The table is in tools/batch_scripts/ross1988_2026_11_26b/ross1988_t32.py; p. 221 was looked at again for the PYS
line. Proto-North-West Solomonic (pnwsol) becomes a node under POc (listed under the Meso-Melanesian linkage), with
Proto-Nehan-North Bougainville (pnn), Proto-Choiseul (pch), Proto-New Georgia (pnge) and Proto-Ysabel (pys) under it,
each with the rows of Ross's own line. Every language is restated against the line printed above it: the Nehan and
North Bougainville languages against PNN, the Piva/Banoni and Mono-Alu/Torau languages against PNS, and so on. The
method is that of apply4_adm.py.
"""
import csv, hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "reverts_2026_11_23"))
sys.path.insert(0, str(HERE.parent / "five_sources_2026_11_24"))
sys.path.insert(0, str(HERE.parent / "ross1988_2026_11_26b"))
from lib import Tables  # noqa: E402
from ross1988_lib import cells, to_ipa, POS_ENV, ROUND, RAISE, LOW  # noqa: E402
import ross1988_t32 as R  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
T = Tables(SRC)
C, L, D = "correspondences", "lects", "decisions"
S, DEC, LOC = "ross1988", "ross1988-nws", "Table 32"
LOST, UNK = "LOST", "UNK"


def A(x, **kw):
    return dict(i=x, m=x, f=x, **kw)


YM = dict(i=LOST, m="y", f="y")
# column -> phoneme of the line printed above the language, by position (see apply4_adm.py). zero_lost: a zero
# reflex continues the zero of the line; byreflex: the line has two values and the reflex shows which.
COMMON = {0: A("p", only="i"), 2: A("b"), 3: A(LOST), 4: A("m"), 5: A(UNK), 6: A("t"), 7: A("d"), 8: A("n"),
          10: A("l"), 11: A("r"), 16: A("k"), 20: A("ɡ"), 21: A("ŋ")}
MAPS = {
    "pnwsol": {**COMMON, **{1: A("v"), 9: A("ñ"), 12: A("s"), 13: A("s"), 14: A("j"), 15: YM, 17: A("ɣ"), 18: A("q"),
                           19: A("q")}},
    "pnn": {**COMMON, **{1: A("v"), 9: A("n"), 12: A("s"), 13: A("s"), 14: A("d"), 15: A(LOST), 17: A(LOST),
                           18: A(LOST), 19: A("q")}},
    "pch": {**COMMON, **{1: A("v"), 9: A("n"), 12: A("s"), 13: dict(i=LOST, m="j", f=LOST, zero_lost=True),
                           14: A("j"), 15: dict(i=UNK, m="z", f="z"), 17: A("ɣ"), 18: A("q"), 19: A("k", only="m")}},
    "pnge": {**COMMON, **{1: A("v"), 9: A("ñ"), 12: A("h"), 13: A("s"), 14: A("j"), 15: YM, 17: A("ɣ"),
                            18: A("q"), 19: A("k", only="m")}},
    # PYS fortis '*s-; *-h-': every Ysabel language has s in the fortis column and -h- in the lenis one, so the
    # fortis cells continue *s and the lenis cells *h.
    "pys": {**COMMON, **{1: A("f"), 5: A("m"), 9: A("ñ"), 11: A("r", byreflex={"l": "l"}), 12: A("s"),
                           13: A("h"), 14: A("j"), 15: dict(i=LOST, m="j", f="j", penv="from POC *y"), 17: A("ɣ"),
                           18: A("q"), 19: A("k", only="m")}},
}
NODE = {"NN": "pnn", "NN2": "pnn", "NS": "pnwsol", "CH": "pch", "NGe": "pnge", "YS": "pys"}
ABBR = {"pnwsol": "PNS", "pnn": "PNN", "pch": "PCH", "pnge": "PNGe", "pys": "PYS"}
NAME = {"pnwsol": "Proto-North-West Solomonic", "pnn": "Proto-Nehan-North Bougainville", "pch": "Proto-Choiseul",
        "pnge": "Proto-New Georgia", "pys": "Proto-Ysabel"}
COLS = R.cols()

new, bykey = {}, {}


def cid(lect, par, child, env, page, printed):
    return "c" + hashlib.sha1("|".join([lect, par, child, env, "regular", S, page, printed]).encode()).hexdigest()[:10]


def put(lect, par, child, env, page, printed, notes="", sf="", derivation="", plect=""):
    k = (lect, par, child, env, plect)
    if k in bykey:
        r = bykey[k]
        if printed not in r["as_printed"]:
            r["as_printed"] += "; " + printed
            if page not in r["page"]:
                r["page"] += ", " + page
        if notes and notes not in r["notes"]:
            r["notes"] = (r["notes"] + " " + notes).strip()
        return
    i = cid(lect, par, child, env, page, printed)
    assert i not in new, i
    new[i] = bykey[k] = dict(
        id=i, child_lect_id=lect, parent_phoneme=par, child_phoneme=child, environment=env, status="regular",
        source_id=S, page=page, notes=notes.strip(), derivation=derivation, as_printed=printed, source_form=sf,
        locator=LOC, decision=DEC, parent_lect_id=plect,
        conditioning="unknown" if "conditions unknown" in env else "")


def env_of(item, positions, extras):
    if positions is None:
        env = item["env"]
    else:
        base = ", ".join(POS_ENV[p] for p in "imf" if p in positions)
        env = base if not item["cond"] else f"{base}, {item['cond']}"
    if item["unknown"]:
        env = env + ", conditions unknown" if env != "elsewhere" else "conditions unknown"
    if extras:
        env = ", ".join(extras) if env == "elsewhere" else f"{env} ({', '.join(extras)})"
    return env


stats = dict(node=0, kept=0, skipped=0)
start = 0
for (n, page), block in zip(R.PAGES, R.BLOCKS):
    rows = {}
    for line in block.splitlines():
        parts = [x.strip() for x in line.split("|")]
        assert len(parts) == n + 1, (page, parts[0])
        rows[parts[0]] = parts[1:]
    assert list(rows) == list(R.CHAIN), page
    for name, cellrow in rows.items():
        lid = R.LECTS[name][0]
        extra = R.LECT_IPA.get(lid)
        node = NODE[R.CHAIN[name]]
        for k, cell in enumerate(cellrow):
            i = start + k
            col = COLS[i]
            spec = MAPS[node][i]
            proto = col["proto"][R.CHAIN[name]]
            printed = f"{col['label']} > " + (f"{proto} > " if proto else "") + f"{name} {cell}"
            items = cells(cell)
            listed = {it["pos"] for it in items if it["pos"]}
            extras = []
            if col.get("penv"):
                extras.append(col["penv"])
            if spec.get("penv"):
                extras.append(spec["penv"])
            # one *s in PNS and PNN: the grade is named where the language keeps the two apart (Nehan)
            if i in (12, 13) and node in ("pnwsol", "pnn") and cells(cellrow[13 - start] if 13 - start < len(cellrow) else ""):
                extras.append(col["grade"] + " grade")
            for it in items:
                child = to_ipa(it["letters"], extra)
                notes = []
                if ROUND in it["marks"]:
                    notes.append("Superscript o: with rounding of the adjacent vowel.")
                if RAISE in it["marks"]:
                    notes.append("Superscript i: with raising of the following vowel.")
                if LOW in it["marks"]:
                    notes.append("Low tone on the following vowel.")
                alts = []
                for a in it["alts"]:
                    x = to_ipa(a, extra)
                    if x != child and x not in alts:
                        alts.append(x)
                if alts:
                    notes.append("Alternates with " + ", ".join(alts) + " in the same environments (Ross's comma).")
                sf = it["letters"] if it["letters"] not in (child, "0") else ""
                if spec.get("zero_lost") and child == "∅":
                    stats["skipped"] += 1
                    continue
                if spec.get("byreflex") and child in spec["byreflex"]:
                    targets = {spec["byreflex"][child]: None}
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
                        if (set(own) <= set(ps) and x not in (LOST, UNK)) or len(targets) == 1:
                            targets[x] = None
                for x, ps in targets.items():
                    env = env_of(it, ps, extras)
                    if x in (LOST, UNK):
                        if x == LOST and child == "∅" and not it["marks"]:
                            stats["skipped"] += 1
                            continue
                        why = (f"Ross's {ABBR[node]} line has zero here" if x == LOST
                               else f"Ross gives no {ABBR[node]} value")
                        for par in col["poc"]:      # as before: composed from POC
                            grade = [col["grade"] + " grade"] if col.get("grade") else []
                            put(lid, par, child, env_of(it, ps, extras + grade), page, printed,
                                " ".join(notes + [f"{why}: composed from POC."]), sf, "composed", "poc")
                        stats["kept"] += 1
                    else:
                        put(lid, x, child, env, page, printed, " ".join(notes), sf)
                        stats["node"] += 1
    start += n
assert start == len(R.SPEC)

# ---------------------------------------------------------------- the lines themselves
PAGE = {}
lo = 0
for n, pg in R.PAGES:
    for i in range(lo, lo + n):
        PAGE[i] = pg
    lo += n
VAL = {"pnwsol": 4, "pnn": 5, "pch": 6, "pnge": 7, "pys": 8}
F, LN, FIN = "fortis grade", "lenis grade", "POC-final"


def line(node, col, par, child, env="elsewhere", note="", plect="", derivation=""):
    sp = R.SPEC[col]
    printed = f"{sp[0]} > PNS {sp[4]}" if sp[4] else sp[0]
    if node != "pnwsol":
        printed += f" > {ABBR[node]} {sp[VAL[node]]}"
    put(node, par, child, env, PAGE[col], printed, note, "", derivation, plect)


for col, par, child, *rest in [
        (0, "p", "p", f"#_ ({F})"), (1, "p", "v", LN), (2, "b", "b"), (3, "w", "∅"), (4, "m", "m"), (6, "t", "t"),
        (7, "d", "d"), (7, "dr", "d"), (8, "n", "n"), (9, "ñ", "ñ"), (10, "l", "l"), (11, "r", "r"), (11, "R", "r"),
        (12, "s", "s"), (12, "c", "s"), (14, "j", "j"), (15, "y", "∅", "#_"), (15, "y", "y", "V_V"),
        (16, "k", "k", F), (17, "k", "ɣ", LN), (18, "q", "q"), (20, "ɡ", "ɡ"), (21, "ŋ", "ŋ")]:
    line("pnwsol", col, par, child, *rest)
bykey[("pnwsol", "q", "q", "elsewhere", "")]["notes"] = "Also word-finally in POC, where PNS has medial *-q- (the column POC *-q, p. 222)."
SAME = [(0, "p", "p", "#_"), (2, "b", "b"), (4, "m", "m"), (6, "t", "t"), (7, "d", "d"), (8, "n", "n"), (10, "l", "l"),
        (16, "k", "k"), (20, "ɡ", "ɡ"), (21, "ŋ", "ŋ")]
LINES = {
    "pnn": SAME + [(1, "v", "v"), (9, "ñ", "n"), (11, "r", "r"), (12, "s", "s"), (14, "j", "d"), (15, "y", "∅"),
                   (17, "ɣ", "∅"), (18, "q", "∅"), (19, "q", "q", f"_# ({FIN})")],
    "pch": SAME + [(1, "v", "v"), (9, "ñ", "n"), (11, "r", "r"), (12, "s", "s", F), (13, "s", "∅", f"#_ ({LN})"),
                   (13, "s", "j", f"V_V ({LN})", "Alternates with ∅ in the same environments (Ross's comma)."),
                   (13, "s", "∅", f"V_V ({LN})", "Alternates with j in the same environments (Ross's comma)."),
                   (14, "j", "j"), (15, "y", "z", "V_V"), (17, "ɣ", "ɣ"), (18, "q", "q"), (19, "q", "k", FIN)],
    "pnge": SAME + [(1, "v", "v"), (9, "ñ", "ñ"), (11, "r", "r"), (12, "s", "h", F), (13, "s", "s", LN), (14, "j", "j"),
                    (15, "y", "y", "V_V"), (17, "ɣ", "ɣ"), (18, "q", "q"), (19, "q", "k", FIN)],
    "pys": SAME + [(1, "v", "f"), (9, "ñ", "ñ"),
                   (11, "r", "r", "elsewhere", "Alternates with l in the same environments (Ross's comma)."),
                   (11, "r", "l", "elsewhere", "Alternates with r in the same environments (Ross's comma)."),
                   (12, "s", "s", f"#_ ({F})"), (12, "s", "h", f"V_V ({F})"), (13, "s", "h", LN), (14, "j", "j"),
                   (15, "y", "j", "V_V"), (17, "ɣ", "ɣ"), (18, "q", "q"), (19, "q", "k", FIN),
                   (5, "mʷ", "m", "elsewhere", "Ross gives no PNS value: composed from POC.", "poc", "composed")],
}
for node, rows in LINES.items():
    for r in rows:
        line(node, *r)

# ---------------------------------------------------------------- replace the rows
lids = {v[0]: NODE[R.CHAIN[n]] for n, v in R.LECTS.items()}
old = [r for r in T.rows(C, decision=DEC)]
assert len(old) == 852 and all(r["child_lect_id"] in lids for r in old), len(old)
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
GC = {"pnwsol": "nort3225", "pnn": "neha1246", "pch": "choi1242", "pnge": "newg1239", "pys": "sant1458"}
WHO = {"pnwsol": "the ancestor of the North-West Solomonic group (pp. 213-217, Figure 10); the Piva/Banoni and "
              "Mono-Alu/Torau languages are stated against it directly",
       "pnn": "the ancestor of his Nehan/North Bougainville network", "pch": "the ancestor of his Choiseul family",
       "pnge": "the ancestor of his New Georgia family", "pys": "the ancestor of his Santa Ysabel family"}
for node in ("pnwsol", "pnn", "pch", "pnge", "pys"):
    T.add(L, id=node, name=NAME[node], alt_names=ABBR[node], type="proto-language", glottocode=GC[node],
          parent_id="poc" if node == "pnwsol" else "pnwsol", tree_parent="mm" if node == "pnwsol" else "",
          notes=f"Ross's (1988: 219-222, Table 32) {ABBR[node]}, {WHO[node]}. Its consonants are the reflexes of his "
                f"{ABBR[node]} line; no vowels are tabulated. Glottocode of the Glottolog 5.4 clade with the same "
                "members. A node since 20 December 2026 (decision ross1988-nws, reverted by the user; his comment "
                "on ross1988-ppt: 'add all intermediate nodes unless contradictory').")
    T.add("notation_map", lect_id=node, system="canonical", source_id=S, page="219-222",
          notes="Ross's symbols in the sheet's Oceanic spelling (g as ɡ).")
for i, node in lids.items():
    l = T.lect(i)
    assert l["parent_id"] == "poc" and l["tree_parent"] in ("mm", ""), i
    T.set(l, parent_id=node, tree_parent="")
    T.append_note(l, f"Since 20 December 2026 the rows are stated against {NAME[node]}, the reconstruction Ross "
                     "prints above the language (decision ross1988-nws).")

d = T.one(D, id=DEC)
assert d["status"] == "reverted"
nl = sum(1 for r in bykey.values() if r["child_lect_id"] in NAME)
T.set(d, applied=f"2026-12-20: pnwsol, pnn, pch, pnge and pys are nodes (pnwsol under POc, the others under pnwsol) with {nl} "
                 f"rows from Ross's own lines; the 31 varieties are restated against the line above them "
                 f"({stats['node']} reflexes), {stats['kept']} reflexes stay composed from POC where the line has "
                 f"zero or no value, and {stats['skipped']} zero reflexes of a phoneme the line has already lost "
                 "are no longer rows")
arch = Path(__file__).resolve().parents[3] / "data" / "migrations" / "decisions_2026_12_20_nws_removed.csv"
with open(arch, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=T.header[C], lineterminator="\n")
    w.writeheader()
    w.writerows(removed)
for tab, s in T.write(OUT).items():
    if any(s.values()):
        print(f"{tab}: {s['modified']} modified in place, {s['deleted']} deleted, {s['appended']} appended")
print(f"rows: {same} unchanged, {changed} changed in place, {len(removed)} removed, {len(new)} new")
print(stats)
