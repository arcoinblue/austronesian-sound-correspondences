"""Restating the cells of Ross's (1988) tables against an intermediate reconstruction that has become a node.

The method of apply4_adm.py, apply7_nws.py and apply8_pcp.py as a library, for the North New Guinea tables. A
column has a spec: the phoneme of the intermediate line by position (i, m, f), and optionally
  only      the one position the phoneme has (an unhyphenated reflex is read as that position);
  vowel     {vowel: phoneme}: the line has another phoneme (or LOST) before that vowel;
  cond      {text: phoneme}: a condition printed in the cell that names another phoneme of the line;
  nonzero   the phoneme of every reflex that is not zero; zero_lost: a zero reflex continues the line's zero;
  byreflex  {reflex: phoneme}: the line has two values and the reflex shows which.
LOST: the line has zero; UNK: the line gives no value. A reflex with no phoneme of the line behind it is stated as
before (composed from POC, named in parent_lect_id), unless it is a zero after a zero.
"""
import csv, hashlib, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "five_sources_2026_11_24"))
from ross1988_lib import cells, to_ipa, combine, POS_ENV, ROUND, RAISE, LOW, VOWELS  # noqa: E402

LOST, UNK = "LOST", "UNK"


def A(x, **kw):
    return dict(i=x, m=x, f=x, **kw)


