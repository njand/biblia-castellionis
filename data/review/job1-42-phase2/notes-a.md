# Job 1–21: light notes (Old Testament search), reader A

Built 2026-11-30 in phase 2 of decision 85 (PLAN.md §4), beside `propose`, by the process in `../ot-notes-process.md`
(decisions 1A–4A) with decision 88's wider bar (§2's last two paragraphs), on the model of `../notes88-2chr-neh.md` and
`../neh1-13-phase2/notes.md`. Kind A when the NRSVue and the BSB both leave the Hebrew for an ancient version and
Castellio keeps it; kinds B and C where his reading or his text departs from the Hebrew against the NRSVue, the BSB and
the Hebrew agreeing, and nobody calls the passage uncertain. One reader for chapters 1–21 in the KJV's numbering
(reader B does 22–42). Latin quoted from `text/draft/JOB.preview.usfm`; the Apply lines are checked against it
(`python -m pipeline review check data/review/job1-42-phase2/notes-a.md --to text/draft/JOB.preview.usfm`; the result
is at the end of the next paragraph). Note wording checked with `pipeline latin macron-check` (no word to check but
*Hebraicē*, as the settled notes have it; *Castelliō* unknown to the tool, as always).

**Sources read:**
- `../job-notes-candidates.md` (`python -m pipeline notes Job`): in 1–21 the BSB *against MT* 7:20, 9:19, 19:28; the
  numbers 1:17, 1:19, 5:19, 9:33, 11:6; no short verse; no *G. … H.* mark.
