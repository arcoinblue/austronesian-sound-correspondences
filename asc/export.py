"""Writing the site's data files and the generated part of STATUS.md."""
from __future__ import annotations

import hashlib
import json
import re
import shutil
from collections import Counter
from pathlib import Path

from .schema import *  # noqa: F401,F403
from .schema import implied_ipa
from .derive import lect_files, index_json, sources_json, sources_full_json, edge
from .geo import reference_coordinates


def site_files(D):
    """{path under data/: record} for every file the site reads."""
    out, lites = {}, {}
    for L in D["lects"]:
        lite, files = lect_files(L, D)
        lites[L] = lite
        out[f"{L}.json"] = lite
        out.update(files)
    out["index.json"] = index_json(D, lites)
    out["sources.json"] = sources_json(D)
    out["sources_full.json"] = sources_full_json(D)
    out["segments.json"] = segments_json(D, lites)
    out["map.json"] = map_json(D, lites)
    out["changes.json"] = changes_json(D, lites)
    return out


def map_json(D, lites, reference=None):
    """Where the lects are spoken, for the map over the lect list (fetched by that page only).

    "points" has one [lect id, latitude, longitude] for every attested lect with a page of
    its own and a known place: its own coordinates (lects.latitude, lects.longitude), else
    Glottolog's for its glottocode (reference/glottolog_coordinates.csv), and then a fourth
    item 1 marks the place as Glottolog's. Reconstructed stages and tree nodes have no place."""
    reference = reference_coordinates() if reference is None else reference
    points = []
    for L, rec in D["lects"].items():
        if rec["type"] not in ("language", "dialect") or lites[L].get("node_only"):
            continue
        if rec.get("coordinates"):
            points.append([L, *rec["coordinates"]])
        elif rec.get("glottocode") in reference:
            points.append([L, *reference[rec["glottocode"]], 1])
    return {"points": points}


def segments_json(D, lites):
    """Every lect's inventory as its page shows it (the default system's
    phonemes), for the Segments page. The same phoneme recurs in hundreds of
    lects, so each distinct [ipa, url id, class, place, manner, voicing,
    rounding] is written once in "seg", and a lect's "p" lists indexes into it:
    a bare index, or [index, flags] with flags "i" implied, "m" marginal or
    doubtful. "nv": 1 marks a lect whose sources give the consonants only
    (vowels_stated false); the Frequency view leaves it out of the vowels' count. (On 26 Nov 2026 the file with every row written out passed
    1.5 MB and the deploy failed.)"""
    seg, where, out = [], {}, []
    for L in D["lects"]:
        lite = lites[L]
        ds = lite.get("default_system")
        rows = []
        for p in lite["phonemes"]:
            if ds and ds in p.get("absent_from", []):
                continue
            key = (p["ipa"], p["url_id"], p["class"], p["place"], p["manner"], p["voicing"], p["rounding"])
            if key not in where:
                where[key] = len(seg)
                seg.append(list(key))
            flags = ("i" if p.get("implied") else "") + ("m" if p.get("status") else "")
            rows.append([where[key], flags] if flags else where[key])
        if rows:
            rec = {"l": L, "st": lite.get("inventory_status", ""), "p": rows}
            if lite.get("vowels_stated") is False:
                rec["nv"] = 1
            out.append(rec)
    return {"seg": seg, "lects": out}


# The rows the Changes page lists: what a source states, against the stage it states it. A row
# restated against another stage (composed) and a retention the build assumes (implied-retention)
# are left out; a retention the source states (a row of its own, or its "unchanged unless listed":
# stated-retention) is in. (The user's choices of 24 Dec 2026.)
CHANGE_DERIVATIONS = {"as-stated", "stated-retention"}
CHANGE_STATUS = {"sporadic": "s", "loan-stratum": "b", "disputed": "d"}
ENV_ELSEWHERE = {"elsewhere", "unconditioned"}


