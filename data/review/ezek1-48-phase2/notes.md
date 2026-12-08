# Ezekiel 1–48: light notes (Old Testament search)

**Progress (2026-12-08):** all parts written. **§A** Castellio's *G.* … *H.* marks (20:15, 40:43, 40:44, 43:7; 38:6's mark is not in Ezekiel);
**§B** the modern Bibles follow a version, Castellio keeps the Hebrew (22:25); **§C** his own readings and text (27:15, 28:14, 31:11, 39:2);
**§D** the candidates file read, no note; **§E** the brief's named candidates; **§F** Castellio's 1554 annotations *IN EZECHIELEM*; **§G** 1738's
152 footnotes; **§H** the verse readers' lists r1–r9; **§I** for `docs/editions.md` (written there); questions for the edition summary; the check.
**Nine notes proposed**: 20:15, 40:43, 40:44, 43:7 (his marks, recommended accept, as Psalms, Proverbs and Esther), 22:25 (kind A), 27:15, 28:14,
31:11, 39:2 (his readings; 27:15 the weakest).

Built in phase 2 of decision 85 (PLAN.md §4), beside `propose`, by the process in `../ot-notes-process.md` (decisions 1A–4A) with decision 88's bar,
on the model of `../jer1-52-phase2/notes.md` and `../isa1-66-phase2/notes.md`, under `notes-brief.md`. Verse ids are the KJV's (the preview's).
Latin quoted from `text/draft/EZK.preview.usfm` as it stood on 2026-12-08 (before the proofreaders' rebuild).

**Sources read:**
- `../ezek-notes-candidates.md` (written 2026-12-08 before the versification) **and a rerun of `pipeline.otnotes.report('Ezek')` to my scratchpad**
  (`.../scratchpad/notes/cand.md`: the same 36 BSB-version verses, 63 numeral verses, 1 short verse, 4 marks; its verse ids are the KJV's in the
  chapters the file's text covers). The WLC, KJV, BSB (`sources/parallel/bsb/Ezek.tsv`, with its footnotes in `files/27-EZKengbsb.usfm`),
  Vulgate and LXX (`parallel.aligned('lxx','Ezek')`) at each verse named, by a script.
- **The NRSVue** (Bible Gateway, read 2026-12-08, not stored): footnotes (textual ones, not cross-references) of chapters **10, 16, 22, 29, 30, 31,
  32 and 37** only. Not read for the rest: the items below that rest on the BSB alone say so.
- 1738: the `%` rows of `data/witnesses/read-1738/Ezek1-48.tsv` (152 lettered footnotes; 211 `%` rows with the catchwords and signatures), placed
  by the readers' lists (`r1.md`–`r9.md`); **the page image of leaf 985 seen** (`sources/archive/crops/1738-page-0985.jpg`).
- **1554** (MDZ bsb10196330): hOCR of canvases **848–854**, fetched to the scratchpad (848 holds the foot of *IN IEREMIAM*/*IN LAMENTA[TIONES]* and
  the start of *IN EZECHIELEM*; 849 a diagram; 850–853 the annotations; 854 not read beyond fetching). No 1554 page image seen.
- **1573** (bsb10141277): hOCR of canvases **554–630**, fetched to the scratchpad (Ezekiel = canvases 558–600: chapter 1 on 558, 28 on 579–580, 31 on
  582, 38 on 587, 40 on 588–589, 43 on 596, 48 on 600). No 1573 page image seen.
- `../ezek1-48-transcription.md` (not reread; the readers' lists give its asterisks and footnotes), `text/orig/EZK.usfm` for the printed words.

## A. Castellio's *G.* … *H.* marks (found in 1738 at 20:15, 40:43, 40:44, 43:7)

**Decision:** as recommended (Nathan, 2026-12-08, "Apply your recommendations"): the notes proposed here are accepted; the items left out stay out.

The settled practice (Psalms 39, Proverbs, Esther, `../ps1-151-edition.md` point 2, `../prov1-31-edition.md`): the marks are dropped from the edited
text and each becomes a note, *‘…’ Castelliō ex Græcō addit; Hebraicē nōn est.* (with *, ut Vulgāta* where his *L.* marks a Vulgate reading). The
preview still has them in the words (`G. … H.`). All four are Castellio's own: **1573 prints each, the same** (hOCR: 20:15 *G. L. eis H.* canvas
574; 40:43–44 canvas 589, *G. Supra easdem mensas … me duxit in interius atrium. 44 H. Erant extra portam interiorem G. duo H. coenacula*; 43:7
*Homo G.vides H.* canvas 596). Each Greek reading checked in `parallel.aligned('lxx','Ezek')`.

**38:6 has no mark.** The candidates file's *L. Augem, G. ad finistram superioris Ciliciae positum. Inde cum suis* (raw OCR of 1738 and 1750) is **not
in Ezekiel**: the same words stand in 1750's OCR at line 74092 among *Nabuchodonosor … Niniue tridui iter … Melothum urbem* (Judith 2), and in 1738's at
line 71035. **Leaf 985 col. 1 seen**: 38:6 (the call *6*) reads *Galatiam cum suis omnibus copiis, genus Thogormæ, tractus septemtrionales cum omnibus
suis copiis, tot populis te comitantibus.* with no *G.*, *L.* or *H.* and no footnote; only *d)* and *e)* (38:8) stand at the foot. Reader r7 was right.

1. **20:15** *quam G. L. iīs H. lacte melleque mānantem dedissem*. The Hebrew אֲשֶׁר־נָתַתִּי has no "to them"; the Septuagint (ἣν ἔδωκα αὐτοῖς) and the
   Vulgate (*quam dedi eis*) have it, so *G. L.*. **The BSB's English "had given them"** supplies it too. **Why it passes**: the mark must go somewhere, and the
   rule of Psalms and Proverbs is one note per mark; the smallest of them (one pronoun). **Against it**: a pronoun, no sense changes; if Nathan prefers,
   drop the marks without a note (the text is the same either way). **Recommendation (Claude): accept** (consistency).
   **Apply:** `Ezek.20.15` la: `quam G. L. iīs H. lacte` → `quam iīs\f + \fr 20:15 \ft ‘iīs’ Castelliō ex Græcō et Vulgātā addit; Hebraicē nōn est.\f* lacte`
2. **40:43** *… carne lībāminum mēnsis imposita. G. Suprā eāsdem mēnsās erat tēctum, quod eās ā pluvia et ārdōribus prōtegeret. Deinde mē dūxit in interius
   ātrium. H.* The Hebrew ends *and upon the tables the flesh of the offering* (KJV, BSB). The Septuagint has the roof (στέγας, "to be covered from the rain and the
   drought", 40:43) and begins 40:44 *καὶ εἰσήγαγέ με εἰς τὴν αὐλὴν τὴν ἐσωτέραν* ("and he brought me into the inner court"); the Vulgate has neither. Castellio puts the two
   Greek sentences after the Hebrew verse, 1738's verse 44 beginning after the *H.* (r8). **The BSB follows the Septuagint at 40:44** (*LXX; Hebrew … chambers for the
   singers*), but it prints no roof. **Why it passes**: two sentences the Hebrew lacks, as Proverbs' additions. **Recommendation (Claude): accept.**
   **Apply:** `Ezek.40.43` la: `imposita. G. Suprā eāsdem mēnsās erat tēctum, quod eās ā pluvia et ārdōribus prōtegeret. Deinde mē dūxit in interius ātrium. H.` → `imposita. Suprā eāsdem mēnsās erat tēctum, quod eās ā pluvia et ārdōribus prōtegeret. Deinde mē dūxit in interius ātrium.\f + \fr 40:43 \ft ‘Suprā … ātrium’ Castelliō ex Græcō addit; Hebraicē nōn est.\f*`
3. **40:44** *Erant extrā portam interiōrem G. duo H. cēnācula in ipsō interiōre ātriō*. The Hebrew is לִשְׁכוֹת שָׁרִים, "chambers of the singers" (KJV; the Vulgate
   *gazophylacia cantorum*); the Septuagint δύο ἐξέδραι, "two chambers", with no singers, **and the BSB, "two chambers", follows it** ("LXX; Hebrew … chambers for the
   singers"). Castellio's *duo* is the Greek's, and his Latin has no *cantōrum*. **Why it passes**: as 40:43; the second half (the singers dropped) is the part a
   reader with a KJV would notice. **Recommendation (Claude): accept.**
   **Apply:** `Ezek.40.44` la: `Erant extrā portam interiōrem G. duo H. cēnācula` → `Erant extrā portam interiōrem duo\f + \fr 40:44 \ft ‘duo’ Castelliō ex Græcō addit; Hebraicē ‘cēnācula cantōrum’, ‘cantōrum’ nōn habet.\f* cēnācula`
4. **43:7** *quī mē sīc est adlocūtus: “Homō G. vidēs H. locum meī soliī*. The Hebrew has no verb (אֶת־מְקוֹם כִּסְאִי, "the place of my throne"); the Septuagint
   ἑώρακας, "you have seen"; the Vulgate none. Neither the KJV nor the BSB has a verb (r8). **Recommendation (Claude): accept**, as the others.
   **Apply:** `Ezek.43.7` la: `Homō G. vidēs H. locum` → `Homō vidēs\f + \fr 43:7 \ft ‘vidēs’ Castelliō ex Græcō addit; Hebraicē nōn est.\f* locum`

## B. The modern Bibles follow a version; Castellio keeps the Hebrew (kind A)

**Decision:** as recommended (Nathan, 2026-12-08, "Apply your recommendations"): the notes proposed here are accepted; the items left out stay out.

1. **22:25** *In eā versātur ejus vātum prōditiō, quī sīcut rūgiēns leō prædam rapit*. The Hebrew קֶשֶׁר נְבִיאֶיהָ, "a conspiracy of her prophets" (the KJV; the Vulgate
   *conjuratio prophetarum*); **the BSB "the conspiracy of the princes"** (note: *LXX; Hebrew prophets*) **and the NRSVue "Its princes within it"** (read: "Gk: Heb *A
   conspiracy of its prophets*"); the Septuagint οἱ ἀφηγούμενοι. Castellio keeps the Hebrew. **Why it passes**: decision 2A's test (both moderns, against the Hebrew),
   and the sense changes who is accused: with the Hebrew the prophets are charged twice (22:25 and 22:28 *Vātēs autem ejus … inconditē trullissant*), the princes once
   (22:27); with the moderns the princes (22:25) and the prophets (22:28) each once, as the lists of 22:23–31 run. **Against it**: the Hebrew is intelligible,
   the Septuagint reading a smoothing; no plot. **Recommendation (Claude): accept**, short.
   **Apply:** `Ezek.22.25` la: `In eā versātur ejus vātum prōditiō,` → `In eā versātur ejus vātum\f + \fr 22:25 \ft Hebraicē ‘vātum ejus’; Septuāgintā ‘prīncipēs’ habet, quod interpretēs nostræ ætātis sequuntur; vātēs 22:28.\f* prōditiō,`

## C. His reading or his text against the moderns (kinds B and C)

**Decision:** as recommended (Nathan, 2026-12-08, "Apply your recommendations"): the notes proposed here are accepted; the items left out stay out.

1. **31:11** *ego eum deō gentium in manum trādam* (1738's 31:10, the asterisk reported by r6: *31:3 and 31:10*). The Hebrew בְּיַד אֵיל גּוֹיִם, "into the hand of the mighty one of the nations"
   (the KJV; the Vulgate *fortissimi gentium*; the Septuagint ἄρχοντος ἐθνῶν; **the BSB "the ruler of the nations", the NRSVue "the prince of the nations"**, read). Castellio
   reads אֵיל as *deus* and **explains it in his annotation** (1554 canvas 852 hOCR; **1573 the same, canvas 582**): *Deum gentium vocat Cyrum regem Persarum, Assyrii regni
   eversorem; quomodo Psal. 45 Solomo vocatur deus, siue diuus; & Ciceronem dicunt oratorum deum … Quod autem sequitur, Vt postulat eius impietas: loquitur de homine.*
   **Why it passes**: a man called *deus* in a prophet, where the reader cannot tell a pagan god from a king, and the man he names (Cyrus) is not the moderns'.
   **Against it**: a word the context ("ā mē rejectum … tractet") sets right. **Recommendation (Claude): accept**, as Isaiah 10:17 *Augustus hīc Deus est*.
   **Apply:** `Ezek.31.11` la: `ego eum deō gentium` → `ego eum deō gentium\f + \fr 31:11 \ft Hebraicē אֵיל גּוֹיִם, ‘potēns gentium’ (Vulgāta ‘fortissimus gentium’, Septuāgintā ‘prīnceps gentium’); ‘deus gentium’ hominem significat, quem Castelliō in annotātiōnibus Cȳrum Persārum rēgem putat.\f*`
2. **28:14** *quī ā mē in sacro Deī monte positus ita es, ut sīs deus*. (The preview reads *facro*, a long ſ read as f; the printed 1738 and **1573, canvas 580 hOCR, read
   *in ſacro Dei monte poſitus ita es, vt ſis Deus*** with a capital.) The Hebrew וּנְתַתִּיךָ בְּהַר קֹדֶשׁ אֱלֹהִים הָיִיתָ, "and I set you [so]; on the holy mountain of God you were" (the
   KJV "I have set thee so"; the BSB "for I had ordained you"); the Vulgate *et posui te in monte sancto Dei*; the Septuagint *ἔθηκά σε ἐν ὄρει ἁγίῳ Θεοῦ*. **No version has *ut sīs deus*.**
   The words are Castellio's reading of the "so", and put in the mouth of the Lord the very claim the prince of Tyre is condemned for (28:2 *perinde ac sī sīs deus*, 28:6).
   No annotation of his on the verse (1554 and 1573's lists have none for chapter 28). **Why it passes**: theological (God is made to say the king is a god), and the reader
   with any other Bible is misled about what the Hebrew says. **Against it**: the line may be his construal of the Hebrew's "so"; the moderns are divided on the whole passage
   (28:12–19). **Recommendation (Claude): accept**, cautiously worded (it says what the Hebrew has and that the phrase is his, nothing about why).
   **Apply:** `Ezek.28.14` la: `ita es, ut sīs deus,` → `ita es, ut sīs deus\f + \fr 28:14 \ft Hebraicē ‘et posuī tē; in monte sānctō Deī fuistī’; ‘ut sīs deus’ Castelliō est, nec Vulgāta nec Septuāgintā ‘deus’ habent.\f*,`
3. **39:2** *tē ego retraham, sextaboque* (1738 footnote *i)*, leaf 986: *sex pœnis adficiam, quas paullo ante posui, videlicet peste, cæde, pluuia, grandine, igne, et sulphure,*;
   call before *sextaboque*). The Hebrew וְשִׁשֵּׁאתִיךָ is a rare verb: the KJV "leave but the sixth part of thee", the BSB "drive you along", the Vulgate *educam te*, the Septuagint
   καθοδηγήσω ("lead"). **A coinage no Latin dictionary has**, which the reader cannot parse without his footnote; he reads the Hebrew's six as six punishments, those of 38:22.
   **Why it passes**: "anything that could confuse" (decision 88); the word and its gloss are both his, as Jeremiah 1:12's *mātūrābō*. **Against it**: a rare word (the process
   leaves out the meaning of rare words); the BSB/NRSVue not read for it. **Recommendation (Claude): accept**, in his own words.
   **Apply:** `Ezek.39.2` la: `sextaboque,` → `sextaboque\f + \fr 39:2 \ft Hebraicē וְשִׁשֵּׁאתִיךָ, verbum rārum; ‘sextabō’ Castelliō ‘sex pœnīs adficiam’ intellegit, quās 38:22 nōminat: pestem, cædem, imbrem, grandinem, ignem, sulphur.\f*,`
4. **27:15** *Rhodiī mercātōrēs tuī*. The Hebrew בְּנֵי דְדָן, "the men of Dedan" (the KJV, **the BSB**: "Hebrew; LXX Rhodes"); the Septuagint υἱοὶ Ῥοδίων. **1738's footnote *k)* (leaf 973) is
   Castellio's own: *Secutus sum Græcum, alioquin Dedan bis poneretur.* (Dedan is named again at 27:20, *Dedanenses*, in the preview.) A name changed against the Hebrew and all the
   moderns, with his reason. **Against it** (and why it is the weakest): a name in a list of Tyre's trading partners, no plot (Nathan, 2026-11-19), the BSB the only modern read;
   but Nathan's 2026-11-27 ruling ("I don't want to leave out any name whatsoever") and 2 Sam 12:31 count for a name changed. **Recommendation (Claude): accept**, short; leave
   out if Nathan holds to the 2026-11-19 line.
   **Apply:** `Ezek.27.15` la: `Rhodiī mercātōrēs tuī,` → `Rhodiī\f + \fr 27:15 \ft Hebraicē בְּנֵי דְדָן, ‘Dedanenses’ (27:20); ‘Rhodiī’ Castelliō ex Græcō habet, ‘aliōquin Dedan bis pōnerētur’.\f* mercātōrēs tuī,`

## D. The candidates read: no note

**The BSB against MT (21).** Castellio keeps the Hebrew (or goes with the moderns) and nothing turns on it:
- **5:15** *infāmia, probrum, exemplum, et admīrātiō* (the Hebrew מוּסָר, "instruction", the BSB "warning" with the DSS, LXX, Syriac and Vulgate): the same shade; no.
- **16:50** *flagitium … quō ego vīsō, eās sustulī* (the Hebrew "as I saw", the BSB "as you have seen"): a pronoun; no. **16:57** *puellārum Syriæ* (Aram, the MT): the BSB and **the NRSVue**
  (read: "Heb mss Syr: MT *Aram*") read **Edom**. Both leave the Hebrew; a nation named among those who despise Jerusalem, no plot, nothing contradicts. **Near the bar; left out.**
- **29:7** *eōrum tōta latera perforāveris*: Castellio's own emendation (he says so in his annotation, 1554 canvas 852: *Latinus vertit, Dissoluisti … conijcio … העמקת quod cauare &
  perforare est*), with the BSB's Syriac and the Vulgate; the NRSVue's note ("Syr: Heb *stand*") on the same word. With the moderns; no.
- **30:13, 30:17** *Memphī*, *Heliopolis Bubastique* (Noph; Aven and Pi-beseth): the cities, in the Septuagint's forms (the BSB's own); no (Isaiah §G.3, *Memphis*).
- **32:27** *neque cum dējectīs praeputiātōrum mīlitibus jacēbunt*: the Hebrew "the uncircumcised"; **the BSB and the NRSVue** ("Gk OL: Heb *of the uncircumcised*") read "of old"
  (עוֹלָם). Both leave the Hebrew; the sense of the verse (those slain by the sword lie with the uncircumcised, 32:19–32) is Castellio's, and the Hebrew's theme. No plot.
  **Near the bar; left out.**
- **37:23** *ubicumque locōrum, (in quibus peccāverint,) dēgentēs servābō*: the Hebrew מוֹשְׁבֹתֵיהֶם "dwelling places"; the BSB (*Many Hebrew manuscripts … LXX*) and **the NRSVue** ("Cn: MT *from all
  the settlements in which they have sinned*") read "apostasies". Both leave the Hebrew, but the NRSVue calls its reading a conjecture (a disputed passage, §3 of the process); the
  sense of the promise (the Lord saves them) is the same. **Near the bar; left out.**
- **40:37, 40:48, 40:49, 41:1, 42:10, 42:16, 43:3, 45:1, 45:5, 47:16, 47:18** (the BSB follows the Septuagint or the Vulgate in the temple's measures and the land's borders): numbers
  and places in the vision of the temple; Castellio keeps the Hebrew (or, at 40:49, goes his own way). **45:1** *longitūdine … vīgintī quīnque mīllium cubitōrum, lātitūdine decem mīllium*
  keeps the Hebrew 10,000 (the BSB 20,000, LXX) and agrees with 45:3, 48:9 in the Hebrew; the preview's *fortiemini* is a long ſ read as f (the brief's *sortiemini*: correct on
  settling). **40:49 *decem gradibus*** and 1738's footnote *m)* (leaf 990) ***Lat. octo.***: his margin says the Vulgate has eight steps where he has the Septuagint's ten (the Hebrew
  gives no number; 40:37 *octō graduum* is the Hebrew's); **his *latitūdine decem*** is neither the Hebrew's eleven, the Septuagint's twelve nor the Vulgate's eleven. A number in the
  temple, no plot (Nathan, 2026-11-19: no note for a number). **Near the bar** (Castellio's own marginal note on a number); **left out.** The NRSVue was not read for these chapters.
- **43:11** (the BSB with MT), **27:16** *Syrī* (Aram, the BSB's text), **18:17**, **32:9**, **6:14**, **7:5**: the BSB keeps the Hebrew and Castellio too; no.

**The BSB other (8).** **5:7** *neque finitimārum gentium consuētūdinēs imitāminī* (the Hebrew "nor have you done according to the ordinances of the nations", the BSB "nor have you even conformed"; 1738's
footnote *p)* reads it: *non obeditis Deo vestro, vt illæ suis*), **20:34**, **23:24**, **25:8** (*Mōabītae et Seirii*), **26:20**, **32:17** (*Diē mēnsis decimā quintā, annō duodecimō*: the Hebrew has no
month, the Septuagint "the first month"; the NRSVue adds it ("Gk: Heb lacks *in the first month*"); a date, no plot), **38:14**, **42:4** (the Hebrew's ten cubits and a cubit): the Hebrew in each; none a departure.

**Numerals (63).** The same number in words or an ordinal the tool does not count: the four of the faces and wings (1:5–18, 10:9–12, written *quaternī* or implied; 1:10's four faces
§E), 40:1's *annō … decimoquartō* and the 25th year, 20:1's *annō quīntō … mēnse septimō, diē decimō*, the 390 days and 40 (4:5–6, 4:9; §E), 13:18's two, 14:21, 21:14, 21:21 (the two
ways), 23:13, 37:9, the temple gates' and chambers' fives, twenties and fifties (40:7–42:20), the altar's (43:13–22: 43:13 *quaternōs digitōs*), the allotment's (45:3–6, 48:16–34: the 25,000, 10,000,
4,500 and the gates by threes). **48:16**, the only short verse (16 Latin words, 27 Hebrew): *cubitōrum quaternā mīlia quīngentēnōs* for the Hebrew's four lists of 4,500 cubits, one sum for all four sides.
No note.

## E. The brief's named candidates

**Decision:** as recommended (Nathan, 2026-12-08, "Apply your recommendations"): the notes proposed here are accepted; the items left out stay out.

- **1:1** *Annō trīcēsimō* (the thirtieth year of what, the Hebrew does not say; 1:2 gives the exile's fifth year): the Hebrew's words, the KJV's and the BSB's; the Septuagint the same. **No note.**
- **1:10 and 10:14** (the faces). 1:10 *dextrā parte hūmānam leōnīnamque faciem: sinistrā bovīnam et aquilīnam* (man and lion on the right, ox and eagle on the left of the whole
  chariot); the Hebrew's face of a man in front, a lion to the right, an ox to the left, an eagle behind (the KJV, the BSB). **Castellio's reading, and his annotation says why**
  (1554 canvas 850 hOCR, with a diagram on 849; 1573 canvas 563): *His uerbis intelligenda est dextera aut sinistra pars, non vniuscuiusque animalis, sed vniuersorum, vt vides in figura.*
  10:14's *ūnam cherūbī, alteram hominis, tertiam leōnis, quārtam aquilæ* is the Hebrew's (the Septuagint lacks the verse), the ox of 1:10 replaced by a cherub's face: **the Hebrew itself
  differs**, and 10:20 *quōs esse cherūbōs cognōvī* says the creatures are cherubim. **The NRSVue** (chapter 10, read) has no textual note on 10:14, only the cross-reference to 1:6, 10 (and
  Rev 4.7); the BSB none. A kind-B departure in 1:10 and a contradiction the Hebrew has; both in a vision without plot. **Near the bar; left out**, for Nathan.
- **4:5–6, 4:9** *trecentōrum nōnāgintā … quadrāgintā diēs*: the Hebrew's 390 and 40 (the KJV, the BSB, the Vulgate), not the Septuagint's 190 (4:5, 4:9) and 150 (4:4); no modern follows the
  Septuagint (the BSB has no note). **No note.**
- **8:14** *plōrantēs Thammuzum*: the Hebrew's Tammuz. 1738's footnote *b)* (leaf 952) *Nonnulli arbitrantur Adonidem.* is his gloss. A name the Hebrew gives, no departure. **No note.**
- **11:19** *ūnum cor … cor … carneum*: the Hebrew's "one heart" (the KJV; the BSB "singleness of heart"). **No note.**
- **20:25** *dēcrēta trādidī nōn bona*: the Hebrew's "statutes that were not good" (the KJV, the BSB), without the reading that softens it; the Vulgate the same. **No note.**
- **21:21** *larēs interrogat*: the Hebrew תְּרָפִים (the KJV "images", the BSB "the idols"); his word for household gods, as he uses *stercorei dīvī* for idols. A word for a thing (§2); **no note.**
  1554's annotation on 21:10 (*Scilicet lætemur*) and 21:25–27 (*donec veniat is, cujus erit judicium*, who is Christ) explain the Latin; the verses are the Hebrew's.
- **28:2, 28:12–19.** 28:2 *prīncipī Tyriō* and 28:12 *Tyrium rēgem* are the Hebrew's two titles; 28:13 *in Ēdēnis dīvīnō pōmāriō*, 28:14 *cherūbus*, the stones, the Hebrew's. The one place the Latin
  goes beyond it is **28:14's *ut sīs deus*** (§C.2).
- **29:17** *vīcēsimō septimō … prīma diē mēnsis prīmī*: the Hebrew's date. **No note.**
- **37:1–14**: the Hebrew's (the NRSVue's note "wind or spirit" at 37:5, 6, 9 for רוּחַ: Castellio's *spīritus* for each, as the Vulgate); 37:1 *Jōvānō adflātū* (his word for "in the spirit of the LORD"). **No note.**
- **38:2–3** *Gōg, terram Magōg, summum Moschōrum Ibērōrumque ductōrem*: the Hebrew's "Gog of the land of Magog, chief prince of Meshech and Tubal" (נְשִׂיא רֹאשׁ מֶשֶׁךְ וְתֻבָל),
  Meshech and Tubal in classical forms, as in 32:26 *Moschia, Iberia* and Isaiah's *Cilicæ*, *Memphis* (§2: names, places). **His annotation (1554 canvases 852–853, 1573 canvas 587)**
  is where he lists Josephus's equivalents (Gomer = the Galatians, Togarmah the Phrygians: hence 38:6 *Galatiam*), uses *Magog* in Hebrew because of the oracle's fame, and ends: ***Sed
  quale sit hoc de Gog & Magog oraculum, ego nescio. Hæc quidem nondum euenisse suspicor.*** An admission, like Isaiah 27:7 and 58:9 and Ecclesiastes 12:6: **no note** by their precedent
  (`../isa1-66-phase2/notes.md` §E); for Nathan's later pass.
- **40–48's measures.** 40:5 *decempeda sex cubitōrum*, the cubit and four fingers (43:13), 45:11–14 *ephi*, *batus*, *corus*, 45:12 *minam*: measures, not noted (§2). 1554's *EX CAP. XL.* annotation
  (canvas 853; 1573 canvas 589) says the text is obscure, that he gives plans (*ichnographia*) for it and that he avoids *canna mensoria* because *decempeda* is the proper word (Carcassonne's *canna* named).
- **47:1–12**: the Hebrew's river, *lacum* (the east sea, 1738's footnote *x*, leaf 997: *scilicet Asphaltitem*), *Engaddi*, *lamas*: places and his words, no departure; **no note**.
- **The verses the Septuagint lacks** (1:14, 10:14, 11:11–12, 27:31, 32:19, 33:26, 40:30): Castellio keeps the Hebrew in each, the moderns too. No note.

## F. Castellio's 1554 annotations on Ezekiel (= 1573's *ANNOTATIONES*)

**Decision:** as recommended (Nathan, 2026-12-08, "Apply your recommendations"): the notes proposed here are accepted; the items left out stay out.

**Found**: 1554 prints ***IN EZECHIELEM*** from the foot of canvas 848 (after *IN LAMENTA[TIONES]*, itself after Jeremiah's) to canvas 853 (OCR page numbers 393–402; canvas 849 is a plan of the vision's
chariot). The lemmas, in the order of the chapters (the OCR's columns run together on 850–852, so the order is the chapters', not the OCR's): **1:5** *Forma quatuor animalium* and **1:10**
*Erant eorum facies* (the genders and numbers, the chariot; *Hasmal*, 1:4's *ēlectrī*, which he says he took from the ancients *cum nihil de eo certius haberemus* and then reads with the alphabet
reversed as a name of Christ, an *ænigma* like Jeremiah's), **3:3** *Istisque visceribus*, **14:22** *Tamen supersunt in ea qui elapsi educantur*, **15:2** *Quid fiet ligno vitis*, **16:53** *Et in iis
etiam tuos*, **17:6** *Euasit in luxuriantem vitem*, **19:3** *Vbi in leonem adoleuit*, **19:7** *Et eorum arces populatus est* (he reads יירש for וידע), **19:10** *Tua mater tamquam vitis*, **20:5** *Promisissem
stirpi Iacobeæ domus*, **20:29** *Quod nam esset sacellum* (Bamah), **21:10** *Scilicet lætemur*, **21:25–27** *Tu vero ô rei capitalis*, **24:7** *Nam eius sanguis est in ea*, **26:18** *Nunc pauent
naues*, **26:21** *Te ita in nihilum redigam*, **29:7** *Eorum tota latera perforaueris* (his emendation, §D), **31:3** *Vt habeat inter nubila cacumen*, **31:11** *Ego eum deo gentium* (§C.1), **32:18**
*Deprime cum descendentibus in tartara*, **33:32** *Faciunt ore suo cantica*, **37:5** *Ego in vos immittam spiritum*, **38:2** *Compone faciem tuam ad Gog* (§E), **40:3**
*Vir ille habens in manu decempedam*, **40:5** *Circundabat autem murus templum* (the plan) and *Mensus est ædificij crassitudinem*, **40:6** *Ad portam obuersam ad orientem*. 1573 prints the same annotations under the chapters (seen in the hOCR on canvases 563 *Hasmal*, 564 3:3, 570 15:2/17:6, 571 16:53, 573 19:3 and 19:10, 574 20:5, 575 21:27/29:7, 578 24:7, 579 26:21, 582 31:3 and 31:11, 586 37:5, 587 38:2, 589 40:5; the wording matches 1554's where compared, no word-by-word collation).

**1738's asterisks reach only some of them.** The readers report asterisks with no note at 1:5, 1:9/10, 3:3, 15:2, 16:54, 17:6, 21:10, 21:25, 24:7, 26:18, 26:21, 29:7, 31:3, 31:10 (= 31:11),
37:4–5, 38:2, and at 40:5 (three), 40:6 and some forty places in 40–42 (r8's list), **none at 14:22, 19:3, 19:7, 19:10, 20:5, 20:29, 32:18, 33:32** (r2, r3, r4, r6 report none in those leaves;
not checked on the page). The asterisks at 40–42 (the plan's letters) stand beside the diagrams 1554 and 1573 print. As in Isaiah and Jeremiah, 1738 marks places Castellio annotated and prints no annotation.

**None is a note of its own** beyond §C.1: they explain constructions (the changes of gender and number, 1:5, 19:10, 31:11; *promittere*, 20:5; *sacellum*, 20:29), emendations that go with the moderns
(29:7) or are offered with no weight (19:7), Christian readings (21:27 *Christus*, the *Hasmal* ænigma), or the temple's plan. **21:27** *Ad nihilum, ad nihilum, ad nihilum* … *donec veniat is, cujus erit
judicium* is the Hebrew's ("until he comes whose right it is", the KJV, the BSB). **19:7** *Et eorum arces populātus est*: the Hebrew וַיֵּדַע "he knew [their widows]" (the KJV "he knew their desolate
palaces", the Vulgate *didicit viduas facere*) read as יירש by his reading: a kind-B reading, an image, no plot; no note.

## G. 1738's 152 footnotes

**Decision:** as recommended (Nathan, 2026-12-08, "Apply your recommendations"): the notes proposed here are accepted; the items left out stay out.

The `%` rows with a letter in `data/witnesses/read-1738/Ezek1-48.tsv` (leaves 945–999; the catchwords and signatures beside them left aside), placed by the readers' lists (§H). **Castellio's?** 1573's
margins were looked for by a script over the hOCR of canvases 558–600 (the first three words of the note, normalized for ſ, u/v, æ, in the text of the whole book): **29 found** (950 *t*, 951 *y*, 953 *d*,
*f*, 958 *m*, 959 *n*, *o*, *q*, 965 *i*, 969 *b*, *e*, 970 *h*, 971 *a*, 972 *g*, *h*, 973 *i*, 974 *m*, 975 *p*, 977 *x*, *a*, 978 *f*, 981 *r*, 985 *e*, 986 *h*, 988 *i*, 989 *k*, 991 *n*, 994 *r*,
997 *y*), and the margin of 40:49 (*Lat.* beside *decem gradibus*, §D, seen in the hOCR of canvas 589). The other 120 not found in the OCR (a gap in the OCR, not evidence that 1573 lacks them: its margins are
poorly read). None cites the first edition (no *1. ed.*, searched). So, as in Isaiah and Jeremiah, they are Castellio's lettered margins, 1738 printing them as footnotes. Kinds: **G** gloss (*scilicet …*, *hoc est …*),
**I** interpretation, **X** cross-reference, **H** the Hebrew. **None meets the bar as a note of its own**; two are used in the notes proposed: 27:15 *k)* (§C.4) and 39:2 *i)* (§C.3).
Of interest, not noted: **8:14 *b)*** *Nonnulli arbitrantur Adonidem.* (I); **16:61 *v)*** *Hierosolyma mater est christianorum ex fœdere gratiæ.* (a Christian reading, I); **14:9 *g)*** *falso spiritu adflaui. Vide
3 Regum 22. Malo consultori malum vatem dat Deus* (X); **24:3 *f)*** (X to 11:3 *e/f*); **24:23 *l)*** *vide cap. 31, in adnotationibus*, **24:26 *m)*** *Id factum est cap. 31* (read by me as a cross-reference to the escape of 33:21–22, the news of Jerusalem's fall; **1738's "cap. 31" does not match the KJV's 33** and the reason is not checked: a slip or another chapter numbering); **21:23 *q)*** *Sedecias de periurio sese iactat* (G); **17:22 *y)*** *Vide cap. 24
paullo ante finem.* (X); **30:3 *x)*** (leaf 976) *Adludit ad illud, quod est in initio cap. Dies nubilus: nam in Hebræo est, Dies nubis, hoc est calamitosus.* (H, X to 1738's own opening of the book of oracles, not placed); **40:49 *m)*** *Lat. octo.* (§D); **43:11 *o)*** *Res
divinæ redeuntibus ad frugem patefiunt.* (G). The rest are glosses of a word (*scilicet Hierosolymæ*, *scilicet per ignem* 16:21, 20:26, *Edenis* 31:9 …).

## H. The verse readers' lists ("For the notes reader")

**Decision:** as recommended (Nathan, 2026-12-08, "Apply your recommendations"): the notes proposed here are accepted; the items left out stay out.

**Sources:** the "For the notes reader" list of each of `r1.md`–`r9.md`; the preview and the sources of §A–C at each verse named. **Result: no note beyond §A–C.** The lists' footnotes are §G's (r6 did not
list those of 30–34; they are the read lines' `%` rows of leaves 977–981 (*Edenis.*, *arbores.*, *impuros et inhonesta morte defunctos.*, *si nos pro nostris meritis Deus punit, actum est de nobis.*, *l) legi, in qua obeunda posita est vita.*, *q) Hebræa vox ouium et caprarum communis est.* …), glosses, not placed on verses here; none meets the bar).

**Candidates read, each left out.**
1. **1:13** *facium rītū* (a coined genitive of *fax*, torches), **13:10** *trullissant* (*trulla*), **13:18** *puluinulos … cervīcālia*, **16:7** *mundō comenda*, **16:10** *mēlinīs* (the KJV's *badgers' skin*), **16:11**
   *comsī*, **16:26** *magna membra habentibus*, **24:4** *ossas*, **29:3** *cete ingens*, **32:2** *cetus*, **32:5** *tabō*, **31:14** *humoribibae*, **33:5** *clanxerit*, **40:3** *forma quasi aerea*: **words of his, mostly
   rare ones**; the sense is the Hebrew's (the KJV's glosses in r1–r9). Isaiah and Jeremiah left such out (Jer 20:3 *Omniterrium*, the nearest, and 39:2 above is proposed only because his footnote says
   what the word means and the verse is not otherwise parsed). **Left out.**
2. **8:3** *obtrectātōrium simulācrum* (the Hebrew "image of jealousy", 1738's note *a)* *alieni dei, quod Iouam irritaret, zelotypumque redderet*): a rendering of a rare word, no plot. **8:11** *Jezoniās, Saphanis fīlius*
   and **11:1** *Jezoniam Azuris* (two men of the same name; the Latin gives each his father): no confusion. **14:14** *Nōa, Daniēl, et Jōbus*, **28:3** *Daniēle sapientior* (Daniel, the Hebrew's): nothing a reader is misled by.
   **Left out.**
3. **16:3, 16:45** *Amorræus … Hettæa* (the Amorite, the Hittite) and *similis mātrī fīlia* (the proverb), **16:49** *Sodomæ … culpa*, **16:57** (§D). **Left out.**
4. **20:26** *fētūs omnēs, quī vulvam aperuissent, trājicerent* (the firstborn passed through the fire; 1738's note *g)* *sc. per ignem*): the Hebrew's, with the gloss of *trājicerent*; **20:29** *sacellum* (Bamah; his gloss in 1554: *Est
   autem Bamah: quasi tu dicas, excelsum*). Nothing departs. **Left out.**
5. **21:7** *ad fāmam*, **21:9** *Gladius, gla. gladius*, **21:13**, **21:16** *Alterutrum facito*, **23:4** *Tabernaculana, Tabernaculimea* (Oholah, Oholibah: **names translated**, as Jeremiah's *Omniterrium*;
   the sense given at once by 23:4's own gloss), **23:20** *cinaedōs, quī asininōs coles* (a crude rendering of the Hebrew's), **23:42** *Sabaeīs, ex saltibus* (Sabeans from the wilderness). **Left out.**
6. **24:17** *funereum luctum* (the Hebrew's "bread of men"), **26:2** *effracta est, quae erat populōrum portae*, **27:5** *assamenta … malum*, **27:9** *Gabalenses*, **27:14** *Thogormae* (1738's *i)* *Phryges*), **27:23** *Haranenses,
   Cannenses, Edenenses*, **27:26** *eurō*: places and trade, words of his; **left out.** **30:5** *Cobii*/*Libyes, Lydii*, **30:14** *Pharum*, *Xoim*, *Diospolim*, **30:15** *Saim*, **30:17** (§D), **30:18** *Thaphnis*, **29:10**, **30:6**
   *a turri Syene*, **29:14** *Phariam*: Egyptian places in classical forms (Jeremiah §H.2.5). The NRSVue's "Cub" at 30:5 (read) agrees with the Hebrew, as does Castellio's *Cobii*. **Left out.**
7. **38:5** *Persās, Aethiopes, Lybies*, **38:13** *Sabaei, Dedanenses, Ciliciae mercatōrēs* (Tarshish), **39:11** *Gogicae turbae vallis*, **39:16** *Hamona*, **39:18** *basanice saginātī*: names and places; **left out**.
   **32:24–30** *Elamis*, *Moschia, Iberia*, *Idumaea*, *Sidonii*: names, the Hebrew's. **Left out.**
8. **40:3, 40:5** and the measures; **41:1** *operīmentī* (the KJV's *tabernacle*), **41:6** *triciēs*, **41:22** *Āra lignea … Jovae adposita mensa*, **41:26** *coassātiō*; **42:16–19** *decempedālibus cubitīs*; **43:15** *Leōdeus*
   (the altar hearth; *Ariel*/*Harel* not checked), **43:17** *Area*, **44:3** *prīnceps*, **44:10** *stercoreōs dīvōs*, **44:15, 48:11** *Sadōciānī*, *Sadōcō prognātī* (the sons of Zadok): the temple's words; nothing a reader
   is misled about (the BSB's notes on these chapters concern the measures, §D).
   **Left out.**
9. **45:2** *pomoerium*, **45:11–14, 12, 15, 46:4–7** measures, **46:22** *atriola fūmōsa* (the Hebrew word obscure; *fumosa*, "smoky", is r9's reading of a letter whose crossbar shows both sides, f or ſ: for the
   proofreader), **47:10** *Engaddi … Enaglaim*, **47:15–17** the north border's names (Hamath, Berothah, Sibraim, Hazar-hatticon: the BSB follows the Septuagint at 47:16 (*LXX; MT …*), §D), **47:19** *Thamare … aquam jurgii*,
   **48:1** *Hazerenane*, **48:15** *profānus* (the common land): names, places, measures. **Left out.**
10. **48:35** *Jōvæ statio*: the Hebrew's name יְהוָה שָׁמָּה, "the LORD is there" (the KJV, the BSB), translated as a name (as Jeremiah 33:16's *Jōva jūstitia nostra* and 23:6, no note there). The book's last words and a
    name whose meaning the Latin carries only by the word *statio*; **near the bar** (a name translated) **and left out**, by the Jeremiah precedent; Nathan may want it.

**Items near the bar, left out, for Nathan's later pass:** **1:10 / 10:14** (the faces; Castellio's reading and the Hebrew's own difference), **16:57** (Syria for Edom), **32:27** (*praeputiātōrum* where the moderns read "of old"),
**37:23** (*ubicumque locōrum* for the apostasies, the NRSVue's conjecture), **40:49** (*decem gradibus*, *Lat. octo*, *latitūdine decem*), **48:35** *Jōvæ statio*, **8:14** *Thammuzum* (1738's gloss *Adonidem*).

## I. For `docs/editions.md` (written there, 2026-12-08)

A section *Ezekiel in 1554 and 1573 (phase 2 notes search, 2026-12-08)* after the Jeremiah paragraph: the annotations *IN EZECHIELEM* (1554 canvases 848–853; 1573 under the chapters, canvases 558–600), 1738's asterisks
reaching some of them, the *G.* … *H.* marks in 1573 as in 1738, 1573's margin *Lat.* at 40:49, *ut sīs deus* at 28:14 in 1573, 31:11's annotation (Cyrus), 38:2's admission, 38:6's mark found to be Judith's.

## For the edition summary (questions for Nathan)

- **The four marks** (20:15, 40:43, 40:44, 43:7): notes as in Psalms, Proverbs and Esther (recommended), or the marks kept as in the printed text? 20:15's is a single pronoun (the note could be left out).
- **27:15** *Rhodiī* (his own *Secutus sum Græcum*) and **28:14** *ut sīs deus*, **31:11** *deō gentium*, **39:2** *sextabō*: the four notes on his readings; **27:15** a name in a list, the weakest.
- **22:25** (kind A, the princes): one more.
- Near the bar and left out (§H): **1:10/10:14**, **16:57**, **32:27**, **37:23**, **40:49**, **48:35**, **8:14**; and his admission at **38:2** (*ego nescio*), no note by Isaiah 27:7's precedent.
- For the proofreader (not notes): the preview's *facro* (28:14), *fortiemini* (45:1, for *sortiemini*) are long ſ read as f; **38:6 has no mark** (the candidates file's hit is Judith 2).

## Check

`python -m pipeline review check data/review/ezek1-48-phase2/notes.md --to text/draft/EZK.preview.usfm`: **9 items, 9 Apply lines, 9 ok** (run 2026-12-08 against the preview as it stood; to be run once more if the proofreaders rebuild it). Macrons of the proposed Latin checked with
`python -m pipeline latin macron-check` (flagged only *Hebraicē*, the settled notes' form, and the names, the Hebrew and *Castelliō*, *Græcō*, *nostræ*, *pœnīs*, *sextabō* as unknown; *aliōquin*, *pōnerētur* set as the lexicon's).


## J. Added by Claude after the proofreaders (2026-12-08): 41:3

**Decision:** applied (Nathan, 2026-12-08, "Apply your recommendations"), as the four marks of §A. 1573 prints *ostii latitudinem G.vtriusque humeri H.septenis* (canvas 592); 1738 prints the
words without the signs (leaf 990 lines 35–36, p4). The Hebrew has *the width of the entrance seven cubits* (וְרֹחַב הַפֶּתַח שֶׁבַע אַמּוֹת); the Septuagint has *the shoulders of the doorway seven cubits
on this side and seven on that* (τὰς ἐπωμίδας τοῦ θυρώματος πηχῶν ἑπτὰ ἔνθεν, καὶ πηχῶν ἑπτὰ ἔνθεν), which is Castellio's *utrīusque umerī septēnīs* (the BSB, too, has "the walls on each side"). Applied directly to
`text/EZK.usfm` at settling: *… lātitūdinem utrīusque umerī septēnīs* + the note *Hebraicē … ‘lātitūdō ōstiī septem cubitōrum’; ‘utrīusque umerī’ Castelliō ex Græcō (ἔνθεν καὶ ἔνθεν) addit.*
