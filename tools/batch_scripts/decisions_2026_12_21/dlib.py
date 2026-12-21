"""Helpers for the decision scripts of 21 December 2026 (on top of reverts_2026_11_23/lib.py)."""
import csv, hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "reverts_2026_11_23"))
from lib import Tables, N  # noqa: E402

C, L, D, P, NM, AL = "correspondences", "lects", "decisions", "phonemes", "notation_map", "allophones"
TODAY = "2026-12-21"


class Work:
    def __init__(self, src):
        self.T = Tables(src)
        self.archived = []

    # ---- correspondences
    def find(self, lect, par, child, env, **kw):
        rs = [r for r in self.T.rows(C, child_lect_id=lect, parent_phoneme=N(par), child_phoneme=N(child),
                                     environment=N(env)) if all(r.get(k) == v for k, v in kw.items())]
        return rs[0] if rs else None

    def put(self, lect, par, child, env, source, page, printed="", notes="", status="regular", sf="", locator="",
            decision="", derivation="", plect="", conditioning="", scope="", merge=True):
        """Add a row, or (merge) add the printed form, page and note to the row that already says the same."""
        old = self.find(lect, par, child, env) if merge else None
        if old is not None and old["derivation"] != "stated-retention" and old["parent_lect_id"] == plect:
            if printed and printed not in old["as_printed"]:
                old["as_printed"] = N((old["as_printed"] + "; " + printed).strip("; "))
            if notes and notes not in old["notes"]:
                self.T.append_note(old, notes)
            return old
        if old is not None and old["derivation"] == "stated-retention":
            self.drop(old)
        if "conditions unknown" in env and not conditioning:
            conditioning = "unknown"
        return self.T.add(C, child_lect_id=lect, parent_phoneme=par, child_phoneme=child, environment=env,
                          status=status, source_id=source, page=str(page), notes=notes, source_form=sf,
                          as_printed=printed, locator=locator, decision=decision, derivation=derivation,
                          parent_lect_id=plect, conditioning=conditioning, lexical_scope=scope)

    def drop(self, r):
        self.archived.append({k: v for k, v in r.items() if not k.startswith("_")})
        self.T.delete(r)

    # ---- decisions and lects
    def applied(self, dec, text, note=""):
        d = self.T.one(D, id=dec)
        assert not d["applied"].strip(), dec
        self.T.set(d, applied=f"{TODAY}: {text}")
        if note:
            self.T.append_note(d, note)

    def lect_note(self, lid, text, replace=None):
        l = self.T.lect(lid)
        if replace:
            assert replace in l["notes"], (lid, replace)
            self.T.set(l, notes=l["notes"].replace(replace, text))
        else:
            self.T.append_note(l, text)

    def finish(self, out, archive=None):
        if archive and self.archived:
            archive = Path(archive)
            archive.parent.mkdir(parents=True, exist_ok=True)
            with open(archive, "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=self.T.header[C], lineterminator="\n", extrasaction="ignore")
                w.writeheader()
                for r in self.archived:
                    w.writerow(r)
        for tab, st in self.T.write(out).items():
            if any(st.values()):
                print(f"{tab}: {st['modified']} modified in place, {st['deleted']} deleted, {st['appended']} appended")
