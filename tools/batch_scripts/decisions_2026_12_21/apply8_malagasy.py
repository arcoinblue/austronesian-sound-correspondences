"""Decision adelaar2012-dialects (reverted; 'inherit when not stated in the source').

    python3 tools/batch_scripts/decisions_2026_12_21/apply8_malagasy.py cldf /tmp/out   # then copy to cldf/

The alternative: a separate Old South Betsimisaraka (Flacourt) lect; Betsileo, Antaisaka and Tanala as dialects of
Plateau Malagasy and Tesaka; Glottolog's Malagasic subgroups as groups (those are in since 20 December, decision
adelaar2013-classification). Adelaar (2012: 128-130, 137) and (2013: 466-467, 474) read again in the text layer on
21 December 2026 (journal page = PDF page + 121 and + 455).

Each new lect has the rows for what Adelaar says of it and inherits the rest from Proto-Malagasy (assumed-unchanged),
as the user's comment asks. Vezo, Masikoro and Mahafaly, named in the classifications only, are still not lects.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dlib import Work, L  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
W = Work(SRC)
T = W.T
DEC, A12, A13 = "adelaar2012-dialects", "adelaar2012", "adelaar2013"
INH = ("Only what Adelaar says of this variety is entered; the other Proto-Malagasy phonemes are taken as kept (the "
       "user's comment on decision adelaar2012-dialects: 'inherit when not stated in the source').")
NEW = " A lect since 21 December 2026 (decision adelaar2012-dialects, reverted by the user)."
for i in ("bets1235", "tana1285", "tesa1236", "anta1261", "old-south-betsimisaraka"):
    assert not T.rows(L, id=i), i
T.add(L, id="bets1235", name="Betsileo", type="dialect", glottocode="bets1235", parent_id="pmlg", language_id="plat1254",
      inherit="assumed-unchanged", inherit_note=INH,
      notes="A central dialect, with Merina, Sihanaka and Tanala (Adelaar 2013: 458); a dialect of Plateau Malagasy "
            "in Glottolog. Adelaar (2012: 129) cites one form, àlakă 'to take', from Dahl." + NEW)
T.add(L, id="tana1285", name="Tanala", alt_names="Tañala", type="dialect", glottocode="tana1285", parent_id="pmlg",
      language_id="plat1254", inherit="assumed-unchanged", inherit_note=INH,
      notes="A central dialect (Adelaar 2013: 458); a dialect of Plateau Malagasy in Glottolog (Tañala). Adelaar's "
            "forms are from Beaujard's dictionary (2012: 128; 2013: 478)." + NEW)
T.add(L, id="tesa1236", name="Tesaka", alt_names="Tesaka Malagasy; Taisaka", type="language", glottocode="tesa1236",
      iso639_3="tkg", parent_id="pmlg", tree_parent="southwestern-malagasic", representative="anta1261",
      latitude="-23.3", longitude="47.33",
      notes="Glottolog's language for Antaisaka and Zafisoro, in its Southwestern Malagasic; entered as the node of "
            "Antaisaka, the dialect Adelaar cites. In the classifications Adelaar (2013) reviews, the place of "
            "Antaisaka and Zafisoro varies with the algorithm (2013: 471); Mahdi puts Taisaka in an eastern branch (2013: 468)."
            + NEW)
T.add(L, id="anta1261", name="Antaisaka", type="dialect", glottocode="anta1261", parent_id="pmlg",
      language_id="tesa1236", inherit="assumed-unchanged", inherit_note=INH,
      notes="A south-eastern dialect; a dialect of Tesaka Malagasy in Glottolog. Adelaar's forms are from the work of "
            "Deschamps (Adelaar 2012: 155). The paragogic vowel is -ĭ, as in Bara (2012: 130)." + NEW)
T.add(L, id="old-south-betsimisaraka", name="Old South Betsimisaraka", alt_names="Old SBM", type="language",
      parent_id="pmlg", tree_parent="central-eastern-malagasic", inherit="assumed-unchanged", inherit_note=INH,
      notes="The language of Flacourt's dictionary of 1658, Adelaar's (2012) 'Old SBM'; in Adelaar (2013: 466) the "
            "dictionary 'is also a Tanosy source, as it was compiled in the region around Fort-Dauphin'. Forms are in "
            "Flacourt's spelling (2013: 461). Listed beside South Betsimisaraka; no Glottocode. Until 21 December "
            "2026 it was cited only in notes." + NEW)
P = "page"


def row(lect, par, ch, env, src, page, pr, note, status="regular", derivation="", sf=""):
    return W.put(lect, par, ch, env, src, page, pr, note, status, sf, "", DEC, derivation=derivation)


row("bets1235", "k", "k", "_#", A12, "129", "*alap > Betsileo àlakă",
    "PMP *alap 'to take' > Betsileo àlakă, one of the eight words in which a final labial stop gives -kă (ex. 2, "
    "p. 129); with the paragogic -ă.", derivation="stated-retention")
row("tana1285", "k", "k", "_#", A12, "128", "*qałimatək > Tanala dimàtiky",
    "'All other MLG dictionaries listing a reflex of *qałimatək that I have been able to consult reflect *k': Tanala "
    "dimàtiky 'leech' (p. 128); with a paragogic vowel.", derivation="stated-retention")
row("tana1285", "y", "j", "conditions unknown", A13, "474", "",
    "'South Betsimisaraka and (in a few cases) Tandroy and Tanala have maintained *y' (p. 474), against the "
    "spirantization *y > z of the other dialects.", status="sporadic", derivation="stated-retention")
row("anta1261", "k", "k", "_#", A12, "128, 130", "*qałimatək > Antaisaka dimàtiki",
    "Antaisaka dimàtiki 'leech' reflects *k (p. 128); with the paragogic -ĭ (p. 130).", derivation="stated-retention")
row("anta1261", "t", "ʈ͡ʂ", "_#", A12, "129-130", "*qudip > Antaisaka ùritry",
    "PMP *qudip 'to live' > Antaisaka ùritry 'to breed, generate', among the words in which a final labial stop "
    "gives the reflex of *-t (ex. 1b, p. 129; Merina -tră); with the paragogic -ĭ (p. 130).", sf="tr")
OS = "old-south-betsimisaraka"
for nas in ("m", "n", "ŋ"):
    row(OS, nas, nas, "_#", A12, "137", "SBM still distinguishes -n and -ŋ, and, in Flacourt's dictionary, also -m",
        "Old SBM velome 'lively', enem 'six', halem 'night' (but minon 'to drink'). 'From the fact that all three "
        "final nasals were still extant in Old SBM, we infer that they were also present in Proto-MLG' (p. 137).",
        derivation="stated-retention")
row(OS, "t", "t͡s", "_#", A12, "137", "Old SBM has a corresponding -ts or -te",
    "MLG2: final *-t is a 'mute r' in South Betsimisaraka, 'although Old SBM has a corresponding -ts or -te' "
    "(p. 137). Flacourt's effats 'four', tahotse 'fear', tapets 'end' (Adelaar 2013: 467).", sf="ts")
row(OS, "l", "l", "_i", A13, "466", "*li > di: Flacourt talinzou, houlitse",
    "Table 5 (p. 466): Flacourt's talinzou 'shadow', houlitse 'skin' keep li where Merina has di (hadìnu, hùditră).",
    derivation="stated-retention")
pl = T.lect("plat1254")
T.append_note(pl, "Betsileo and Tanala are dialect lects under it since 21 December 2026.")
W.applied(DEC, "new lects: Betsileo (bets1235) and Tanala (tana1285) as dialects of Plateau Malagasy; Antaisaka "
               "(anta1261) under a language node Tesaka (tesa1236) in Southwestern Malagasic; Old South Betsimisaraka "
               "(Flacourt's dictionary; no Glottocode) beside South Betsimisaraka. Ten rows for what Adelaar (2012, "
               "2013) says of them; everything else is inherited from Proto-Malagasy (assumed-unchanged). Glottolog's "
               "subgroups were entered as groups on 20 December. Vezo, Masikoro and Mahafaly are still not lects.")
W.finish(OUT)
