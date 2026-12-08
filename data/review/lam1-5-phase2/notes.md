# Lamentations 1–5: light notes (Old Testament search)

**Progress:** complete (one run, 2026-12-07): §A the notes proposed (1:0 and the repeated 5:21, both recommended); §B the
optional notes against the recommendation; §C the candidates read, no note; §D 1738's 14 footnotes; §E Castellio's
annotations (1554, 1573) and 1738's three asterisks; §F questions for Nathan; the check at the end; `docs/editions.md`
written. **Two notes proposed, both recommended**; three more Apply lines given only if Nathan wants them.

Built in phase 2 of decision 85 (PLAN.md §4), by the process in `../ot-notes-process.md` (decisions 1A–4A) and decision
88's bar, on the model of `../jer1-52-phase2/notes.md` and `../isa1-66-phase2/notes.md`, under `notes-brief.md`. Latin
quoted from `text/draft/LAM.preview.usfm` as it stood on 2026-12-07 (**before** the verse reader r1's layout was merged:
the preview still has `\p`-less first lines as `\q1` but the preamble as `\v 0 G. L. POSTQUAM … H.`; recheck the Apply
lines once the preview is rebuilt).

**Sources read:**
- `../lam-notes-candidates.md` (`python -m pipeline notes Lam`): 155 verses; one BSB note naming a version (1:14); no
  numerals, no short verses, no *G. … H.* marks (the one such pair, the preamble's, is verse 0 and not counted).
- WLC, KJV, BSB (with its footnotes in `sources/parallel/bsb/files/26-LAMengbsb.usfm`), the Clementine Vulgate and
  Brenton's Septuagint (`parallel.aligned`) at 1:0, 1:14, 3:21–24, 3:29–30, 3:33, 3:38, 4:7, 4:21 and 5:21–22.
- **The NRSVue** (Bible Gateway, read 2026-12-07 through the fetch tool, not stored), for 1:14, 3:21–24, 4:7 and 4:21:
  1:14 "My transgressions were bound into a yoke; by his hand they were fastened together" (note: "Meaning of Heb
  uncertain"); **3:22 "The steadfast love of the Lord never ceases, his mercies never come to an end" (note: "Syr Tg:
  Heb *Lord, we are not cut off*")**; 4:7 "Her princes were purer than snow … their form cut like sapphire" (note: "Or
  *lapis lazuli*"); 4:21 "daughter Edom, you that live in the land of Uz" (no note).
- `../lam1-5-transcription.md`, `r1.md`, the printed text `text/orig/LAM.usfm`, the readers' notes
  `../lam1-5-readers/reader-01.md` and `reader-02.md` (where each footnote's call stands), 1738's 14 footnotes
  (`data/witnesses/read-1738/Lam1-5.tsv`, the `%` rows).
- **1573** (MDZ bsb10141277): Lamentations is on canvases 553 (after Jeremiah 52) to 556, the hOCR of 553–560 fetched
  and read with `pipeline.mdz` (copied into `sources/mdz-1573/`, git-ignored). **1554** (MDZ bsb10196330): the
  annotations *IN LAMENTA[TIONES]* on canvas 848 (hOCR read; the text of the book itself in 1554 not read; no 1554
  page image seen, no 1573 page image seen).
- The settled books for the forms: `text/JOB.usfm` 1:1 (*Hūsā*), `text/NUM.usfm` 6 (*Nāzaræī*), `text/MAT.usfm` 2:23,
  `text/PSA.usfm` (the notes that replace *G. … H.*).

## A. Notes proposed

**Decision:**

1. **1:0** (the preamble): *POSTQUAM āctīs in captīvitātem Isrāēlītīs, Hierosolyma dēserta est, sēdit Jēremīās vātēs
   plōrāns … hīs verbīs:* In 1738 it stands before *Ergōne* with no verse numeral, headed *G. L.* and ended *H.*
   (leaf 932, rows 900 and 71), Castellio's marks for words his Latin has from the Greek and Latin and the Hebrew lacks.
   **Not in the Hebrew** (the WLC begins at *אֵיכָה*); it is the Septuagint's and the Vulgate's opening: the Vulgate
   (`sources/parallel/vulgate/Lam.tsv`, at 1:1, *Prologus*) *Et factum est, postquam in captivitatem redactus est
   Israël, et Jerusalem deserta est, sedit Jeremias propheta flens …*; Brenton's text as the tool gives it has none
   (`../../versification/lxx.map.tsv`, the Lam row), the Septuagint's own preface read elsewhere not seen here. **1573**
   prints it as 1738 does, unnumbered, headed by the argument *Hierosolymam lamentans vates. Vrbis, & incolarum
   erumna. Peccata …* and closed *his uerbis :* (canvas 553, hOCR; the *G. L.* and *H.* marks of the verse are as 1738
   has them, the hOCR of 553 reads the heading's start only). **Why it passes**: the same rule as the Psalms' 39 notes
   (`../ps1-151-edition.md`, Nathan 2026-12-03, option A): his marks go and a note says what they said; a reader of
   the edited text with the KJV or the BSB, which have no preamble, finds a verse that is not in them, and no word of
   its source. Verse 0 itself stays. **Recommendation (Claude): accept**, in the Psalms' wording (*Titulum Castelliō ex
   Græcō addit; Hebraicē nūllus est.*, `text/PSA.usfm` 1:0).
   **Apply:** `Lam.1.0` la: `G. L. POSTQUAM` → `POSTQUAM`
   **Apply:** `Lam.1.0` la: `hīs verbīs: H.` → `hīs verbīs:\f + \fr 1:0 \ft Hoc prooemium Castelliō ex Græcō et Vulgātā addit; Hebraicē nūllum est.\f*`

2. **5:22**, the tail: *Reconciliā nōs tibi, Jōva, et reconciliābimur: īnstaurā tempora nostra, quālia fuēre quondam.*
   (the second time). 1738's 22 repeats its 20 (the KJV's 21), after the Hebrew's last verse (*כִּי אִם־מָאֹס … עַד־מְאֹד*,
   the KJV "But thou hast utterly rejected us"). **1573 prints the same**: its 20 *Reconcilia nos tibi Ioua …*, 21
   *Etenim repudiasti nos …*, 22 *Reconcilia nos tibi Ioua, & reconciliabimur: instaura tempora nostra, qualia fuêre
   quondam.* (canvas 556, hOCR; 1554 not read at this verse), so the repeat is Castellio's (1573 is the earlier
   printing 1738 follows). It is the Hebrew reading tradition's repetition of 5:21 after the last verse, so that the
   book does not end on *vehementius* (from the transcription, `../lam1-5-transcription.md` § 4; **not checked against a
   Hebrew source here**). Neither the WLC nor the KJV, the BSB, the NRSVue has it. The draft joins it to 5:22 as its
   tail (`data/versification/Lam1-5.draft.edits.tsv`), so the edited text ends on the refrain with no sign that a verse
   is said twice, the Latin saying a thing the Hebrew text does not.
   **Why it passes**: decision 88's "who is who" in a wider sense (the reader cannot tell Castellio's addition from the
   Hebrew), and the settled books' practice with additions of his own (Esther's Greek additions, the Psalms' titles):
   a note says what is added and why it stands. **Against it**: no plot or doctrine, and the repeat is a verbatim
   duplicate. **The three places for it (the transcription's question)**: (a) **keep it as the tail of 5:22 with the
   note** (recommended: the edition ends as the page does, in the settled form of Castellio's own numbering, with
   one signal); (b) drop it into a note only (loses his closing line, and nothing in the Hebrew's order is gained); (c)
   a separate unnumbered line after 5:22 (a `\b` before it, as r1 mentions): the same as (a) in effect and the tool has
   no marker for a verse's tail. **Recommendation (Claude): (a), accept.**
   **Apply:** `Lam.5.22` la: `īnstaurā tempora nostra, quālia fuēre quondam.` → `īnstaurā tempora nostra, quālia fuēre quondam.\f + \fr 5:22 \ft Versus 21 hīc iterātur; Hebraicē nōn scrīptus est, sed in Hebræōrum lēctiōne repetitur, nē liber ā verbō trīstī fīniat.\f*`

## B. Optional notes (not recommended; Apply lines only if Nathan wants them)

**Decision:**

3. **3:22–23** *Jōvæ clēmentiam vidēlicet nōn esse cōnsūmtam: nōn dēfēcisse misericordiam, quæ cotīdiē recēns est*
   (3:21 *hoc in mentem revocō, ideōque spērō:*, the verse a famous one). The Hebrew חַסְדֵי יְהוָה כִּי לֹא־תָמְנוּ, "the
   LORD's steadfast love, that **we** are not consumed" (the KJV "It is of the LORD's mercies that we are not consumed",
   the BSB the same, the Vulgate *quia non sumus consumpti*). Castellio has the love itself not consumed, *tammū* (Syriac,
   Targum). **The NRSVue goes the same way** ("never ceases", note "Syr Tg: Heb *Lord, we are not cut off*", read); the
   **BSB does not** (its notes there are on *chesed* only). So decision 2A's test (both moderns against the Hebrew)
   fails: one modern Bible with him, one with the Hebrew. The two construals differ in one pronoun and the next verses
   (*quæ cotīdiē recēns est*, *multa fidē præditus es*) read the same either way; no plot, no doctrine at stake.
   Brenton has no verse for KJV 3:22–24 (its 3:21 holds them on four lines), no evidence for the choice. **Why it
   might**: the verse is among the best known in the book. **Recommendation (Claude): no note**, the sense kept.
   **Apply (only if accepted against the recommendation):** `Lam.3.22` la: `Jōvæ clēmentiam vidēlicet nōn esse cōnsūmtam:` → `Jōvæ clēmentiam vidēlicet nōn esse cōnsūmtam\f + \fr 3:22 \ft Hebraicē ‘Jōvæ clēmentiae, quia nōn cōnsūmptī sumus’; Castelliō cum Syrō et Targūm ‘clēmentiam nōn cōnsūmptam’ legit.\f*:`

4. **3:19** *Mementō meæ miseriæ et acerbitātis, absinthiī et fellis.* The Hebrew וּמְרוּדִי, "and my wandering / homelessness"
   (the KJV "and my misery", the BSB "and wandering", the NRSVue "and my homelessness"); **Castellio emends it** to
   מְרוֹרִי, "my bitternesses", and says so: 1554 canvas 848 and 1573 canvas 556 (hOCR) *Miseriæ & acerbitatis. ( [the
   Hebrew word] legendum videtur, daleth penultima, qui facilis est lapsus, indiscreta penè literarum similitudo. Est
   enim gemina sententia, eleganter composita. Alioqui quale esset, Memento meæ miseriæ & rebellionis? cùm sit potius
   Deo obliuiscenda rebellio, vt misereatur.* (the OCRs misread the Hebrew word: 1554 *מוורי*, 1573 *מרודי*; the line
   not seen on the page; his *rebellionis* is the Vulgate's *prævaricationis*, not the Hebrew's). 1738 marks the place
   with an asterisk (reader 02, leaf 935 row 276, between *meæ* and *miseriæ*) and prints no annotation. A kind-C
   departure (his emendation against the Hebrew and all the moderns), a word in a lament; no plot, no theology.
   **Near the bar** because it is the one place in the book where his text rests on a conjecture and says so; the
   comparable Jeremiah 52:15 and Isaiah 27:7 (*Hos duos versus non intelligo*) were left out or recorded without a
   note. **Recommendation (Claude): no note.**
   **Apply (only if accepted against the recommendation):** `Lam.3.19` la: `Mementō meæ miseriæ et acerbitātis,` → `Mementō meæ miseriæ et acerbitātis\f + \fr 3:19 \ft Hebraicē ‘et errōris meī’; Castelliō in annotātiōne legendum putat ‘acerbitātis’ (daleth per lapsum prō rēsh), quia cum ‘absinthiī et fellis’ cohæret.\f*,`

5. **1:1**, the acrostic: 1738 and 1573 print the Hebrew letters before each verse in chapters 1–4 (chapter 3 three times
   each; chapter 5, 22 verses, has none), the BSB notes the acrostic at 1:1, 2:1, 3:1 and 4:1. The edited text has no
   letters (the brief's ground for leaving the ע/פ order alone). Whether the letters appear (`\qa`, or in the
   printed-text view only: the transcription's flagged question, `../lam1-5-transcription.md` § 2) is Nathan's call;
   **if they do not, one note at 1:1 is the only sign that the book is an acrostic.** Not a departure from anything, so
   outside decision 88's bar; the question is the layout's. **Recommendation (Claude)**: no note if `\qa` letters are
   used or the printed view suffices; else this one.
   **Apply (only if accepted):** `Lam.1.1` la: `Ergōne sōla manet urbs tam populōsa?` → `Ergōne sōla manet urbs tam populōsa?\f + \fr 1:1 \ft Liber acrostichus est: in Hebraicō versūs ex ōrdine litterārum incipiunt, in capite tertiō ternī.\f*`

## C. The candidates read: no note

- **1:14** *Connexum est … jugum* (the BSB's one version note: "Most Hebrew manuscripts; other Hebrew manuscripts and
  LXX *He kept watch over my sins*"). The Hebrew נִשְׂקַד, "is bound" (the KJV, the NRSVue "bound", note "Meaning of Heb
  uncertain"; the BSB "bound into a yoke"); the Vulgate *vigilavit* and the Septuagint *ἐγρηγορήθη* the other reading.
  Castellio keeps the Hebrew with both moderns. The decision 2A's test fails the other way (nobody follows the
  versions). No note.
- **3:21–24** (Brenton has no verses for KJV 3:22–24 or 3:29): a versification fact (`../../versification/lxx.map.tsv`, Lam
  row), not a departure; the Latin has all the Hebrew's verses. 3:22 itself is §B.3. No note.
- **3:24** *“Mihi cum Jōva rēs est …”*: the Hebrew's חֶלְקִי יְהוָה, "the LORD is my portion"; Castellio's paraphrase
  (*mihi cum Jōva rēs est*) keeps the sense. No note.
- **3:29** *Ōs suum admoveat humō, sī quā sit spēs*: the Hebrew; no note.
- **3:30** *saturētur ignōminiā*: the Hebrew's יִשְׂבַּע בְּחֶרְפָּה (the KJV "filled full with reproach", the Vulgate
  *saturabitur opprobriis*). Literal. No note.
- **3:33** *Nōn enim libentī animō premit et adflīgit hominum genus*: the Hebrew's מִלִּבּוֹ, "from his heart", with the
  KJV, the BSB. Castellio's *libentī animō* is the same. No note.
- **3:38** *quīn ex ōre suprēmī malum bonumque prōdeat?*: the Hebrew's הָרָעוֹת וְהַטּוֹב in a rhetorical question, as
  the KJV and the BSB (Isaiah 45:7's theme); the Latin keeps the question. No note.
- **4:7** *Ejus Nāzaræī, quī fuerant nive pūriōrēs*: the Hebrew's נְזִירֶיהָ, which **both moderns translate**
  ("princes" the NRSVue, "dignitaries" the BSB), where the KJV has *Nazarites* and Castellio the word itself. *Nāzaræī*
  is the form of the settled Numbers 6 (*Nāzaræī vōtō*, 6:2; 6:13), so a reader of this Bible meets the same word
  there. Matthew 2:23 gives *Nāzaræum* for the man of Nazareth (`text/MAT.usfm`): the one word for two things, his own
  usage, with the BSB's note ("lapis lazuli" for the sapphire) the only footnote there. A kind-B departure in an image of
  the nobles' beauty; no plot or theology. **Near the bar** for the confusion with the Gospels' *Nāzaræus*, but the
  verse's own context (*nive pūriōrēs … in Sapphīrō*, the rest of the chapter on the city's nobles) leaves no reader
  thinking of Jesus. No note.
- **4:21** *Hus* (Uz): a name. The settled Job writes the land *Hūsā* (`text/JOB.usfm` 1:1), the Vulgate *Hus*; both
  moderns have *Uz*. A place (decision 88's bar, Nathan 2026-11-19: a name, no note) and consistent with Job. No note.
  (The macron on *Hus* is the proofreaders'.)
- **4:21–22** *puella Idūmæa*: the Hebrew's "daughter of Edom"; no note.
- **ע/פ order in chapters 2–4** (1738 prints ע before פ, the Masoretic text פ before ע in chapters 2–4, the order of
  chapter 1): seen on the page by Claude at 2:16–17 (`../lam1-5-transcription.md`). The Hebrew letters are not in the
  edited text, so no reader meets the order. No note; recorded in `docs/editions.md`.
- **Brenton's differences** (the Greek letter names, no preamble, 3:21's four lines in one verse): nothing in the edited
  text turns on them.

## D. 1738's 14 footnotes (m–z, a, b)

**Decision:**

Each placed by the readers' reports (`../lam1-5-readers/reader-01.md` and `reader-02.md`: the word its call stands
before), compared with the margins of **1573**'s hOCR (canvases 553–556: lettered margins, split over the column's lines,
where the OCR shows them). Kinds: **G** gloss, **I** interpretation, **X** cross-reference. **None meets the bar as a
note of its own**; the edition does not print them (decision 67).

| 1738 | verse | the note | kind | 1573 margin |
|---|---|---|---|---|
| m) | 1:8 on *retrōvertit* | *præ pudore auertit.* | G | call *a* at *a retrouertit* (c554) |
| n) | 1:9 on *Laciniās* | *per lutum agitur in exsilium, et ita vrgetur a prædonibus, vt respiciendi non sit potestas,* | I | margin *b per lutũ agitur in exi- … vrger à prae- spiciédi non sit potestas.* (c554) |
| o) | 2:3 on *eōrum dexteram … retrahēns* | *eis resistendi vim adimens,* | G | margin *a eis resistédi vim adimés.* (c554) |
| p) | 3:13 on *pharetræ* | *sagittas.* | G | margin *a sagittas.* (c555) |
| q) | 3:35 on *in suprēmī cōnspectū* | *in iudicio: nam Deus adest in iudicantibus.* | G | margin *b in iudicio* (c555, the OCR joins it to 3:35) |
| r) | 3:44 on *nē trānseant* | *ne nostras preces audias.* | G | not in the OCR |
| s) | 3:51 on *adficiunt* | *mærent.* | G | not in the OCR |
| t) | 4:1 on *obscūrātum* | *pretiosa indigne tractantur.* | G | not in the OCR |
| u) | 4:2 on *Nātī Sīōnis* | *superioris versus declaratio.* | G | margin *superio-* (c556) |
| x) | 4:6 on *Majōrque* | *grauiores culpæ dant pœnas quam Sodoma, quippe quum illa sine longo obsidionis languore perierit.* | I | margin *grauiores pa culpe dat pe doma, quip- … illa fi- he longoob … gnorepierit.* (c556), with *Gen.19.24.* |
| y) | 4:17 on *adhuc* | *frustra auxilium ab Aegyptiis intentissime exspectaremus.* | G | margin *xiliũ ab Ae- … tifsimè expe* (c556) |
| z) | 4:20 on *Narium nostrōrum* | *vita nostra. Vide Esai 3.* | G, X | margin *e vita no- stra. Vide E fai. 3.* (c556) |
| a) | 5:9 on *propter* | *hostes foris grassantes.* | G | margin *a hostes fo- ris grafsaces.* (c556) |
| b) | 5:13 on *juvenēs* | *lignatores sunt,* | G | margin *b lignatd .* (c556) |