class Restate:
    def __init__(self, source, decision, locator):
        self.S, self.DEC, self.LOC = source, decision, locator
        self.new, self.bykey = {}, {}
        self.stats = dict(node=0, kept=0, skipped=0)

    def put(self, lect, par, child, env, page, printed, notes="", sf="", derivation="", plect="", unknown=False):
        k = (lect, par, child, env, plect)
        if k in self.bykey:
            r = self.bykey[k]
            if printed not in r["as_printed"]:
                r["as_printed"] += "; " + printed
                if page not in r["page"]:
                    r["page"] += ", " + page
            if notes and notes not in r["notes"]:
                r["notes"] = (r["notes"] + " " + notes).strip()
            return r
        i = "c" + hashlib.sha1("|".join([lect, par, child, env, "regular", self.S, page, printed]).encode()).hexdigest()[:10]
        assert i not in self.new, i
        self.new[i] = self.bykey[k] = dict(
            id=i, child_lect_id=lect, parent_phoneme=par, child_phoneme=child, environment=env, status="regular",
            source_id=self.S, page=page, notes=notes.strip(), derivation=derivation, as_printed=printed,
            source_form=sf, locator=self.LOC, decision=self.DEC, parent_lect_id=plect,
            conditioning="unknown" if (unknown or "conditions unknown" in env) else "")
        return self.new[i]

    @staticmethod
    def _env(item, positions, extras, cond=None):
        c = item["cond"] if cond is None else cond
        if positions is None:
            env = combine(item["pos"], c)
        else:
            base = ", ".join(POS_ENV[p] for p in "imf" if p in positions)
            env = base if not c else (combine(positions[0], c) if len(positions) == 1 else f"{base}, {c}")
        if item["unknown"]:
            env = env + ", conditions unknown" if env != "elsewhere" else "conditions unknown"
        if extras:
            env = ", ".join(extras) if env == "elsewhere" else f"{env} ({', '.join(extras)})"
        return env

    def cell(self, lid, name, cell, printed, page, spec, back, abbr, extras=(), back_extras=(), ipa=None):
        """back: dict(pars=[...], plect, derivation, where) for a reflex the line has no phoneme for."""
        items = cells(cell)
        listed = {it["pos"] for it in items if it["pos"]}
        for it in items:
            child = to_ipa(it["letters"], ipa)
            notes = []
            if len(child) > 1 and child[0] in VOWELS and child[1:] and child[1] not in VOWELS:
                notes.append(f"Printed {it['letters']}: the consonant follows an {child[0]}.")
                child = child[1:]
            if child not in ("∅",) and len(child) > 1 and child[-1] in VOWELS and child[0] not in VOWELS and \
                    not child.startswith(("ⁿ", "ᵐ", "ᵑ")):
                notes.append(f"Printed {it['letters']}: followed by {child[-1]}.")
                child = child[:-1]
            if ROUND in it["marks"]:
                notes.append("Superscript o: with rounding of the adjacent vowel.")
            if RAISE in it["marks"]:
                notes.append("Superscript i: with raising of the following vowel.")
            if LOW in it["marks"]:
                notes.append("Low tone on the following vowel.")
            alts = [x for x in dict.fromkeys(to_ipa(a, ipa) for a in it["alts"]) if x != child]
            if alts:
                notes.append("Alternates with " + ", ".join(alts) + " in the same environments (Ross's comma).")
            sf = it["letters"] if it["letters"] not in (child, "0") else ""
            if spec.get("zero_lost") and child == "∅":
                self.stats["skipped"] += 1
                continue
            pos = it["pos"] or spec.get("only")
            targets = []      # (phoneme, positions or None, condition or None)
            over = next((v for c, v in spec.get("cond", {}).items() if c in it["cond"]), None)
            m = re.fullmatch(r"(\*?)_(\*?)\[?([aeiou](?:,[aeiou])*)\]?(#?)", it["cond"].replace(" ", "")) if spec.get("vowel") else None
            if over:
                targets.append((over, None, None))
            elif spec.get("byreflex") and child in spec["byreflex"]:
                targets.append((spec["byreflex"][child], None, None))
            elif spec.get("nonzero") and child != "∅":
                targets.append((spec["nonzero"], None, None))
            elif m and pos:
                groups = {}
                for v in m.group(3).split(","):
                    groups.setdefault(spec["vowel"].get(v, spec[pos]), []).append(v)
                for x, vs in groups.items():
                    c = "_" + m.group(2) + (vs[0] if len(vs) == 1 else "[" + ",".join(vs) + "]") + m.group(4)
                    targets.append((x, [pos] if not it["pos"] else None, c))
            elif pos:
                targets.append((spec[pos], [pos] if not it["pos"] else None, None))
            else:
                rest = [p for p in "imf" if p not in listed] or list("imf")
                g = {}
                for p in rest:
                    g.setdefault(spec[p], []).append(p)
                for x, ps in g.items():
                    own = [p for p in "imf" if spec[p] == x]
                    whole = (set(own) <= set(ps) and x not in (LOST, UNK)) or len(g) == 1
                    targets.append((x, None if whole else ps, None))
            for x, ps, c in targets:
                if x in (LOST, UNK):
                    if x == LOST and child == "∅" and not it["marks"]:
                        self.stats["skipped"] += 1
                        continue
                    why = f"Ross's {abbr} line has zero here" if x == LOST else f"Ross gives no {abbr} value"
                    env = self._env(it, ps, list(extras) + list(back_extras), c)
                    for par in back["pars"]:
                        self.put(lid, par, child, env, page, printed,
                                 " ".join(notes + [f"{why}: {back['where']}."]), sf, back["derivation"],
                                 back["plect"], it["unknown"])
                    self.stats["kept"] += 1
                else:
                    self.put(lid, x, child, self._env(it, ps, extras, c), page, printed, " ".join(notes), sf, "", "",
                             it["unknown"])
                    self.stats["node"] += 1

    def finish(self, T, old, archive):
        """Replace the old rows by the new ones: same id = changed in place; returns counts."""
        C = "correspondences"
        removed, same, changed = [], 0, 0
        for r in old:
            if r["id"] in self.new:
                nr = self.new.pop(r["id"])
                if any(r[k] != v for k, v in nr.items()):
                    T.set(r, **nr)
                    changed += 1
                else:
                    same += 1
            else:
                removed.append({k: v for k, v in r.items() if not k.startswith("_")})
                T.delete(r)
        ids = {r["id"] for r in T.rows(C)}
        for i, nr in self.new.items():
            assert i not in ids, i
            T.add(C, **nr)
        with open(archive, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=T.header[C], lineterminator="\n")
            w.writeheader()
            w.writerows(removed)
        return dict(same=same, changed=changed, removed=len(removed), new=len(self.new))
