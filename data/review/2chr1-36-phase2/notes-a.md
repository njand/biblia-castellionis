# 2 Chronicles 1–18: light notes (Old Testament search), reader A

Built 2026-11-26 in phase 2 of decision 85 (PLAN.md §4), beside `propose`, by the process in `../ot-notes-process.md`
(decisions 1A–4A), as 2 Kings' (`../2kgs1-25-phase2/notes-a.md`, settled 2026-11-23 with one note) and 1 Kings'
(three notes, 2026-11-22), with the bar as it now stands (Nathan, 2026-11-19: no note for a departure without plot or
theological significance, a name, place or number included; 2026-11-21: a note where the book would contradict itself
and the Hebrew does not; `../num-notes.md` §F: a construal the context sets right is left out). Kind A when the NRSVue
and the BSB both leave the Hebrew for an ancient version and Castellio keeps it; kinds B and C where his reading or his
text departs from the Hebrew against the NRSVue, the BSB and the Hebrew agreeing, and nobody calls the passage
uncertain. Chapters 19–36 are reader B's. Castellio's 1554 annotations on these chapters and the 1554 text's margins,
read on the page in this pass, are in `notes-1554-a.md`. Names in note text as the preview has them
(`text/draft/2CH.preview.usfm`); the Apply lines are checked against the preview (`python -m pipeline review check
data/review/2chr1-36-phase2/notes-a.md --to text/draft/2CH.preview.usfm`: the two proposed, `2 ok`; the four
"only if accepted" lines, which the tool does not parse in that form, checked on a copy with them made plain Apply
lines: `6 ok`).

**Sources read:**
- `../2chr-notes-candidates.md` (`python -m pipeline notes 2Chr`), its entries for chapters 1–18: the BSB *against MT*
  1:5, 3:1, 3:4, 7:21, 9:4, 10:14, 10:16, 15:8; *with MT* 13:2; *other* 5:9, 8:17; 11 numbers (1:2, 3:12, 4:7, 7:8,
  10:13, 13:1, 13:3, 13:17, 13:21, 14:9, 15:11); one short verse (3:12); Castellio's one mark (25:28) is reader B's.
- The NRSVue (Bible Gateway, read 2026-11-26) for chapters 1–18 with all its footnotes (not stored): 1:13, 2:1, 2:2,
  2:10 (twice), 3:3, 3:4, 3:10, 3:13, 3:14, 3:16, 4:5, 5:9, 5:10, 6:12, 7:18, 7:19, 7:20 (twice), 8:16, 9:4, 9:6, 9:11,
  9:15, 9:16, 9:21, 13:13, 13:19, 14:1, 14:2, 14:3, 14:13, 14:15, 15:8 (twice), 16:1, 17:3, 17:6, 18:16, 18:18, 18:21;
  chapters 10–12 have cross-references only. The NET was not read. Every verse of 1–18 read in the preview against the
  BSB, and the verses below against the WLC, the Clementine Vulgate, Brenton's LXX and the KJV (`sources/parallel/`);
  the printed text `text/orig/draft/2CH.usfm`; the verse readers' reports `r1.md`–`r5.md` (r1 1:16–17 and the asterisk
  at 4:11; r2 6:13's footnote; r3 9:12, 9:18, 9:21; r4 13:3, 13:17, 12:3, 13:5, 13:9; r5 15:11, 15:8's footnote,
  16:8, 18:30) and the names reader's `names.md`.
- 1738's 5 footnotes in these chapters and its 4 asterisks, from phase 1 (`data/witnesses/read-1738/2Chr1-36.tsv`,
  `../2chr1-36-transcription.md` § For phase 2, `../2chr1-36-transcription-readers.md`).
- The printings: 1738 as printed (`text/orig/draft/2CH.usfm`), **1554** (canvases 239–248, 834) on page images read
  here (`notes-1554-a.md`), **1573** through the MDZ search API and its hOCR only (no 1573 page image read).