So 1738's footnotes are Castellio's own lettered margins of 1573 (or older), nearly all the shape *scilicet …*. Points
the brief named:
- **z) *Vide Esai 3.*** is one note with its gloss (reader 02 read *Vide Esai 3.* as the second line of *z)*, not of *y)*;
  1573's margin puts it after *vita nostra.*, which supports that). The reference is to Isaiah 2:22 in 1738's numbering
  (3:1 there: the note there is *Vide Lament. 4. ad finem*, `../isa1-66-phase2/notes.md` §D.6), the "breath in his
  nostrils", and the two notes cite one another. 4:20's *Jōvæ ūnctus* is the Hebrew's "the LORD's anointed", the king;
  no departure. No note.
- ***x)*** on Sodom is the book's longest footnote: it explains *Majōrque est … culpa, quam Sodomæ peccātum* (Jeremiah's
  point that Zion's punishment is longer than Sodom's, hers sudden). The moderns read the same Hebrew; the gloss gives
  Castellio's reading of "hands" (*nec in ea relanguērunt manūs*, the KJV "no hands stayed on her"). No note.
- ***o)*** *eis resistendi vim adimens* glosses *retrahens* (the horn, 2:3: the BSB "Or all the strength"); the context
  (the right hand drawn back before the enemy) leaves the sense clear. No note.
