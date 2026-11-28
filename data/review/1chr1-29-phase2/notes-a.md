# 1 Chronicles 1–12: light notes (Old Testament search), reader A

Built 2026-11-27 in phase 2 of decision 85 (PLAN.md §4), beside `propose`, by the process in `../ot-notes-process.md`
(decisions 1A–4A), as 2 Kings' (`../2kgs1-25-phase2/notes-a.md`, settled 2026-11-23 with one note), with the bar as it
now stands (Nathan, 2026-11-19: no note for a departure without plot or theological significance, a name, place or
number included; 2026-11-21: a note where the book would contradict itself and the Hebrew does not; `../num-notes.md`
§F: a construal the context sets right is left out). Kind A when the NRSVue and the BSB both leave the Hebrew for an
ancient version and Castellio keeps it; kinds B and C where his reading or his text departs from the Hebrew against the
NRSVue, the BSB and the Hebrew agreeing, and nobody calls the passage uncertain. Chapters 13–29 are reader B's (1738's
chapter 13 begins at the KJV's 12:39; these chapters are on the KJV's numbering, as the preview). Castellio's 1554
annotations on these chapters and the 1554 text's margins, read on the page in this pass, are in `notes-1554-a.md`.
Names in note text as the preview has them (`text/draft/1CH.preview.usfm`). The chapters are genealogies (1–9), Saul's
death (10) and David's heroes and allies (11–12): almost every departure is a name or a number.

**Sources read:**
- `../1chr-notes-candidates.md` (`python -m pipeline notes 1Chr`), its entries for chapters 1–12: the BSB *against MT*
  1:6, 1:17, 1:22, 1:36, 1:40, 1:41, 1:42, 1:50, 2:11, 2:50, 3:5, 4:3, 4:13, 6:26, 6:28, 6:59, 6:60, 7:25, 8:29, 9:41,
  12:33; *with MT* 1:4, 2:6, 2:42, 4:7, 4:33, 6:27, 6:40, 7:13, 9:42, 11:20; *other* 1:24, 2:24, 6:77, 7:28, 8:30,
  11:11, 11:34; 21 numbers (3:1, 3:4, 3:5, 3:6, 3:8, 4:27, 5:13, 5:14, 5:18, 7:1, 7:7, 8:1, 8:39, 9:24, 9:26, 12:14,
  12:20, 12:26, 12:36); one short verse (1:49). No Castellio's mark in these chapters (the file's one, 18:8, is reader
  B's and a false hit).