def changes_json(D, lites):
    """Every stated step between a lect and its predecessor, for the Changes page (#/changes/),
    which groups the rows by change (*p > f) and searches them by segment, features and
    environment. One row per correspondence, as a list of indexes:

        [from, to, child lect, predecessor lect, environment, source, page, flags(, system)]

    "seg" has each distinct [symbol, class, place, manner, voicing, rounding] once (a phoneme
    as its own lect's inventory reads it: the same letter with another value is another entry),
    "lects", "env" and "src" the ids and strings the rows point into. An environment of "" is
    an unconditioned change: the lect's only reflex of that phoneme in its source, entered as
    "elsewhere" (as soleRows() of the site reads it). Flags: "r" a retention (see retained()
    below), "u" a retention generated from the source's statement that what it does not list is
    unchanged (always with "r"), "s" sporadic, "b" borrowed (loan-stratum), "d" disputed, "l" lexically
    conditioned, "k" conditions unknown, "f" one member of a fused cluster, "o" stated against
    a stage that is not the lect's predecessor. The system is there only for a phoneme of a
    reconstruction system other than the predecessor's default one (pan:c@Blust)."""
    feats = {}
    for lite in lites.values():
        for p in lite["phonemes"] + lite["stray_phonemes"] + [q for s in lite["systems"] for q in s["phonemes"]]:
            feats.setdefault(p["id"], p)
    tables = {k: ([], {}) for k in ("seg", "lects", "env", "src")}

    def idx(table, key):
        items, where = tables[table]
        if key not in where:
            where[key] = len(items)
            items.append(list(key) if isinstance(key, tuple) else key)
        return where[key]

    def seg(pid, symbol):
        p = feats.get(pid)
        return idx("seg", (symbol,) + (tuple(p.get(k, "") for k in ("class", "place", "manner", "voicing", "rounding"))
                                       if p else ("",) * 5))

    def retained(r):
        """The reflex is the predecessor's sound: the source says so (stated-retention), the symbol
        is the same, or it is the reconstruction's letter in IPA (*y > j) with the same place and
        manner. A letter of the reconstruction orthography (PROTO_ORTHO: *e a schwa, *j a velar)
        that the reflex's lect reads as another sound is a change, though the symbol is the same."""
        if r.get("derivation") == "stated-retention":
            return True
        old, new = feats.get(r["parent_phoneme_id"]), feats.get(r["child_phoneme_id"])
        value = lambda p: (p["place"], p["manner"])
        known = bool(old and new and all(x and x != UNKNOWN for x in value(old) + value(new)))
        if r["parent_phoneme"] == r["child_phoneme"]:
            letter = PROTO_ORTHO.get(r["parent_phoneme"])
            return not (known and letter and (old["class"],) + value(old) == letter[:3] and value(old) != value(new))
        return known and implied_ipa(r["parent_phoneme"], old) == r["child_phoneme"] and value(old) == value(new)

    reflexes = Counter((r["child_lect_id"], r["parent_phoneme_id"], r["source_id"]) for r in D["corrs"])
    rows = []
    for r in D["corrs"]:
        if (r.get("derivation") or "as-stated") not in CHANGE_DERIVATIONS or not r["child_phoneme"]:
            continue
        parent_lect, _, rest = r["parent_phoneme_id"].partition(":")
        system = rest.rpartition("@")[2] if "@" in rest else ""
        env = r["environment"]
        if env in ENV_ELSEWHERE and not r.get("fusion") \
                and reflexes[(r["child_lect_id"], r["parent_phoneme_id"], r["source_id"])] == 1:
            env = ""
        flags = ("r" if retained(r) else "") + ("u" if r.get("derivation") == "stated-retention" else "") \
            + CHANGE_STATUS.get(r["status"], "") + {"lexical": "l", "unknown": "k"}.get(r.get("conditioning"), "") \
            + ("f" if r.get("fusion") else "") + ("o" if r.get("other_predecessor") else "")
        row = [seg(r["parent_phoneme_id"], r["parent_phoneme"]), seg(r["child_phoneme_id"], r["child_phoneme"]),
               idx("lects", r["child_lect_id"]), idx("lects", parent_lect), idx("env", env),
               idx("src", r["source_id"]), r["page"], flags]
        if system:
            row.append(system)
        rows.append(row)
    return {**{k: v[0] for k, v in tables.items()}, "rows": rows}