- The catchwords (*lu-*, *CAPVT*, *per*, *pre-*, *cessite*, *Exem-*) are not footnotes.

## E. Castellio's annotations (1554, 1573) and 1738's three asterisks

**Decision:**

**Found**: 1554 prints ***IN LAMENTA[TIONES]*** on canvas 848, between *IN EZECHIELEM* (hOCR only; the OCR interleaves
the columns of this page with the end of Jeremiah's annotations, so the order of lemmas below is the chapters', not the
OCR's), with **three lemmas**, and 1573 prints the same three under chapter 5 (*ANNOTATIONES.* on canvas 556, the
second of the three under chapter 4, hOCR) with its verse numbers. They are 1738's **three asterisks** (reader 02, the
asterisks taken out of the rows: 935 row 251 at 3:5 after *mihi,*, 935 row 276 at 3:19 between *meæ* and *miseriæ*,
936 row 407 at 4:13 after the letter *מ*, before *ob eius vatum*). As in Isaiah and Jeremiah, 1738 marks each place
Castellio annotated and does not print the annotation.

1. **3:5** *Obstrūxit mihi, fellē mē, et fatigātiōne circumvallāns* (1738 and 1573 *Obstruxit mihi, felle me, & fatigatione
   circumuallans*; the Hebrew רֹאשׁ וּתְלָאָה, "gall and hardship"): *Fatigatio cum felle non bellè coniungitur. Vide num
   legendum sit* [a Hebrew word, the OCRs of 1554 and 1573 garbled] *vt fel cum absinthio coniungatur, duæ res amarissimæ:
   vt fit & paulò post hunc locum in Zain, & Deut. 29.* (1554 c848; 1573 c556 *Felle & fatigatione circumuallans. )
   Fatigatio cum felle non bellè coniungitur. Vide num legendum sit …*): his conjecture ולענה, "wormwood", for the
   Hebrew's "hardship"; **the text keeps the Hebrew** (*fatigatione*). A question left in the margin, no departure. No
   note.