The yield is **2 notes proposed in 18 chapters** (0.11 a chapter). **18:29** repeats in Chronicles the reading Nathan
accepted at 1 Kgs 22:30 (Jehoshaphat told to wear Ahab's clothes, from the Greek): the same note, so the Bible does
not note it in one book and not the other. **13:3** is near the bar: Castellio cuts Abijah's battle to a tenth of the
Hebrew's numbers (40,000 against 80,000, 50,000 slain, for 400,000, 800,000 and 500,000), deliberately, as his 1554
annotation says (*cum sit hic numerus incredibilis*). No kind A passes. Four places where his text departs from the
Hebrew without plot (9:12 and 9:18 corrected from Kings, 15:11's 600 oxen, 17:1's victory over Israel) are recommended
left out, with Apply lines ready.

## A. Modern Bibles follow the versions (kind A)

None proposed. The one place where the NRSVue and the BSB both leave the Hebrew and Castellio keeps it is **15:8**
(§C item 6). At 1:5 (*illīc esset*), 1:13 (*ab ōrāculōrum tabernāculō*, "from"), 8:16 (*ex quō diē*, "from"), 9:4
(*quæ in Jōvæ templō sacrificia faciēbat*, "burnt offerings" for the Hebrew's "ascent"), 10:14 (*Meus pater vōs gravī
jugō pressit*) and 10:16 (*videntēs*) Castellio already reads as the versions and the modern Bibles do. Everywhere
else one of the two keeps the Hebrew (§F).

## B. Castellio's text departs from the Hebrew (kind C)

**Decision:**

1. **18:29** *monuitque Isrāēlītārum rēx Jōsāphātum, ut prœlium initūrus habitum mūtāret, et ipsīus rēgis Achābī
   vestītum indueret, neque nōn ipse rēx Isrāēlītārum habitum mūtāvit*: Ahab tells Jehoshaphat to change his dress
   and to **put on Ahab's own clothes**. The Hebrew וְאַתָּה לְבַשׁ בְּגָדֶיךָ, "but you put on your (own) robes"; the BSB "but you
   wear your royal robes", the NRSVue with no note at 18:29 (its notes in the chapter are 18:16, 18:18, 18:21,
   each "Heb *he*"; its wording of 18:29 was not taken down), the KJV "but put thou on thy robes", the Clementine Vulgate *tu autem induere vestibus
   tuis*. Brenton's LXX has καὶ σὺ ἔνδυσαι τὸν ἱματισμόν μου, "and you put on **my** clothing": Castellio follows the Greek,
   here as in 1 Kgs 22:30, the same scene told again.
   **Why it passes the bar**: it is **the same reading as the settled 1 Kgs 22:30, which Nathan accepted with a note**
   (2026-11-22: it changes the ruse of the battle; Castellio's 1554 annotation on 1 Kgs 22:30, canvas 833, argues for
   it from the charioteers' mistake, 18:31 here: *ratī rēgem esse Isrāēlītārum*). Chronicles has no annotation of its
   own on it (the annotations *IN II. PARALIPOMENON* skip from chapter 13 to 20: `notes-1554-a.md` §1), but the reading
   is the same, and a reader who meets the note in Kings and not here would take the two Latin texts to differ. 1554
   (canvas 248, column 467, zoom `sources/mdz-1554/z248-18_29.jpg`: *ut prælium initu-|rus habitũ mutaret,
   & ipſius regis Achabi ue-|ſtitum indueret: neq; non ipſe rex Iſraelitarum*), 1573 (canvas 293, search API: *& ipſius
   regis Achabi veſtitum indueret*), 1738 (`text/orig/draft/2CH.usfm`) alike. The note is 1 Kgs 22:30's word for word
   (the Hebrew is the same: וְאַתָּה לְבַשׁ בְּגָדֶיךָ); words checked with `pipeline latin macron-check` (*Hebraicē* as the
   settled notes have it).
   **Recommendation (Claude): accept.**
   **Apply:** `2Chr.18.29` la: `Achābī vestītum indueret, neque` → `Achābī vestītum indueret\f + \fr 18:29 \ft Hebraicē וְאַתָּה לְבַשׁ בְּגָדֶיךָ, ‘tū vērō indue vestēs tuās’; Castelliō Septuāgintā sequitur, ut Rēg. I 22:30.\f*, neque`

2. **13:3, 13:17** *Ābīās, dīrēctīs in aciem quadrāgintā mīllibus lēctōrum mīlitum, (cum Jeroboāmus contrā eum in aciem
   īnstrūxisset octōgintā mīlitum item ēgregiōrum mīllia,)* … (13:17) *cæsīs eōrum quīnquāgintā mīllibus ēlēctōrum
   mīlitum*: **40,000 against 80,000, and 50,000 of Israel slain**. The Hebrew אַרְבַּע־מֵאוֹת אֶלֶף, שְׁמוֹנֶה מֵאוֹת אֶלֶף and חֲמֵשׁ־מֵאוֹת אֶלֶף,
   **400,000, 800,000 and 500,000**; the NRSVue and the BSB the same, neither with a note; the KJV, the Clementine
   Vulgate (*quadringenta … octingenta … quingenta millia*) and Brenton's LXX (τετρακοσίαις … ὀκτακοσίαις …
   πεντακόσιαι χιλιάδες) the same. **Castellio's own, and deliberate**: his 1554 annotation (canvas 834, column 364,
   zoom `sources/mdz-1554/z834-2chr-9-20.jpg`; `notes-1554-a.md` §1) says *In Hebræo est, Quadringenta, itemq; mox
   octingenta, & in uictoria quingenta millia. Sed cum sit hic numerus incredibilis, sequi malui Græcum & Latinum
   interpretem, & Iosephum, qui omnes in hoc conueniunt*; 1573 prints the same annotation after the chapter (canvas 291,
   hOCR: *ANNOTATIO. 3 Quadraginta militum item egregiorum millia.) In Hebræo est, Quadringenta …*), and 1738 marks the
   place with an asterisk (row 1128, *egregio-/rum millia,) \* surrexit*). The Greek and Latin he followed are not the
   texts we have: the Clementine Vulgate and Brenton's LXX in `sources/parallel/` have the Hebrew's numbers; which
   printings of the Vulgate, the Septuagint and Josephus read 40,000 was not found (unverified). 1554 (canvas 245,
   zooms `z245-13_3.jpg`, `z245-13_17.jpg`: *Abias directis | in aciem quadraginta millibus lectorum mili-|tum ( cum
   Ieroboamus contra eum in aciem | inſtruxiſſet octoginta militum item egregiorũ*; *quinquaginta millibus electorum
   militum*), 1573 (canvases 290–291, hOCR) and 1738 alike.
   **Why it passes the bar (near it)**: a number, so dropped by the rule of 2026-11-19 unless it carries the story. For
   it: it is **every number of the battle at once, by a factor of ten, on purpose**, in the book's greatest slaughter
   (the Chronicler's point is God's victory for an outnumbered Judah over a vast army; the Latin keeps the odds, two to
   one, but not the scale); Castellio judged the Hebrew "incredible" and said so, which is a judgment on the text a
   reader comparing a modern Bible would want to know is his, not a misprint; and the context does not set it right.
   Against it: the odds and the outcome are unchanged, and Castellio elsewhere keeps the book's huge armies (11:1
   180,000; 14:8 580,000; 14:9 a million; 17:14–18 1,160,000), so his Chronicles does not contradict itself. Gen 8:14's
   day and 1 Kgs 10:27's gold were left out as details; this is larger, and stated.
   **Recommendation (Claude): accept, as near the bar** (leave out if no number is ever to be noted). Words checked with
   `pipeline latin macron-check`.
   **Apply:** `2Chr.13.3` la: `ēgregiōrum mīllia,)` → `ēgregiōrum mīllia\f + \fr 13:3 \ft Hebraicē אַרְבַּע־מֵאוֹת אֶלֶף … שְׁמוֹנֶה מֵאוֹת אֶלֶף, ‘quadringenta mīllia … octingenta mīllia’, et 13:17 חֲמֵשׁ־מֵאוֹת אֶלֶף, ‘quīngenta mīllia’; Castelliō numerōs ut incrēdibilēs minuit.\f*,)`