- **Every BSB footnote** of 1–21 (not only those naming a version), from `sources/parallel/bsb/files/19-JOBengbsb.usfm`.
- **The NRSVue** (Bible Gateway, read 2026-11-30, not stored), all footnotes of chapters 1–21, in five passes (1–3,
  4–7, 8–11, 12–15, 16–18, 19–21) and a check of 1:5, 1:11, 2:5, 2:9, 7:20, 9:19 and 19:25–29 verse by verse. Those
  that bear on the text: 1:6 and 2:1 ("Heb *sons of God*"), the *satan* notes, 2:9 ("Heb *Bless*"), 3:8 (Cn: Heb
  *day*), 5:5 (uncertain; "Aquila Symmachus Syr Vg: Heb *snare*"), 5:7, 6:6, 6:7, 6:10 (uncertain), 6:14 (uncertain),
  6:21 (Cn, uncertain), 8:16 ("Heb *He thrives*"), 8:17, 8:19 (uncertain), 9:8, **9:19 ("Compare Gk: Heb *me*")**, 9:23
  (uncertain), 9:33 ("Another reading is *Would that there were a mediator*"), 9:35 (Cn), 10:8, 10:17, 10:20 (Cn), 11:4
  (Gk), 11:6, 11:12 (uncertain), 12:5, 12:6 (uncertain), 12:24, 13:14 (Gk), 13:15 ("Or *Though he kill me, yet I will
  trust in him*"), 14:6 (Cn), 14:16 (Syr), 15:12 (uncertain), 15:29 (Vg: uncertain), 15:30 (Gk), 16:7–8 ("Heb *you
  have*"), 16:21 (Syr Vg Tg), 17:12 (uncertain), 18:12, 18:13 (Cn), 19:12 (Cn), 19:25 ("Or *redeemer*"), 20:23, 20:28,
  21:16 ("Heb *in their hand*"), 21:17. **7:20** has no footnote: the NRSVue prints "Why have I become a burden to you?"
  The small model that reads the page for me may have missed a note; the verses that matter were read again singly.
- Every verse of 1–21 read in the preview against the BSB and the KJV, and the verses below against the WLC, the
  Clementine Vulgate and Brenton's LXX (`sources/parallel/`). The NET was not read.
- The verse readers' "for the notes reader" lists (`r1.md`–`r5.md`), `../job1-42-draft-fixes.md` (§1.6, §5),
  `../job1-42-transcription.md` § For phase 2, `names.md`.
- 1738's 109 footnotes and 8 asterisks in 1–21 (`%` rows of `data/witnesses/read-1738/Job1-42.tsv`, leaves 618–632).
- **1573** (Basel, Perna): the hOCR of canvases 355–364 (`sources/mdz-1573/`), margins and *Annotationes* read; no page
  image looked at. **1554** (Basel, Oporinus; MDZ bsb10196330) through the MDZ search API only (canvases 307–316 and the
  annotations at canvas 836): 6:10, 7:20, 15:23, 19:22, 19:28, 21:14, 1:16's margin, 3:8's annotation.

The yield is **5 notes proposed in 21 chapters** (0.24 a chapter), none of them a name: two of Castellio's readings of
the Hebrew against both modern Bibles in passages that matter (2:9 Job's wife, 19:26 the Redeemer passage), one word
that could confuse (6:10 *Augustī* for God), and two kind A (7:20, 9:19), each a pronoun where both modern Bibles
leave the Hebrew with the Greek. Job's poetry is full of places the NRSVue calls uncertain or emends by conjecture;
under §3 none of those gets a note, so most of the book's differences are left out below. Check result:
`5 ok` for the proposed notes; the three "only if" lines (§D 15:23 and 21:14, §E 9:13), which the tool does not parse
in that form, checked on a scratch copy as plain Apply lines: `3 ok`.

## A. Modern Bibles follow the versions (kind A)

**Decision:** accept (Nathan, 2026-11-30, `job1-42-edition.md` point 2: "All 11")

1. **7:20** *cūr mē tibi contrārium fēcistī, ut ipse mihi sim onerī?*: the Hebrew וָאֶהְיֶה עָלַי לְמַשָּׂא, "so that I am a
   burden **to myself**" (the KJV the same; the Clementine Vulgate *et factus sum mihimetipsi gravis*). The BSB "so that I
   am a burden **to You**" (note "LXX; Hebrew *to myself*"), the NRSVue "Why have I become a burden **to you**?" (no
   footnote); Brenton's LXX εἰμὶ δὲ ἐπὶ σοὶ φορτίον. Both modern Bibles leave the Hebrew for the Greek; Castellio keeps it.
   **Castellio's own**: 1554 *mihi sim oneri* (canvas 309, search API), 1573 the same (canvas 359, hOCR), 1738 the same;
   1738's margin note x) on the verse, *non possum tibi satisfacere, qui hominum peccata obseruas*, is 1573's.
   The sense changes (whether Job is a burden to himself or to God), in Job's first direct complaint to God.
   **Recommendation (Claude): accept** (near the bar: one pronoun; but it is the case decision 1A was made for, and the
   reader with the NRSVue meets "to you" with no note there).
   **Apply:** `Job.7.20` la: `ut ipse mihi sim onerī?` → `ut ipse mihi sim onerī\f + \fr 7:20 \ft Septuāgintā habent ‘ut tibi sim onerī’.\f*?`

2. **9:19** *Sī vīribus agātur, invictus est: sīn jūre, quis mē submonēbit?*: the Hebrew מִי יוֹעִידֵנִי, "who will summon
   **me**?" (the KJV "who shall set me a time to plead?"; the Vulgate *nemo audet pro me testimonium dicere*). The BSB
   "who can summon **Him**?" (note "See LXX; Hebrew *me*"), the NRSVue "who can summon **him**?" ("Compare Gk: Heb
   *me*"); Brenton's LXX τίς οὖν κρίματι αὐτοῦ ἀντιστήσεται, "who then shall withstand his judgment?". Both modern
   Bibles leave the Hebrew; Castellio keeps it. 1573 *quis me submonebit* (canvas 359, hOCR), 1738 the same.
   The sense changes: in the modern Bibles Job cannot bring God to court, the theme of 9:2–3, 9:14–16 and 9:32–33; in
   the Hebrew and Castellio the line is read as Job's (or as God's own words quoted).
   **Recommendation (Claude): accept** (the same kind as 7:20; both modern Bibles footnote it). The note gives the Greek
   in Latin, since the moderns' "him" is the Greek's sense, not its words.
   **Apply:** `Job.9.19` la: `quis mē submonēbit?` → `quis mē submonēbit\f + \fr 9:19 \ft Septuāgintā ad Deum referunt: ‘quis ejus jūdiciō resistet?’\f*?`

Considered and left out:
- **19:28** *Itaque dolēbitis, vōs īnsectātōs esse mē, in quō reī fuerit inventa rādīx*: the BSB's "with him" (note: many
  Hebrew manuscripts, the LXX and the Vulgate; most Hebrew manuscripts "with me"); the NRSVue "found in him" with no
  footnote. Castellio keeps most manuscripts' בִי, "in me", as the KJV, but builds the verse otherwise (Job's warning,
  not the friends' words quoted), so the pronoun is not where the difference lies; in every reading the root is in
  Job. 1554 *in q[uo] rei fuerit inu[e]nta radix* (canvas 313, search API). No note.