2. **3:19**: §B.4 above.
3. **4:13** *Ob eius vātum peccāta et sacerdōtum vitia, quī in ejus mediō innocentum effūdēre sanguinem*: *Falsi vates &
   sacerdotes fuerunt tantæ calamitatis autores, qui Hierosolymis effuderunt innocentum sanguine: hoc est, falsa
   vaticinati sunt, quæ secutus populus, incidit in hæc mala. Ibant enim cæci ( neque enim Deo afflati ) per vicos
   vrbis, ita sanguine illo, quem dixi, contaminati, vt eorum vestes tangi non possent: quippe adeo sanguine imbutæ, vt in
   eis nihil præter sanguinem tangi posset: hoc est, erant magnæ cædis causa. Repellebant autem alios à se, tanquam sacri
   profanos ( vide Esa. 65.) passim iurgabantur vaticinantes.* (1554 c848 in its two columns' interleaved lines; 1573
   c556). His reading of the "blood" the prophets shed (the Hebrew דַּם צַדִּיקִים, "the blood of the righteous") as the
   false prophecies that led to the slaughter; the Latin text has the literal *innocentum sanguinem*, the blind in 4:14
   *sanguine contāminātī*. An interpretation that the Hebrew, the KJV, the BSB and the NRSVue (read in 4:7 only) take
   literally, and a doctrinal-sounding one (the prophets' guilt, the wine of the nations of 4:15). **Near the bar**,
   but the Latin text does not depart (it is *innocentum sanguinem*, as the Hebrew), and the explanation is Castellio's
   commentary on it, which the edition does not print (decision 67). **Recommendation (Claude): no note.**

Also in 1573, margins that are cross-references only: 1:2 *Ordine alphabeti incipiunt versus in Hebraeo …* (the margin's
words cut by the OCR; *Ierem. 13.17.*), 1:16 *Jerem. 14.17.*, 1:17 and 1:19 *Deut. 28.15, Lewis. 26.14*, 2:18 *Terem.
14.17*, 4:15 *Esa. 65. 4.* (the OCR of canvases 554–556; not seen on the page). The acrostic margin at 1:2 is Castellio's
own statement that the verses go by the alphabet (§B.5).

## F. For the edition summary (questions for Nathan)

- **5:22's repeat**: kept as the tail with a note (§A.2, recommended), or dropped into the note?
- **The acrostic letters**: shown in the edited text (`\qa`) or not; if not, one note at 1:1 (§B.5).
- Near the bar and left out, for his later pass: **3:19** *acerbitātis* (Castellio's emendation, §B.4), **3:22** the
  clemency not consumed (§B.3), **4:7** *Nāzaræī* (both moderns say *princes*), **4:13**'s annotation (§E.3).
- **The ע/פ order** in chapters 2–4 is recorded in `docs/editions.md` only.

## Check

`python -m pipeline review check data/review/lam1-5-phase2/notes.md --to text/draft/LAM.preview.usfm` (2026-12-07,
against the preview as it stood before the verse reader's layout was merged): 2 items, 3 Apply lines, **3 ok**; the optional lines of items 3–5 (not counted by the tool) checked on a copy with "only if" removed: all ok. Macrons of
the proposed Latin checked with `python -m pipeline latin macron-check` (flagged only the Hebrew, *Hebraicē* (the settled
notes' form), *Græcō*/*Castelliō*, *acrostichus*, *cohæret*, *Targūm*, *prooemium*). **To be run again** once the preview
is rebuilt after r1's merge and the proofreaders.
