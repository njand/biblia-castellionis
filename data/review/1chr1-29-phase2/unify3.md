# The Old Testament's people and places in the New Testament: one spelling across the Bible (unifier U3, 2026-11-28)

Decision 88 (Nathan, 2026-11-27: "Unify spellings for names that refer to the same person/place"), carried across the
Testaments: for a person or place of the Old Testament, **the OT (Hebrew-based) form wins** over the New Testament's
Greek-based one (Claude's call, put to Nathan and not objected to), its stem and marks taken over and each place
keeping the case its syntax needs, in the OT form's declension (*Esrōmum* → *Hesrōnem*, as the OT declines *Hesrōn*).
Where the OT's own marks are wrong by the dictionaries, both Testaments are brought to the right form (Isaiah,
the Sodomites). People and places found only in the New Testament are not touched (a later pass checks the NT within
itself); nor is the printed text (`text/orig/`).

**Method.** Every settled verse (`text/*.usfm`, Genesis–2 Kings and the 27 NT books) and 1 Chronicles' preview
(`text/draft/1CH.preview.usfm`) read by script into one table; each English name of the WEB (which gives the NT's OT
figures their Hebrew forms: *Hezron*, *Uzziah*, *Peleg*) paired with the Latin word of its verse nearest in letters,
and the forms of the names the WEB has in both Testaments compared (186 names). Then by hand: the two genealogies
(Matt 1, Luke 3:23–38, against Gen 5, 11, Ruth 4, 1–2 Kings, 1 Chr 1–3), Acts 7 and 13, Hebrews 5–7 and 11, Rom 4,
9–11, 15, Gal 3–4, Jas 2, 5, 1 Pet 3, 2 Pet 2, Jude, Rev 2, 7, 11, 20, and the OT figures, places and peoples the
Gospels and Acts name (unify2's §d 6 and unify1's §d 4 list among them). Every stem compared with its marks; the
dictionaries asked through `python -m pipeline latin macron`; the Hebrew taken by script from `sources/parallel/wlc/`,
the Greek from `sources/parallel/tr/`.

