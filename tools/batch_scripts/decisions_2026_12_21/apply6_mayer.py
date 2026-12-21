"""Decision mayer2025-pck-vowels (reverted): Mayer's proposed Proto-Chuukic vowels are a second system of pck.

    python3 tools/batch_scripts/decisions_2026_12_21/apply6_mayer.py cldf /tmp/out   # then copy to cldf/

Mayer (2025: 72-74), read again on 21 December 2026 (book page = PDF page; Tables 2.16-2.17 from the page images).
- Table 2.16: PCk *i *ʉ *u *e *o *æ *a *ɔ, as system `Mayer` in notation_map. *ʉ is matched with the default *ɨ
  (Jackson's high central vowel); *æ and *ɔ have no counterpart among the vowels pck inherits from PMc.
- Table 2.17: one cognate set per vowel in Woleaian, Ulithian, Chuukese, Puluwatese, Mortlockese (Pakin Lukunosh:
  Odango 2015) and Satawalese, entered as rows with system Mayer on each lect, in the lect's own phonemes (the
  spelling of the table in source_form). Underlined forms (vowel 'unexpectedly different') are sporadic rows with
  the etymon; the bold form (not cognate) is not a row. The text's *e > ə, ɞ (e) in Central Chuukic (p. 73) gives a
  second reflex of *e there, with conditions unknown.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dlib import Work, C, L, NM  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
W = Work(SRC)
T = W.T
S, DEC, PCK, SYS = "mayer2025", "mayer2025-pck-vowels", "pck", "Mayer"
assert not T.rows(NM, lect_id=PCK, system=SYS)
TENT = ("Table 2.16, 'Proposed proto-Chuukic vowel phoneme inventory' (p. 73); tentative: 'a full-fledged analysis of "
        "historical vowel phoneme development is beyond the scope of this grammar' (p. 72).")
for sym, ph, place, manner, extra in (
        ("i", "i", "front", "close", ""), ("e", "e", "front", "close-mid", ""), ("a", "a", "central", "open", ""),
        ("o", "o", "back", "close-mid", ""), ("u", "u", "back", "close", ""),
        ("ʉ", "ɨ", "central", "close",
         " '/ʉ/ seems to have formed from the vowel sequence */iu/, as well as through (environmentally-conditioned) "
         "vowel raising, such as /n_#/ (e.g., PMc *manu > PCk *manʉ), although not all exact environments have been "
         "determined yet' (n. 11); 'the arising of /ʉ/ is likely a Chuukic development' (p. 73). Matched here with "
         "the high central vowel *ɨ that Jackson (1984) derives from *u next to a non-round vowel and *i before *u."),
        ("æ", "", "front", "open-mid",
         " In the open-mid row of the table. No counterpart among the vowels Proto-Chuukic inherits from "
         "Proto-Micronesian here; Mayer does not say what it continues."),
        ("ɔ", "", "back", "open",
         " In the open row of the table. No counterpart among the vowels Proto-Chuukic inherits from "
         "Proto-Micronesian here; Mayer does not say what it continues.")):
    T.add(NM, lect_id=PCK, phoneme=ph, system=SYS, symbol=sym, source_id=S, page="73", notes=TENT + extra,
          place=place, manner=manner)
pck = T.lect(PCK)
T.append_note(pck, "Mayer (2025: 72-74) proposes the vowels *i *ʉ *u *e *o *æ *a *ɔ for Proto-Chuukic, with *e > ə, "
                   "ɞ (e) in Central Chuukic; they are the system 'Mayer' here, with the cognate sets of his Table "
                   "2.17 as rows on six Chuukic lects (decision mayer2025-pck-vowels, reverted by the user).")

WOE, ULI, CHK, PUW, MRL, STW = "wole1240", "ulit1238", "chuu1238", "pulu1242", "pakin-lukunosh", "sata1237"
T217 = "Table 2.17 (p. 74), one cognate set for each proposed vowel: {} '{}'."
SP = {WOE: "Woleaian iu is /ʉ/ (entered as ɨ, the phoneme of Tawerilmang & Sohn 1984), eo /œ/ and oa /ɒ/ (their "
           "long ə and ɔ).",
      ULI: "Ulithian is in the community's spelling, in which a stands for /æ/ and /a/ and u for /ʉ/ and /u/ (n. 15); "
           "the vowel is entered as the phoneme of Table 2.15 that the proposal implies.",
      CHK: "Chuukese á is /æ/, ó /ɔ/.", PUW: "Puluwatese á is /æ/, ó /ɔ/, ú /ʉ/ (entered as ɨ, the phoneme of the "
                                             "inventory here).",
      MRL: "Mortlockese (Odango 2015, Pakin Lukunosh) á is /æ/, ó /ɔ/, ú /ʉ/; the front mid vowel is /ɛ/ (Table "
           "2.15).",
      STW: "Satawalese ae is /æ/, oa /ɒ/, iu /ʉ/; the front mid vowel is /ɛ/ (Table 2.15)."}
n = 0


def row(lect, sym, child, form, gloss, sf="", status="regular", env="elsewhere", extra="", scope="", spell=False):
    global n
    r = W.put(lect, sym, child, env, S, "74", f"*{sym}: {form}", T217.format(form, gloss)
              + (" " + SP[lect] if spell else "") + (" " + extra if extra else ""), status, sf, "Table 2.17", DEC,
              conditioning="lexical" if scope else "", scope=scope, merge=False)
    r["system"] = SYS
    n += 1
    return r


SETS = {  # symbol: gloss, {lect: (form, child, source_form, spelling note?)}
    "i": ("fish", {WOE: ("iige", "i", "", 0), ULI: ("ig", "i", "", 0), CHK: ("iik", "i", "", 0),
                   PUW: ("iik", "i", "", 0), MRL: ("iik", "i", "", 0), STW: ("ig", "i", "", 0)}),
    "e": ("2SG", {WOE: ("geele", "e", "", 0), ULI: ("gel", "e", "", 0), CHK: ("een", "e", "", 0),
                  PUW: ("yeen", "e", "", 0), MRL: ("een", "ɛ", "e", 1), STW: ("een", "ɛ", "e", 1)}),
    "æ": ("unipinnate fern", {ULI: ("hamarag", "æ", "a", 1), CHK: ("ámááre", "æ", "á", 1),
                              PUW: ("yámááre", "æ", "á", 1), MRL: ("amáárá", "æ", "á", 1),
                              STW: ("amaerei", "æ", "ae", 1)}),
    "a": ("eight", {WOE: ("waluwe", "a", "", 0), ULI: ("walu", "a", "", 1), CHK: ("wanuuw", "a", "", 0),
                    PUW: ("waal", "a", "", 0), MRL: ("wali", "a", "", 0), STW: ("wanuw", "a", "", 0)}),
    "ʉ": ("chicken", {WOE: ("maliuge", "ɨ", "iu", 1), PUW: ("malúk", "ɨ", "ú", 1), MRL: ("mélúk", "ʉ", "ú", 1),
                      STW: ("maniug", "ʉ", "iu", 1)}),
    "u": ("taro", {WOE: ("bulage", "u", "", 0), ULI: ("bulog", "u", "", 1), CHK: ("pwuno", "u", "", 0),
                   PUW: ("pwula", "u", "", 0), MRL: ("pwula", "u", "", 0), STW: ("pwuna", "u", "", 0)}),
    "o": ("turtle", {WOE: ("woonge", "o", "", 0), ULI: ("wol", "o", "", 0), CHK: ("woong", "o", "", 0),
                     PUW: ("woong", "o", "", 0), MRL: ("woon", "o", "", 0), STW: ("woong", "o", "", 0)}),
    "ɔ": ("on top (of)", {WOE: ("woale", "ɔː", "oa", 1), ULI: ("uwol", "ɔ", "o", 1), CHK: ("wóó-", "ɔ", "ó", 1),
                          PUW: ("wóón", "ɔ", "ó", 1), MRL: ("óón", "ɔ", "ó", 1), STW: ("woai", "ɒ", "oa", 1)}),
}
for sym, (gloss, cells) in SETS.items():
    for lect, (form, child, sf, spell) in cells.items():
        row(lect, sym, child, form, gloss, sf, spell=bool(spell))
# the two underlined forms and the expected ones
AB = "Underlined in the table: 'vowel quality unexpectedly different' (n. 14). "
row(WOE, "æ", "əː", "*gemeoreoge (expected)", "unipinnate fern", "eo",
    extra="The attested form is gemarage, 'where a form like *gemeoreoge would be expected' (p. 74): the regular "
          "reflex is Woleaian eo. " + SP[WOE])
row(WOE, "æ", "a", "gemarage", "unipinnate fern", status="sporadic", env="conditions unknown",
    extra=AB + "'These forms cannot be easily explained without a more detailed study of vowels in Chuukic' (p. 74).",
    scope="'unipinnate fern'")
row(ULI, "ʉ", "u", "*maluge (expected)", "chicken", extra="The attested form is malege, 'where *maluge would be "
    "expected' (p. 74): Ulithian has no /ʉ/ in Table 2.15. " + SP[ULI])
row(ULI, "ʉ", "e", "malege", "chicken", status="sporadic", env="conditions unknown", extra=AB.strip(),
    scope="'chicken'")
# *e in Central Chuukic (p. 73)
CE = ("'The mid-central vowels (/ə, ɞ/) correspond to /e/ in the other languages, for example Mortlockese /mɞ/ 'and', "
      "/pɞ/ FUT, and /wɞɞr/ '(to) see' vs. Woleaian /me/, /be/, /weɾ̺i/, although /e/ (or /ɛ/) is also still present "
      "in the Eastern Chuukic languages ... I lean towards hypothesizing the development of *e > /ə, ɞ(, e)/ for "
      "Central Chuukic' (p. 73). No condition is given for the two reflexes.")
for lect, ch in ((CHK, "ə"), (PUW, "ə"), (MRL, "ɞ"), (STW, "ɞ")):
    r = W.put(lect, "e", ch, "conditions unknown", S, "73", "*e > /ə, ɞ(, e)/", CE, "regular", "", "§2.2", DEC,
              merge=False)
    r["system"] = SYS
    n += 1
    old = W.find(lect, "e", "e" if lect in (CHK, PUW) else "ɛ", "elsewhere", system=SYS)
    T.set(old, environment="conditions unknown", conditioning="unknown")
    T.append_note(old, "Beside the mid-central reflex (p. 73).")
W.applied(DEC, f"the system 'Mayer' of pck (8 notation rows: *i *ʉ *u *e *o *æ *a *ɔ; *ʉ matched with the default *ɨ, "
               f"*æ and *ɔ without a counterpart) and {n} rows with that system on Woleaian, Ulithian, Chuukese, "
               "Puluwatese, Pakin Lukunosh Mortlockese and Satawalese from Table 2.17 and p. 73.")
W.finish(OUT)