- **5:5** *sitibundī*: the NRSVue's "the thirsty" ("Aquila Symmachus Syr Vg: Heb *snare*") is the BSB's too, and
  Castellio's: he reads as both.
- The NRSVue alone (the BSB with the Hebrew): 11:4 (Gk "conduct"; Castellio *ōrātiōnem*, the Hebrew's "teaching"),
  13:14 (Gk), 14:16 (Syr "not"; Castellio *meōs gressūs numerās*, the Hebrew), 15:29, 15:30 (Gk "blossom"; Castellio
  *illīus ōris flātū*, the Hebrew's "his mouth"), 16:21 (Syr Vg Tg "as"; Castellio *et cum Deō … et cum hominibus*, the
  Hebrew's "and").

## B. Castellio's reading or text against the Hebrew (kinds B and C)

**Decision:** accept (Nathan, 2026-11-30, `job1-42-edition.md` point 2: "All 11")

3. **2:9** *Adhūc tū persevērās in integritāte tuā: age sānē Deō grātiās, et morere.*: "go on, give thanks to God, and
   die". The Hebrew בָּרֵךְ אֱלֹהִים וָמֻת, literally "bless God and die", is the euphemism the Hebrew uses for cursing God
   in 1:5, 1:11 and 2:5, where Castellio himself renders it *maledīxissent*, *maledīcet*, *maledīcet*. The BSB "Curse God
   and die!" (note "Or *Bless*"), the NRSVue "Curse God and die" ("Heb *Bless*"), the KJV "curse God, and die"; the
   Clementine Vulgate *Benedic Deo, et morere*, which Castellio follows. Brenton's LXX expands: ἀλλὰ εἶπόν τι ῥῆμα εἰς
   Κύριον, καὶ τελεύτα. His sense is irony: his margin (1573, canvas 356; 1738 footnote d) glosses *nonne deliras, qui Deo
   gratias agas, quum is te mori sinat?* **Castellio's own**: 1573 *age ſane Deo gratias, & morere* (hOCR), 1738 the same.
   **Why it passes**: Satan's wager is that Job will curse God (1:11, 2:5); his wife urges him to do it, and 2:10 says he
   did not sin with his lips. In Castellio's text she mocks his piety instead, and the link to the wager is lost, though
   his own 1:11 and 2:5 render the same verb as cursing. A reader comparing a modern Bible would think the Hebrew says
   something else here. Against it: Castellio translates the Hebrew word literally, with the Vulgate, and the NRSVue
   itself footnotes "Heb *Bless*".
   **Recommendation (Claude): accept.**
   **Apply:** `Job.2.9` la: `age sānē Deō grātiās, et morere.` → `age sānē Deō grātiās\f + \fr 2:9 \ft Hebraicē בָּרֵךְ אֱלֹהִים, ‘benedīc Deō’, ut Vulgāta; idem verbum 1:5, 11 et 2:5 ‘maledīcere’ vertitur.\f*, et morere.`

4. **19:26** *et posteā, hoc ipsum circumdatum īrī meā cute, et mē ex meō corpore vīsūrum esse Deum*: "and afterwards that
   this very [body] will be clothed again with my skin, and that I shall see God from my body". The Hebrew וְאַחַר עוֹרִי
   נִקְּפוּ־זֹאת, "and after my skin, [when] this has been struck off" (נקף in the piel, "cut down", as Isa 10:34): the BSB
   "Even after my skin has been destroyed, yet in my flesh I will see God" (its note, "Or *without my flesh*", is on the
   second half), the NRSVue "and after my skin has been destroyed, then in my flesh I shall see God" (no footnote on
   19:26), the KJV "And though after my skin worms destroy this body". Castellio takes נקף as "go round, surround" (its
   other root), with the Clementine Vulgate *et rursum circumdabor pelle mea*: the skin restored, a bodily
   resurrection. Brenton's LXX differs again (ἀναστῆσαι τὸ δέρμα μου, "raise up my skin"). **Castellio's own**: 1573
   *& poſtea hoc ipſum circundatum iri mea cute* (canvas 363, hOCR; beside it the margins 1738 prints as footnotes t)
   *Christi resurrectio, quam hominum resurrectio sequitur* (1573 *d. Christi …*) on 19:25, u) *meum corpus* on *hoc
   ipsum* (1573 *e. meu[m] cor[pus]*), x) *quamuis nunc conficiar*, y) *Hoc de resurrectione mysterium …*); 1554 not
   checked here; his preface to Job (1573, canvas 355) cites chapter 19 as the place where Job speaks of the
   resurrection.
   **Why it passes**: the Redeemer passage, the book's most quoted, and what it says of the body after death changes:
   in the Hebrew and both modern Bibles the skin is destroyed and Job sees God "in my flesh" (or "without"); in Castellio
   the skin is put back on. Against it: 19:25–27 is among the hardest passages in the book (the NET, which would say
   how disputed, was not read; the BSB's alternative "without my flesh" shows the second half is open), and Castellio's
   reading is the Vulgate's, which a Latin reader knows. But on the first half, the word he reads otherwise, the BSB,
   the NRSVue and the KJV agree.
   **Recommendation (Claude): accept.**
   **Apply:** `Job.19.26` la: `hoc ipsum circumdatum īrī meā cute,` → `hoc ipsum circumdatum īrī meā cute\f + \fr 19:26 \ft Hebraicē וְאַחַר עוֹרִי נִקְּפוּ־זֹאת, ‘et postquam cutis mea ita cōnfecta erit’; Castelliō ‘circumdare’ intellegit, ut Vulgāta ‘rūrsum circumdabor pelle meā’.\f*,`

## C. A word that could confuse

**Decision:** accept (Nathan, 2026-11-30, `job1-42-edition.md` point 2: "All 11")

5. **6:10** *Id vērō mihi etiam sōlātiō foret, gaudēremque in dolōre, illō nihil parcente, tantum abest, ut Augustī
   verba renuam.*: *Augustus* for God, the Hebrew קָדוֹשׁ, "the Holy One" (the BSB "the words of the Holy One", the NRSVue
   the same; the KJV "the words of the Holy One"; the Vulgate *nec contradicam sermonibus Sancti*). Castellio's own
   (1554 *Augusti uerba renua[m]*, canvas 309, search API; 1573 *Auguſti* canvas 358; 1738), and his 1573 annotation on
   6:2 explains it: *tantumque abest vt Augusti, hoc est Dei, verba respuam*. **The only *Augustus* for God in the
   edition so far**: the other three (Luke 2:1 *Augustō*, Acts 25:21 and 25:25) are the emperor. A reader meeting
   *Augustī verba* in Job's mouth with no capital-letter clue but the name may take it for the emperor, or not know
   what it is; decision 88's "anything that could confuse". Not a name in a list, and not classical vocabulary for an
   institution (which the front matter explains once): a divine title given a Roman one.
   **Recommendation (Claude): accept.** If Castellio uses *Augustus* for God again in the books still to do (Isaiah's
   "Holy One of Israel"?), the front matter could explain it once instead, and this note go.
   **Apply:** `Job.6.10` la: `ut Augustī verba renuam.` → `ut Augustī\f + \fr 6:10 \ft Augustus hīc Deus est; Hebraicē קָדוֹשׁ, ‘Sānctus’.\f* verba renuam.`

## D. For Nathan with the draft fixes (the notes depend on them)

**Decision:**

6. **15:23** *Errābundus vīctum quæritat, scit, tibi ad manum parātum esse tenebricōsam diem.*: *tibi* in a description of
   the wicked man in the third person (15:20–35), where the Hebrew has בְּיָדוֹ, "at **his** hand" (the BSB "he knows the day
   of darkness is at hand", the NRSVue "at hand", the KJV "is ready at his hand"; the Vulgate *in manu eius*). r4 found
   1573 also *tibi* (canvas 362; the hOCR *tibi* checked here), Wikisource *sibi*. **1554 prints *sibi***: *Errabundus
   uictum quæritat: scit ſibi* (OCR *fibi*) *ad manu[m] parata[m] eſſe tenebricoſam die[m]* (canvas 312, search API,
   the long *s* read as *f* by the OCR, as throughout). So *tibi* came in after Castellio's lifetime (1573 is Perna's
   posthumous printing), a slip that turns Eliphaz's description into a threat at Job. **Recommended**: restore *sibi* by
   a draft fix, as Neh 7:43 (1554 against 1738) and `../job1-42-draft-fixes.md` §5; the printed text keeps 1738's *tibi*
   (decision 58). Draft fix line: `Job.15.23` la: `scit, tibi ad manum` → `scit, sibi ad manum` (r4's forms rows for 15:23,
   if any carry *tibi*, follow). No note then. **Only if *tibi* is kept**, a note:
   **Apply (only if *tibi* is kept):** `Job.15.23` la: `scit, tibi ad manum` → `scit, tibi\f + \fr 15:23 \ft Hebraicē בְּיָדוֹ, ‘eī ad manum’.\f* ad manum`

7. **21:14** *tuās quidem nōsse viās vōbīs nōn libet*: §5.4 of the draft fixes (*nōbīs*), waiting on Nathan. **1554 also
   *nobis*** (*tuas quide[m] noſſe uias nobis no[n] libet*, canvas 314, search API), as 1573 (canvas 364) and 1750: 1738
   alone has *vobis*, which makes the wicked tell God "you do not wish to know your ways". Recommended: accept §5.4; no
   note then. **Only if §5.4 is rejected**:
   **Apply (only if §5.4 is rejected):** `Job.21.14` la: `viās vōbīs nōn libet.` → `viās vōbīs\f + \fr 21:14 \ft Hebraicē לֹא חָפָצְנוּ, ‘nōbīs nōn libet’.\f* nōn libet.`

**19:22** *īnsectāminī*: settled by draft fix §1.6 (1573's page *inſectamini*, r5); nothing for the notes. 1554's OCR has
*infectamini* (canvas 313), which cannot tell *ſ* from *f*.

## E. Places near the bar (recommended left out)

- **9:13** *Deī irrevocābilis īra est, eī succumbunt cōnspīrātī superbī*: the Hebrew עֹזְרֵי רָהַב, "the helpers of
  **Rahab**", the sea monster of the myths (26:12, Ps 89:10, Isa 51:9); the BSB and the NRSVue "the helpers of Rahab" (no
  note); Castellio reads רַהַב as the common noun "pride", as the KJV ("the proud helpers") and the Vulgate (*sub quo
  curvantur qui portant orbem* differs again). A name read as an ordinary word with the KJV, but the moderns are not
  divided. Left out: no one does anything differently, and the line still says God's anger subdues the proud; an
  allusion lost, not a sense changed. (Reader B meets the same at 26:12.)
  **Apply (only if accepted against the recommendation):** `Job.9.13` la: `eī succumbunt cōnspīrātī superbī,` → `eī succumbunt cōnspīrātī superbī\f + \fr 9:13 \ft Hebraicē עֹזְרֵי רָהַב, ‘Rahabī adjūtōrēs’, bēluæ marīnæ nōmen.\f*,`
- **8:16–19** *Novella arbor exposita sōlī …*: Castellio reads the green plant as the upright man, who thrives even
  among stones and springs again when cut down (his margin e), 1573 and 1738); the BSB "He is a well-watered plant"
  continuing the godless of 8:13–15, the NRSVue "The wicked thrive" ("Heb *He thrives*"). The Hebrew says only "he"; the
  NRSVue calls 8:17 and 8:19 uncertain, and some interpreters read the passage as Castellio does. Disputed: no note.
