# Jeremiah 1–52: light notes (Old Testament search)

**Progress:** part 1 complete (2026-12-05): **§A–C** the candidates file (17 BSB notes, 21 numerals, 2 short verses);
**§D** the brief's named candidates; **§E** 1554's annotations *IN IEREMIAM* (canvases 847–848) = 1573's *ANNOTATIONES*
= 1738's 22 asterisks; **§F** 1738's 156 footnotes; **§G** for `docs/editions.md` (written); the check at the end.
**§H** the verse readers' lists: r1 (1–4) done; **part 2 complete (2026-12-07): r2–r9 read (§H.2), no new note**;
four items near the bar left out (20:3, 23:33–38, 26:22, 46:25). **Five notes proposed and recommended**: 1:12 (*mātūrābō*, the
almond), 10:11 (Castellio's Italian verse), 25:26 (*Sesac*), 27:1 (*Jōācimī*), 51:1 (*Lebcamai*); **one more with an
Apply line, recommended left out**: 52:15 (Castellio's emendation from 2 Kings).

Built in phase 2 of decision 85 (PLAN.md §4), beside `propose`, by the process in `../ot-notes-process.md` (decisions
1A–4A) with decision 88's bar, on the model of `../isa1-66-phase2/notes.md`, under `notes-brief.md`. Kind A when the
NRSVue and the BSB both leave the Hebrew for an ancient version and Castellio keeps it; kinds B and C where his reading
or his text departs from the Hebrew against the NRSVue, the BSB and the Hebrew agreeing, and nobody calls the passage
uncertain; decision 88's "who is who" and "anything that could confuse". Latin quoted from
`text/draft/JER.preview.usfm` as it stood on 2026-12-05 (before the verse readers' merge).

**Sources read (part 1):**
- `../jer-notes-candidates.md` (`python -m pipeline notes Jer`), each verse with its WLC, Vulgate, LXX, BSB and KJV as
  the tool prints them; the BSB's footnotes for the named verses from `sources/parallel/bsb/files/` (script, not
  stored); the LXX at KJV ids by `parallel.aligned('lxx','Jer')`.
- **The NRSVue** (Bible Gateway, read 2026-12-05, not stored), for 1:11–12, 25:26, 27:1, 31:22, 51:1, 51:41, 52:15
  only: 1:12 "watching" ("In Heb the word for *almond* resembles the word for *watching*"); 25:26 "Sheshach" ("That
  is, Babylon"); **27:1 "In the beginning of the reign of King Zedekiah" ("Heb mss Syr: MT Jehoiakim")**; 31:22 "a
  woman encompasses a man" ("Meaning of Heb uncertain"); 51:1 "Leb-qamai" ("That is, Chaldea"); 51:41 "Sheshach"
  ("That is, Babylon"); 52:15 "some of the poorest of the people", no footnote. 52:31 and 10:11 not reached on the page
  (the fetch cut off); not read.
- 1738: the `%` rows of `data/witnesses/read-1738/Jer1-52.tsv`, each call placed from the readers' reports
  (`../jer1-52-readers/reader-01.md`–`reader-20.md`) and, where they give no verse, by finding the word in
  `text/orig/JER.usfm` (script). The readers' asterisk lists (their "G./L./H. marks and asterisks" sections).
- **1554** (MDZ bsb10196330): the search API (`?q=IEREMIAM`, `Ieremiam`, `direte`, `amygdalus`, `Iunonem`,
  `maturando`, `Sefac`; cached as `sources/mdz-1554/search-*.json`) and the hOCR of canvases 847–848 (cached). No page
  image of 1554 seen.
- **1573** (bsb10141277): the hOCR of canvases 519–553 (`pipeline.mdz`, text blocks and the raw words with the margins);
  two page images seen: canvas 525 (10:11, crop 230,2850,980,170, `sources/mdz-1573/crops/jer10_11-italian.jpg`) and
  canvas 519 (1:11–12, crop 1250,1590,1249,200, `crops/jer1_11-12.jpg`).
- 1750's OCR (`sources/archive/1750/text.txt`, lines 114305–114316) for 10:11.
- `text/HEB.usfm` 8:8–12, `text/MAT.usfm` 2:17–18 and 21:13, `text/2KI.usfm` 25:11 and 25:27 (the settled text).
- `../jer1-52-transcription.md` (§ Footnotes, § For phase 2), `../jer1-52-draft-fixes.md` (the 52:15 and 52:31 items).

## A. The modern Bibles follow a version; Castellio keeps the Hebrew (kind A)

**Decision:**

1. **27:1** *Initiō rēgnī Jōācimī, Jōsīæ fīliī, Jūdææ rēgis, habitus est ad Jēremīam hic sermō ā Jōva*. The Hebrew
   יְהוֹיָקִם, Jehoiakim (the KJV; the Vulgate *Joakim*); **the BSB "Zedekiah"** ("A few Hebrew manuscripts and Syriac
   (see also verses 3 and 12, and Jeremiah 28:1); most Hebrew manuscripts Jehoiakim"; and "Most LXX manuscripts do not
   include this verse") and **the NRSVue "Zedekiah"** ("Heb mss Syr: MT Jehoiakim", read). Castellio keeps the Hebrew.
   **His own chapter then contradicts itself**: the envoys come *ad Sedecīam Jūdææ rēgem* (27:3), Jeremiah speaks to
   *Sedecīam quoque Jūdææ rēgem* (27:12), and 28:1 dates the next scene to *Eō annō initiō rēgnī Sedecīæ*: the same
   year, "the beginning of the reign" of the other king. 1738 prints no footnote here; nothing in 1554's or 1573's
   annotations.
   **Why it passes**: decision 2A's test (both moderns, against the Hebrew), and the rule of 2026-11-21 and decision 88
   (the book contradicting itself over who is king; a name that changes the story). **Against it**: Castellio follows
   the Hebrew, and the moderns' reading is a minority of manuscripts. **Recommendation (Claude): accept.**
   **Apply:** `Jer.27.1` la: `Initiō rēgnī Jōācimī,` → `Initiō rēgnī Jōācimī,\f + \fr 27:1 \ft Cōdicēs Hebræī quīdam et versiō Syra habent ‘Sedecīæ’, ut versūs 3 et 12 et 28:1.\f*`

## B. His reading or his text against the moderns (kinds B and C)

None among the candidates file's verses (§C). Castellio's own departures, from his annotations, are in §E: 52:15 the
nearest (§E.2).

## C. The candidates read: no note

**The BSB against MT (10).** Castellio goes with the moderns, or keeps the Hebrew where nothing turns on it:

- **2:16, 44:1, 46:14** *Memphiticī*, *Memphī*: the Hebrew Noph, which is Memphis (the BSB's notes only the name). No
  note.
- **3:8** *vidēns, ut ego … repudiāssem … tamen adeō nihil metuit perfida Jūdæa*: already the BSB's "She saw" (DSS,
  Syriac) against the Hebrew's "I saw"; **Castellio says so** in his 1554 annotation (*Videns ut ego.) Hoc uerbum in
  tertia persona legendum puto, ut legit uetus interpres*, canvas 847, hOCR; 1573 canvas 521 the same), 1738's
  asterisk at *videns* (§E). With the moderns. No note.
- **15:14** *vōsque hostibus vestrīs in ignōta vōbīs terra subjiciam*: already the BSB's "enslave you to your enemies"
  (some MSS, LXX, Syriac, 17:4) against most MSS' "cause your enemies to pass"; **Castellio's emendation**, from 17:4
  (1554 annotation on 15:13–14: *ego duos hos locos contuli … facili mutatione literæ daleth in res*, canvas 847,
  hOCR). With the moderns. No note.
- **25:38** *ob atrōcem sævitiam*: the Hebrew's "fierceness of the oppressor" (the KJV), not the BSB's "sword" (some
  MSS, LXX). An image. No note.
- **27:1**: §A.
- **33:2** *Jōva ejus auctor*: the Hebrew's "who made it" (the KJV), not the BSB's "the earth" (LXX); 1738's footnote
  *b) Sionis.* (909) reads "it" as Zion. No note.
- **43:13** *statuīs templī sōlis, quod est in Ægyptō*: Beth-shemesh as the temple of the sun, the BSB's own text. No
  note.
- **48:32** *trājectō lacū, ad jazerēnsem lacum pertingunt*: the Hebrew's "sea of Jazer" (the KJV), not the BSB's
  "Jazer" (2 MSS, LXX). A place (§2). No note.

**The BSB with MT (4)**, Castellio with the Hebrew and the BSB's text, so no departure to note (§1):

- **25:34** *tamquam ēlegāns supellex, cadētis*: the Hebrew's "pleasant vessel", not the LXX's rams. No note.
- **31:32** *quod quidem meum, iīs imperantis, fœdus violārunt*: the Hebrew בָּעַלְתִּי בָם "I was lord (husband) over
  them", **not the LXX's "and I disregarded them" that Hebrews 8:9 quotes** (the edition's Hebrews: *et ego eōs
  neglēxī*, `text/HEB.usfm`). The BSB gives the LXX in a note and keeps the Hebrew, as Castellio. **Near the bar** as
  the New Testament's longest Old Testament quotation (§D.1); no note, as Isaiah's places where the New Testament
  quotes the Greek (Isaiah §C: 28:16, 40:3, 53:4, 61:1).
- **42:1** *Jezoniās, Ōsajæ fīlius*: the Hebrew's Jezaniah, not the LXX's Azariah (43:2). No note.
- **48:4** *ēdunt ejus parvulī querēlam*: the Hebrew's "little ones" (the Qere), not the LXX's "to Zoar". No note.

**The BSB other (3)**: 9:7 *quid enim aliud agerem circā populī meī puellam?* (the Hebrew, not the LXX's "wickedness");
50:21 (*terram contumācem … in pūniendōs incolās*: Merathaim and Pekod read as words, "rebellious" and "punishment",
with the Vulgate; names, §2; *inquit Jōva* missing, `../jer1-52-transcription.md`: a wording question for the verse
readers, not a note); 51:11 *replēte pharetrās* (the BSB's own alternative). No note.

**Numerals (21).** Each the same number in words or a joined numeral the tool missed: 1:2 *decimōtertiō* (13), 1:13
*iterum*, 13:3 *iterātō*, 33:1 *iterum*, 41:4 *Secundō* (second), 15:3 *quatuor*, 15:9 *septipara*, 16:18 *duplō*,
17:18 *duplicī* (the Hebrew's מִשְׁנֶה), 32:1 *duodēvīcēsimus* (18), 36:23 *tribus aut quatuor*, 39:4 and 52:7 *duōbus
mūrīs*, *inter duōs mūrōs* (the dual), 43:9 *duōs magnōs lapidēs* (the Hebrew "great stones", no number: a detail),
48:34 *vitulam trīmam* (Eglath-shelishiyah read as words, with the KJV; a place, §2, as Isaiah 15:5), 49:36 *quatuor*,
52:12 *ūndēvīcēsimus* (19), 52:21 *duodēvīgintī … duodecim … quatuor*, 52:29 *duodēvīcēsimō … octingenta trīgintā duo*,
52:30 *vīcēsimōtertiō … septingenta quadrāgintāquīnque … quatuor mīllia sexcenta*. **52:31** *diē vicesimoquarto*: §D.6.
No note.

**Short (2).** 48:23 (the Hebrew's three "and upon", a list of towns) and 52:34 (the Hebrew's repetitions, *quamdiū
vīxit* for both "until the day of his death" and "all the days of his life"). No note.

## D. The brief's named candidates

**Decision:**

1. **31:31–34** (Hebrews 8:8–12, 10:16–17): *Tempus erit … cum feriam cum isrāēlītica jūdæaque domō novum fœdus … Meam
   lēgem in eōrum pectora dabō, īnscrībamque cordī … quī eōrum culpæ ignōverō, eōrum peccātum nōn recordātūrus
   amplius.* The Hebrew throughout (the KJV, the BSB). Against the edition's Hebrews: 31:32's clause (§C, the LXX's "I
   disregarded them", *neglēxī*), and the words *fœdus* here, *testāmentum* there (Castellio's choice for בְּרִית and
   διαθήκη; the sense the same). No departure from the Hebrew; the New Testament's divergence is the Septuagint's.
   **No note**; for Nathan's later pass, as the passage a reader would most compare with the New Testament.
2. **31:15** (Matthew 2:18): *audītur apud Rāmam lāmentābilis acerbæ complōrātiōnis vōx, Rāchēlis suōs nātōs ita
   dēplōrantis, ut dē iīs cōnsōlātiōnem respuat, quia periērunt*. The Hebrew (the KJV, the BSB, which notes only "Cited
   in Matthew 2:18"); Ramah a town, as the edition's Matthew (*Audītur apud Rāmam vōx*), not the Vulgate's *in excelso*.
   Castellio's 1554 annotation (§E) explains Rachel as the Benjaminite mothers and defends Matthew's use (*vatum dicta
   sæpe spectare longius, quam videantur … recte hunc locum adduxisse Matthæum de infantibus*). Nothing disagrees.
   **No note.**
3. **31:22** *ambībit femina marem*: the Hebrew נְקֵבָה תְּסוֹבֵב גָּבֶר, word for word (the KJV "A woman shall compass a
   man"; the BSB "will surround", with "Or … will return to"); **the NRSVue "a woman encompasses a man", "Meaning of Heb
   uncertain"** (read). The Vulgate's *femina circumdabit virum*, read of the Virgin since Jerome, is not what Castellio
   means: his 1554 annotation (1573 the same, canvas 539) reads a woman courting a man in marriage, so few will the men
   be after the slaughter (*Vide Esa. 4*). A disputed passage (§3), and the Latin is the Hebrew's words. **No note**;
   his reading is on record here for Nathan's later pass.
4. **23:5–6** *ut ego suscitem Dāvīdī jūstam stirpem … Vocābitur autem hoc nōmine: Jōva jūstitia nostra* (and 33:15–16,
   the city so named, as the Hebrew's לָהּ): the Hebrew, the KJV ("THE LORD OUR RIGHTEOUSNESS") and the BSB ("Hebrew
   YHWH Tsidqenu"). Nothing departs. **No note.**
5. **7:11** *Prō spēluncā grassātōrum habētis hanc ā mē nuncupātam ædem*: the Hebrew's question made a statement, the
   sense the same; the edition's Matthew 21:13 *spēluncam latrōnum* differs only in the word for robbers. **No note.**
   **17:9** *Cum omnium malitiosissimum sævissimumque sit cor, quis id cognōscat?*: the Hebrew's "deceitful … desperately
   sick" (the KJV "desperately wicked"); his superlatives keep the sense. **No note.**
6. **52:31** *duodecimī mēnsis diē vicesimoquarto*: the 24th day, as the Septuagint (ἐν τῇ τετράδι καὶ εἰκάδι,
   `parallel.aligned`), against the Hebrew's and the Vulgate's 25th; 1573 *die vigesimoquarto* (canvas 553, hOCR) and
   1750 the same, so Castellio's (`../jer1-52-draft-fixes.md`); the edition's 2 Kings 25:27 has the Hebrew's 27th
   (*diē vīcēsimā septimā*, `text/2KI.usfm`). A date (Nathan, 2026-11-19: no note, as Gen 8:14's day). **No note**;
   for Nathan's later pass, since the Hebrew itself already differs from Kings.
7. **52:15**: §E.2.
8. **39:1–2** (one verse in the draft, `\v 1-2`): *Quā quidem captā, (inruptum est autem in urbem annō Sedecīæ
   ūndecimō, quārtī mēnsis diē nōnō, cum quidem ejusdem Sedecīæ … annō nōnō, mēnse decimō, Nabūchodonosor … Hierosolymam
   adortus obsēdisset,)*: the breach first, the siege after it in the pluperfect; the dates are the Hebrew's (the 9th
   year, 10th month; the 11th year, 4th month, 9th day), the order a construal of one sentence. Nothing a reader is misled
   by. **No note**; the verse number is the versification's.
9. **1:11–12** (the almond): **note proposed**, §D.10. **25:26 and 51:41** (Sheshach): §D.11. **The Septuagint's order
   of the chapters**: the edition follows the Hebrew's, as 1738 and Castellio (the transcription); the site's Greek is
   mapped to the KJV's numbering (`../jer1-52-readers/maps.md`). **No note.**

**Notes proposed from this block:**

10. **1:12** *Et Jōva, rēctē vidēs, inquit: nam ego meum dictum exsequī mātūrābō* (1:11 *baculum amygdalinum videō*).
    The Hebrew plays on שָׁקֵד "almond" (1:11) and שֹׁקֵד "watching" (1:12); without it the Latin's *nam* gives no reason
    why the almond rod is "seen rightly". **Castellio glossed it**: 1573 prints the call *a* before *maturabo* and the
    margin *a amygda-…* (canvas 519, page image seen; the rest of the margin cut by the crop), 1738 the footnote *k)
    amygdalus hebraice a maturando nomen habet.* (874; the call before *maturabo*, reader 01). The BSB ("The Hebrew for
    watching sounds like the Hebrew for almond tree") and the NRSVue ("In Heb the word for *almond* resembles the word
    for *watching*", read) both note it. **Why it passes**: decision 88's "anything that could confuse": the verse's
    logic rests on a Hebrew word the Latin cannot carry, and both moderns explain it. **Against it**: a wordplay is not
    a departure, and Isaiah 10:21's pun on a name got none. **Recommendation (Claude): accept**, in Castellio's words.
    **Apply:** `Jer.1.12` la: `exsequī mātūrābō.` → `exsequī mātūrābō.\f + \fr 1:12 \ft Hebraicē שֹׁקֵד, ‘mātūrāns’ sīve ‘vigilāns’, ad שָׁקֵד, ‘amygdalum’ (1:11), adlūdit: ‘amygdalus Hebraicē ā mātūrandō nōmen habet’ (Castelliō).\f*`
11. **25:26** *Rēx autem Sesac pōtābit post illōs*. The Hebrew שֵׁשַׁךְ (the KJV "Sheshach"), a cipher for בָּבֶל, Babylon,
    by reading the alphabet backwards; the BSB "Sheshach" ("a code name for Babylon"), the NRSVue the same ("That is,
    Babylon", read); the LXX lacks the clause. **Castellio glossed it**: 1738 *c) Babyloniæ.* (900; the call before
    *Sesac*, reader 09), 1573 the call *b* before *Sefac* (canvas 534, hOCR; the margin not in the OCR), and his 1573
    annotation on 51:1 names the cipher: *Eiusmodi ænigmate dictum videtur supra cap. 25. pro* בבל (canvas 552, hOCR).
    **Why it passes**: decision 88's "who is who": a king the reader cannot place, where both moderns say who he is.
    At 51:41 the parallel line names *Babylōn*, so one note serves, with a cross-reference. **Against it**: the moderns
    keep the name too. **Recommendation (Claude): accept**, at 25:26 (51:41 named in it). (The draft spells the name
    *Sesac* here and *Sesach* at 51:41, as 1738 prints them; 1573 *Sefac*, *Sefach* the same: for the proofreader and
    §7 of the draft fixes, not for the note.)
    **Apply:** `Jer.25.26` la: `Rēx autem Sesac pōtābit` → `Rēx autem Sesac\f + \fr 25:26 \ft Sesac Babylōn est: Hebraicē שֵׁשַׁךְ prō בָּבֶל, litterīs alphabētī præposterē numerātīs, ut ‘Lebcamai’ 51:1 (Castelliō). Item 51:41.\f* pōtābit`
12. **51:1** *Sīc dīcit Jōva: ego in Babylōnem et incolās Lebcamai spīritum excitābō perniciōsum*. The Hebrew לֵב קָמָי
    ("the heart of those who rise against me"), the cipher for כַּשְׂדִּים, Chaldea; the LXX Χαλδαίους
    (`parallel.aligned`), the BSB "Leb-kamai" ("a code name for Chaldea, that is, Babylonia"), the NRSVue "Leb-qamai"
    ("That is, Chaldea", read). **Castellio's 1554 annotation explains it** (1573 the same, canvas 552): *Hoc uerbum
    significat, cor infestorum meorum: qua uoce Chaldæam terram innuit … nam hæ literæ si alphabetum præpostere numeres,
    in eodem sunt numero, in quo* כשדים *… Itaque Græci uerterunt* Χαλδαίοις. **Why it passes**: as 25:26, a place the
    reader cannot place, explained by both moderns and by Castellio himself. **Recommendation (Claude): accept.**
    **Apply:** `Jer.51.1` la: `incolās Lebcamai spīritum` → `incolās Lebcamai\f + \fr 51:1 \ft Hebraicē לֵב קָמָי, ‘cor īnfēstōrum meōrum’, quod litterīs alphabētī præposterē numerātīs idem est quod כַּשְׂדִּים, ‘Chaldæī’ (Castelliō); Septuāgintā ‘Chaldæōs’.\f* spīritum`

## E. Castellio's 1554 annotations on Jeremiah (= 1573's *ANNOTATIONES* = 1738's asterisks)

**Decision:**

**Found**: 1554 prints ***IN IEREMIAM*** at canvas 847 (after Isaiah's last annotation, on 58:4) and runs to canvas
848, where *IN LAMENTA[TIONES]* and *IN EZECHIELEM* follow (OCR page numbers 389–391; hOCR only, the columns of 848
interleaved by the OCR, so the order of the lemmas below is the chapters', not the OCR's). The lemmas (each closed by
*)* or *(*): **2:33** *Quid tuam rationem componis ad amorem captandum* (with 2:34 *ac si insontes interficias*),
**3:8** *Videns ut ego* (§C), **9:25** *In omnes qui circunciso sunt præputio* (the nations named were circumcised,
from Herodotus' *Euterpe*), **10:11** *Cosi gli direte* (§E.1), **11:15** *Quid meo dilecto est in templo meo* and
*Facessant à te sacræ carnes* (the Hebrew's changes of gender and number), **15:13–14** *Vestras copias et facultates*
(the two places, 15:13–14 and 17:3–4, compared and 15:14 emended, §C), **16:7** *Neque panis in luctu distribuetur*
(לחם for להם, *ut & uetus & Græcus interpres legit*), **17:16** *Atqui non ego te sequens incommodare conor* (רעה read
"to bring evil"), **18:7** *Verbi gratia* (רגע), **18:14** *Niuemne relinqui subdialis rupis Libani*, **18:18** *Neque
sacerdoti lex* (with Virgil's *Nec lachrymis crudelis amor*), **22:6** *Tu mihi Galaadus es, ô Libani caput* (the name
as "heap of witness", Gen 31), **28:8** *Bellum aut malum* (רעב "famine" for רעה, offered, not printed), **31:3** *Cui
Ioua procul apparuit* (לו for לי, with the Greek ὤφθη αὐτῷ: the BSB's own alternative "appeared to him"), **31:15**
*Auditur apud Ramam lamentabilis* (§D.2), **31:22** *Ambibit fæmina marem* (§D.3), **33:6** *Pacis fideique ornamentum
aperiam* (עטרת "crown" read for עתרת), **34:5** *Quemadmodum cremati sunt* (*Hunc locum deprehendo sic melius transferri*:
the better rendering he gives is the one 1738 prints), **37:21** *Eique quotidie panis unus dabatur* (ככר, the
Vulgate's *tortam* "true but hardly Latin"), **46:20** *Quam inuadet ab aquilone impressio* (באה with Jerome and the
Greek), **51:1** *Ego in Babylonem et incolas Lebcamai* (§D.12), **52:15** *Reliquias hominum, qui in urbe supererant*
(§E.2).

**These are 1738's asterisks.** The verse readers list 22 asterisks with no note (`../jer1-52-transcription.md`,
"Footnotes, asterisks and calls", and the readers' reports): 2:33 *Quid*, 3:8 *videns*, 9:25 *in omnes*, 10:11 *Quì*
(with an upright bar), 11:15 *Quid* and *facessant*, 15:13 *Vestras*, 16:7 *neque panis*, 17:16 *Atqui*, 18:7 *Verbi*,
18:14 *Niuemne*, 18:18 *neque*, 22:6 *Tu mihi Galaadus es*, 28:8 *bellum*, 31:3 *cui Ioua procul adparuit*, 31:15
*auditur apud Ramam*, 31:22 *ambibit femina marem*, 33:6 *pacis*, 37:21 *eique*, 46:20 *quam*, 51:1 *ego*, 52:15
*Reliquias*. **Every one is a lemma above**, in order; only 34:5's annotation has no asterisk reported (reader 13:
"None on these leaves"; not checked on the page). As in Isaiah, 1738 marks each place Castellio annotated and does not
print the annotation.

**1573 prints them under the chapters** (*ANNOTATIO.* / *ANNOTATIONES.*, with 1573's verse numbers), the same lemmas
and wording where compared in the hOCR: 3:8 (canvas 521), 9:25 (525), 10:11 (525), 16:7 (529), 18:18 (530), 22:6
(532–533), 31:3, 31:15, 31:22 (538–539), 37:21 (543), 46:20 (548), 51:1 (552), 52:15 (553). The OCR finds the heading
only on 536; the others' headings lost. A word-by-word collation not made.

**None of the annotations is a note of its own** beyond §D.12 (51:1) and §E.1–2: they explain his readings, which are
the moderns' (3:8, 15:14, 16:7, 31:3), a disputed passage (31:22), constructions (11:15, 17:16, 18:7, 18:14, 18:18,
22:6), or emendations without plot (33:6; 28:8 and 46:20 offered beside the text). **17:16** *nōn ego, tē sequēns,
incommodāre cōnor*: the Hebrew מֵרֹעֶה "from being a shepherd" (the KJV "pastor", the BSB "Your shepherd"), read as
"from doing evil"; a kind-B departure in a lament, without plot. No note.

### E.1 10:11, the verse Castellio wrote in Italian

**Decision:**

The Hebrew Bible's one Aramaic verse in Jeremiah (the BSB: "The original text of this verse is in Aramaic"). **1554 and
1573 print it in Italian**: 1573 *11 Cosi gli direte: Gli iddij, i quali non hanno fatto il cielo & la terra, saranno
tolti de la terra, & di sotto'l cielo.* (italic; canvas 525, **page image seen**, crop 230,2850,980,170); 1554 the same
by the search API (*Cosi gli direte: Gli iddj, i quali non hanno fatto il cielo & la terra, saran-*, canvas 454). His
annotation (1554 canvas 847, 1573 canvas 525): *Ieremias Hebraicè scribens, hunc versum scripsit Chaldaicè, vt Chaldæos
ipsorum lingua alloqueretur. Id ego imitari conatus, eundem scripsi Italicè. Est autem hæc eorum verborum notio: Qui dij
cælum & terram non fecerunt ex terra & locis cælo subiectis tollentur.* **1738 prints the annotation's Latin as the
verse**, italic, with an asterisk and an upright bar before it (reader 04, leaf 884): *Quì dii cælum et terram non
fecerunt, ii ex terra, et locis cælo subiectis tollentur.* (only *ii* added); 1750 the same (OCR). So the edition's
10:11 is Castellio's gloss, put in place of his text by a later editor (when, unverified: after 1573, by 1738).
**Why a note**: the one place in the book where the edition's text is not what Castellio printed, and his most
characteristic choice in it, the reason for which (a foreign tongue inside the Hebrew) the BSB also notes. **Against
it**: no departure from the Hebrew's sense; a note about the edition rather than the text. **Recommendation (Claude):
accept**, with the Italian as 1573 prints it (s for ſ). **For Nathan** (the edition summary): whether the edited text
should print Castellio's Italian, as he did, with the Latin in the note instead; the printed text (`text/orig/`) keeps
1738's Latin either way (decision 58).
**Apply:** `Jer.10.11` la: `et locīs cælō subjectīs tollentur.` → `et locīs cælō subjectīs tollentur.\f + \fr 10:11 \ft Hic versus Hebraicē Chaldaicē scrīptus est; Castelliō, ut Jēremīam imitārētur, Ītalicē vertit: ‘Cosi gli direte: Gli iddij, i quali non hanno fatto il cielo & la terra, saranno tolti de la terra, & di sotto’l cielo’. Hæc Latīna ex ejus annotātiōne sunt.\f*`

### E.2 52:15, his emendation from 2 Kings: near the bar, recommended left out

**Decision:**

*Reliquiās hominum, quī in urbe supererant, quīque ad Babylōniæ rēgem trānsfūgerant, quodque vulgī supererat,
Nabūzardān in exsilium dēportāvit*: the Hebrew begins וּמִדַּלּוֹת הָעָם, "and some of the poorest of the people" (the
KJV, the BSB, the NRSVue, read: no footnote), which Castellio leaves out. **Deliberately**: *Hunc locum redundantem
emendaui ex 4. Reg. 24 [= 2 Kings 25:11]. Alioqui plebei iidem & relicti & relegati uiderentur. Et sane caput hoc multis
in locis discrepat ab illo.* (1554 canvas 848, 1573 canvas 553, hOCR); 1738's asterisk at *Reliquias* (reader 20). The
edition's 2 Kings 25:11 has the same words (*Reliquiās hominum, quī in urbe supererant …*, `text/2KI.usfm`), as the
Hebrew there. A kind-C departure (a clause left out against the Hebrew and all the moderns), with his reason. **Against
a note**: the clause is who among the people was deported, without plot; the next verse (52:16 *relictīs ex tenuī
plēbe*) keeps the poor left behind, so nothing in the Latin confuses, and Isaiah 31:8 (a reading with the versions,
explained in his annotation, the point unchanged) was left out on the same ground. **Recommendation (Claude): leave
out**; if Nathan wants it:
**Apply (only if accepted against the recommendation):** `Jer.52.15` la: `Reliquiās hominum,` → `Reliquiās\f + \fr 52:15 \ft Hebraicē ante hæc est ‘et ex tenuī plēbe quōsdam’; Castelliō id ut redundāns ex Rēg. II 25:11 ēmendāvit, nē plēbēiī īdem et relictī (52:16) et relēgātī vidērentur.\f* hominum,`

## F. 1738's 156 footnotes

**Decision:**

The `%` rows with a letter in `data/witnesses/read-1738/Jer1-52.tsv` (leaves 874–931; the catchwords and signatures
beside them left aside), each placed by the readers' reports (the word its call stands before) or, where they give no
verse, by finding that word in `text/orig/JER.usfm`. **Castellio's?** 1573's margins were looked for by a script over
the raw hOCR of canvases 519–553 (the note's words and word pairs on the canvas where its verse falls): **48 found**
(2:25 *e*, 2:26 *f*, 2:31 *g*, 3:2 *m*, 3:21 *r*, 3:22 *s*, 4:12 *y*, 4:29 *b*, 5:8 *c*, 5:24 *e*, 5:31 *f*, 6:4 *h*,
7:21 *l*, 8:13 *o*, 8:19 *q*, 10:18 *x*, 11:19 *z*, 12:5 *c*, *d*, 12:9 *e*, 13:17 *g*, 14:22 *k*, 15:12 *s*, 15:18
*x*, 17:2 *b*, 17:13 *d*, 20:7 *h*, 22:22 *o*, 22:30 *q*, 23:11 *t*, 23:23 *x*, 23:28 *y*, 23:31 *z*, 29:15 *e*, 30:6
*f*, 31:14 *l*, 33:5 *c*, 44:14 *l*, 45:5 *m*, 46:21 *q*, 48:26 *h*, 49:4 *m*, 49:19 *q*, 51:5 *y*, 51:25 *b*, 51:32 *d*,
51:58 *k*, 52:3 *l*), and three more seen otherwise: 1:12 *k* (1573's margin, image seen), 7:18 *k* *Iunonem* (1573
*a Iunonem* in the hOCR; 1554's margin *Iunonem* by the search API, canvas 452), 25:26 *c* (1573's call *b*, hOCR).
The other 105 not found in the OCR (a gap in the OCR, not evidence that 1573 lacks them: its margins are poorly read).
None cites the first edition (no *1. ed.*, unlike Isaiah). So, as in Isaiah, these are Castellio's lettered margins,
1738 printing them as footnotes. Kinds: **G** gloss (*scilicet …*, *hoc est …*, the sense of a figure), **I**
interpretation, **X** cross-reference, **H** the Hebrew. **None meets the bar as a note of its own**; three are used
in the notes proposed (1:12 *k*, 25:26 *c*; 51:1's cipher from the annotation). Each: verse (1738 leaf, letter) the
note, on the word; kind.

**1–5.** 1:12 (874 *k*) *amygdalus hebraice a maturando nomen habet.* on *mātūrābō*: H; §D.10. 2:10 (875 *a*, *b*)
*græcas.* on *cittiās*, *scilicet nuntios.* on *mittite*: G. 2:11 (*c*) *Deum.* on *glōriam*: G. 2:18 (*d*) *Euphratis.*
on *flūminis*: G. 2:25 (*e*) *Caue ne committas, vt tibi in captiuitatem nudis pedibus procul eundum sit.* on *Prohibē*:
G. 2:26 (*f*) *non magis pudet Israelitas quam fures.*: G. 2:31 (876 *g*) *inutilisne fui Israelitis …* on
*Dēsertane*: G. 2:34 (*h*, *i*) *homicida es …*, *occultis locis.*: G. 2:37 (*k*) *cum probro, vt stuprata ab Amnone
Thamar.* on *manūs*: G, X. 3:2 (*l*, *m*) *scilicet montium.*, *pastores erant vagi.* on *Arabs*: G. 3:3 (*n*)
*scilicet ob tuum peccatum.*: G. 3:5 (*o*) *scilicet Ioua.*: G. 3:12 (*p*) *non sæuiam.*: G. 3:20 (877 *q*)
*coniugi.* on *amīcō*: G. 3:21 (*r*) *ob istam perfidiam calamitas accidit Israelitis …*: G. 3:22 (*s*) *hoc dicite:
ecce cet.*: G. 3:23 (*t*) *scilicet deorum,* on *turba*: G. 4:1 (*u*) *si te corriges.*: G. 4:11 (878 *x*) *ciuitatem,
videlicet Hierosolymam.* on *puellam*: G. 4:12 (*y*) *ad ventilandum.*: G. 4:13 (*z*) *Nabuchodonosor.* on *adscendit*:
I. 4:15 (*a*) *illac Babyloniis erat iter in Iudæam.* on *ā Dāne*: G. 4:29 (*b*) *ardua loca.* on *nūbila*: G. 5:8
(879 *c*) *equi mane …*: G. 5:14 (*d*) *quæ ego tibi dicenda mando, damnabunt eos …* on *verba*: G. 5:24 (*e*) *stata
messis tempora. Vide Deut. 16.*: G, X. 5:31 (*f*) *videlicet munera, mercede docentes. Vide Mich. 3.* on *manibus*:
G, X.

**6–10.** 6:3 (880 *g*) *vt pastores lætum pascuum vndique depascunt, sic hostes Sionem.*: G. 6:4 (*h*) *tam auide
inuadent vrbem hostes …* on *Hei*: G. 6:9 (*i*) *crebros capiendo, vt solent leguli.* on *refer*: G. **7:18 (881 *k*)
*Iunonem puto.*** on *cælī*: I (the queen of heaven as Juno; the moderns keep "the Queen of Heaven", and so does his
text; 1554 and 1573 the same margin). 7:21 (*l*) *habete vobis istas victimas.*: G. **7:22 (*m*) *lege 4 Esdr. 3.*** on
*Nec*: X (to 2 Esdras 3, outside the canon). 7:30 (882 *n*) *nefarios deos* on *flāgitia*: G. 8:13 (883 *o*) *quæ dedero
peribunt.*: G. 8:16 (*p*) *Assyrii.* on *ejus*: I (Babylon's horses called Assyrian). 8:19 (*q*) *vanis diis.*: G. 9:26
(884 *r*) *Cedarianos. Vide cap. 49.* on *extrēmum*: G, X. 10:5 (*s*) *scilicet lignei dii.* on *Illī*: G. 10:13 (*t*)
*in aere.* on *in cælō*: G. 10:17 (885 *u*) *Hierosolymitani.* on *quæ dēgis*: G. 10:18 (*x*) *ad verbum, vt inueniant,
scilicet quod quærunt, hoc est, vt dignas dent pœnas.*: H, G.

**11–20.** 11:15 (886 *y*) *Hierosolyma.* on *ea*: G. 11:19 (*z*) *Ieremiam interficiamus …*: G. 12:4 (*a*) *supplicium,
sicut minari soleo, vt cap. 11 …* on *exitum*: G, X. 12:5 (*b*, *c*, *d*) *si te fatigant Anathotenses, quid facient
Hierosolymitani?*, *patria tua.* on *pācātō*, *montibus, in quibus sunt leones, vt est cap. 49. hoc est Hierosolymæ.*
on *fastīgiō*: G, X. 12:9 (*e*) *Mea patria sic infestatur a multis, vt noctua ab auibus.*: G. 12:13 (887 *f*) *habent
minimos prouentus.*: G. 13:17 (888 *g*) *dabitis superbiæ pœnas, id quod mihi Ieremiæ dolebit.*: G. 13:22 (*h*) *foedo
adfecta supplicio es …* on *tuī calcēs*: G. 14:8 (*i*) *cur adeo auersus es …* on *cūr sīs*: G. 14:22 (889 *k*) *vanis
diis.*: G. 15:1 (*l*) *pro eis oraret.* on *stāret*: G. 15:5 (*m*) *salutem.* on *petere*: G. 15:6 (*n*) *a pœnis me
continendo.* on *temperandō*: G. 15:8 (*o*) *Hierosolymam.* on *mātrem*: G. 15:9 (*p*, *q*) *fecunda.* on *septipara*,
*lætæ res.* on *sōl*: G. 15:10 (*r*) *quum sim a litibus alienus.*: G. 15:12 (*s*, *t*) *Quum te ferreum æneumque
fecerim … Vide finem capitis.*, *quod ex septemtrione importatur, hoc est durissimum.*: G, X. 15:15 (890 *u*) *hostium
pœnas differendo …* on *tuā lentitūdine*: G. 15:18 (*x*) *speratum a te auxilium non adipiscor …* on *tū mihi*: G.
15:19 (*y*, *z*) *ministraturum.*, *prudens eris.*: G. 16:5 (*a*) *in qua fiunt parentalia, hoc est funebre conuiuium.*:
G. 16:18 (891 *a*) *foedis suis diis.* on *flāgitiōrum*: G. 17:2 (*b*) *non minus amant aras, quam solent amari
liberi.*: G. 17:6 (*c*) *sterili.* on *salsā*: G. 17:13 (*d*) *in terram redibunt, hoc est, morientur.* on
*īnscrībentur*: G. 17:25 (892 *e*) *salua manebit vrbs et regnum.* on *ingredientur*: G. 18:14 (893 *f*) *iugem.* on
*recentem*: G. 18:18 (*g*) *hoc est, eum occidamus, vt loqui desinat.*: G. 20:7 (894 *h*) *vide not. capit,15. paullo
ante finem.* on *Dēcēpistī*: X (to 15:18's *x*). 20:16 (*i*) *scilicet pereuntium.* on *clāmōrem*: G.

**21–30.** 21:14 (895 *k*) *Hierosolymæ.* on *istīus*: G. 22:14 (896 *l*) *alta et ventis exposita.*: G. 22:15 (*m*)
*satis locuples erat.* on *habēbat*: G. 22:18 (*n*) *nec a cognatis, nec a subditis lugebitur.*: G. 22:22 (*o*) *ad
nihilum redigentur.* on *pāscet*: G. 22:24 (*p*) *carissimus et coniunctissimus.* on *ānulus*: G. 22:30 (*q*) *quæ
scribuntur, certa sunt …*: G. 23:4 (897 *r*) *perdantur.* on *dēsīderentur*: G. 23:9 (*s*) *ob vates.*: G. 23:11 (*t*)
*in templo.* on *domī meæ*: G. 23:14 (*u*) *improbos in improbitate confirmantibus.*: G. 23:23 (*x*) *antiquus, et
cuius omnium rerum cognitio …* on *longinquus*: G (the Hebrew's "afar off" read as "of old"). 23:28 (898 *y*) *vanitati
cum veritate? …* on *strāminī*: G. 23:31 (*z*) *dicunt illud, inquit Ioua.* on *suīs linguīs*: G. 23:33 (*a*) *minax
oraculum.* on *minæ*: H (מַשָּׂא as "burden" and "threat"). 25:14 (899 *b*) *scilicet diis peregrinis, vt et
Israelitæ.* on *eīs*: G. **25:26 (900 *c*) *Babyloniæ.*** on *Sesac*: §D.11. 25:33 (*d*) *quam longe patet terra.*: G.
29:15 (903 *e*) *ne forte fidem habeatis vatibus, quos Babylone habetis …* on *quī dīcitis*: G. 30:6 (904 *f*) *quum
viri parere non soleant …*: G. 30:21 (905 *g*) *nemo nisi adliciente me.*: I.

**31–40.** **31:3 (905 *h*) *femininum in Hebr. est, quippe relatum ad puellam Israelem.*** on *tē amōre prōsecūtus
sum*: H (the "thee" feminine; his annotation on the same verse, §E). 31:5 (*i*) *fructum percipient. Adlud. ad Deut.
8.* on *profānābunt*: G, X (the Hebrew's חִלְּלוּ, "enjoy the fruit", Deut 20:6). 31:7 (*k*) *editissimo loco.* on
*cacūmine*: G. 31:14 (906 *l*) *terram ita fecundabo, vt primitiis et primogenitis … sacerdotes ad satietatem
epulentur,*: G. 32:34 (908 *a*) *infandis simulacris.* on *sceleribus*: G. 33:2 (909 *b*) *Sionis.* on *ejus*: G (§C).
33:5 (*c*) *Sunt enim in caussa, vt multi occidantur, dum Babyloniæ regi repugnant.* on *domōs*: G. 33:22 (910 *d*)
*stellæ.* on *cælestēs*: G. 33:24 (*e*) *regalem et sacerdotalem.* on *familiās*: I (the Hebrew's "two families",
which the KJV and the BSB take as Israel and Judah; the context, 33:17–22 on David and the Levites, supports his
reading; the moderns' notes not read). 35:4 (911 *f*) *vatis.* on *dīvīnī*: G. 35:19 (912 *g*) *de stirpe Ionadabi.*
on *Jōnadābō*: G. 41:5 (917 *h*) *lugentes.* on *rāsīs*: G. 42:6 (918 *i*) *suaue siue acerbum.* on *bonum*: G.

**43–52.** 43:12 (920 *k*) *Aegypto spoliata.* on *ægyptia*: G. 44:14 (*l*) *pauci qui euaserint.* on *ēlāpsī*: G. 45:5
(921 *m*) *ardua et difficilia, videlicet requietem, in omnium inquietudine.* on *magna*: G. 46:7 (922 *n*) *rabide.* on
*rītū*: G. 46:17 (*o*) *repentinus hostium aduentus Aegyptum opprimit …* on *tumultus*: G. 46:18 (*p*) *Assyrius in
Aegyptum.* on *ille veniet*: I (Nebuchadnezzar called Assyrian, as 8:16's *p*). 46:21 (*q*) *scilicet milites.* on
*mercēnāriī*: G. 46:22 (*r*) *Aegyptus attonita stridebis.*: G. 47:3 (923 *a*, *b*) *Nabuchodanosoris.* on *illīus
ducum*, *territi homines.* on *solūtæ manūs*: G. 47:4 (*c*) *insulam vocat maritimum locum.* on *īnsulæ Cappadocum*: G
(Caphtor as Cappadocia, his name: §2). 47:5 (*d*, *e*) *luctus, in quo raduntur pili.*, *scil. in luctu, hoc est,
quousque lugebis.*: G. 47:7 (*f*) *vbi te adesse iussit.*: G. 48:7 (*g*) *Moabitarum deus.* on *Chamōsus*: G. 48:26
(924 *h*) *ira Iouæ, ita inebrietur …*: G. 48:27 (*i*) *exsultas eius calamitatis lætitia.*: G. 48:34 (*k*)
*lasciuam.* on *vitulam trīmam*: G (§C). 49:1 (925 *l*) *Ammonitarum deus.* on *Melchomus*: G. 49:4 (*m*) *quæ te a
nemine inuadi posse putas.*: G. 49:7 (*n*) *Is fuit Esai nepos, Eliphazi filius, a quo mons Seir Theman adpellatur.*
on *Themāne*: G. 49:12 (*o*) *perferendi supplicii.* on *pōtandī*: G. 49:19 (*p*, *q*) *montibus et siluis.* on
*fastīgiō*, *hoc dicit propter similitudinem, quam paullo ante duxit a leone,* on *pāstor*: G. 50:12 (927 *r*) *gentes
ad extremum vastantur.*: G. 50:15 (*s*) *vincitur.* on *dat manūs*: G. 50:27 (*t*) *homines præcipuos,* on *taurōs*:
G. 50:28 (*u*) *qui Babylonios vltus sit ob profanatum suum templum,*: G. 50:44 (928 *x*) *eadem capite 40.* on *Ac
velutī leō*: X (the verses are 49:19–21's; 1738's *40* a slip or another numbering, not checked). 51:5 (*y*) *non ideo
in Chaldæa exsulant, quia sint a Deo destituti …*: G. 51:13 (929 *z*) *opibus adfluis, vt arbores in humido loco.*: G.
51:14 (*a*) *Eadem cap. 10.* on *Jūrat*: X (51:15–19 repeat 10:12–16).
51:25 (*b*) *Babylon quæ elata es et excellens.* on *mōns*: G. 51:27 (*c*) *horridos et densissimos.* on *hirsūtārum
ērūcārum*: G. 51:32 (*d*) *exhaustam aquam. Nam Cyrus Euphratem ab vrbe corriuasse alio et per alueum ingressus esse
dicitur.* on *stagna*: I (Herodotus' story, unnamed). 51:33 (*e*) *excidii,* on *messis*: G. 51:34 (*f*) *Sionis
verba,*: G. 51:35 (930 *g*) *hoc est cædis, scilicet autores sunt.* on *sanguinis*: G. 51:38 (*h*) *Medi.* on *Illī
simul*: G. 51:44 (*i*) *victimas et ferta.* on *bolum*: G. 51:58 (*k*) *quod opus magno cum labore
fecerint, id igni flagrabit.*: G. **52:3 (931 *l*) *et ideo regem bonum non daret, cuius pietate posset ab irrogando
supplicio reuocari … Vide Esa. 6.*** on *abiiceret*: I, X (why God gave Judah Zedekiah). No note.

## G. For `docs/editions.md` (written there, 2026-12-05)

A section *Jeremiah in 1554 and 1573 (phase 2 notes search, 2026-12-05)* after the paragraph *Jeremiah in 1738*: the
annotations *IN IEREMIAM* (1554 canvases 847–848, 22 lemmas = 1738's asterisks; 1573 under the chapters); 10:11 in
Italian in 1554 and 1573, the annotation's Latin in 1738 and 1750; 52:15's emendation from 2 Kings and 52:31's 24th day
as Castellio's; the margins of 1554 and 1573 behind 1738's footnotes (7:18 *Iunonem*, 1:12, 25:26).

## H. The verse readers' lists ("For the notes reader")

**Decision:**

**r1 (1–4)**, read 2026-12-05. Its footnote list is §F's 1–4 (the same placements); its notes on 1573's annotations
(2:33–34, 3:8) are §E. Its places worth a note:
- **1:12** *mātūrābō*: §D.10, proposed.
- **3:8** *vidēns*: §C, with the moderns; no note.
- **2:34** *quōs nōn in scrobibus, sed apud omnēs quercūs inveniō*: the Hebrew עַל־כָּל־אֵלֶּה "upon all these" (the
  KJV; the BSB "in spite of all these things") read as אֵלָה "oak", from other vowel points, as his 1554 annotation says
  (*quod uerto … quercus, in Hebreo paulo aliter habet puncta uocalia*, canvas 847; 1573 canvas 520). A kind-B
  reading of an obscure half-line; an image, no plot. No note.
- **3:16** *fētificāveritis*: a form (the settled *fētificāte*), the Hebrew's "be fruitful"; for the forms, not a note.
- **3:19** *exercitūs gentium*: the Hebrew צִבְאוֹת גּוֹיִם word for word (the KJV "hosts of nations"; the BSB "of all
  the nations"). No note.
- **4:12** *Ventus plēnior, quam ad tālia, mihi venit*: the Hebrew יָבוֹא לִי "shall come unto me" (the KJV); the BSB
  "comes from Me". A construal of the preposition. No note.

### H.2 r2–r9 (chapters 5–9, 10–16, 17–23, 24–29, 30–35, 36–44, 45–50, 51–52), read 2026-12-07

**Sources (part 2):** the "For the notes reader" list of each of `r2.md`–`r9.md`; the preview `text/draft/JER.preview.usfm`
as rebuilt after the merge (verses printed by script); the WLC, KJV, BSB (text and the footnotes in
`sources/parallel/bsb/files/25-JERengbsb.usfm`), Vulgate (`sources/parallel/<key>/Jer.tsv`) and the LXX
(`parallel.aligned('lxx','Jer')`) at each verse named; `text/orig/JER.usfm`; 1573's hOCR of canvas 535 (fetched again for
26:22; the local cache held only canvases up to 522). The NRSVue was **not** read again for these items (the
candidates below turn on names and on readings the BSB's footnotes already state; none reached the bar on the Hebrew
and the BSB, so a further modern Bible could not have raised it). **Result: no new note.** The readers' lists of 1738's
footnotes (r2 on 5–9, r4 on 17–23, r5 on 25–29, r7 on 36–44, r9 on 51–52) are §F's, placed the same way (checked
against §F: 5:8 *c*, 5:14 *d*, 5:24 *e*, 5:31 *f*, 6:3 *g*, 6:4 *h*, 6:9 *i*, 7:18 *k*, 7:21 *l*, 7:22 *m*, 7:30 *n*, 8:13
*o*, 8:16 *p*, 8:19 *q*, 9:26 *r*; 17:2 *b*, 17:6 *c*, 17:13 *d*, 17:25 *e*, 18:14 *f*, 18:18 *g*, 20:7 *h*, 20:16 *i*,
21:14 *k*, 22:14–30 *l*–*q*, 23:4–31 *r*–*z*, 23:33 *a*; 25:14 *b*, 25:26 *c*, 25:33 *d*, 29:15 *e*; 41:5 *h*, 42:6 *i*,
43:12 *k*, 44:14 *l*; 51:5 *y* to 52:3 *l*); no new footnote; none meets the bar (§F). The two lists' notes on 1573's
annotations (10:11, 11:15, 16:7, 46:20, 51:1, 52:15) are §E.

**Candidates read, each left out.** Hebrew, versions and Latin as printed in the preview.

1. **20:3** *Nōn Phassūrem nōminat tē Jōva, sed Omniterrium* (and 20:10 *terrōre circumsessus*). The Hebrew מָגוֹר מִסָּבִיב,
   Magor-missabib ("terror on every side"): the KJV and the BSB keep the name (BSB note: "means terror on every side or
   the man who lives in terror"); the Vulgate translates it (*Pavorem undique*), the LXX too (Μέτοικον); **Castellio
   translates it with a coinage**. 20:4 gives the sense at once (*ego et tibi et tuīs omnibus amīcīs terrōrem incutiam*),
   and 20:10 echoes it. A name's meaning (Nathan, 2026-11-19: a name, no note), as Isaiah 8:3, 29:1 *Leodeus* (Isaiah
   §G.3). **Near the bar** (it renames a person); **left out**.
2. **23:33–38** *Jōvæ minæ* for the Hebrew מַשָּׂא, "burden" or "oracle" (the KJV and the BSB "burden"; the Vulgate and
   the LXX give the word play *onus* / *vos estis onus*, λῆμμα). Castellio reads *minæ*, "threats", glossing it in 1738's
   footnote *a) minax oraculum.* (898). The pun on "burden", which turns at 23:33 (*Quid minæ? cum ego sim sublātūrus
   vōs*, the Hebrew's "I will cast you off"), is not carried by the Latin, but the prohibition and its reason (23:36
   *sua cuique verba erunt minæ*) read through, and the footnote is 1738's. The moderns keep "burden", and Castellio's
   word is his rendering of a double sense, without plot. **Near the bar**; **left out** (a word's sense; §F's 23:33 *a*,
   H).
3. **39:3, 39:13** *Neregal, Sareser, Samgarnabo, Sarsachimus, Rabsaris, Neregal, Sareser, Rabamagus*: the Hebrew's names
   with the titles *Rab-saris* and *Rab-mag* (the KJV the same, as a list; the BSB gives them as titles: "Nebo-sarsekim
   the Rabsaris", footnotes on the titles), which the Latin, like the Vulgate (*Neregel, Sereser, Semegarnabu,
   Sarsachim, Rabsares, Neregel, Sereser, Rebmag*), prints as names. The reader counts more officers than the BSB
   does, and nothing in the story turns on it (they sit in the gate and send for Jeremiah). Names (§2). **Left out.**
4. **26:22** *Sed mīsit rēx Jōācimus hominēs Ægyptiōs, vidēlicet Elnāthanem Achobōris fīlium … in Ægyptum*. The Hebrew
   אֲנָשִׁים מִצְרָיִם is "men (to) Egypt" (the KJV "men into Egypt", the BSB "men to Egypt", the Vulgate *viros in
   Ægyptum*, the LXX *ἄνδρας εἰς Αἴγυπτον*): **the Latin makes the envoys "Egyptian men"**, Elnathan included. **Castellio's:
   1573 prints *homines Ægyptios* with the capital** (canvas 535, hOCR, fetched for this note), 1738 the lower case. A
   kind-C wording against the Hebrew and all the moderns, and a mistake about who they are. **Against a note**: the
   verse ends *in Ægyptum* and 26:23 has Urijah brought back *ex Ægyptō*, and 36:12 and 36:25 (the edition's own
   text) make Elnathan the king's Judaean official, so the construal the context sets right (`../num-notes.md` §F), and
   Castellio's word is as printed (decision 58). **Near the bar**; **left out**; the word is a question for Nathan's
   later pass (r5 raised it; the draft fixes keep it).
5. **44:1, 44:15** *Pharī* for Pathros (the Latin *Phatures* in the Vulgate; the BSB's footnote "Upper Egypt"), **44:30**
   *Ophram* (the Hebrew חָפְרַע, Hophra), **41:5** *Sīlūnte* (Shiloh), **40:14** *Baalī* (Baalis), **46:25** *turbam
   minoanam* (the Hebrew אָמוֹן מִנֹּא, "Amon of No": the KJV "the multitude of No", the BSB "Amon god of Thebes", the
   Vulgate *tumultum Alexandriæ*), **47:4** *īnsulæ Cappadocum* (Caphtor: the BSB's note "That is, Crete"; the
   Vulgate *Cappadociæ*; 1738's footnote *insulam vocat maritimum locum.*), **51:27** *Armeniæ, Minææ, et Ascaniæ*
   (Ararat, Minni, Ashkenaz; the Vulgate *Ararat, Menni, Ascenez*), **10:9** *ex Ciliciā* (Tarshish; the Vulgate *de
   Tharsis*) and *Ophaz*: places and kings' names in his classical vocabulary or in the Septuagint's and the Vulgate's
   forms; nothing a reader is misled about beyond the name (Nathan, 2026-11-19: a name, a place, no note; §2; Isaiah
   §G.3, *Cilicæ*, *Memphis*). **46:25** is the least placeable (the Latin loses Amon the god, and *Minoa* is not
   a place the reader knows), a name in a list of gods and kings with no plot. **Left out.**
6. **9:26, 25:23** *extrēmum sōlitūdinis tractum incolentēs*, *ultimās incolentēs ōrās*: the Hebrew קְצוּצֵי פֵאָה, "those
   with hair clipped at the temples" (the KJV "in the utmost corners", the BSB "who clip the hair"; the Vulgate
   *qui attonsi sunt in comam*). A custom read as a place, a kind-B departure; 1738 glosses *Cedarianos* (9:26 *r*, §F). The
   sense of the verse (the nations, all alike uncircumcised in heart) is unchanged, no plot. **Left out.**
7. **6:27** *Castellum … mūnītum* (the Hebrew מִבְצָר, "fortress", beside בָּחוֹן, "assayer"; the BSB's footnote "Or to
   examine My people, a fortress"); **12:5** *in Jordānis fastīgiō* (the Hebrew בִּגְאוֹן הַיַּרְדֵּן, the KJV "the swelling of
   Jordan", the BSB "thickets"; the Vulgate *in superbia Jordanis*): images, the readings are his, without plot. **Left
   out.**
8. **32:9** *septem siclōs, et decem argenteōs* (the Hebrew שִׁבְעָה שְׁקָלִים וַעֲשָׂרָה הַכָּסֶף, "seven shekels and ten (of)
   silver", which the KJV and the BSB take as seventeen shekels, BSB footnote "17 shekels is approximately 6.8 ounces";
   the Vulgate *septem stateres et decem argenteos*): the Hebrew's words, the sum the same as the moderns'. A number
   (Nathan, 2026-11-19); **left out.**
9. **37:12** *ut inde hominum vulgus subterfugeret* (the Hebrew's "to take his portion", the BSB "Literally to divide
   from there"): a construal of an obscure phrase, no plot. **Left out.**
10. **51:59** *cubiculārius* (the Hebrew שַׂר מְנוּחָה, the KJV "a quiet prince", the BSB "quartermaster"): a title, the
    Vulgate's *princeps prophetiæ* differs again. No plot. **Left out.**
11. **31:26** *ad id expergēfactus et intuitus, meō somnō dēlectātus*: the Hebrew's "Upon this I awoke and beheld; and my
    sleep was sweet" (the KJV, the BSB, the Vulgate *Ideo quasi de somno suscitatus sum*), the Latin joined to 31:25's
    *Nam* sentence (r6). The words are the Hebrew's. **32:6** *(inquit Jēremīās,)*, **34:5** *heu domine*, **49:29**
    *terror* (a reading that 1573 prints *error*: a wording for the proofreader), **50:21** (§C): nothing a note
    could add. **31:22, 31:31–34, 33:16** (*Jōva jūstitia nostra*), **23:6, 7:11, 17:9, 52:31**: §D. **35:14–18** *Jōnadabī*:
    a form in the draft fixes. **Left out.**

**Items near the bar, left out, for Nathan's later pass:** 20:3 *Omniterrium* (a coined name), 23:33–38 *minæ* (the
burden word play), 26:22 *hominēs Ægyptiōs* (the envoys' nationality, as 1573 prints it), 46:25 *turbam minoanam*.

**Nothing in r2–r9 asks for a change to the five notes proposed.** 25:26 and 51:1 are confirmed by r5 and r9 (1738's
*c)* *Babyloniæ.* at 25:26; 1573's annotation on 51:1), and r9 notes that 51:41 *Sesach* is covered by 25:26's note, as
proposed.

## For the edition summary (questions for Nathan)

- **10:11**: the edited text keeps 1738's Latin (the annotation's gloss) with the Italian in a note (recommended), or
  prints Castellio's Italian as 1554 and 1573 do?
- 31:31–34 against Hebrews 8 (*fœdus*/*testāmentum*, 31:32's clause), 31:22, and 52:31 (the 24th day; Kings the 27th,
  the Hebrew the 25th): no note recommended; named for his later pass.
- Near the bar and left out (§H.2), for his later pass: **20:3** *Omniterrium* (Magor-missabib translated by a coinage;
  20:4 gives the sense), **23:33–38** *Jōvæ minæ* (the Hebrew's "burden" pun, not carried; 1738's footnote glosses it),
  **26:22** *hominēs Ægyptiōs* (1573 prints it with the capital: the Hebrew's "men to Egypt" made "Egyptian men"; the
  context sets it right; the word is as printed), **46:25** *turbam minoanam* (Amon of No).

## Check

`python -m pipeline review check data/review/jer1-52-phase2/notes.md --to text/draft/JER.preview.usfm` (2026-12-05,
part 1, against the preview before the verse readers' merge): 5 items, 5 Apply lines, **5 ok** (1:12, 10:11, 25:26,
27:1, 51:1). The 52:15 line ("only if accepted against the recommendation") is not counted by the tool; its old text
*Reliquiās hominum,* stands in 52:15 (and in 39:9, another verse). Macrons of the proposed Latin checked with
`python -m pipeline latin macron-check` (nothing flagged but *Hebraicē*, the settled notes' form, and *Ītalicē*, set
as the lexicon's M; the names and the Hebrew unknown). **Run again 2026-12-07** (part 2, no new Apply line) against
the preview as rebuilt after the verse readers' merge: 5 items, 5 Apply lines, **5 ok**; 27:1's old text *Initiō rēgnī
Jōācimī,* (with the comma) occurs once (26:1 has none). **To be run once more** if the proofreaders rebuild the preview.
