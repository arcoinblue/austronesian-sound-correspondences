"""Decision song2025-ch7 (reverted): Toda-Truku, Toda and Truku are proto-languages, with their changes stated once.

    python3 tools/batch_scripts/decisions_2026_12_21/apply9_song.py cldf /tmp/out   # then copy to cldf/

Song (2025: 156-166, Tables 7.1-7.8), read again in the PDF's text layer on 21 December 2026 (page = PDF page - 23).
He writes PTo-TR and PTR forms, so the three groups become proto-languages (same ids: toda-truku, toda, truku):
- Proto-Toda-Truku, under Proto-Seediq: the assimilations of *ə (Tables 7.1-7.2) and the sporadic changes of Table
  7.3, stated against Song's Proto-Seediq (system Song);
- Proto-Toda: non-final *g > *w (Table 7.5) and initial *gə- > u-;
- Proto-Truku: *c > *s (Table 7.6), *t, *d > c [tɕ], ɟ before *i (Table 7.7), the sporadic changes of Table 7.8.
The dialects' copies of these rows are removed (archived). The four dialects stand under Proto-Toda and Proto-Truku;
their other rows, which Song states against Proto-Seediq (Tables 4.3-4.23), keep it as predecessor (parent_lect_id
psed). Eastern Toda's own *c > s and palatalization stay on it: contact with Eastern Truku (p. 165).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dlib import Work, C, L, NM  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
W = Work(SRC)
T = W.T
S, DEC = "song2025", "song2025-ch7"
ARCH = Path(__file__).resolve().parents[3] / "data" / "migrations" / "decisions_2026_12_21_song_removed.csv"
TT, TO, TR = "toda-truku", "toda", "truku"
CT, ET, CR, ER = "toda-central", "toda-east", "truku-central", "truku-east"
NODE = " A proto-language since 21 December 2026 (decision song2025-ch7, reverted by the user); a group before."
for i, name, alt, clade, par, note in (
        (TT, "Proto-Toda-Truku", "PTo-TR", "Toda-Truku", "psed",
         "Song (2025: 153-161): the ancestor of the Toda and Truku dialects of Seediq, beside Tgdaya (Figure 7.3). "
         "Its evidence is two assimilations of Proto-Seediq *ə (Tables 7.1-7.2), sporadic changes (Table 7.3) and "
         "lexical innovations (Table 7.4); Song writes PTo-TR forms. Eastern Toda is included by inference from its "
         "closeness to Central Toda (p. 156)."),
        (TO, "Proto-Toda", "", "Toda", TT,
         "Song (2025: 161-163): Central and Eastern Toda. 'The only phonological evidence' is the merger of "
         "Proto-Seediq non-final *g and *w as Proto-Toda *w, found in no other Seediq dialect or Formosan language "
         "(p. 161); one lexical innovation (*ləhəŋay 'corn')."),
        (TR, "Proto-Truku", "PTR", "Truku", TT,
         "Song (2025: 163-166): Central and Eastern Truku. The merger of *c and *s (Table 7.6), the palatalization of "
         "*t and *d before *i, later than the merger (Table 7.7), sporadic changes (Table 7.8) and three lexical "
         "innovations (Table 7.9); Song writes PTR forms. Tsukida's Teruku, the same dialect, is listed here.")):
    l = T.lect(i)
    assert l["type"] == "group", i
    T.set(l, name=name, alt_names=alt, type="proto-language", clade=clade, parent_id=par, tree_parent="",
          inherit="assumed-unchanged", inherit_source_id=S, inherit_page="156-166",
          inherit_note="Song (2025, chapter 7) states the innovations of this stage; the other phonemes of the stage "
                       "above are taken as kept.", notes=note + NODE)
    T.add(NM, lect_id=i, system="canonical", source_id=S, page="156-166",
          notes="The symbols of Proto-Seediq here; Song writes c for t͡s, h for ħ, y for j and r for ɾ.")
for lid, par in ((CT, TO), (ET, TO), (CR, TR), (ER, TR)):
    l = T.lect(lid)
    assert l["parent_id"] == "psed", lid
    T.set(l, parent_id=par, tree_parent="")
    old = ("Song’s subgroups (fig. 7.1, p. 154) are not entered as nodes; the dialects are stated against his "
           "Proto-Seediq (decision song-seediq).")
    if old in l["notes"]:
        T.set(l, notes=l["notes"].replace(old, "").strip())
    T.append_note(l, f"Under {T.lect(par)['name']} since 21 December 2026; the changes of Song's chapter 7 are rows "
                     "of the proto-languages, and the rows of his Tables 4.3-4.23 stay stated against Proto-Seediq "
                     "(decision song2025-ch7).")

# ---- rows: one dialect's row becomes the node's, the other copies go
moved = dropped = 0


def lift(node, src_lect, par, child, env, others, new_child=None, system="Song", note=None, new_env=None):
    """Move src_lect's row to the node; delete the same statement on the other dialects (child may differ)."""
    global moved, dropped
    r = W.find(src_lect, par, child, env)
    assert r is not None, (src_lect, par, child, env)
    T.set(r, child_lect_id=node, child_phoneme=new_child or child, system=system, environment=new_env or env)
    if note is not None:
        T.set(r, notes=note)
    moved += 1
    for lid, ch in others:
        o = W.find(lid, par, ch, env)
        assert o is not None, (lid, par, ch, env)
        W.drop(o)
        dropped += 1
    return r


