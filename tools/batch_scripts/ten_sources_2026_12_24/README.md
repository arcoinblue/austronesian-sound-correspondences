# Ten sources of 24 December 2026

The ten PDFs added to Downloads in December 2026. One script per batch; each writes `data/incoming/<batch>/`.

| Script | Batch | Source |
|---|---|---|
| `clark2009.py` | `clark2009-ncv` | Clark 2009 |
| `elkins1974.py` | `elkins1974-manobo` | Elkins 1974 |
| `himes2002.py` | `himes2002-umiray` | Himes 2002 |
| `himes2006.py` | `himes2006-kalamian` | Himes 2006 |
| `sneddon1978.py` | `sneddon1978-minahasan` | Sneddon 1978 |
| `sneddon1984.py` | `sneddon1984-sangiric` | Sneddon 1984 |
| `adelaar1992.py` | `adelaar1992-malayic` | Adelaar 1992 |
| `vandenberg.py` | `vandenberg-muna-buton` | van den Berg 1991; van den Berg 2003 (in Lynch, ed., 2003) |
| `mead2003.py` | `mead2003a-saluan-banggai` | Mead 2003a (in Lynch, ed., 2003) |
| `small.py` | `charles1974-philippine`, `mcginn2003-rejang`, `blust2003b-selau` | Charles 1974; McGinn 2003 and Blust 2003b (in Lynch, ed., 2003) |

`common.py` has the row notation (`p > f / _V# @sporadic # note`), `pl550.py` the bibliographic rows of the Lynch volume.
`apply_edits.py` changes rows that were in the sheet before; **run it only after the batches are in the sheet** (its docstring says how).