## C. Places near the bar (recommended left out)

**Decision:**

3. **9:12** *Tum rēx Solomō rēgīnæ Sabæ dedit, quidquid illa petere voluit, præter ea, quæ eī suā sponte dedit rēx*:
   "besides what the king gave her **of his own accord**". The Hebrew of Chronicles מִלְּבַד אֲשֶׁר־הֵבִיאָה אֶל־הַמֶּלֶךְ, "besides what
   **she had brought** to the king"; the BSB "far more than she had brought the king", the NRSVue "beyond what she had
   brought", the Vulgate *multo plura quam attulerat*, the LXX ἐκτὸς πάντων ὧν ἤνεγκε. Castellio **corrected Chronicles
   from Kings**, as his own margin says: 1554 prints beside *ᵃ præter ea* the gloss *a quædã poſtulãti dedit, quædã
   ultro. Correxi autem hũc locum ex 3.Reg.10.* (canvas 243, zoom `sources/mdz-1554/z243-9_12.jpg`); 1 Kgs 10:13's
   Hebrew has "besides what he gave her by the hand of King Solomon" (his settled 1 Kgs 10:13 *præter ea, quibus illam
   … ultrō dōnāvit*). 1573 has the margin too (canvas 289, hOCR fragments *quædam po-|… dit, quædam | vltro.Corre-|xi
   aut hunc*); 1738 prints it as footnote b) with *ex 3. Reg. 10, 19.* (the *19* not in 1554; `notes-1554-a.md` §3).
   It changes only what the queen took home; no plot. **Recommendation (Claude): leave out.**
   **Apply (only if accepted against the recommendation):** `2Chr.9.12` la: `suā sponte dedit rēx: atque` → `suā sponte dedit rēx\f + \fr 9:12 \ft Hebraicē מִלְּבַד אֲשֶׁר־הֵבִיאָה אֶל־הַמֶּלֶךְ, ‘præter ea, quæ illa rēgī attulerat’; Castelliō ex Rēgum librō priōre corrigit.\f*: atque`