- **14:14** *Sī futūrum est, ut mortuus homō resurgat: equidem tōtō meī spatiī tempore exspectābō*: the Hebrew אִם־יָמוּת
  גֶּבֶר הֲיִחְיֶה, a question ("If a man dies, will he live again?", the BSB, the NRSVue, the KJV), made a condition. The
  doubt stays (*sī*), and the waiting that follows is the Hebrew's; his annotation on 14:18 (1573) says Job argues there
  from his friends' premises. A construal, not a different text.
- **13:15** *Mē licet ille interimat, tamen eum suspiciam*: the BSB and the KJV "Though He slay me, I will hope in Him"
  (the Hebrew's margin, לוֹ), the NRSVue "I have no hope" (the written text, לֹא) with the other in a footnote. The
  modern Bibles divided: no note.
- **20:11** *Membra habet occultīs plēna peccātīs*: the Hebrew עלומו, "his youth" (the BSB "youthful vigor", the NRSVue
  "youthful vigor"); Castellio reads "his hidden things", from עלם, "hide", and adds *peccātīs* (the KJV and the Vulgate
  "the sins of his youth"). The wicked man's end is the same either way.
- **21:16** *Sī nōn habent in manū suum bonum, mē præterit impiōrum cōnsilium*: "if they did not have their good in their
  hand, I could not understand the counsel of the wicked" (his 1573 annotation: the wicked must be prospering, or they
  would be fools). The BSB "their prosperity is not in their own hands, so I stay far from the counsel of the wicked";
  the NRSVue "Is not their prosperity indeed their own achievement? The plans of the wicked are repugnant to me" (a
  question, "Heb *in their hand*"). Castellio's sense of the first half is the NRSVue's; the second half is his
  construal of רָחֲקָה מֶנִּי ("is far from me" as "is beyond me"). The modern Bibles divided: no note.