# ---------------------------------------------------------------- packing (site/js/data.js unpacks)
#
# site_files() gives every file with its rows in full, as the pages read them. As written to
# disk, a correspondence row is in one place only: <child lect>/rows.json ({row id: row}), and
# again in rows.json ({lect: {row id: row}}) for the pages that need the rows of many lects.
# Everywhere else a row is {"$r": "<child lect>|<row id>"} plus whatever that place adds to it
# (via, conflict, alt_via). Until 6 Dec 2026 each file had its rows in full: a row was written
# ten times on average (one 2,474 times), 180 MB in all.
ROW_REF = "$r"
ROWS_FILE = "rows.json"
# The fields every phoneme record of a lect file has; a blank one is left out of the file.
PHONEME_BLANKS = ("source_symbol", "place", "manner", "voicing", "rounding", "source_id", "page", "reason",
                  "notes", "status", "via_source_id", "via_page", "via_note")
PHONEME_LISTS = ("absent_from", "allophones", "inferred_fields")


def rows_by_lect(D):
    """{lect: {row id: the row as edge() writes it}} for every row of the build."""
    out = {}
    for r in D["corrs"]:
        out.setdefault(r["child_lect_id"], {})[r["id"]] = edge(r)
    return out


def pack_rows(obj, rows, only=None):
    """obj with each row it repeats replaced by a reference. A record is a row when it has
    every field of the row with the same value; what it has besides stays next to the
    reference. A record that changes a field of its row (a fusion's parent) stays as it is.
    only: refer to this lect's rows alone (a lect file is read with its own rows.json)."""
    if isinstance(obj, list):
        return [pack_rows(x, rows, only) for x in obj]
    if not isinstance(obj, dict):
        return obj
    row = rows.get(obj.get("child_lect_id"), {}).get(obj.get("correspondence_id")) if "correspondence_id" in obj else None
    if row is not None and (only is None or obj["child_lect_id"] == only) \
            and all(k in obj and obj[k] == v for k, v in row.items()):
        return {ROW_REF: f'{obj["child_lect_id"]}|{obj["correspondence_id"]}',
                **{k: pack_rows(v, rows, only) for k, v in obj.items() if k not in row}}
    return {k: pack_rows(v, rows, only) for k, v in obj.items()}


def pack_phoneme(p):
    """A phoneme record of a lect file without its blank fields (unpackPhoneme puts them back).
    Only for a record that has all of them: the unpacked record must be the one packed."""
    if not all(k in p for k in PHONEME_BLANKS + PHONEME_LISTS):
        raise ValueError(f"phoneme record {p.get('id')} lacks one of the fields the site fills in")
    return {k: v for k, v in p.items()
            if not ((k in PHONEME_BLANKS and v == "") or (k in PHONEME_LISTS and v == []))}


def pack_files(files, D):
    """{path: record} as written to disk, from site_files()."""
    rows = rows_by_lect(D)
    out = {}
    for path, obj in files.items():
        if "/" in path:
            out[path] = pack_rows(obj, rows)
        elif path[:-5] in D["lects"]:
            lite = dict(obj)
            lite["phonemes"] = [pack_phoneme(p) for p in obj["phonemes"]]
            out[path] = pack_rows(lite, rows, only=path[:-5])
        else:
            out[path] = obj
    for L, own in rows.items():
        out[f"{L}/{ROWS_FILE}"] = own
    out[ROWS_FILE] = rows
    return out


