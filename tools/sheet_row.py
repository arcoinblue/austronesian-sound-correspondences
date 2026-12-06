#!/usr/bin/env python3
"""Find the sheet row of a record by its key, before editing it in the Google Sheet.

    python3 tools/sheet_row.py phonemes lect_id=pmc ipa=k
    python3 tools/sheet_row.py allophones lect_id=hawa1245 phoneme=k --all
    python3 tools/sheet_row.py correspondences id=c2c1348cf7e

A tab's rows are in the order of cldf/<tab>.csv after a sync (sheet row = CSV line, the
header is row 1), and phonemes, notation_map and allophones have no id column: a row is
found by the values that identify it, never by counting. On 24 Nov 2026 an edit meant
for PMc went into the row under it.

Prints the row number, column A of that row (read the same cell in the sheet before
writing: the two must agree, or the sheet has changed since the last sync) and the
row's filled cells. Exits 1 when nothing matches, or when more than one row does and
--all was not given: add a column to the key.

Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def find(table, key, data=ROOT / "cldf"):
    """[(sheet row number, row)] of the rows of data/<table>.csv whose cells equal key."""
    path = Path(data) / f"{table}.csv"
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        unknown = [k for k in key if k not in (reader.fieldnames or [])]
        if unknown:
            raise KeyError(f"{table} has no column {', '.join(unknown)}")
        want = {k: unicodedata.normalize("NFC", v) for k, v in key.items()}
        return [(i, row) for i, row in enumerate(reader, start=2)
                if all((row[k] or "").strip() == v for k, v in want.items())]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("table")
    ap.add_argument("key", nargs="+", metavar="column=value")
    ap.add_argument("--all", action="store_true", help="list every matching row")
    ap.add_argument("--data", default=str(ROOT / "cldf"))
    args = ap.parse_args(argv)
    key = {}
    for pair in args.key:
        if "=" not in pair:
            ap.error(f"{pair!r}: write column=value")
        k, v = pair.split("=", 1)
        key[k] = v
    try:
        hits = find(args.table, key, args.data)
    except (KeyError, FileNotFoundError) as e:
        print(f"ERROR {e.args[0] if isinstance(e, KeyError) else e}", file=sys.stderr)
        return 1
    if not hits:
        print("No row matches.", file=sys.stderr)
        return 1
    if len(hits) > 1 and not args.all:
        print(f"{len(hits)} rows match (rows {', '.join(str(i) for i, _ in hits[:12])}"
              f"{', …' if len(hits) > 12 else ''}): add a column to the key, or pass --all.", file=sys.stderr)
        return 1
    for i, row in hits:
        first = next(iter(row))
        print(f"row {i}  (column A, {first}: {row[first]!r})")
        for k, v in row.items():
            if v:
                print(f"    {k}: {v if len(v) <= 100 else v[:100] + '…'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