- **21:22** *Numquid Deus ejus reī certior fīet, cum altē jūdicet?*: the Hebrew הַלְאֵל יְלַמֶּד־דָּעַת, "Will anyone teach God
  knowledge?" (the BSB, the NRSVue "Will any teach God knowledge"), the same words with God as the one taught. His margin
  o) reads it as the wicked's thought (God too high to be told of earth), but the margin is not printed, and the text
  says what the Hebrew says.
- **6:7** *Quæ ego tangere renuēbam, ea mihi prō vīctū satis essent*: "they would now be enough to live on". His 1573
  annotation on 6:2 says he read כְּדֵי, "enough", for the Hebrew's כִּדְוֵי, "like the sickness of" (*legitur כדורי, pro
  כדי: alioquin insipida esset sententia*; the OCR's *כדורי* for כדוי). An emendation of his own; but the NRSVue calls 6:7
  "Meaning of Heb uncertain" and the BSB paraphrases ("they are loathsome food to me"): disputed, no note.
- **The numbers** (the tool's candidates): 1:17 *tripartītō* (three bands), 1:19 *quattuor* (the tool missed the
  spelling), 5:19 *in sex septemve* (the Hebrew's six … seven, as one phrase), 9:33 *utrīque nostrum* (both), 11:6
  *duplum* (the Hebrew כִּפְלַיִם, "double": the tool counted it on the Latin side only): all as the Hebrew. Every number
  of 1–3 (Job's flocks, sons and daughters) checked: as the Hebrew.

## F. Considered and left out

- **The verse readers' flags**, besides the items above: 1:6 *dīvī* (the "sons of God" as divine beings, the NRSVue's
  "heavenly beings": as the modern Bibles); 3:8 *Leviāthānem* (the BSB's Leviathan, not the KJV's "mourning"; the NRSVue
  emends to "Sea"; his 1573 annotation, the asterisk's lemma, explains Leviathan as the whale, standing for the greatest
  of demons); 7:15 *quam meōs artūs* (the Hebrew "my bones": a body part for a body part); 9:7 *phœbus* for the sun
  (classical vocabulary); 12:5 *Fax parvī penditur quiēscentī* (the KJV's lamp, the NRSVue "Meaning of Heb uncertain");
  13:12 *crētācea corpora* (the KJV's "bodies of clay"); 16:20 *disceptātōrēs meī sunt meī familiārēs* (the BSB's "My
  friends are my scoffers"); 17:4 *nōn legēs eōs* ("you will not choose them", as sureties, for "exalt": a construal
  inside his reading of 17:3, which his annotation explains); 18:13 *prīmāria mors* (the firstborn of death, rendered);
  21:18 *acērēs* (chaff: a classical word, *acus, -eris*).
- **The NRSVue's uncertain passages and conjectures** (§3: no note where the NRSVue calls the Hebrew uncertain or
  emends without the BSB): 3:8, 5:5, 6:6, 6:10 (the first half), 6:14, 6:21, 8:17, 8:19, 9:23, 9:35, 10:8, 10:17, 10:20,
  11:6, 11:12, 12:5, 12:6, 14:6, 15:12, 15:29, 17:12, 18:13, 19:12. In each Castellio's Latin was read beside the BSB:
  where he differs from both it is his construal of a hard line, not a reading the modern Bibles agree against.
- **His construals that keep the sense or that the context sets right**: 4:6 (*Nīmīrum tantum religiōnis, quantum
  exspectātiōnis*, ironic), 8:4 (conditional), 11:6 (his *duplum*: "it would be doubly just that you understand"),
  12:17 and 12:19 *mancipia* ("as slaves" for "barefoot"), 15:31, 16:7–8 (third person, as the NRSVue), 16:21, 17:5,
  18:15 *nōn suus* (the Hebrew's "what is not his"), 20:3, 20:10 (see draft fixes §5.3), 21:13 *subitō* (the BSB's
  alternative "in an instant"), 21:17 (*Sī quandō* for "How often", the same doubt), 21:28–33.
- **Names**: the names reader's (`names.md`); none in 1–21 changes who did what.

## G. 1738's footnotes and asterisks in 1–21 (recommended: none printed)

**Decision:**

**The footnotes are 1573's margins.** 1738 prints 109 lettered footnotes in chapters 1–21 (leaves 618–632, a)–r) on 632;
the rest of 632's are chapter 22's). Every one compared with 1573's hOCR margins matches, word for word with 1738's
spelling (the verse given where the 1573 margin stands beside it or the gloss plainly fits it): 1:1 a) *in ea est
Idumæa, vt adparet Lam. 4.* (1573 *in ea eſt Idumea, vt apparet Lam.4.*), 1:16 b) *fulmen*, 2:4 c) *aliena vita suam
redimere facile est*, 2:9 d) *nonne deliras …*, 3:10 e) *ventris, qui me gestauit, hoc est materni*, 3:14 f) *diruta
loca, vt solent diuites*, 4:3 h) *adflictos*, 4:6 i) *non Dei, sed tui amore …*, 5:3 n), 5:7 o), 6:29 p), 6:30 q), 7:3 r),
7:7 s), 7:20 x), 7:21 a), 8:11 d), 8:16 e), 13:26 h) *ex librario*, 14:16 m), 17:15–16 h)–i), 19:25–27 t)–y): about twenty
compared, no difference but spelling and the letters (1573 letters per page, as 1738 does). 1738 leaves out 1573's
**cross-references** in the margin (3:3 *Ier.20.14*, the hOCR *Zer.20.14*; 5:13 *1.Cor.3.19*; 5:17 *Iacob.* (the hOCR
*1.1*); 12:14 *Apoc.3.7*; *Psal.7.13* on canvas 362 in chapter 15 or 16; *Prouerb.2* beside 18:18–19; 21:14
*Malac.3.13*; for reader B, *Psal.107.41* at the top of canvas 365, chapter 22): none is printed among 1738's
footnotes. 1554 has the same margins (1:16 *b. fulmen*, canvas 307, search API).

