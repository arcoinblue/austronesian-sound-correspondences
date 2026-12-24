"""Row builders for the batches of 24 December 2026 (nine sources): those of ../ten_sources_2026_12_24/common.py, whose
notation (`p > f / _V# @sporadic # note`) is explained there."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
_spec = importlib.util.spec_from_file_location("common_ten", ROOT / "tools/batch_scripts/ten_sources_2026_12_24/common.py")
_ten = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ten)
B, write, PROTO = _ten.B, _ten.write, _ten.PROTO
DAY = "24 December 2026"


def same(symbols):
    """Identity rows for a list of symbols."""
    return "\n".join(f"{s} > {s}" for s in symbols.split())