A71 = ("Table 7.1 (p. 157): 'the full assimilation of the penultimate schwa to the following vowel if there is no "
       "intervening consonant between them', Proto-Seediq *ə > Vx /_Vx(C)# (p. 156): *məhəal > PTo-TR *məhaal, "
       "*ləməiŋ > *ləmiiŋ, *qəhədəun > *qəhəduun.")
A72 = ("Table 7.2 (p. 158): *ə 'will be assimilated as high front vowels *i/*u by the homorganic glides *y/*w' "
       "(p. 157): *bəyax > PTo-TR *biyax 'power', *məyah > *miyah, *wəəwa > *wəuwa 'young woman'.")
for ch, env in (("a", "_a"), ("i", "_i"), ("u", "_u")):
    lift(TT, CT, "ə", ch, env, [(CR, ch), (ER, ch)], note=A71)
for ch, env in (("i", "_j"), ("u", "_w")):
    lift(TT, CT, "ə", ch, env, [(CR, ch), (ER, ch)], note=A72)
SP3 = "Table 7.3 (p. 159), a sporadic change of Proto-Toda-Truku: "
lift(TT, CT, "s", "k", "#_", [(CR, "k"), (ER, "k")], note=SP3 + "*sumay > PTo-TR *kumay 'bear' (p. 158).")
lift(TT, CT, "ɡ", "l", "#_Vl", [(CR, "ɮ"), (ER, "ɮ")],
     note=SP3 + "*gəlabaŋ > *ləlabaŋ 'broad; wide'; 'such assimilation from *gVl... to *lVl... is unique' (p. 158).")
lift(TT, CT, "j", "ħ", "V_V", [(CR, "ħ"), (ER, "ħ")],
     note=SP3 + "*ŋayan > *ŋahan, *haŋan 'name': 'the medial consonant *y ... sporadically changed into *h' (p. 158).")
lift(TT, CT, "k", "q", "_#", [(CR, "q"), (ER, "q")],
     note=SP3 + "*dəhuk > *dəhuq 'to arrive (AV)': the final *k 'is assimilated to the onset *h [ħ] of the same "
                "syllable' (p. 158).")
lift(TT, CT, "d", "t͡s", "conditions unknown", [(CR, "s"), (ER, "s")],
     note=SP3 + "*dəmahug > *cəmahug 'to scoop up (AV)', *səkadu > *cəkacu 'Formosan Michelia': 'sporadic instances "
                "of coronal obstruents turning into *c' (p. 158). Proto-Truku has s (*səmahug, *səkasu) through its "
                "merger of *c and *s (Table 7.6).")
lift(TT, CT, "s", "t͡s", "conditions unknown", [],
     note=SP3 + "*səkadu > *cəkacu 'Formosan Michelia' (p. 158); Proto-Truku *səkasu through the merger of *c and *s.")