By kind: almost all are **glosses on the sense of a phrase** (3:10 *ventris* = the mother's womb, 5:3 *vidi florentes
stultos …*, 7:7 *saltem hanc vitam … adeo vexare noli*, z) on leaf 625 the torch of 12:5 explained); some only **say who
is meant** (1:16 *fulmen*; *Deum*, *scilicet Dei*, *Deum adloquitur*, *Dei* elsewhere); one **places** Uz (1:1, with
Lam 4:21); one marks **irony** (f) *ironia*, leaf 629, chapter 17); and a few are **doctrine**: 19:25 t) *Christi
resurrectio, quam hominum resurrectio sequitur*, 19:27 y) *Hoc de resurrectione mysterium, postquam omnibus exspectanda
sunt præmia, quæ vos nequidquam quæritis in hac vita*. As in Joshua through Nehemiah, the edition prints no glosses
(brief.md); 2:9 and 19:26 above take from them only the evidence for Castellio's sense. **Recommendation (Claude):**
print none.

**The asterisks are 1573's Annotationes.** 1738's eight asterisks without a footnote in 1–21 (3:8 *eam*, 5:1 *quis*, 6:2
*impatientia*, 6:25 (the KJV's 6:26) *caussa*, 14:18 *et rupes*, 17:3 *Depone*, 21:4 *An*, 21:16 *Si non habent*) stand at
the lemmas of exactly the eight annotations 1573 prints in these chapters, each after its chapter under *ANNOTATIO* or
*ANNOTATIONES* (canvases 356–364): 3:8 Leviathan the whale, put for the greatest of demons, and the night cursed as the
Romans cursed the days of the Allia and Cannae; 5:1 the syllogism of Eliphaz's speech (the pious God defends; he does
not defend you; so you are not pious); 6:2 a paraphrase of 6:2–23, with the reading at 6:7 (§E) and *Augusti, hoc est
Dei* (6:10, §C); 6:25 the friends' words as wounding, not reproof; 14:18 Job argues from his friends' premises, not
denying the resurrection, which chapter 19 shows he hopes for; 17:3 Job addresses God, with the sureties; 21:4 *homines*
for true men (Prov 28, 16; Eccl 7); 21:16 the wicked act for their good, so must be prosperous. 1554 prints the same
annotations at the end of its volume (3:8 at canvas 836, search API: *Leuiathan balena eſt, Iob. 40. Pſal. 104.
Quoniam autem balena eſt omnium animalium maximum …*). The edition prints no asterisks.

## H. For `docs/editions.md`: Job in 1573 (and 1554), from this pass

All from the 1573 hOCR (canvases 355–364, Job 1–22; not page images) and the 1554 MDZ search API; unverified on the
page unless said.

- **1573 (Basel, Perna)** opens Job (canvas 355) with ***IN IOBVM PRAEFATIO***, Castellio's preface: the story is true
  history, not fiction (God spoke with Noah and Abraham too; Ezekiel and James name Job); when Job lived is uncertain,
  but after Moses, since chapter 15 seems to recall the Israelites brought into Canaan and chapter 32 a saying from
  Deut 4 or Ps 111, and 12:21 is Ps 107 almost word for word (unless the psalm took it from Job: *qua de re ego nolo
  contendere*); the argument of the dispute (the friends: only the wicked suffer; Job: the good suffer too, and the
  wicked prosper; God the judge rebukes Job for saying God wronged him, an error of ignorance not wickedness, and the
  friends more severely); the cause is given at the start of the book (God tested Job at Satan's instigation, and was
  not beaten); and Job saw that God's justice is judged from the life to come, as chapter 19 on the resurrection shows.
  Then ***ARGVMENTVM IN TOTVM IOBVM***, a list of the book's topics; each chapter its own summary.
- **Margins**: lettered glosses (a, b, … on each page) and a few cross-references (§G). **Annotationes** after the
  chapter they comment, under *ANNOTATIO*/*ANNOTATIONES*, eight in chapters 1–21 (§G; reader B: 1573 also has them on
  31:35 and 42:13, by the verse readers). 1554 has the same margins and annotations, but the annotations gathered at
  the end of the volume (canvas 836 for 3:8), so 1573's placement after each chapter is the posthumous edition's
  layout. Whether the preface and the *Argumentum* stand in 1554 was not checked (a search for *fabulosa* found
  nothing, which the OCR may explain).
- **1738** (Leipzig) prints the chapter summaries and 1573's glosses as footnotes, but not the preface, the *Argumentum*
  (leaf 618 shows the title, *CAPVT I.* and its summary below the end of Esther: the transcription, point 4 and § For
  phase 2's page notes), the cross-references, or the annotations, whose places it keeps with bare asterisks.
- **Readings** (in 1–21): **15:23** 1554 *scit ſibi ad manum*, 1573 and 1738 *tibi* (a change after Castellio's death,
  §D); **21:14** 1554 and 1573 *nobis*, 1738 alone *vobis*; 6:10 *Augusti* (God) in 1554, 1573 and 1738 alike; 7:20
  *mihi sim oneri* in 1554 and 1573. 1554's text of Job: canvases about 307–316 (1:16 on 307, 6:10 and 7:20 on 309, 10:21
  on 310, 14:7–8 on 311, 15:22–24 on 312, 19:22–28 on 313, 21:14 on 314).
- For reader B: 1554's margin at Job 22 has *h. Per ter-*, the start of the note 1738 prints at leaf 633 d) *Per
  tertiam personam transtuli, vt postulat sententia, et Græcus habet ac Latinus interpres, quum tamen in Hebræo sit
  prima* (canvas 314, search API): one of the few margins where Castellio says he left the Hebrew.