def write_site(D, out_dir, site_dir):
    """Write data/ (compact JSON, packed; one folder per lect for its rows and its phonemes) and
    copy the viewer. Returns the files as site_files() gives them (unpacked)."""
    out_dir = Path(out_dir)
    data = out_dir / "data"
    if data.exists():
        shutil.rmtree(data)
    files = site_files(D)
    for rel, obj in pack_files(files, D).items():
        p = data / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(obj, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    for f in Path(site_dir).rglob("*"):
        if f.is_file():
            dest = out_dir / f.relative_to(site_dir)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(f, dest)
    stamp_index(out_dir, files)
    return files


def stamp_index(out_dir, files):
    """Give every script and stylesheet in index.html a ?v=<content hash>, and
    the data a build stamp, so that a browser fetches them again after a
    deploy instead of using its cached copy."""
    index = Path(out_dir) / "index.html"
    if not index.exists():
        return
    digest = lambda b: hashlib.sha1(b).hexdigest()[:10]
    def stamp(m):
        f = Path(out_dir) / m.group(2)
        return f'{m.group(1)}="{m.group(2)}?v={digest(f.read_bytes())}"' if f.is_file() else m.group(0)
    html = re.sub(r'(src|href)="((?:js/)?[\w.-]+\.(?:js|css))"', stamp, index.read_text(encoding="utf-8"))
    build = digest(json.dumps(files.get("index.json"), ensure_ascii=False, sort_keys=True).encode("utf-8")
                   + json.dumps(files.get("sources_full.json", files.get("sources.json")), ensure_ascii=False, sort_keys=True).encode("utf-8")
                   + str(len(files)).encode())
    html = html.replace("</head>", f'<meta name="asc-build" content="{build}">\n</head>', 1)
    index.write_text(html, encoding="utf-8")

STATUS_BEGIN = "<!-- BEGIN GENERATED: python3 build.py --check --status STATUS.md; do not edit by hand -->"
STATUS_END = "<!-- END GENERATED -->"
STATUS_HAND = """
## Not yet entered

(Hand-kept. Sources or parts of sources still to read into the sheet.)

## Code to-do

(Hand-kept. Work on build.py, the site and the tools.)
"""


def _cell(text, limit=160):
    text = " ".join(str(text).split()).replace("|", "\\|")
    return text if len(text) <= limit else text[:limit - 1] + "…"


WARNING_KINDS = [
    (re.compile(r"is cited in notes but has no sources row"), "a work cited in notes has no sources row"),
    (re.compile(r"^reflex \S+ is not in .* sourced inventory"), "a reflex is not in the lect's sourced inventory"),
    (re.compile(r"has symbols that are not IPA"), "an attested lect has symbols that are not IPA"),
    (re.compile(r"^implied \*\S+ of .* is kept as"), "an implied phoneme of an attested lect could not be written in IPA"),
    (re.compile(r"^source \S+ is never cited"), "a source is never cited"),
    (re.compile(r"^lect id should be its Glottocode"), "lect id is not its Glottocode"),
]


def warning_kind(w):
    msg = w.split(": ", 1)[-1]
    for pat, kind in WARNING_KINDS:
        if pat.search(msg):
            return kind
    msg = re.sub(r"'[^']*'|\{[^}]*\}|\([^)]*\)", "…", msg.split(";")[0])
    return re.sub(r"\S*[\d:*]\S*", "…", msg)


def status_md(t, D, rep, counts=None):
    """The generated part of STATUS.md: table sizes, check results, open decisions.
    Deterministic (no dates), so it changes only when the data or the checks do."""
    out = [STATUS_BEGIN, "", "## Data", ""]
    gen = Counter(r["derivation"] for r in D["corrs"] if r["_where"].startswith("lects.csv"))
    out += ["| Table | Rows | |", "|---|---|---|"]
    for name in TABLES:
        n = (counts or {}).get(name, len(t.get(name, [])))
        extra = ""
        if name == "lects":
            types = Counter(r["type"] for r in t["lects"])
            extra = ", ".join(f"{v} {k}" for k, v in sorted(types.items()))
        elif name == "correspondences":
            extra = (f"plus {gen['implied-retention']} implied and {gen['stated-retention']} stated retentions "
                     "generated from lects.inherit")
        elif name == "decisions":
            st = Counter(d["status"] for d in D["decisions"].values())
            extra = ", ".join(f"{v} {k}" for k, v in sorted(st.items()))
        out.append(f"| {name} | {n} | {extra} |")
    inh = Counter((r["inherit"] + (" (automatic, fewer than 13 phonemes known)" if r.get("inherit_auto") else ""))
                  or "(blank)" for r in D["lects"].values())
    inv = Counter(D["inv_status"].values())
    out += ["", "Lects by `inherit`: " + ", ".join(f"{k} {v}" for k, v in sorted(inh.items())) + ".",
            "Inventories: " + ", ".join(f"{k} {v}" for k, v in sorted(inv.items())) + ".",
            f"Unconditioned splits (several regular reflexes in one environment, one source, no condition): "
            f"{D.get('unmarked_splits', 0)} groups.",
            "", "## Checks", "",
            f"`build.py --check`: {len(rep.errors)} error(s), {len(rep.warnings)} warning(s), "
            f"{len(rep.notes)} note(s).", ""]
    kinds = Counter(warning_kind(w) for w in rep.warnings)
    if kinds:
        out += ["| Warnings | Count |", "|---|---|"]
        out += [f"| {_cell(k)} | {v} |" for k, v in kinds.most_common(20)]
        if len(kinds) > 20:
            out.append(f"| other kinds | {sum(v for _, v in kinds.most_common()[20:])} |")
        out.append("")
    opened = [d for d in D["decisions"].values() if d["status"] == "open"]
    out += ["## Open decisions", "",
            "From the `decisions` tab. Confirm or revert one by changing its `status` in the sheet.", ""]
    if opened:
        out += ["| id | Question | Reading taken | Rows | Comments |", "|---|---|---|---|---|"]
        out += [f"| `{d['id']}` | {_cell(d['question'])} | {_cell(d['chosen_reading'])} | {len(d['rows']) or ''} "
                f"| {_cell(d.get('comments', ''))} |"
                for d in opened]
    else:
        out.append("None.")
    owed = [d for d in D["decisions"].values() if d["status"] == "reverted" and not d.get("applied")]
    out += ["", "## Reverted decisions not yet carried out", "",
            "A reverted decision is an instruction. When it has been carried out, write the date in its "
            "`applied` cell.", ""]
    if owed:
        out += ["| id | Question | To do (the alternative, and the comments) |", "|---|---|---|"]
        out += [f"| `{d['id']}` | {_cell(d['question'])} | "
                f"{_cell('; '.join(x for x in (d['alternatives'], d.get('comments', '')) if x))} |" for d in owed]
    else:
        out.append("None.")
    out += ["", STATUS_END]
    return "\n".join(out) + "\n"


def write_status(path, text):
    """Replace the generated block of STATUS.md, keeping everything else (the hand-kept sections)."""
    path = Path(path)
    old = path.read_text(encoding="utf-8") if path.exists() else ""
    if STATUS_BEGIN in old and STATUS_END in old:
        head, rest = old.split(STATUS_BEGIN, 1)
        tail = rest.split(STATUS_END, 1)[1]
        new = head + text.rstrip("\n") + tail
    elif old.strip():
        new = old.rstrip("\n") + "\n\n" + text   # no block yet: add it, keep the file
    else:
        new = ("# ASC status\n\nThe generated part is rewritten by every sync; the sections after it are kept by hand.\n\n"
               + text + STATUS_HAND)
    if new != old:
        path.write_text(new, encoding="utf-8")
