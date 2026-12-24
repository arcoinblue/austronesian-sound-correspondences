"""Shared row builders for the batches of 24 December 2026 (ten sources).

Extends the writer of ../five_sources_2026_11_25d/common.py with a compact notation, one row per clause:

    p > f / _V# @sporadic # note

`/ env` defaults to `elsewhere`; `?` is `conditions unknown`; `0` is ∅; `@status` defaults to `regular`.
A line that starts with `%` is a comment. Symbols are IPA in attested lects, the source's in proto-languages.
"""
import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from asc import schema  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "common_five_d", ROOT / "tools/batch_scripts/five_sources_2026_11_25d/common.py")
_five = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_five)
write = _five.write

PROTO = {  # letters of the reconstruction orthographies used here that are not IPA
    "y": ("C", "palatal", "approximant", "voiced", ""), "ñ": ("C", "palatal", "nasal", "voiced", ""),
    "R": ("C", "unknown", "unknown", "", ""), "e_": ("V", "front", "mid", "", "unrounded"),
    "j": ("C", "palatal", "plosive", "voiced", ""), "z": ("C", "alveolar", "affricate", "voiced", ""),
    "c": ("C", "palatal", "plosive", "voiceless", ""),
}


class B(_five.Batch):
    def rows(self, lect, page, text, derivation="", parent="", **kw):
        for line in text.strip().splitlines():
            line = line.strip()
            if not line or line.startswith("%"):
                continue
            body, _, note = line.partition(" # ")
            m = re.match(r"^(\S+) > (\S+)(?: / (.*?))?(?: @(\S+))?$", body.strip())
            if not m:
                raise SystemExit(f"cannot read {line!r}")
            par, child, env, status = m.groups()
            z = lambda s: "∅" if s == "0" else s
            env = "conditions unknown" if env == "?" else (env or "elsewhere")
            note = " ".join(x for x in (note.strip(), kw.get("notes", "")) if x)
            k = {a: b for a, b in kw.items() if a != "notes"}
            self.corr(lect, z(par), z(child), env, page=page, notes=note, status=status or "regular",
                      derivation=derivation, **k)
            if parent:
                self.t["correspondences"][-1]["parent_lect_id"] = parent

    def inv(self, lect, page, symbols, sym=None, notes=None, proto=False, status=None):
        sym, notes, status = sym or {}, notes or {}, status or {}
        for s in symbols.split():
            f = (PROTO.get(s) if proto else None) or schema.IPA.get(s) or schema.IPA.get(s.replace("ʷ", ""))
            if not f:
                raise SystemExit(f"{lect}: no features for {s!r}")
            self.ph(lect, s, f[0], f[1], f[2], f[3], f[4], sym=sym.get(s, s), page=page,
                    notes=notes.get(s, ""), status=status.get(s, ""))

    def lect(self, **kw):
        self.t["lects"].append(kw)

    def source(self, **kw):
        self.t["sources"].append(kw)

    def canon(self, lect, page, notes):
        self.t["notation_map"].append(dict(lect_id=lect, phoneme="", system="canonical", symbol="",
                                           source_id=self.S, page=page, notes=notes))

    def spell(self, lect, system, page, pairs, notes=""):
        for ph, s in pairs.items():
            self.t["notation_map"].append(dict(lect_id=lect, phoneme=ph, system=system, symbol=s,
                                               source_id=self.S, page=page, notes=notes))