**Found the same in both Testaments** (no change): Abraham, Isaac, Jacob, Joseph, Judah (*Jūd-*), Perez (*Phārēs,
Phārem, Phāris*), Zerah, Tamar, Rahab, Salmon, Boaz, Obed, Ruth, David, Uriah, Solomon, Rehoboam, Asa, Jehoshaphat,
Joram, Uzziah (*Ozīās*), Jotham, Ahaz, Manasseh, Amon, Josiah, Jehoiakim (*Jōācim-*, Matt 1:11), Shealtiel,
Zerubbabel, Nathan, Terah, Nahor, Shelah (*Sala*), Eber (*Heber, Hebris*), Cainan son of Arphaxad (*Caīnān-*, Gen
11:12–13 as Luke 3:36), Shem, Noah, Lamech, Methuselah, Enoch, Seth, Adam, Eve, Cain, Abel, Melchizedek and Salem
(*Melchisedech-*, *Solyma*), Sarah, Hagar, Rebekah, Esau, Rachel, Levi, Pharaoh, Moses, Aaron, Joshua (*Jōsua*),
Balaam, Balak, Gideon, Barak, Samson, Jephthah, Samuel, Kish (*Cīs*), Abiathar, Elijah, Elisha, Naaman, Jezebel,
Jonah, Zechariah son of Berechiah (*Zacharīæ, Barachīæ*, the OT's spelling of the names), Michael, the twelve tribes
of Rev 7 (but Issachar), Abijah's priestly course (Luke 1:5 *Ābīānæ*, 1 Chr 24:10 *Ābīæ*); Jerusalem, Jericho,
Jordan, Bethlehem, Zion, Galilee, Samaria, Sidon, Tyre, Damascus, Syria, Egypt, Babylon, Mesopotamia, the Chaldeans,
Canaan, Midian, Sinai, Shechem (*Sichem-*), Gaza, Azotus (*Azōt-*, Ashdod), Joppa, Kidron, Zarephath, Idumaea,
Euphrates, Ethiopia, Arabia, Gomorrah, Magog, Moloch, the Medes (*Mēdī*).

**Output**: §c, 22 items, 56 Apply lines against the settled books (36 in the NT, 20 in the OT); §b, no Apply line (four
forms rows to change in 1 Chronicles, for the merge). Checked by `review check` (below).

## a. The pairs

The NT's form, the OT's (settled, or 1 Chronicles' preview), the winner. *Why*: **OT** the OT form wins; **D** the
dictionaries correct the OT's marks, and both Testaments take the corrected form; **M** the OT's own forms differ,
its most frequent wins.

| Person / place | Hebrew / Greek | NT | OT | Winner | Why |
|---|---|---|---|---|---|
| Hezron, Perez's son | חֶצְרוֹן / Ἐσρώμ | *Esrōmum, Esrōmus* (Matt 1:3), *Esrōmī* (Luke 3:33) | *Hesrōn, -ōnem, -ōnis* (Gen 46:9, 12, Exod 6:14, Num 26, Ruth 4:18–19; 1 Chr 2) | *Hesrōn-* | OT (third declension, as the OT declines it) |
| Ram, Hezron's son | רָם / Ἀράμ | *Arāmum, Arāmus* (Matt 1:3–4), *Arāmī* (Luke 3:33) | *Rāmum, Rāmus* (Ruth 4:19; 1 Chr 2:9–10) | *Rām-* | OT; *Arām-* is Shem's son Aram (Gen 10:22–23), another man |
| Amminadab | עַמִּינָדָב / Ἀμιναδάβ | *Amīnādāb-* (Matt 1:4, Luke 3:33) | *Ammīnādāb-* (Exod 6:23, Num 1:7 …, Ruth 4:19–20) | *Ammīnādāb-* | OT |
| Nahshon | נַחְשׁוֹן / Ναασσών | *Naassōnem, Naasson* (Matt 1:4), *Naassōnis* (Luke 3:32) | *Nahasōn, -ōnem, -ōnis* (Exod 6:23, Num 1:7 …, Ruth 4:20) | *Nahasōn-* | OT |
| Jesse | יִשַׁי / Ἰεσσαί | *Jessæum, Jessæus* (Matt 1:5–6); *Isæa* (Rom 15:12, the adjective) | *Īsæus, Īsæum, Īsæī* (Ruth 4:17, 22, 1 Sam 16–22; Luke 3:32 and Acts 13:22 already *Īsæī*) | *Īsæ-* | OT (Rom 15:12 takes the OT's long *Ī*) |
| Abijam (Abijah), king of Judah | אֲבִיָּם / Ἀβιά | *Ābīam* (acc.), *Ābīās* (Matt 1:7) | *Ābīamus, Ābīamum, Ābīamī* (1 Kgs 14:31, 15:1–8; 1 Chr 3:10 by U2) | *Ābīamum, Ābīamus* | OT (unify2 §d 6) |
| Hezekiah | חִזְקִיָּה / Ἐζεκίας | *Ezeciam, Ezeciās* (Matt 1:9–10) | *Ezechiās, -am, -æ* (2 Kgs 16–20, 1 Chr 3:13) | *Ezechi-* | OT (Gaffiot *Ezĕchĭās*, Wiktionary *Ezechīās*: the *ch*) |
| Jehoiachin (Jeconiah) | יְהוֹיָכִין (2 Kgs), יְכָנְיָה (1 Chr) / Ἰεχονίας | *Jechoniam, Jechoniās* (Matt 1:11–12) | *Jōāchin, Jōāchinem, Jōāchinis* (2 Kgs 24:6–17, 25:27; 1 Chr 3:16–17 by U2) | *Jōāchin-* | OT (the two elements reversed, as U2 counted them one name: §d 1) |
| Serug | שְׂרוּג / Σαρούχ | *Sarūchī* (Luke 3:35) | *Sarugus, Sarugum* (Gen 11:20–22, 1 Chr 1:26) | *Sarugī* | OT |
| Reu | רְעוּ / Ῥαγαῦ | *Ragāvī* (Luke 3:35) | *Reus, Reum* (Gen 11:18–20, 1 Chr 1:25) | *Reī* | OT |
| Peleg | פֶּלֶג / Φαλέκ | *Phalecī* (Luke 3:35) | *Phalegus, Phalegum* (Gen 10:25, 11:16–18, 1 Chr 1:19, 25) | *Phalegī* | OT (Wiktionary *Phaleg*) |
| Arphaxad | אַרְפַּכְשַׁד / Ἀρφαξάδ | *Arphaxātī* (Luke 3:36) | *Arphaxadus, -um* (Gen 10:22–24, 11:10–13, 1 Chr 1:17–24) | *Arphaxadī* | OT |
| Jared | יֶרֶד / Ἰαρέδ | *Jarēthī* (Luke 3:37) | *Jaredus, Jaredum* (Gen 5:15–18, 1 Chr 1:2) | *Jaredī* | OT |
| Mahalaleel | מַהֲלַלְאֵל / Μαλελεήλ | *Maleleēlis* (Luke 3:37) | *Mahalaleēl, -ēlem* (Gen 5:12–15, 1 Chr 1:2) | *Mahalaleēlis* | OT |
| Kenan (Cainan), Enosh's son | קֵינָן / Καϊνάν | *Caīnānis* (Luke 3:37) | *Cēnānem, Cēnan* (Gen 5:9–12, 1 Chr 1:2) | *Cēnānis* | OT (Luke 3:36's Cainan, Arphaxad's son, is Gen 11:12–13's *Caīnān-*: kept) |
| Enosh (Enos) | אֱנוֹשׁ / Ἐνώς | *Ēnōsī* (Luke 3:38) | *Enossus, Enossum* (Gen 4:26, 5:6–9, 1 Chr 1:1) | *Enossī* | OT (Castellio's *ss*; Gaffiot *Ēnōs* is the Greek form) |
| Obed | עוֹבֵד | *Ōbēdīs* (Luke 3:32, gen.) | *Ōbēd, Ōbēdem* (Ruth 4, 1 Chr 2:12) | *Ōbēdis* | the third declension's short *-is* (every other genitive of Luke 3:23–38 in *-is* is short); marks only |
| Saul, king | שָׁאוּל / Σαούλ | *Saūlem* (Acts 13:21) | *Saūlus, Saūlum* (1 Sam 9 – 2 Sam, 170 places) | *Saūlum* | OT (its second declension; Paul's *Saulus*: §d 4) |
| Hamor, Shechem's father | חֲמוֹר / Ἐμμόρ | *Emōris* (Acts 7:16) | *Hemōr, -ōris* (Gen 33:19, 34, Josh 24:32, Judg 9:28) | *Hemōris* | OT |
| Korah | קֹרַח / Κόρε | *Corānāque* (Jude 11, the adjective) | *Cōra, Cōræ*, adjective *Cōrānæ, Cōrānī, Cōrānus* (Exod 6:24, Num 16, 26; 1 Chr 9, 12, 26) | *Cōrān-* | OT (the long *ō*) |
| Beor, Balaam's father | בְּעוֹר / Βοσόρ | *Bosoris* (2 Pet 2:15) | *Beōris* (Gen 36:32, Num 22:5, 24:3, 15, 31:8, Deut 23:4, Josh 13:22, 24:9) | *Beōris* | OT (the same man; the Greek's *Bosor*: §d 2) |
| Issachar | יִשָּׂשכָר | *Issacharis* (Rev 7:7) | *Issāchar, -aris, Issāchariān-* (Gen 46:13 … 40 places); *Issachārem* once (Gen 30:18) | *Issāchar-* | OT, M (Gen 30:18 follows) |
| Isaiah | יְשַׁעְיָהוּ / Ἠσαΐας | *Ēsāiās, -æ, -ā, -am* (22 places, Matt–Rom) | *Ēsaiās, -æ, -ā, -am* (2 Kgs 19–20, 11 places) | *Ēsāi-* | D: Gaffiot *Esāĭās*, Wiktionary *Ē̆sāïās*, Morpheus *Ēsāiās*: all a long *ā*; the vocalic *i* (names-settled §5) unchanged |
| Haran, the city | חָרָן / Χαρράν | *Charræ* (Acts 7:2, 4) | *Charram, Charrā* (Gen 11:31, 12:4–5); *Harānem, Harāne* (Gen 27:43, 28:10, 29:4, 2 Kgs 19:12) | *Harān-* | OT, M (4 to 3), and the Hebrew-based form (*Charra* is the Greek's, Χαρράν); the question in §d 3 |
| Ramah | הָרָמָה / Ῥαμά | *Ramam* (Matt 2:18) | *Rāma, Rāmam* (Josh 18:25, 19:29, 1 Sam 19:19, 22:6, 1 Kgs 15:17) | *Rāmam* | OT (Ramah of Benjamin, Josh 18:25, as Jer 31:15) |
| Sharon | הַשָּׁרוֹן / τὸν Σάρωνα (TR) | *Assarōnis* (Acts 9:35) | *Sarōnis, Sarōne*, *Sarōnius* (1 Chr 5:16, 27:29) | *Sarōnis* | OT (Castellio's *Assarōn* keeps the article, *Ἀσσάρωνα*; as U2's *Baalātham* → *Baalam*); 1 Chronicles is not yet settled, its form is the preview's |
| Nineveh, the Ninevites | נִינְוֵה / Νινευΐ | *Ninivītæ* (Matt 12:41, Luke 11:32), *Ninivītīs* (Luke 11:30) | *Nīnivem* (Gen 10:11–12, 2 Kgs 19:36) | *Nīniv-* | OT (the Hebrew's *ī*; Wiktionary *Nīnivē*, Morpheus *Nīnivītae*; Gaffiot leaves *Ninivē* unmarked) |
| Sodom, the Sodomites | סְדֹם / Σοδομῖται | *Sodomītānōrum, Sodomītānæ* (Matt 10:15, 11:24) | *Sodomitārum* (Gen 18:20), *Sodomitānī* (19:4), *Sodomitānīs* (Deut 32:32) | *Sodomīt-* | D: Gaffiot *Sŏdŏmītæ*; the OT's short *i* is the slip (its *Samarītān-*, *Bēthlehemīta*, *Madiānīt-* are long) |
| the Elamites | עֵילָם / Ἐλαμῖται | *Elamitæ* (Acts 2:9) | *Elamitārum* (Gen 14:1) | *Elamīt-* | D, both changing: the TR's Ἐλαμῖται (as Σοδομῖται, Gaffiot *Sŏdŏmītæ*); no dictionary knows the word (§d 5) |
| Media | מָדָי / Μῆδοι | *Mēdī* (Acts 2:9) | *Mēdicæ* (2 Kgs 18:11); *Mediā* (2 Kgs 17:6) | *Mēd-* | D, M: Gaffiot *Mēdī*, Morpheus *Mēdia, Mēdiā*; 2 Kgs 17:6 follows |

## b. 1 Chronicles

No draft fix: 1 Chronicles' preview already has the OT forms the NT now takes (*Hesrōn, Rāmus, Ammīnādāb, Nahasōn,
Īsæus, Ābīamus, Ezechiās, Jōāchin, Sarugus, Reus, Phalegus, Arphaxadus, Jaredus, Mahalaleēl, Cēnan, Enossus,
Issāchar, Sarōn-*). **For the merge, if §c 18 (Isaiah) is accepted**: the marks of the same name in 1 Chronicles' forms
rows (`data/decisions/1Chr.forms.tsv`), three other men called Jeshaiah (יְשַׁעְיָה), whose draft words (*Esaias*,
*Esaiae*) do not change, only their marks: 1Chr.3.21 *Ēsaiās* → *Ēsāiās*; 1Chr.25.3 *Ēsaiās* → *Ēsāiās*; 1Chr.25.15
*Ēsaiæ* → *Ēsāiæ*; 1Chr.26.25 *Ēsaiās* → *Ēsāiās*. (Not written here: this pass writes only this file.)

## c. Settled-book edits (against `text/<BOOK>.usfm`, marks as there)

**Decision:** accept all except 19 (Nathan, 2026-11-27, decision 88; item 19 replaced by 23, Claude: the city and the man kept apart as Castellio has them)

1. **Matt 1:3–4, Luke 3:33** Hezron: *Esrōm-* → *Hesrōn-* (§a).
    **Apply:** `Matt.1.3` la: `Phārēs Esrōmum.` → `Phārēs Hesrōnem.`
    **Apply:** `Matt.1.3` la: `Esrōmus Arāmum.` → `Hesrōn Rāmum.`
    **Apply:** `Luke.3.33` la: `Esrōmī fīliī` → `Hesrōnis fīliī`
2. **Matt 1:4, Luke 3:33** Ram: *Arām-* → *Rām-*; Amminadab: *Amīnādāb-* → *Ammīnādāb-*.
    **Apply:** `Matt.1.4` la: `Arāmus Amīnādābum.` → `Rāmus Ammīnādābum.`
    **Apply:** `Luke.3.33` la: `Amīnādābī fīliī, Arāmī fīliī` → `Ammīnādābī fīliī, Rāmī fīliī`
3. **Matt 1:4, Luke 3:32** Amminadab and Nahshon: *Naass-* → *Nahas-*.
    **Apply:** `Matt.1.4` la: `Amīnādābus Naassōnem.` → `Ammīnādābus Nahasōnem.`
    **Apply:** `Matt.1.4` la: `Naasson Salmōnem.` → `Nahasōn Salmōnem.`
    **Apply:** `Luke.3.32` la: `Naassōnis fīliī` → `Nahasōnis fīliī`
4. **Luke 3:32** Obed's genitive: *Ōbēdīs* → *Ōbēdis* (marks only).
    **Apply:** `Luke.3.32` la: `Ōbēdīs fīliī` → `Ōbēdis fīliī`
5. **Matt 1:5–6, Rom 15:12** Jesse: *Jessæ-* → *Īsæ-*; Rom 15:12's adjective *Isæa* → *Īsæa*.
    **Apply:** `Matt.1.5` la: `Ōbēd Jessæum.` → `Ōbēd Īsæum.`
    **Apply:** `Matt.1.6` la: `Jessæus Dāvīdem` → `Īsæus Dāvīdem`
    **Apply:** `Rom.15.12` la: `Isæa rādīx` → `Īsæa rādīx`
6. **Matt 1:7** Abijam: *Ābīam, Ābīās* → *Ābīamum, Ābīamus* (as 1 Kgs 14:31, 15:7 and 1 Chr 3:10).
    **Apply:** `Matt.1.7` la: `Roboāmus Ābīam.` → `Roboāmus Ābīamum.`
    **Apply:** `Matt.1.7` la: `Ābīās Asam.` → `Ābīamus Asam.`
7. **Matt 1:9–10** Hezekiah: *Ezeci-* → *Ezechi-*.
    **Apply:** `Matt.1.9` la: `Achazus Ezeciam.` → `Achazus Ezechiam.`
    **Apply:** `Matt.1.10` la: `Ezeciās Manassem.` → `Ezechiās Manassem.`
8. **Matt 1:11–12** Jehoiachin: *Jechoni-* → *Jōāchin-* (as 2 Kgs 24–25 and 1 Chr 3:16–17; §d 1).
    **Apply:** `Matt.1.11` la: `Jōācimus] Jechoniam,` → `Jōācimus] Jōāchinem,`
    **Apply:** `Matt.1.12` la: `Jechoniās genuit` → `Jōāchin genuit`
9. **Luke 3:35** Serug, Reu, Peleg: *Sarūchī, Ragāvī, Phalecī* → *Sarugī, Reī, Phalegī*.
    **Apply:** `Luke.3.35` la: `Sarūchī fīliī, Ragāvī fīliī, Phalecī fīliī` → `Sarugī fīliī, Reī fīliī, Phalegī fīliī`
10. **Luke 3:36** Arphaxad: *Arphaxātī* → *Arphaxadī*.
    **Apply:** `Luke.3.36` la: `Arphaxātī fīliī` → `Arphaxadī fīliī`
11. **Luke 3:37–38** Jared, Mahalaleel, Kenan, Enosh: *Jarēthī, Maleleēlis, Caīnānis, Ēnōsī* → *Jaredī, Mahalaleēlis,
    Cēnānis, Enossī* (Luke 3:36's *Caīnānis* is Arphaxad's son, Gen 11:12–13 *Caīnān-*, and stays).
    **Apply:** `Luke.3.37` la: `Jarēthī fīliī,` → `Jaredī fīliī,`
    **Apply:** `Luke.3.37` la: `Maleleēlis fīliī, Caīnānis fīliī` → `Mahalaleēlis fīliī, Cēnānis fīliī`
    **Apply:** `Luke.3.38` la: `Ēnōsī fīliī` → `Enossī fīliī`
12. **Matt 2:18** Ramah: *Ramam* → *Rāmam*.
    **Apply:** `Matt.2.18` la: `apud Ramam` → `apud Rāmam`
13. **Matt 12:41, Luke 11:30, 11:32** the Ninevites: *Ninivīt-* → *Nīnivīt-*.
    **Apply:** `Matt.12.41` la: `Hominēs Ninivītæ` → `Hominēs Nīnivītæ`
    **Apply:** `Luke.11.30` la: `signum Ninivītīs` → `signum Nīnivītīs`
    **Apply:** `Luke.11.32` la: `Hominēs Ninivītæ` → `Hominēs Nīnivītæ`
14. **Acts 7:16** Hamor: *Emōris* → *Hemōris*.
    **Apply:** `Acts.7.16` la: `fīliīs Emōris` → `fīliīs Hemōris`
15. **Acts 9:35** Sharon: *Assarōnis* → *Sarōnis* (§d 2).
    **Apply:** `Acts.9.35` la: `Lyddæ et Assarōnis` → `Lyddæ et Sarōnis`
16. **Acts 13:21** Saul: *Saūlem* → *Saūlum*.
    **Apply:** `Acts.13.21` la: `Deus Saūlem` → `Deus Saūlum`
17. **Jude 11** Korah: *Corānāque* → *Cōrānāque*; **2 Pet 2:15** Beor: *Bosoris* → *Beōris* (§d 2); **Rev 7:7**
    Issachar: *Issacharis* → *Issācharis*, and **Gen 30:18** *Issachārem* → *Issācharem* (the OT's other 40 places).
    **Apply:** `Jude.1.11` la: `Corānāque` → `Cōrānāque`
    **Apply:** `2Pet.2.15` la: `Bosoris fīliī` → `Beōris fīliī`
    **Apply:** `Rev.7.7` la: `Ex Issacharis` → `Ex Issācharis`
    **Apply:** `Gen.30.18` la: `Issachārem` → `Issācharem`
18. **2 Kgs 19–20** Isaiah: *Ēsai-* → *Ēsāi-*, the NT's form and the dictionaries' (§a; 1 Chronicles' Jeshaiahs in §b).
    **Apply:** `2Kgs.19.2` la: `ad Ēsaiam` → `ad Ēsāiam`
    **Apply:** `2Kgs.19.5` la: `Ezechiānī Ēsaiæ` → `Ezechiānī Ēsāiæ`
    **Apply:** `2Kgs.19.6` la: `Ēsaiās illīs` → `Ēsāiās illīs`
    **Apply:** `2Kgs.19.20` la: `Tum Ēsaiās` → `Tum Ēsāiās`
    **Apply:** `2Kgs.20.1` la: `vēnit Ēsaiās` → `vēnit Ēsāiās`
    **Apply:** `2Kgs.20.4` la: `cum Ēsaiā,` → `cum Ēsāiā,`
    **Apply:** `2Kgs.20.7` la: `jussit Ēsaiās` → `jussit Ēsāiās`
    **Apply:** `2Kgs.20.8` la: `dīxit Ēsaiās:` → `dīxit Ēsāiās:`
    **Apply:** `2Kgs.20.11` la: `ab Ēsaiā vāte` → `ab Ēsāiā vāte`
    **Apply:** `2Kgs.20.14` la: `Tum Ēsaiās` → `Tum Ēsāiās`
    **Apply:** `2Kgs.20.16` la: `Et Ēsaiās,` → `Et Ēsāiās,`
19. **Gen 11:31, 12:4–5, Acts 7:2, 7:4** Haran, the city: *Charr-* → *Harān-* (§a; the alternative in §d 3).
    **Apply:** `Gen.11.31` la: `ad Charram` → `ad Harānem`
    **Apply:** `Gen.12.4` la: `cum Charrā` → `cum Harāne`
    **Apply:** `Gen.12.5` la: `apud Charram` → `apud Harānem`
    **Apply:** `Acts.7.2` la: `antequam Charræ habitāsset` → `antequam Harāne habitāsset`
    **Apply:** `Acts.7.4` la: `Charræ habitāvit` → `Harāne habitāvit`
20. **Gen 18:20, 19:4, Deut 32:32** the Sodomites: *Sodomit-* → *Sodomīt-*, as Matt 10:15, 11:24 (Gaffiot *Sŏdŏmītæ*).
    **Apply:** `Gen.18.20` la: `Sodomitārum` → `Sodomītārum`
    **Apply:** `Gen.19.4` la: `Sodomitānī` → `Sodomītānī`
    **Apply:** `Deut.32.32` la: `Sodomitānīs` → `Sodomītānīs`
21. **Gen 14:1, Acts 2:9** the Elamites: *Elamit-* → *Elamīt-* (§d 5).
    **Apply:** `Gen.14.1` la: `Elamitārum` → `Elamītārum`
    **Apply:** `Acts.2.9` la: `Elamitæ` → `Elamītæ`
22. **2 Kgs 17:6** Media: *Mediā* → *Mēdiā*, as 2 Kgs 18:11 *Mēdicæ*, Acts 2:9 *Mēdī* (Gaffiot *Mēdī*, Morpheus *Mēdiā*).
    **Apply:** `2Kgs.17.6` la: `in Mediā` → `in Mēdiā`

23. **Gen 27:43, 28:10, 29:4, 2 Kgs 19:12** Haran, the city: *Harān-* → *Charr-* (Claude, in place of item 19, §d 3).
   Castellio keeps Abraham's brother *Harān* (הָרָן; Gen 11:26–31, *Lōtō … ex Harāne*) apart from the city *Charra*
   (חָרָן; Gen 11:31, 12:4–5, Acts 7:2, 7:4 *Charræ*, the Greek Χαρράν). One spelling for the city, and one for the man.
    **Apply:** `Gen.27.43` la: `in Harānem,` → `in Charram,`
    **Apply:** `Gen.28.10` la: `Bersabā Harānem contendēns,` → `Bersabā Charram contendēns,`
    **Apply:** `Gen.29.4` la: `“Ex Harāne,”` → `“Ex Charrā,”`
    **Apply:** `2Kgs.19.12` la: `Gōzānem, Harānem,` → `Gōzānem, Charram,`

## d. Doubts and questions (nothing applied)

1. **Jeconiah in Matthew** (§c 8). U2 counted Jehoiachin and Jeconiah one name (the elements reversed) and gave 1 Chr
   3:16–17 the settled *Jōāchin-*; Matthew follows. But *Jechonias* is the name Matthew's Greek and the Vulgate give,
   and the one Jeremiah (*Jeconiah*, *Coniah*) and Esther will meet. If Nathan would rather keep Matthew's *Jechoni-*,
   reject §c 8 (and U2's 1 Chr 3:16–17 can be reconsidered with it).
2. **The NT's Greek letters for the same man or place**, applied under the rule but for review: 2 Pet 2:15 *Bosoris*
   (the TR's Βοσόρ for Beor, בְּעוֹר: the consonants differ, perhaps an Aramaic pronunciation); Acts 9:35 *Assarōnis*
   (the article kept, Ἀσσάρωνα of the early printed Greek; the TR has τὸν Σάρωνα); Luke 3:35 *Ragāvī* (Ῥαγαῦ for
   Reu, רְעוּ, the *ayin* heard as *g*); Matt 1:3–4 *Arām-* (Ἀράμ for Ram). Each is the Greek spelling of the OT
   name, so taken as another form of it.
3. **Haran** (§c 19). Rule M and the Hebrew-based form give *Harān-* (Gen 27:43, 28:10, 29:4, 2 Kgs 19:12), changing
   Gen 11:31, 12:4–5 and Acts 7:2, 4. But in Gen 11:31 Castellio writes *Lōtō … ex Harāne nepōte … ad Charram*:
   Abraham's brother Haran (הָרָן) and the city (חָרָן) kept apart, and *Charr-* is the city's form in the whole
   Bible five times against four. Alternative: *Charr-* everywhere for the city (*Charram* Gen 27:43, 28:10, 2 Kgs
   19:12, *Charrā* 29:4), Gen 11–12 and Acts 7 unchanged. Nathan's call; §c 19 as written takes *Harān-*.
4. **Left: the NT's own people with OT names** (not OT figures; for the NT pass): Paul's *Saulus, Saule, Saulum*
   (Acts 7–26) against King Saul's *Saūl-* (the same Hebrew name, שָׁאוּל); Luke 3:28 *Hērīs* (Er) against Judah's son
   *Ēr* (Gen 38); Luke 3:29 *Eliezeris*, Matt 1:13–15 *Eliācīmus, Sadōcus, Eleāzarus*, Luke 3:24–31 *Lēvis, Simeōnis,
   Jūdæ, Jōsēphī, Nāthanī* (the OT spellings already). Luke 1:5's Elisabeth (*Elisabeta*) and Aaron's wife Elisheba
   are other women.
5. **The Elamites** (§c 21): both Testaments agree on *Elamit-*; changed only because the suffix *-īta* is long
   wherever the dictionaries know it (Gaffiot *Sŏdŏmītæ*; Wiktionary *Madiānītae*; Morpheus *Nīnivītae*) and the
   Greek has Ἐλαμῖται. No dictionary knows *Elamita* itself. Reject §c 21 if that is not evidence enough.
6. **Not changed, for the record:**
   - Lydda (Acts 9:32–38 *Lydda*) and Lod (1 Chr 8:12 *Lōdamque*): the town's Greek name of the NT's time, another
     name rather than another spelling; left.
   - Sodom and Gomorrah: the NT declines them as neuter plurals (*Sodomīs, Sodomōrum, Gomorrīs*: the Greek Σόδομα),
     the OT as feminine singulars (*Sodomam, Gomorram*); the stems agree, the declension is grammar; left.
   - Prophets whose books are not yet in the edition keep the NT's forms, which agree with the OT's spelling of
     other men of the same name: *Ōsēā* (Rom 9:25; King Hoshea *Ōsēa*, 2 Kgs 15:30, 17:1), *Jōēle* (Acts 2:16; the
     Joels of 1 Sam 8:2, 1 Chr), *Jēremīā* (Matt 2:17, 27:9; 2 Kgs 23:31 *Jēremīæ*), *Daniēle* (Matt 24:15; 1 Chr 3:1
     *Daniēl*); NT only so far: *Jōbī* (Jas 5:11), *Remphanis* (Acts 7:43), *Gabriēl*.
   - Uzziah: Matt 1:8–9 *Ozīās* agrees with 2 Kgs 15:13, 30–34; the OT also calls him *Āzariās* (2 Kgs 14:21, 15:1–27), another
     name, left.
7. **OT-internal, for a later pass** (not NT clashes): the people of Jacob, *Jācōbæ-* in Gen 35:5, 49:7, 2 Sam 23:1
   (and Luke 1:33, Acts 7:46, Rom 11:26) but *Jācōbē-* in Balaam's and Moses' songs (Num 23:7–24:5, Deut 32:9, 33:4,
   33:10: nine places); 1 Sam's Ramah *Rāmātha(m)* beside *Rāma(m)* (Samuel's town, two Hebrew forms).

## Check

`python -m pipeline review check` on a copy of this file with the Decision line set to `accept`, `--all`: 22 items,
56 Apply lines, **56 `ok`** (all against the settled books), 2026-11-28.