- The NRSVue (Bible Gateway, read 2026-11-27) for chapters 1–12 with all its footnotes (not stored): 1:12, 1:17, 1:42
  (twice), 1:48, 1:49, 1:51 (three), 1:54, 2:6, 2:9, 2:18 ("Meaning of Heb uncertain"), 4:3, 4:6, 4:7, 4:13, 4:14, 4:17
  (twice), 4:22 (twice), 4:24; 5:6, 5:24, 5:26, 6:1, 6:16, 6:27, 6:28 (twice), 6:58, 6:72, 7:1, 7:6, 7:23 (twice),
  7:27, 7:35, 8:3, 8:7 (twice), 8:29, 8:33 (twice), 8:38; 9:41, 9:44, 10:7, 10:14, 11:11 (twice), 11:20 (three), 11:21
  (twice), 11:22 (twice), 11:27, 11:34, 12:4, 12:5, 12:18, 12:21, 12:27, 12:33. The NET was not read. The verses below
  read in the preview and the printed text (`text/orig/1CH.usfm`) against the BSB, the WLC, the Clementine Vulgate,
  Brenton's LXX and the KJV (`sources/parallel/`); the verse readers' reports `r1.md`–`r5.md` (r3 left 6:28 *Vasnis*
  and 6:57 *oppida asyla* to the notes; r5 11:40 *Gareb* and 11:12's asterisk) and the names readers' `names1.md`,
  `names2.md`.
- 1738's six asterisks in these chapters (2:18, 2:24, 2:54, 3:5, 3:22, 11:12) and no lettered footnote, from phase 1
  (`data/witnesses/read-1738/1Chr1-29.tsv`, `../1chr1-29-transcription.md`, `../1chr1-29-readers/` readers 01, 02, 04).
- The printings: 1738 as printed (`text/orig/1CH.usfm`), **1554** (canvases 221, 222, 224, 229, 833, 834) on page
  images read here (`notes-1554-a.md`), with the locating pass (`notes-1554-locate.md`); **1573** through the MDZ search
  API only.

The yield is **no note proposed in 12 chapters**. Castellio's seven 1554 annotations here are on names, a construal
and places he calls corrupt; two of them (2:18, 2:24) defend departures from the Hebrew after the Greek and the old
Latin, and only 2:24's is a departure the modern Bibles do not share. It, Samuel's firstborn at 6:28 (kind A) and the
hero missing at 11:40 are recommended left out with Apply lines ready, as names or genealogy without plot.

## A. Modern Bibles follow the versions (kind A)

None proposed. The places where both the NRSVue and the BSB leave the Hebrew are all names in lists: 1:17 ("The sons of
Aram" added), 2:50, 4:13 (*Meonothai*), 6:28 (*Joel*: §C item 1), 8:29 (*Jeiel*), and 12:33 ("to David", not a name
but the object supplied); 9:41 *Achazum* Castellio adds with them. Each below (§C, §F).

## B. Castellio's text departs from the Hebrew (kind C)

None proposed (2:24, Castellio's own departure after the Greek, is near the bar: §C item 2).

## C. Places near the bar (recommended left out)

**Decision:**

1. **6:28** *Samuēlis fīliī fuērunt, prīmus Vasnis et Ābīās*: "Samuel's sons were the first **Vashni**, and Abijah".
   The Hebrew וּבְנֵי שְׁמוּאֵל הַבְּכֹר וַשְׁנִי וַאֲבִיָּה (WLC 6:13), the KJV "the firstborn Vashni, and Abiah", the
   Vulgate *primogenitus Vasseni, et Abia*: Castellio follows the Hebrew as pointed. The NRSVue "Joel his firstborn,
   the second Abijah" (notes: "Gk Syr: Heb lacks *Joel*"; "Lucianic Syr: Heb *Vashni, and Abijah*"), the BSB "Joel his
   firstborn and Abijah his second son" (note: "See Syriac and some LXX manuscripts (also verse 33 and 1 Samuel 8:2);
   Hebrew The sons of Samuel: the firstborn Vashni, then Abiah"): **kind A**, as reader r3 saw. Castellio's book
   then names Samuel's firstborn twice: *Vasnis* here, *Jōēl* at 6:33 (*Hēmān cantor, Jōēlis fīlius, Samuēlis nepōs*)
   and at 1 Sam 8:2 (settled: *quōrum grandiōrī Jōēl, alterī Ābīās nōmen erat*). **Why it is near the bar**: Joel and
   Abijah are the corrupt judges whose conduct moved Israel to ask for a king (1 Sam 8:1–5), so the name has some
   weight, and a reader comparing a modern Bible finds Joel missing. **Against it**: a name (the rule of 2026-11-19),
   and the Hebrew contradicts itself in the same way (it too has Vashni here and Joel at 6:33), so the rule of
   2026-11-21 does not call for it. 1554 (canvas 224, column 423: *Sa-|muelis filij fuerunt primus Vasnis & Abias.*),
   1573 (canvas 270, search API: *primus Vasnis & Abias*), 1738 alike; 1554 has no annotation. Words checked with
   `pipeline latin macron-check` (*Hebraicē* as the settled notes; *Jōēl* as the preview's 6:33).
   **Recommendation (Claude): leave out.**
   **Apply (only if accepted against the recommendation):** `1Chr.6.28` la: `prīmus Vasnis et Ābīās.` → `prīmus Vasnis\f + \fr 6:28 \ft Hebraicē הַבְּכֹר וַשְׁנִי, quod etiam ‘prīmōgenitus, et secundus’ legī potest; prīmōgenitus Jōēl erat (6:33).\f* et Ābīās.`

2. **2:24** *Post Hesrōnis obitum Cālēbus cum Ephrātā congressus est. Hesrōnis uxor erat Ābīa, quæ ex eō peperit
   Ashūrem Thecuæ patrem*: "after Hezron's death **Caleb went in to Ephrathah**". The Hebrew וְאַחַר מוֹת־חֶצְרוֹן
   בְּכָלֵב אֶפְרָתָה וְאֵשֶׁת חֶצְרוֹן אֲבִיָּה וַתֵּלֶד לוֹ, "and after the death of Hezron **in Caleb-ephrathah**, Hezron's wife Abijah
   bore him …"; so the NRSVue ("After the death of Hezron in Caleb-ephrathah, Abijah wife of Hezron bore him Ashhur",
   no note) and the BSB ("After Hezron died in Caleb-ephrathah, his wife Abijah bore to him Ashhur", with the note "Or
   *After Hezron died, Caleb had relations with Ephrathah, the wife of Hezron his father, and she bore*; see also LXX").
   Castellio follows the Greek (Brenton: *ἦλθε Χαλὲβ εἰς Ἐφραθά*) and the Vulgate (*ingressus est Caleb ad Ephratha*),
   and says so in his 1554 annotation (canvas 833, column 362: *Calebus cum Ephrata congressus est.) Et hic eosdem
   secutus sum interpretes*; 1738 marks it with an asterisk, row 150; `notes-1554-a.md` §1). His Ephrathah is Caleb's
   own wife (2:19 *Mortuā Azūbā, dūxit Cālēbus Ephrātham*), so the book does not contradict itself, and nothing in the
   genealogy changes but where Hezron died. A genealogy with no plot: dropped by the rule of 2026-11-19. 1554 (canvas
   221, column 418: *Post Hesronis obi-|tum Calebus cū Ephratha congressus est*), 1573 (canvas 267, search API), 1738
   alike. **Recommendation (Claude): leave out.**
   **Apply (only if accepted against the recommendation):** `1Chr.2.24` la: `Cālēbus cum Ephrātā congressus est.` → `Cālēbus cum Ephrātā congressus est.\f + \fr 2:24 \ft Hebraicē וְאַחַר מוֹת־חֶצְרוֹן בְּכָלֵב אֶפְרָתָה, ‘post mortem Hesrōnis in Cālēb Ephrāthā’; Castelliō Septuāgintā et Vulgātam sequitur.\f*`

3. **11:40** *Īra Jethræus,*: Castellio lists one Ithrite where the Hebrew has two, עִירָא הַיִּתְרִי גָּרֵב הַיִּתְרִי, "Ira the
   Ithrite, **Gareb the Ithrite**"; the NRSVue, the BSB, the KJV, the Vulgate (*Ira Jethræus, Gareb Jethræus*) and
   Brenton's LXX (*Γαβὴρ ὁ Ἰεθρὶ*) all have him, and Castellio's own 2 Sam 23:38 (settled: *Īra Jethrius, Garebus
   Jethrius*). 1554 lacks him too (canvas 229, column 430: *Ira Iethræus, Vrias Hettæus*; `notes-1554-locate.md`),
   and 1573's search API finds no *Gareb* in 1 Chronicles: so the omission is Castellio's (an eye-skip from one
   *Iethræus* to the next, perhaps), not 1738's, and the words stay (reader r5). One name in a list of heroes: dropped
   by the rule of 2026-11-19. **Recommendation (Claude): leave out.**
   **Apply (only if accepted against the recommendation):** `1Chr.11.40` la: `Īra Jethræus,` → `Īra Jethræus,\f + \fr 11:40 \ft Hebraicē sequitur גָּרֵב הַיִּתְרִי, ‘Garebus Jethræus’, quem Castelliō omittit.\f*`

4. **2:18** *Cālēbus, Hesrōnis fīlius uxōrem dūxit Azūbam et Jerīōtham*: the Hebrew הוֹלִיד אֶת־עֲזוּבָה אִשָּׁה וְאֶת־יְרִיעוֹת, "begot
   Azubah, a wife, and Jerioth". Castellio's 1554 annotation (canvas 833, column 362) calls the Hebrew's verb absurd
   (a wife begotten by her husband) and follows the Greek and old Latin, "married Azubah and Jerioth"; 1738's asterisk,
   row 133. **The modern Bibles give the same sense**: the NRSVue "had children by his wife Azubah and by Jerioth"
   (note "Meaning of Heb uncertain"), the BSB the same, no note. Nothing for a reader to be misled by. **Recommendation
   (Claude): leave out** (no Apply line).

5. **2:50** *Hōs fīliōs habuit Cālēbus Hūris fīlius, Ephrāthæ prīmōgenitus*: "Caleb **son of Hur**, Ephrathah's
   firstborn", where 2:19 has Hur Caleb's son. The Hebrew אֵלֶּה הָיוּ בְּנֵי כָלֵב בֶּן־חוּר בְּכוֹר אֶפְרָתָה reads so too (the KJV "the
   sons of Caleb the son of Hur, the firstborn of Ephratah"); the BSB "These were the descendants of Caleb. The sons of
   Hur the firstborn of Ephrathah" (note: "LXX and Vulgate; Hebrew *son*"); the NRSVue begins "These were the
   descendants of Caleb." (no footnote on the verse; I did not see the rest of its wording). Kind A by the BSB, and the
   book contradicts itself, but the Hebrew does too: not called for by the rule of 2026-11-21. Genealogy, no plot. 1554
   (canvas 222, column 419: *Hos filios habuit Calebus Huris filius, Ephra-|thæ primogenitus*) and 1738 alike.
   **Recommendation (Claude): leave out** (no Apply line).

## D. 1738's footnotes

None in chapters 1–12 (its seven lettered footnotes are in 15–26: reader B's).

## E. 1738's asterisks

1738's six asterisks with no footnote in these chapters (2:18, 2:24, 2:54, 3:5, 3:22, 11:12; rows 133, 150, 212, 237,
271 reader 01, 1101 reader 04) **each stand at the lemma of one of Castellio's 1554 annotations *IN LIBROS
PARALIPOMENON*** (canvases 833–834; `notes-1554-a.md` §2), as in Ruth, 1–2 Samuel and 1–2 Kings. The three rows the
transcription left unplaced are **150 = 2:24, 212 = 2:54, 271 = 3:22** (reader 01's words). The seventh annotation,
4:21, has no asterisk in 1738 (checked on the page, leaf 464); 1573 prints it (search API, canvas 269). The edition
prints no asterisks. Five are commentary: 2:54 and 4:21 places he cannot construe or calls corrupt; 3:22 *sex* with
five names (the Hebrew's, and the NRSVue's "six"); 11:12 Eleazar where 2 Sam 23 has Shammah, the place *mutilatus*
(the Hebrew's); 3:5 *Bethsaba* for the Hebrew's Bath-shua, a name (the BSB "Bathsheba" too). Two defend departures:
2:18 (§C item 4) and 2:24 (§C item 2).

## F. Considered and left out

- **The tool's candidates**, besides the items above: **names** read by the BSB or the NRSVue against the Hebrew, where
  Castellio has the Hebrew's or a traditional form: 1:6 *Riphatus* (with the Vulgate, the BSB, the NRSVue; the WLC
  Diphath), 1:22 *Ebalem*, 1:36 *Sephis*, 1:40 *Alian*, *Sephis*, 1:41 *Hamran*, 1:42 *Jachan*, 1:50 *Pai*, 2:6 *Dara*,
  2:11 *Salmam … Salma*, 2:42 *Maresæ*, 4:7 *Seohar*, 4:33 *Baal*, 6:40 *Baasejæ*, 7:13 *Sellumus*, 8:30 (no *Ner*),
  9:42 *Jaaram*, 11:34 *Hassemi Gezonensis filii*; **1:17** (both moderns add "The sons of Aram", the NRSVue "Cn";
  Castellio keeps the Hebrew's list as Shem's, as 1554, canvas 221, column 417); **4:13** (*Meonothai*, kind A; his 4:14
  has *Meonothais genuit Ophram*, the Hebrew's); **8:29** *Abīgabaōn* (the Hebrew's "the father of Gibeon" made a name;
  both moderns supply *Jeiel*); **9:41** *Achazum* (with the versions, the NRSVue and the BSB); **4:3** *familiārum
  capita* (the Hebrew's "these were the father of Etam" construed; the NRSVue "sons", Gk); **6:26–27** (the BSB's and
  the NRSVue's Elkanah and "Samuel his son": a line of names); **6:59, 6:60** (the BSB alone adds Juttah and Gibeon from
  Joshua 21; the NRSVue keeps the Hebrew, as Castellio); **6:77** (the BSB's LXX note; Castellio the Hebrew's two towns); **7:25** (the BSB alone, "his son");
  **7:28** *Adaja* (Ayyah); **12:33** *sine ūllā simulātiōne alacrēs* (both moderns add "to David", Gk; he has come to
  David at Hebron, 12:23 and 12:38: the context sets it); **1:4** (the Hebrew's bare list, kept); **1:24** (no Cainan, the
  Hebrew's). **11:11** *ex trīgintā præcipuus* (the *ketiv* "the Thirty", where the NRSVue has "the Three" and the BSB
  "the officers": neither agrees with the other) and **11:20–21** *alterōrum trium præcipuus … inter alterōs trēs nōmen
  habuit … quamquam ad trēs superiōrēs nōn pervēnit* (his "second three" reconciles the Hebrew's Three with "he did
  not attain to the Three", as in his settled 2 Sam 23:18–19; *nōmen habuit* with the *qere*, the NRSVue and the BSB):
  construals the context sets right. **Numbers**: 3:1, 3:4–3:8 (the Hebrew's 33 years and the nine sons moved a verse,
  the counts the same), 4:27 *sexdecim*, 5:13–14 (*septem* in 5:14 for the Hebrew's "seven" in 5:13), 5:18 (44,760),
  7:1, 7:7 (22,034), 8:1, 8:39, 9:24, 9:26, 12:20 *cōpiārum ducēs* for "chiefs of thousands", 12:26 (4,600), 12:36
  (*quadrāgiēs mīlle*): each the Hebrew's, the tool's flags from words for "four", "second", "third" spelt out or moved.
  **12:14** *quōrum minimus centuriō, maximus tribūnus erat mīllēnārius* ("the least a commander of a hundred, the
  greatest of a thousand", the KJV's construal; the NRSVue "the least equal to a hundred and the greatest to a
  thousand", the BSB "a match for": the Hebrew's לְמֵאָה … לְאָלֶף can be either; no note in either Bible): a construal, no plot.
  **1:49** (short: *Saulō Baalhānān Achobōris fīlius*, "to Shaul [succeeded] Baal-hanan", the Hebrew's "Shaul died and
  Baal-hanan reigned" in his ellipsis, as from 1:44 *Mortuō Balā successit in rēgnum Jōbābus*).
- **The NRSVue alone** (the BSB with the Hebrew, or the matter only a word supplied): 2:6 *Darda*, 4:22 *Lehem*, 6:27,
  7:1, 7:6, 7:23 *Ephraim* for "he", 8:7, 10:7 "the army", 10:14 "the LORD", 11:22 (twice), 12:18 "and he said"
  (*inquit*: Castellio has it), 12:27.
- **The Hebrew uncertain** (the NRSVue's notes) or alternatives: 2:18 (§C item 4), 1:12, 1:42, 1:48–1:54, 2:9, 4:6,
  4:7, 4:14, 4:17, 4:22, 4:24, 6:58, 6:72, 7:35, 8:3, 8:7, 8:33, 8:38, 9:44, 11:11, 11:27, 12:21.
- **6:57** *Aharōnis nātīs data sunt oppida asȳla Hebrōn et Lebna* (reader r3: only Hebron was a city of refuge, Josh
  21:13): the Hebrew has the plural עָרֵי הַמִּקְלָט before both names, and so the NRSVue ("they gave the cities of refuge:
  Hebron, Libnah with its pasturelands"); only the BSB makes Hebron alone the city of refuge ("Hebron (a city of
  refuge), Libnah", no note). Castellio's is the Hebrew's wording, with the NRSVue. 1554 the same (canvas 224, column 424: *oppida asyla Hebron, & Lebna*).
- **His vocabulary**: 10:13 *tum quia Apollinis, nōn Jōvæ ōrāculum scīscitātus erat* for consulting a medium (the
  Hebrew לִשְׁאוֹל בָּאוֹב): his classical name, the sense kept, as 1 Sam 28:7–8 was left out (`../1sam-notes-b.md` §F).
- **Castellio's marks**: none in chapters 1–12.

**For the edition summary (not a note):** 2:24's place-name *Ephrātā* (1573, 1738) is *Ephratha* in 1554's text (its
annotation's lemma *Ephrata*); the preview has *Ephrātham* (2:19), *Ephrātā* (2:24), *Ephrāthæ* (2:50): one spelling is
the names reader's call, no question for Nathan beyond it. 4:21's annotation has no asterisk in 1738 (recorded in
`docs/editions.md`).
