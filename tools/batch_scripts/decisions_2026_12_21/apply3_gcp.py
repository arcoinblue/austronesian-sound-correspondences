"""Decision blust1991-gcp (reverted; 'add all microgroup nodes, unless conflicting with existing system').

    python3 tools/batch_scripts/decisions_2026_12_21/apply3_gcp.py cldf /tmp/out   # then copy to cldf/

Blust (1991: 81-87, §2.7-2.15), read again on 21 December 2026 (journal page = PDF page + 71). Of the seven
microgroups he puts into Greater Central Philippines, Danaw and Subanun are already nodes (pdan, psub, from Lobel
2013). The other five are added as groups under pgcph, with the Glottocode of Glottolog's clade of the same name.
Molbog, a Palawanic language for Blust (p. 82), is listed under Palawanic; its rows stay against PGCPh.

The nine languages of Table 2 (p. 90) that belong to these groups and were not lects are added with their reflexes of
*R, stated against PGCPh *ɡ (*R and *g merged there, p. 96), as Molbog's were: Tagalog, Bikol, Cebuano, Mansaka,
Hanunóo, Palawan Batak, Western Bukidnon Manobo, Bolaang Mongondow, Gorontalo. A group needs a member (the build warns
about an empty one). The Table 2 languages outside Greater Central Philippines are still not lects.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dlib import Work, L, C  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
W = Work(SRC)
T = W.T
DEC = "blust1991-gcp"
TAIL = (" One of the microgroups that Blust (1991) joins in Greater Central Philippines; a group with no "
        "proto-language here (decision blust1991-gcp, reverted by the user: 'add all microgroup nodes').")
GROUPS = (
    ("south-mangyan", "South Mangyan", "sout2915",
     "Blust (1991: 81-82, §2.7): Hanunóo and Buhid of Mindoro, 'quite distinct' from North Mangyan, which is not in "
     "Greater Central Philippines. Table 2 (p. 90) has Hanunóo *R > g."),
    ("palawanic", "Palawanic", "pala1354",
     "Blust (1991: 82, §2.8): 'at least four languages, including Palawano, Aborlan Tagbanwa and Batak of Palawan "
     "Island, and Molbog of Balabac Island'; Kalamian is not included. Glottocode of Glottolog's Palawanic, which is "
     "under a Palawanic-Kalamian clade there."),
    ("central-philippines", "Central Philippines", "cent2246",
     "Blust (1991: 82-83, §2.9): Tagalog, Bikol, the Bisayan languages and the Mansakan languages. Table 2 (p. 90) "
     "has *R > g for Tagalog, Bikol, Cebuano and Mansaka."),
    ("manobo", "Manobo", "mano1276",
     "Blust (1991: 83, §2.10): the Manobo languages of Mindanao. Table 2 (p. 90) has Western Bukidnon Manobo *R > "
     "g."),
    ("gorontalo-mongondow", "Gorontalo-Mongondow", "goro1257",
     "Blust (1991: 85, §2.15): 'a group of nine languages' of northern Sulawesi, the only languages outside the "
     "Philippines in Greater Central Philippines; the Sangiric and Minahasan languages north of them are not in it. "
     "Table 2 (p. 90) has Bolaang Mongondow *R > g and Gorontalo *R > h."),
)
for i, name, gc, note in GROUPS:
    assert not T.rows(L, id=i) and not T.rows(L, glottocode=gc), i
    T.add(L, id=i, name=name, type="group", glottocode=gc, parent_id="pgcph", notes=note + TAIL)
m = T.lect("molb1237")
assert m["parent_id"] == "pgcph" and not m["tree_parent"]
T.set(m, tree_parent="palawanic")
T.append_note(m, "Listed under Palawanic after Blust (1991: 82) since 21 December 2026; the rows stay against "
                 "Proto-Greater Central Philippine (decision blust1991-gcp).")
g = T.lect("pgcph")
T.append_note(g, "Blust's (1991) microgroups South Mangyan, Palawanic, Central Philippines, Manobo and "
                 "Gorontalo-Mongondow are groups under this node since 21 December 2026, beside Proto-Danaw and "
                 "Proto-Subanen (decision blust1991-gcp).")
S = "blust1991"
T2 = ("Table 2, reflexes of *R (p. 90): direct reflex, indirect reflexes (counts in brackets) and the percentage of "
      "probable loans.")
SRCS = {"reid": "Counted in the 372-word list of Reid (1971) (p. 90).",
        "dict": "'I searched the available dictionaries rather hastily, and undoubtedly missed a number of reflexes of "
                "*R in final position' (p. 90).", "": "No count is given."}
LANGS = (  # id, name, alt, iso, group, lat, lon, direct, count, [(indirect, count)], loan percent, how counted
    ("taga1270", "Tagalog", "", "tgl", "central-philippines", "14.06", "121.75", "ɡ", "53", [("j", "5")], "8.5", "dict"),
    ("biko1240", "Bikol", "", "", "central-philippines", "13.4", "123.4", "ɡ", "83", [("r", "5"), ("j", "2")], "5.5",
     "dict"),
    ("cebu1242", "Cebuano", "Cebuano Visayan", "ceb", "central-philippines", "8.39", "124.37", "ɡ", "", [], "", ""),
    ("mans1262", "Mansaka", "", "msk", "central-philippines", "6.79", "126.18", "ɡ", "30", [], "", "reid"),
    ("hanu1241", "Hanunóo", "Hanunoo", "hnn", "south-mangyan", "12.42", "121.22", "ɡ", "46", [("j", "10")], "18.0",
     "dict"),
    ("bata1301", "Palawan Batak", "Batak", "bya", "palawanic", "10.11", "119.03", "ɡ", "24", [("j", "2")], "6.5",
     "reid"),
    ("west2555", "Western Bukidnon Manobo", "", "mbb", "manobo", "7.67", "124.83", "ɡ", "", [], "", ""),
    ("mong1342", "Bolaang Mongondow", "Mongondow", "mog", "gorontalo-mongondow", "0.65", "124.11", "ɡ", "", [], "", ""),
    ("goro1259", "Gorontalo", "", "gor", "gorontalo-mongondow", "0.63", "122.29", "h", "", [], "", ""),
)
GNAME = {i: name for i, name, *_ in GROUPS}
for i, name, alt, iso, grp, lat, lon, direct, n, indirect, loan, how in LANGS:
    assert not T.rows(L, id=i), i
    T.add(L, id=i, name=name, alt_names=alt, type="language", glottocode=i, iso639_3=iso, parent_id="pgcph",
          tree_parent=grp, latitude=lat, longitude=lon, inherit="assumed-unchanged",
          inherit_note="Only the reflexes of *R are entered (Blust 1991, Table 2); the other phonemes of "
                       "Proto-Greater Central Philippine are taken as kept until a source for this language is read.",
          notes=f"One of the languages of Blust's (1991: 90) Table 2, in his {GNAME[grp]} group. Entered on 21 December "
                "2026 with its reflexes of *R only, so that the group has a member (decision blust1991-gcp, reverted "
                "by the user)." + (" 'Bikol' is not narrowed to one of the Bikol languages: Glottocode of Glottolog's "
                                   "Bikol family." if i == "biko1240" else "")
                + (" Coordinates from Glottolog 5.4." if i != "biko1240" else " Coordinates approximate."))
    pr = f"*R > {'g' if direct == 'ɡ' else direct}" + (f" ({n})" if n else "")
    W.put(i, "ɡ", direct, "elsewhere", S, 90, pr, f"{T2} PGCPh *ɡ continues *R and *g, merged in the language from which Blust derives 'the *R > /g/ languages "
          f"of the central Philippines and the Gorontalo-Mongondow languages' (p. 96). {SRCS[how]}"
          + (" Table 2 has h as Gorontalo's direct reflex." if direct == "h" else ""), "regular", "", "Table 2", DEC, derivation="composed")
    if n:
        W.find(i, "ɡ", direct, "elsewhere")["evidence_count"] = n
    for ch, cnt in indirect:
        r = W.put(i, "ɡ", ch, "conditions unknown", S, 90, f"*R > {'y' if ch == 'j' else ch} ({cnt})",
                  f"{T2} An 'indirect' reflex: Blust takes these as loans from languages with that reflex of *R "
                  f"({loan} percent of the reflexes are probable loans).", "sporadic", "y" if ch == "j" else "",
                  "Table 2", DEC, derivation="composed")
        r["evidence_count"] = cnt
W.applied(DEC, "the groups south-mangyan (sout2915), palawanic (pala1354), central-philippines (cent2246), manobo "
               "(mano1276) and gorontalo-mongondow (goro1257) are under pgcph; Danaw and Subanun were nodes already "
               "(pdan, psub), so nothing conflicts. Molbog is listed under Palawanic. Nine Table 2 languages of these "
               "groups are lects with their reflexes of *R against PGCPh *ɡ (Tagalog, Bikol, Cebuano, Mansaka, "
               "Hanunóo, Palawan Batak, Western Bukidnon Manobo, Bolaang Mongondow, Gorontalo). The Table 2 languages "
               "outside Greater Central Philippines are still not lects.")
W.finish(OUT)