4. **9:18** *cujus soliī sex erant gradūs, aureaque soliī fornix ā tergō*: "and a **golden arch behind** the throne".
   The Hebrew וְכֶבֶשׁ בַּזָּהָב לַכִּסֵּא מָאֳחָזִים, "and a **footstool of gold**, fastened to the throne"; the BSB and the NRSVue the
   same (the NRSVue with no note here), the Vulgate *scabellum aureum*. Castellio emends Chronicles from 1 Kgs 10:19
   ("the top of the throne was round behind", מֵאַחֲרָיו), as his 1554 annotation says: *A tergo.) מאחריו legendum uidetur,
   ut in tertij Regum decimo. Alioqui si מאחזים legas, non constabit sententia* (canvas 834, column 364); his settled
   1 Kgs 10:19 *fastīgium ā tergō rotundum*. 1738 marks the place with an asterisk (*a tergo, \**) and glosses *solii*
   with footnote c) *ea pars, quæ a tergo est, et fornicatur* (1554's margin b). A furnishing of the throne: dropped by
   the rule of 2026-11-19, as 1 Kgs 7's and 2 Kgs' furnishings. **Recommendation (Claude): leave out.**
   **Apply (only if accepted against the recommendation):** `2Chr.9.18` la: `fornix ā tergō, et` → `fornix ā tergō\f + \fr 9:18 \ft Hebraicē וְכֶבֶשׁ בַּזָּהָב לַכִּסֵּא מָאֳחָזִים, ‘et scabellum aureum soliō adhærēns’; Castelliō ex Rēgum librō priōre corrigit.\f*, et`

5. **15:11** *immolārunt eō diē Jōvæ ex prædā, quam addūxerant, bovēs sescentōs, pecorumque septem mīllia*: **600**
   oxen where the Hebrew has שְׁבַע מֵאוֹת, **700**; the BSB, the NRSVue, the KJV, the Vulgate (*septingentos*) and the LXX
   (ἑπτακοσίους) the same, no note anywhere. **Castellio's own, not 1738's**: 1554 *bo-|ues ſexcentos, pecorumq;
   ſeptem millia* (canvas 246, zoom `sources/mdz-1554/z246-15_11.jpg`), 1573 *boues fexcentos* (canvas 292, search
   API), 1738 and 1750 the same. No annotation, no asterisk, and not the tenth of 13:3: a slip of Castellio's own or a
   source not found. A number in a list of sacrifices, no plot: dropped by the rule of 2026-11-19. **Recommendation
   (Claude): leave out.**
   **Apply (only if accepted against the recommendation):** `2Chr.15.11` la: `bovēs sescentōs, pecorumque` → `bovēs sescentōs\f + \fr 15:11 \ft Hebraicē שְׁבַע מֵאוֹת, ‘septingentōs’.\f*, pecorumque`

6. **15:8** *Hāc Obœdī vātis ōrātiōne et vāticinātiōne audītā*: kind A by the letter. The Hebrew וְהַנְּבוּאָה עֹדֵד הַנָּבִיא,
   "and the prophecy, Oded the prophet"; the NRSVue "the prophecy of Azariah son of Oded" (note "Compare Syr Vg: Heb
   *the prophecy, the prophet Oded*"), the BSB the same (note "Vulgate and Syriac (see also verse 1 and LXX); Hebrew
   does not include Azariah son of"). Castellio keeps the Hebrew. A name, and the context sets it: 15:1 has the
   speaker, *Āzariās, Obœdī fīlius*, and the Hebrew is no less at odds with 15:1 than the Latin. **Recommendation
   (Claude): leave out** (no Apply line; the preview's *Obœdī* waits on the names reader's call 1 in any case).

7. **17:1** *Eī successit in rēgnum Jōsāphātus ejus fīlius, quī victīs ā sē Isrāēlītīs, mīlitēs … disposuit*: "who,
   **having defeated the Israelites**, stationed troops …". The Hebrew וַיִּתְחַזֵּק עַל־יִשְׂרָאֵל, "and he strengthened himself
   against Israel"; the BSB and the KJV the same, the NRSVue with no note, the Vulgate *et invaluit contra Israël*, the
   LXX κατίσχυσεν … ἐπὶ τὸν Ἰσραήλ. Castellio takes חזק על as "prevail over", a sense it has (2 Chr 27:5, Jotham and the
   Ammonites, וַיֶּחֱזַק עֲלֵיהֶם); the modern Bibles read it as defence. It implies a victory over Israel that the book does
   not tell; but nothing later turns on it (17:2 has the garrisons in the cities of Ephraim Asa had taken, 18:1 the
   marriage alliance with Ahab either way). A construal, not another text; 1554 (canvas 247, zoom
   `sources/mdz-1554/z247-17_1.jpg`: *qui uictis à ſe Iſraelitis, milites in omnibus*) and 1573 (canvas 292, search
   API) the same. **Recommendation (Claude): leave out.**
   **Apply (only if accepted against the recommendation):** `2Chr.17.1` la: `victīs ā sē Isrāēlītīs,` → `victīs ā sē Isrāēlītīs\f + \fr 17:1 \ft Hebraicē וַיִּתְחַזֵּק עַל־יִשְׂרָאֵל, ‘et invaluit contrā Isrāēlītās’.\f*,`

## D. 1738's footnotes (recommended: none printed)

**Decision:**

1738 prints 5 lettered footnotes in chapters 1–18 (`%` rows of `data/witnesses/read-1738/2Chr1-36.tsv`; readers 02,
03, 04, 05). As in Joshua through 2 Kings (`../2kgs1-25-phase2/notes-a.md` §D), the edition prints no glosses
(brief.md: "No marginal notes or commentary"). Four are 1554's margins; 6:13's is not in 1554 and seems to be 1573's
(`notes-1554-a.md` §3). Each, with what it glosses:

- **6:13** *a) fecerat enim suggestum instar lauacri æneum,* (on *adstāns*: Solomon "stood by the bronze laver", where
  the Hebrew's כִּיּוֹר is a bronze platform he stood on, the BSB and the NRSVue "platform", no note; the gloss says the
  *lavācrum* was a platform shaped like a laver). A furnishing; the gloss already reconciles the two.
- **9:12** *b) quædam postulanti dedit, quædam vltro. Correxi autem hunc locum ex 3. Reg. 10, 19.* (§C item 3: the
  correction is of 9:12 itself, as 1554's margin shows, not of 9:18 as phase 1 wondered).
- **9:18** *c) ea pars, quæ a tergo est, et fornicatur.* (on *soliī … fornix*: §C item 4).
- **13:5** *d) inuiolabili.* (on *salītō fœdere*, "a covenant of salt": "inviolable").
- **15:8** *e) nefarios deos.* (on *nefās*: "wicked gods", the Hebrew's "abominations").

None calls for a note beyond §C. **Recommendation (Claude):** print none.

## E. 1738's asterisks

1738's four asterisks with no footnote in these chapters **each stand at the lemma of one of Castellio's four 1554
annotations on chapters 1–18** (canvas 834, *IN II. PARALIPOMENON*; `notes-1554-a.md` §2), as in Ruth through
2 Kings:

- **4:10** (*meridiem. \* Faciebat item Hiramus*, row 286, reader 01; the brief and the transcription place it at 4:11,
  before *Faciēbat*, but it closes 4:10): the annotation on *ad dextrum latus orientale secundum meridiem*, which
  side is "right" (commentary).
- **9:15** (*sexcentena-/ria, \* et trecentos*, row 829, reader 03; listed as 9:17 in the brief): the annotation on
  *scuta ex auro ductili sexcentenaria*, the shekels understood, and the mina of a hundred shekels from 1 Kgs 10:17
  (commentary; the NRSVue's "Heb lacks *shekels*" is the same point).
- **9:18** (*a tergo, \**, row 835): the emendation from Kings, §C item 4.
- **13:3** (*millia,) \* surrexit*, row 1128, reader 04): the numbers, §B item 2.

The edition prints no asterisks.

## F. Considered and left out

- **The tool's candidates**, besides the items above: **1:5**, **9:4**, **10:14**, **10:16** (Castellio with the versions,
  §A); **3:1** *in eō locō, quī ejus patrī Dāvīdī mōnstrātus … fuerat* (the BSB "where the LORD had appeared to his
  father David", the NRSVue the same: the place "shown" to David, near enough); **3:4** *altitūdō centum vīgintī* (the
  Hebrew's 120 cubits; the BSB 20 with some LXX and the Syriac, the NRSVue 120 with "Meaning of Heb uncertain": not
  both, and uncertain); **7:21** *quod fuerit singulāre* (the Hebrew's "which is (was) exalted"; the BSB "a heap of
  rubble" with some LXX, the NRSVue "now exalted" with the Hebrew); **5:9** *ut eōrum capita ad frontem penetrālis ex
  arcā exstārent* (the Hebrew's "from the ark"; the NRSVue "from the holy place", Gk and Hebrew mss, the BSB neither: a
  furnishing); **8:17** *Ēlōtha* (a name); **13:2** *Michajam, Ūrīēlis fīliam* (the Hebrew's, with the BSB; 11:20's
  Maacah daughter of Absalom is the Hebrew's own tension). **The numbers** of 1:2 (*tribūnīs, centuriōnibus*), 3:12
  (the wings grouped in 3:11, the short verse: nothing lost), 4:7 (*quīna*), 7:8 (*septemdiāle*), 10:13 (*senum*, the
  old men, read as six), 13:1 (*duodēvīcēsimum*), 13:21, 14:9 (*deciēs centēnīs mīllibus*): each the Hebrew's.
- **Chronicles beside Castellio's Kings** (the brief asks): where the Hebrew of Chronicles differs from Kings, his
  Chronicles follows the Hebrew of Chronicles: 4:3 *boum simulācra* (1 Kgs 7:24 his *cucurbitārum*), 4:5 *batōrum tria
  mīllia* (1 Kgs 7:26 *duōrum mīllium*), 8:18 450 talents (1 Kgs 9:28 420), 9:25 *stabula quater mīlle* (1 Kgs 4:26
  *quadrāgintā … mīllia*), 9:27 *argentī* (his 1 Kgs 10:27 *aurī*, against the Hebrew there: left out 2026-11-22). He
  makes Chronicles agree with Kings against its own Hebrew at **9:12** and **9:18** (§C items 3–4, both stated by
  him), at **9:21** *in Ciliciam* for Tarshish (as his 1 Kgs 10:22 *Cilica classis*; a place, and the same in both
  books), and at **18:29** (§B item 1, the Greek in both). 1:16–17 has neither Kue nor the KJV's "linen yarn" (מִקְוֵא),
  only *equōrum multitūdinem*, exactly as his 1 Kgs 10:28 (a place, dropped). 18:30 *nē quem omnīnō* for the Hebrew's
  "small or great" (his 1 Kgs 22:31 *nē quem parvum magnumve*): the same sense.
- **The NRSVue alone** (the BSB with the Hebrew, or only a pronoun or name supplied): 1:13 (Castellio "from", with
  it), 3:3 "measurements" (Syr), 3:10, 3:13, 3:14, 6:12, 13:13, 14:13, 18:16, 18:18, 18:21 (Heb "he/they"), 3:16
  "encircling" (Cn: Castellio *catēnās ad penetrāle*, the Hebrew's), 5:10 and 7:18 (Heb lacks "a covenant"), 7:19, 7:20
  (the Hebrew's "them": Castellio *hominēs … iīs*), 9:6, 9:15, 9:16 (Heb lacks "shekels": Castellio *sescentēnāria*,
  *trecentēnāriōs*, his annotation supplying the shekels), 16:1 (Heb lacks "the territory of"), 17:3 "his father" (Gk:
  Castellio *Dāvīdis auctōris suī*, the Hebrew's, with the BSB). 2:1, 2:2, 14:1, 14:2 are the Hebrew's verse numbers;
  2:10, 4:5 measures; 9:21 "Or baboons", 13:19 "Or Ephrain" (Castellio *Ephrainam*, the Qere), 14:3, 17:6 "Or
  Asherahs": alternatives.
- **The Hebrew uncertain** (the NRSVue's notes): 3:4, 9:11 (*gestātiōnēs*), 14:15.
- **Names and peoples**: 12:3 *Libyum, Trōglodytārum, et Æthiopum* (the Greek's Τρωγοδύται, and the Vulgate's
  *Troglodytæ*, for the Hebrew's Sukkiim; r4), 16:8 *Libyumque* (Lubim; r5): names, dropped.
- **His construals the context sets right**: 11:18 *Mahalatham … et Abīchāilem* as two wives (the KJV the same; the BSB
  and the NRSVue make Abihail Mahalath's mother); 11:23 the many wives taken as Rehoboam's own, not sought for his sons;
  13:9 a statement where the Hebrew asks (r4); 16:10 *nōnnūllōs dē populō trucīdāvit* for וַיְרַצֵּץ, "oppressed" (the
  Vulgate *interfecit … plurimos*; 1554, canvas 247, and 1573, canvas 292, the same); 15:16 *mātrem* (the Hebrew's אֵם;
  the BSB "grandmother"), *Pāna* as his settled 1 Kgs 15:13 (left out there); 6:13 the laver (§D); 17:1 (§C item 7).
- **Castellio's marks**: none in chapters 1–18 (25:28 and 33:13 are reader B's).

**For the edition summary (not a note):** two places where 1738's wording is not 1554's and 1573's, both read on the
page in 1554 (`notes-1554-a.md` §4): **3:8** 1554 *Faciebat item ædis ſanctius ſanctuarium … quod*, 1573 the same
(canvas 285, search API), 1750 too (transcription § For phase 2), where 1738 has *ædem sanctioris sanctuarii … quam*
(the form of 3:10, 4:22): a later editor's smoothing, the sense the same; the printed text keeps 1738 and so does the
edited text (no question). **6:13** 1554 *flexis genibus* (canvas 241, zoom `sources/mdz-1554/z241-6_13b.jpg`) and 1573
*flexis genibus* (canvas 287, search API), where 1738 prints *genubus* (r2 kept it as an attested ablative): a question
for Nathan, as 1 Kgs 3:7 *necdum* was (restore *genibus* by a draft fix, as Castellio printed it and as the settled
1 Kgs 8:54 has, or keep 1738's).
