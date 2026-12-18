# 2 Maccabees 1–15: light notes

**Progress (2026-12-17):** all parts written. **§A** the head note (1:1: the book from the Greek, its place in Castellio's Bible inside the
Josephus history, which 1738 drops); **§B** three more proposed: 4:40 *tyrannō* (a name read as a common noun, with the Vulgate), 12:24
*Sōsitheō* (Dositheus of 12:19, by Castellio's own slip in all three editions), 12:36 *Gorgiānīs* (Esdris dropped); **§C** the three
footnotes (all Castellio's margins; none proposed); **§D** 7:7; **§E** readings against the Greek (numbers and dates: none proposed);
**§F** the edited title; **§G** fixes and numbering for Claude (not notes); **§H** left out near the bar; **§I** place and apparatus in 1554
and 1573; **§J** `docs/editions.md`; the check.

Phase 2 of decision 85, under `notes-brief.md` here (which follows `../sir1-51-phase2/notes-brief.md`), models `../2esd1-16-phase2/notes.md`,
`../1esd1-9-phase2/notes.md` and `../epjer-bar-phase2/notes.md`, decision 88's bar (`../ot-notes-process.md` §2: no note for a number, a
date or a minor name unless who did what changes, or a name is left out, or the reader could be confused). Verse ids are 1738's
(decisions 90, 142), with 7:7 as the edited draft numbers it. The Latin quoted is `text/draft/2MA.preview.usfm` as it stood on 2026-12-17;
the Apply lines are checked against it (each old text inside one line, no marker in it) and must be checked again if the preview is rebuilt.
No 1 Maccabees file in the repo was opened.

**Sources read:**
- `../2macc-notes-candidates.md` (empty: no Hebrew, no BSB or WEB notes), `maps.md`, `STATUS.md`, `r1.md`–`r4.md` here ("Kept as printed",
  names, calls), `../2macc1-15-transcription.md`, `../2macc1-15-draft-fixes.md`, the `%` rows of `data/witnesses/read-1738/2Macc1-15.tsv`,
  `text/orig/2MA.usfm`; the Clementine Vulgate, Brenton's Greek and the WEB through `parallel.aligned(key, '2Macc')` at the verses named;
  1738's OCR (`sources/archive/1738/text.txt`, searched for the Josephus history: not found).
- **1573** (MDZ bsb10141277): hOCR of canvases **16** (the *Ad lectores admonitio*), **22** (the *Ordo librorum*), **661**, **663–672**
  (the Josephus history and 1 Maccabees' head only, to see the order and title) and **684–704** (1 Maccabees' end, 2 Maccabees on 688–701,
  the Josephus history after it). **Page images seen**: 688 (the head, *MACHABAEORVM LIBER II.* and the *Argumentum*), 698 (12:19, 12:24,
  12:43–46 with a reader's handwriting in the margin).
- **1554** (MDZ bsb10196330): hOCR of canvases **5** (title page), **7** (the *admonitio*), **567–580** (the Josephus history, 1 Maccabees'
  head only), **590–610** (2 Maccabees on 593–606, then the Josephus history) and **863–864** (the annotations at the end of the volume).
  **Page images seen**: 593 (the head), 603 (12:24).
- The search API on both copies (*Antiochenum*, *quatuordecim*, *maledicere*, *Nicanor*, *Razis*, *Heliodorus*, *Machabæus*, *fustigio*,
  *Iasonis Cyrenæi*, *Machabæis*, *Machabeis*, *Machabaeos*).
- Everything else from 1554 and 1573 below is from the hOCR, unverified on the page.

## A. The head note

**Decision:** accepted, shortened (Claude, 2026-12-18, under Nathan's "Finish 2 Maccabees phase 2"): 1 Maccabees, settled first, tells the Josephus history in its head note (`text/1MA.usfm` 1:1), so this one says only what differs; the Apply line below is the shortened one.
1. **1:1: what the book is in Castellio's Bible.**
   - **His *admonitio*** (1573 canvas 16, hOCR; 1554 canvas 7, hOCR, the same words): *Vetus de Hebræo, exceptis Iuditha, Sapientia,
     Ecclesiastico, tertio Esdræ, epistola Ieremiæ, Barucho, Machabeis, parte Esdræ Danielis: quæ cùm in Hebræo non extent, de Græco
     transtulimus.* Then: since the Bible's history is broken (*mutila*), holding nothing of what happened *ab Esdræ temporibus vsque ad
     Machabeos, itemq; à Machabeis vsque ad CHRISTVM*, *eam suppleui ex Iosepho*; *Neq; verò id feci, quò supplementum hoc pro sacris literis
     habeatur*, but for readers who want to know those times; *Quòd si cui tamen displicebit hoc supplementum, licebit non legere.* 1554's
     title page says the same (*adiecit ex Flauio Iosepho historiæ supplementum ab Esdræ temporibus usq; ad Machabæos, itemq; à Machabæis
     usq; ad CHRISTVM*, canvas 5, hOCR).
   - **Its place.** In both editions the two books of the Maccabees stand inside that history, between the Testaments: after 4 Esdras,
     *HISTORIAE CONTINVATIO EX IOSEPHO* (from *Antiquities* XI); then *MACHABAEORVM LIBER I* and *LIBER II*; then *QVAE POST MACHABAEOS
     GESTA SVNT, EX FLAVII IOSEPHI ANTIQVITATVM LIBRO DECIMOTERTIO* (§I). 1573's *Ordo librorum* (canvas 22) lists *Historiæ continuatio ex
     Iosepho*, *Machabæorum libri II.*, *Continuatio historiæ ex Iosepho* in that order.
   - **1738** prints no Josephus history (its OCR has neither *CONTINVATIO* nor *Bagoses*, the first chapter's subject in 1554 and 1573;
     unverified on the page). It ends its Old Testament with this book: *Atque hic finis erit.*, then *VETERIS TESTAMENTI FINIS.* (leaf 1154,
     `../2macc1-15-transcription.md`).
   - **No *G.*/*L.* mark** at the head in 1554 or 1573 (page images, canvases 593 and 688) or in 1738; none inside (the readers found none).

   **Why it passes**: decision 92's model, as every book of the Apocrypha settled so far (Tobit, 3 Esdras, Judith, Wisdom, Sirach, the
   Letter, Baruch, Susanna, Bel, 4 Esdras). A reader meets a book no Hebrew Bible has, and Castellio's Bible set it inside a history he
   added and said was not scripture, which the base edition drops. **Against it**: there is no mark in the text to explain, so it is
   lighter than the others; and the clause on the Josephus history belongs as much to 1 Maccabees (being done elsewhere: whichever book
   settles second should not repeat it at length, or 1 Maccabees' head note can say it and this one shorten to the first sentence).
   **Recommendation (Claude): accept.**
   **Apply:** `2Macc.1.1` la: `salūtem et bonam pācem.` → `salūtem et bonam pācem\f + \fr 1:1 \ft Hunc quoque librum, ut priōrem, Castelliō ex Græcō trānstulit; in ejus ēditiōnibus inter Testāmenta stat, ante historiam quam ex Jōsēphō addidit. Ēditiō Lipsiēnsis eum Veteris Testāmentī postrēmum pōnit.\f*.`

## B. Three more proposed

**Decision:** 2–4 accepted (Claude, 2026-12-18): 12:24 keeps Castellio's *Sōsitheō* with its note (all three editions print it); 4:40's note cut to what was seen (the Greek and the Vulgate; the WEB's *Hauran* alone is not "the modern versions").
2. **4:40 *duce quōdam tyrannō*: a name read as a common noun, with the Vulgate.**
   - Brenton's Greek *προηγησαμένου τινὸς Τυράννου* (a name, capitalized); the WEB *under the leadership of Hauran*; the Vulgate *duce quodam
     tyranno*, as Castellio.
   - Castellio's in **1554** (canvas 597, *duce quodam tyranno, ætate iuxta ac men[te]*) and **1573** (canvas 691, *duce quodam tyranno*),
     hOCR; r1 kept it as printed.

   **Why it passes (narrowly)**: decision 88, *a name the text leaves out gets one*. The man leads Lysimachus's attack; the modern Bibles
   name him and Castellio does not. **Against it**: `../ot-notes-process.md` gives none where *a name Castellio reads as an ordinary word with
   the Vulgate or the KJV, the moderns divided*; here the modern versions are not seen divided (the WEB alone seen, with *Hauran*, a form
   the Greek here does not give). **Recommendation (Claude): accept, short**; the weakest of the four.
   **Apply:** `2Macc.4.40` la: `duce quōdam tyrannō,` → `duce quōdam tyrannō\f + \fr 4:40 \ft Græcē nōmen virī est, ‘Tyrannus’; Castelliō ut Vulgāta.\f*,`

3. **12:24 *ā Sōsitheō et Sōsipatrō exceptus*: Dositheus under another name.**
   - 12:19 *Dōsitheus et Sōsipater, quī erant ex Māchabæānōrum ducibus*; at 12:24 Timotheus falls into the hands of the same two, but
     Castellio names the first *Sositheo*. The Greek *τοῖς περὶ τὸν Δωσίθεον καὶ Σωσίπατρον*, the Vulgate *in partes Dosithei et Sosipatris*,
     the WEB *Dositheus and Sosipater*. (12:35's *Dōsitheus quīdam* is another man, of Bacenor's: the Greek *Δωσίθεος δέ τις*.)
   - ***Sositheo* is Castellio's, not 1738's misprint**: **1573** canvas 698, page image: *24 Ipſe Timotheus à Soſitheo, & Soſipatro
     exce-*, with *19 … Doſitheus & Soſipater* on the same page (image); **1554** canvas 603, page image: *theus à Soſitheo & Soſipatro
     exceptus*. 1738 and 1750 the same (r3). So it is not a fix to the edited text (the brief's condition is not met): a slip by attraction
     to *Sosipatro*, carried through every edition seen. Gaffiot has *Sōsitheus* and *Dōsitheus* as separate names (`latin macron`).

   **Why it passes**: decision 88, anything that could confuse over who is who: a reader would take *Sōsitheus* for a third captain.
   **Against it**: Nathan could prefer to correct it in the edited text (*Dōsitheō*), as a plain slip, and keep *Sositheo* only in
   `text/orig/`; then no note. **Recommendation (Claude): keep Castellio's word and accept the note**, since all his editions print it.
   **Apply:** `2Macc.12.24` la: `ā Sōsitheō et` → `ā Sōsitheō\f + \fr 12:24 \ft Græcē et Vulgāta ‘Dōsitheus’, īdem quī 12:19 cum Sōsipatrō dux est.\f* et`

4. **12:36 *pugnantibus Gorgiānīs*: Esdris left out.**
   - The Greek *Τῶν δὲ περὶ τὸν Ἔσδριν ἐπιπλεῖον μαχομένων, καὶ κατακόπων ὄντων*, the Vulgate *At illis qui cum Esdrim erant diutius
     pugnantibus et fatigatis*, the WEB *those who were with Esdris*. Castellio makes the long-fighting, weary men Gorgias's, whom Judas
     then charges (12:37 *Gorgiānōs dē imprōvīsō … adgressus*); the name Esdris is not in his text.
   - His in **1573** (canvas 698, *36 Sed diutius pugnantibus Gorgianis, & iam de[fatigatis]*) and **1554** (canvas 603, *[diu]tius
     pugnantibus Gorgianis, & iam defatiga[tis]*), hOCR; 1573's chapter summary has *Profligati Gorgiani* (canvas 697). r3 kept it.

   **Why it passes**: decision 88 twice: a name left out, and a change in who was fighting and worn out. **Recommendation (Claude):
   accept.** The note says only what the Greek and the Vulgate print; whose side Esdris's men were on is not said in the sources read.
   **Apply:** `2Macc.12.36` la: `pugnantibus Gorgiānīs` → `pugnantibus Gorgiānīs\f + \fr 12:36 \ft Græcē et Vulgāta ‘illīs quī cum Esdrim erant’; Castelliō Gorgiæ mīlitēs facit, quōs Jūdās 12:37 adgreditur.\f*`

## C. The three footnotes: Castellio's margins

All three are **Castellio's own margins**, in both lifetime-line editions at the same place (1738 reletters them):

| 1738 leaf, letter | Text (1738) | Verse | 1573 (canvas, hOCR) | 1554 (canvas, hOCR) |
|---|---|---|---|---|
| 1137 *a)* | *Latinus habet Antiochenum.* | 6:1 *senem Athēniēnsem* | 692 *a Latinus / habet Antio-/chenum.* beside *senem a Atheniensem* | 598 *a Latinus / habet An-/tiochenú.* beside *senem Atheniensem* |
| 1140 *b)* | *suspicans ex pronuntiatione matris, (nam ipse hebraice nesciebat,) eam sibi maledicere.* | 7:24 *exprōbrantem vōcem suspectam habēns* | 693 *Suspicās / ex pronū-/ciatione matris / (nā ipse He-/braice nescie-/bat) eam sibi / [m]aledicere*, call *a* at *expro-/brantem* | 599 *a suspicans / ex pronun-/ciatióe ma-/tris (nā ipse / Hebraicè / nesciebat) / ea sibi ma-/ledicere.* |
| 1149 *a)* | *Latinus quatuordecim.* | 13:15 *ad hominum quattuor mīllia* | 699 *a Latinus / quatuorde[cim]* at *ad hominū a quatuor millia* | 604 *a Latinus / quatuor-/decim.* |

**None is proposed** (decision 88's bar):
- **6:1**: Castellio follows the Greek (*γέροντα Ἀθηναῖον*; the WEB *an old man of Athens*) and notes the Vulgate's *senem quemdam
  Antiochenum*. The modern Bibles agree with him, so no reader of one is misled; a Douay reader would be, which is not the bar. **No**
  (nearest of the three; if Nathan wants Castellio's margins kept where they name a person or place, a note would read *Castelliō in
  margine: ‘Latīnus habet Antiochēnum’.*, anchored at `senem Athēniēnsem,`).
- **7:24**: a gloss on a clear text (the king suspects the mother's Hebrew words of cursing him; she speaks *patriō sermōne*, 7:21, 7:27).
  Decision 67 keeps glosses out. **No.**
- **13:15**: a number (the Greek *τετρακισχιλίους*, 4,000, as Castellio; the WEB *two thousand*; his "Latin" fourteen, though the
  Clementine Vulgate here reads *quatuor millia*). No plot turns on it. **No.**

## D. 7:7

- **1738**: no 7 in the margin (reader 06; the margin clean between 6 and 8); its 7:6 runs on through *Hoc pacto quum primus occubuisset …*.
- **1573 numbers it there**: canvas 693, hOCR, left margin *Secundus.* (a side-head) and *7 Hoc pacto cùm primus occubuisset, illi secundum*,
  after *Deut.32.43* in the margin of 7:6's *Et suis propitiabitur.* So the edited draft's 7:7 (`../2macc1-15-draft-fixes.md` item 1) is
  Castellio's last edition's, not only 1750's.
- **1554** prints no verse numbers (canvas 598: *tiabitur. Hoc pacto cũ primus occubuisset*, run on; its marginal numbers are line counts,
  as in 4 Esdras).
- **No note**: 4 Esdras 8:3–4 (decision 132) was numbered in the edited text on 1573's authority with no note, `text/orig/` keeping 1738's
  skip; the same here. The pages file and the maps already treat 7:7 as numbered (`maps.md`: no row).

## E. Readings against the Greek (kept as printed)

Each is Castellio's, the same in 1573 (and 1554 where looked at); none is proposed, under `../ot-notes-process.md` §2 (*a departure that
touches only a name, a place, a number, a date … dropped*):

| Verse | Castellio | Greek / Vulgate | 1573 (hOCR) | 1554 (hOCR) |
|---|---|---|---|---|
| 1:7 | *annō centēsimō sexāgēsimō* | 169 / *sexagesimo nono* | 688 *anno centesimo sexagesimo* | — |
| 1:10 | *Annō centēsimō duodēvīcēsimō* (118) | 188 (the WEB's 1:9) / *octogesimo octavo* | 688 *10 Anno centesimo duodeuigesimo* | 593 *centesimo duodeuigesimo* |
| 10:35 | *illūcēscente vīcēsimō quīntō diē, Māchabæānī juvenēs* | the fifth day, twenty young men (*πέμπτης … εἴκοσι νεανίαι*) / *dies quinta … viginti juvenes* | 696 *35 illucescente vigesimo quinto die* | 602 *quinto die Machabæani iuuenes* |
| 11:33 | *Xantici vīcēsimā quīntā* | the fifteenth / *quintadecima* | 697 *Xantici vigesima quinta* | 602 *Xantici uigesimaquinta* |
| 12:1 | *Xantici vīcēsimāquīntā* | the fifteenth / *quintadecima* | 697 *Xantici vigesimaquinta* | 602 *Xantici uigesimaquinta* |
| 12:29 | *stadia sexāgintā* | 600 / *sexcentis* | 698 *stadia sexaginta* | 603 *stadia sexaginta* |
| 13:15 | *quattuor mīllia* | 4,000 (the WEB 2,000) | 699 | 604 |

- **10:35** comes nearest: Castellio reads the two numerals as one date and loses the twenty, but the young men are still there and nothing
  else changes. **No.**
- **1:10**'s 118 dates the second letter before the events it tells (Antiochus's death); only a reader who counts the Seleucid years sees
  it. A date. **No.**
- **8:11** *nōnāgintā* is the Greek's 90 (the WEB's seventy is the WEB's). **8:8** *hominem* was a misprint (draft fix 9), not a reading.
- **12:36 *Gorgiānīs*** is taken above (§B 4), because a name goes.
- **The date of 12:1 and 11:38 / 12:1**: 1738's 12:1 begins *Igitur annō centēsimō quadrāgēsimō octāvō, Xantici vīcēsimāquīntā, factīs hīs
  pactiōnibus …*: the date the Vulgate gives as the Romans' letter's close (its 11:38 in some texts, its 12:1 in the Clementine as
  aligned) is in Castellio the opening of the narrative, with no *Valete* (the letter closes at 11:38 *Valete*). **1573** the same (canvas
  697: *38 … Valete.* / *CAPVT XII.* / *IGitur anno centesimo quadragesimo octauo, Xantici vigesimaquinta, factis his pactionibus*), and
  **1554** (canvas 602). So it is Castellio's division, not 1738's. The day differs from the letter's of 11:33 in the Greek (15th) but
  agrees with Castellio's own 11:33 (25th), so his text is consistent with itself. **No note**; `maps.md` has the rows.

## F. The edited title

The preview has `\mt1 Machabaeorum liber 2` (and `\h`, `\toc1–2` the same). In the settled style of 3 and 4 Esdras (`text/1ES.usfm`
`\mt1 Esdræ` / `\mt2 Liber Tertius`; `text/2ES.usfm` `\mt2 Liber Quārtus`), from 1738's *MACHABAEORVM LIBER II.*:

```
\h Māchabæōrum II
\toc1 Māchabæōrum Liber Secundus
\toc2 Māchabæōrum II
\mt1 Māchabæōrum
\mt2 Liber Secundus
```

`python -m pipeline latin macron`: *Machabaeōrum* (M), Gaffiot *Māchăbæī, ōrum* (so *Māchabæōrum*, as the names-forms rows give
*Māchabæus*); *secundus* short throughout; *liber* (book) short. Castellio's own heads: **1554** *MACHABAEORVM / LIBER SECVNDVS.* (canvas
593, image); **1573** *MACHABAEORVM / LIBER II.* and *IN II. LIB. MACHABAEORVM Argumentum.* (canvas 688, image); running heads
*MACHABAEORVM* / *LIBER II.* For 1 Maccabees (not looked at beyond its head): 1573 *MACHABAEORVM LIBER I* (canvas 669, hOCR), 1554
*MACHABAEORVM / LIBER* (canvas 575, hOCR, the next word not read), so the pair would be `\mt2 Liber Prīmus` / `Liber Secundus`: whoever
settles 1 Maccabees should match. Whether `\h` takes macrons is Claude's call: 3 Esdras's `\h Esdræ III` has no vowel to mark; 4 Esdras's
`\toc1` has *Quārtus*.

## G. For Claude: fixes and numbering (not notes)

1. **No fix to the words** found while comparing 1554 and 1573 at the verses above: *Sositheo* is Castellio's (§B 3), and so are the
   numbers of §E and *tyranno*, *Gorgianis*, *Atheniensem*.
2. **13:2 and 14:14** (draft fixes 29–30, moved by hand): **1573 confirms both** (canvas 699, hOCR): *2 & cum eo Lysiam procuratorem*, and
   *14. Tum extranei à Iuda ex Iudæa fugati*. `../2macc-orig-fixes.md` (the printed text's same misplacement) has 1573's support too.
3. **14:9: 1573 begins it at *His omnibus perspectis*** (canvas 699, hOCR: *… rum quos dixi, importunitate vniuersum genus nostrum læditur
   non mediocriter.* / *9 His omnibus perspectis, tu rex, & regioni, & circumuento generi nostro prospicito*), where the Vulgate's 14:9
   (*Sed his singulis, o rex, cognitis*) begins; 1738 and 1750 set 9 three lines early, at *Nam eōrum* (transcription; r4 kept it). Unlike
   7:7 this is not a gap but a misplaced boundary, and decision 90 keeps 1738's numbering. **For Nathan, with the edition summary**: move
   `\v 9` to *Hīs omnibus perspectīs* on 1573's authority and the Vulgate's (as 13:2 and 14:14 were moved by the evidence), or keep 1738's.
   Recommendation: move it (the edited 14:8 then ends *nōn mediocriter.*); `text/orig/` keeps 1738's. If moved, check the 14:8–9 rows of
   `vulgate.map.tsv`, `lxx.map.tsv`, `web.map.tsv` (`maps.md` has none there now, which suggests the move would remove a length difference).
4. **Two other boundaries 1573 sets as the Vulgate, not as 1738** (hOCR, seen in passing; not proposed): 4:35 (1573 *35 Quam ob causam
   multi etiam aliarum gentium*; 1738 at *eumque statim*, one clause early), 6:22 (1573 *22 vt hac ratione mortem euitaret*; 1738 at *et
   interim simularet*). Both are 1738's numbering, with no misplacement evident; keep (decision 90). Where 1573 agrees with 1738 against the
   Vulgate: 4:20 (*quas tamen qui ferebant*), 6:24 (*[stati]m respondit*), 9:7 (*At ille tantum abfuit*), 14:24 (*dimissaque*), 11:37–38.
   Not a sweep: the other places of the transcription's list (1:25, 5:2–3, 7:14, 7:22, 8:8) were not looked at in 1573.
5. **1573's chapter 15 ends at 40** as 1738's (canvas 701: *38 Igitur cum res Nicanoris*, *39 & si quidem bene*, *40 Vt enim vinum*), so
   1738's printed *83* is a misprint for 38, as the transcription took it.

## H. Left out near the bar

- **6:1** his margin *Latinus habet Antiochenum* (§C). **No.**
- **12:43–46, prayer for the dead** (decision 88's theological weight): the Vulgate's familiar 12:46 *Sancta ergo et salubris est cogitatio
  pro defunctis exorare, ut a peccatis solvantur* has no match word for word in Castellio, who follows the Greek: 12:44 *supervacāneum esset
  et nūgātōrium prō mortuīs ōrāre*, 12:45 *sāncta erat et pia cōgitātiō*, 12:46 *prō mortuīs expiātiōnem prōcūrāvit, ut absolverentur ā
  peccātō* (1573 canvas 698, image, the same). The sense, prayer and sacrifice for the dead, is all there, as in the Greek and the modern
  Bibles; nothing a reader would be misled by. **No.** (In the BSB copy of 1573 a later owner wrote in the margin *An sit orandum pro
  Mortuis?* with a Protestant answer: handwriting, not Castellio's; for `docs/editions.md`.)
- **15:12–16**, Jeremiah praying for the people: *quī multa prō populō sānctāque urbe precātur*, the Greek's and the Vulgate's sense. **No.**
- **12:35 *Dōsitheus quīdam, Bascenoris fīlius*** against the Greek *τις τῶν τοῦ Βακήνορος* (one of Bacenor's men; the Vulgate *de
  Bacenoris*): a minor man's father for his company (1573 canvas 698 *Dositheus quidam Bascenoris filius*). Nothing turns on it. **No.**
- **4:40** is proposed (§B 2) but is the weakest; drop it if Nathan holds the "Vulgate's common noun" rule.
- **7:24's margin** (§C). **No.**

## I. Place and apparatus in 1554 and 1573

- **Place.** In both, after 4 Esdras: a *HISTORIAE CONTINVATIO EX IOSEPHO* from *Antiquities* XI (*CAPVT vii*, Bagoses; 1554 canvas 568,
  1573 canvas 661), then 1 Maccabees (1554 from canvas 575, 1573 from 669, *IN I. LIB. MACHABAEORVM Argumentum*), then **2 Maccabees**
  (**1554** canvases 593–606, *MACHABAEORVM / LIBER SECVNDVS.* on 593 under 1 Maccabees' last lines; **1573** canvases 688–701, pages
  1331 ff., the *Ordo librorum* giving 1293 for the two books), then on the same page as 15:40 *QVAE POST MACHABAEOS GESTA SVNT, EX FLAVII
  IOSEPHI ANTIQVITATVM LIBRO DECIMOTERTIO. CAPVT XV.* (*Ptolemæus principatum affectat, Hyrcanus occupat*; 1554 canvas 606, 1573 canvas
  701), running on to the New Testament. The *admonitio* (§A) says why the history is there and that it is not scripture.
- **1573 prints an *IN II. LIB. MACHABAEORVM Argumentum*** (canvas 688, image: *Iudæorum ad populares epistola. Antiochi lethum. Ignis putei.
  … Nicanoris nex.*) and an italic summary under each *CAPVT*. 1554 has no *Argumentum* (canvas 593, image: the title, then *CAPVT I.*).
  1738 keeps the chapter summaries (not transcribed), not the *Argumentum*.
- **No annotations**: none inside the book in 1573 (no *ANNOTATIO* in the hOCR of 688–701), none at the end of 1554 (canvases 863–864 run
  *IN MALACHIAM* … *IN ESDRAE LIB. IIII.*, *IN SAPIENTIAM*: no Maccabees).
- **Margins**: the three notes of §C (both editions); side-heads (1554 *Præfatio* at 1:1, image; 1573 *Propositio* at 2:20 [hOCR
  *Proposite*], *Secundus*, *Quartus*, *Quintus*, *Sextus*, *Mater* down chapter 7, *Romanorum … literæ* at 11:34, *Iudas c[…]* at
  12:32); cross-references (1573 *Deut.32.43* at 7:6, *4.Reg.18.* at 8:19, *2. Par.16.12* in chapter 9). 1738 drops all but the three
  notes.
- **No *G.*/*L.*/*H.* marks** in either, at the head or inside (hOCR; the heads seen on the page).
- **Verse numbers**: 1573 numbers the verses; 1554 has line counts only.

## J. `docs/editions.md`

Added a section "2 Maccabees in 1554, 1573 and 1738 (phase 2 notes search, 2026-12-17)" after "2 Maccabees in 1738 (phase 1)": the place
inside the Josephus history and 1738's omission of it; the *admonitio*'s words; the titles; the *Argumentum*; no annotations or marks; the
three footnotes as his margins; the readings of §B and §E as his; 7:7 and 14:9 in 1573; the owner's handwriting in the BSB copy. The
phase 1 section's "whether Castellio's own, or Bünemann's, is not checked" is answered there. Marked: hOCR unless a page image is named.

## Questions for the edition summary

1. **The head note** (§A): accept; and agree with 1 Maccabees' head note so the Josephus history is not explained twice at length.
2. **12:24 *Sōsitheō***: keep with the note (recommended), or correct to *Dōsitheō* in the edited text with no note?
3. **14:9** (§G 3): move to *Hīs omnibus perspectīs* on 1573's authority (recommended), or keep 1738's?
4. **The title** (§F): `\mt1 Māchabæōrum` / `\mt2 Liber Secundus` (recommended).

## Check

`python -m pipeline review check data/review/2macc1-15-phase2/notes.md --to text/draft/2MA.preview.usfm` (2026-12-17): 4 items, 4 Apply
lines, **4 ok**. The proposed Latin went through `python -m pipeline latin macron-check`: *ējus* corrected to *ejus* (the settled spelling,
3,007 times); *Hebraicē*, *ūsque*, *Lipsiēnsis* as the settled notes spell them; the unknowns are names and forms spelt as the settled
notes or the preview (*Castelliō*, *Græcē*, *Græcō*, *Esdræ*, *Māchabæōs*, *Sōsipatrō*, *Gorgiæ*), *Esdrim* (the Vulgate's, quoted) and
*Hauran* (the WEB's, quoted).