# Proto-Toda (against Proto-Toda-Truku: no system)
g = lift(TO, CT, "ɡ", "w", "elsewhere", [(ET, "w")], system="", new_env="#_, V_V",
         note="Table 7.5 (p. 162): 'the merger of Proto-Seediq non-final *g and *w as Proto-Toda *w' (p. 161): *gaga "
              "'that' and *wawa 'meat' > wawa, *baga > bawa 'hand'. Also Tables 4.13 (pp. 74-76).")
T.set(g, decision=DEC)
lift(TO, CT, "ə", "u", "#ɡ_", [(ET, "u")], system="",
     note="Table 7.5 (p. 162): *gəciluŋ > uciluŋ 'lake; sea': 'the initial syllable underwent a process from *gə- > "
          "**wə- > **wu- > u-' (p. 161), the *w (< *g) being lost. The one environment where *ə > u next to *g is "
          "'stable'; elsewhere Song does not count it as a shared innovation (pp. 161-163).")
# Proto-Truku (against Proto-Toda-Truku: no system)
for par, ch, env, pr, note in (
        ("c", "s", "elsewhere", "t͡s", "Table 7.6 (p. 164): 'the merger of Proto-Seediq *c and *s as s': *camat > PTR "
         "*samat 'animal', *cakus > *sakus, *macu > *masu 'millet' beside *masug. Also Table 4.9 (p. 72)."),
        ("t", "t͡ɕ", "_i", "t", "Table 7.7 (pp. 164-165): 'the palatalization of Proto-Seediq *t and *d before the high "
         "front vowel *i, resulting in Proto-Truku *c [ʨ] and *ɟ [ʥ~ɟ]': *timu > *cimu 'salt', *quti > *quci. Later "
         "than the merger of *c and *s (p. 165). Also Table 4.4 (p. 69)."),
        ("d", "ɟ", "_i", "d", "Table 7.7 (pp. 164-165): *diyan > PTR *ɟiyan 'daytime', *budi > *buɟi 'bow and arrow'; "
         "*ɟ is [ʥ~ɟ]. Also Table 4.8 (pp. 71-72).")):
    r = lift(TR, CR, par, ch, env, [(ER, ch)], system="", note=note)
    T.set(r, parent_phoneme=pr, decision=DEC)
SP8 = "Table 7.8 (p. 166), a sporadic change of Proto-Truku: "
for par, ch, env, note in (
        ("n", "∅", "#_", "*nunuh > PTR *unuh 'breast' (p. 165)."),
        ("∅", "ŋ", "_#", "*saya > *sayaŋ 'now; today', 'the nasal insertion at the end' (p. 165)."),
        ("ŋ", "n", "_i", "*məŋihur > *mənihur 'spicy' (p. 165)."),
        ("r", "p", "V_V", "*puru > *pupu 'axe', 'the unexpected complete assimilation' (p. 165)."),
        ("l", "d", "conditions unknown", "*məluk ~ *ləban > *məduk ~ *dəpan 'to close' (p. 165)."),
        ("b", "p", "V_V", "*ləban > *dəpan 'to close (LV)' (p. 165).")):
    r = lift(TR, CR, par, ch, env, [(ER, ch)], system="", note=SP8 + note)
    if par == "r":
        T.set(r, parent_phoneme="ɾ")
assert (moved, dropped) == (22, 31), (moved, dropped)
# the two rows that stay on Central and Eastern Toda, and Central Toda's two of Table 7.3 that moved: nothing else
# ---- the dialects' remaining rows keep Proto-Seediq as predecessor
kept = 0
for lid in (CT, ET, CR, ER):
    for r in T.rows(C, child_lect_id=lid, source_id=S):
        assert not r["parent_lect_id"]
        T.set(r, parent_lect_id="psed")
        kept += 1
W.applied(DEC, "toda-truku, toda and truku are proto-languages (Proto-Toda-Truku, Proto-Toda, Proto-Truku) with 11, "
               "2 and 9 rows: the changes of Song's chapter 7 stated once on each, with *g > *w, *c > *s and the "
               f"palatalization that were on the dialects from chapter 4. {dropped} dialect copies removed. The four "
               f"dialects are under Proto-Toda and Proto-Truku; their {kept} other rows keep Proto-Seediq as "
               "predecessor (parent_lect_id).")
W.finish(OUT, ARCH)
print(moved, dropped, kept)
