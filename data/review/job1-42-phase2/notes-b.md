# Job 22–42: light notes (Old Testament search), reader B

Built 2026-11-30 in phase 2 of decision 85 (PLAN.md §4), beside `propose`, by the process in `../ot-notes-process.md`
(decisions 1A–4A) with decision 88's wider bar (§2's last two paragraphs), on the model of `notes-a.md` (reader A,
chapters 1–21), whose method, shape and bar this follows. Kind A when the NRSVue and the BSB both leave the Hebrew for
an ancient version and Castellio keeps it; kinds B and C where his reading or his text departs from the Hebrew against
the NRSVue, the BSB and the Hebrew agreeing, and nobody calls the passage uncertain; and, under decision 88, a word
that could confuse. Chapters 22–42 in the KJV's numbering. Latin quoted from `text/draft/JOB.preview.usfm`; the Apply
lines are checked against it (`python -m pipeline review check data/review/job1-42-phase2/notes-b.md --to
text/draft/JOB.preview.usfm`; the result is at the end of the next paragraph). Note wording checked with `pipeline latin
macron-check` (one word to check, *Hebraicē*, as the settled notes have it; unknown to the tool: *Castelliō*, *Gen.*,
*Leviāthān* (Gaffiot only, without quantities; the edition's 3:8 *Leviāthānem*), *behemoth* (the Vulgate's word,
quoted), and *bēluæ*, *marīnæ*, *bālænam*, which the tool knows only spelled with *ae*).

**Sources read:**
- `../job-notes-candidates.md` (`python -m pipeline notes Job`): in 22–42 the BSB *against MT* 30:18, *with MT* 28:11;
  the numbers 33:14, 33:29, 40:5, 42:12, 42:13; no short verse; no *G. … H.* mark.
- **Every BSB footnote** of 22–42, from `sources/parallel/bsb/files/19-JOBengbsb.usfm`.
- **The NRSVue** (Bible Gateway, read 2026-11-30, not stored), all footnotes of chapters 22–42, in seven passes (22–24,
  25–28, 29–31, 32–35, 36–37, 38–39, 40–42), with the verses below read in full. Those that bear on the text: 22:9 (Gk
  Syr Tg Vg), **22:17 ("Gk Syr: Heb *them*")**, 22:21, 22:30 (uncertain), **23:2 ("Syr Vg Tg: Heb *rebellious*"; "Gk
  Syr: Heb *my*")**, 23:9 (Syr Vg), 23:12 (Gk), 23:17 (Or), 24:2 (Gk), 24:11 (uncertain), 24:21 (Gk Tg), 24:22 ("Heb
  *he*"), 24:24 (Gk), 25:2, 27:22–23 (Or *He*), 28:3, 28:11 ("Gk Vg: Heb *bind*"), 28:13 (Gk), 29:18 (Or *like sand*),
  29:22, 29:24 (uncertain), 30:13 (Cn), **30:18 ("Gk: Heb *my garment is disfigured*"; "Heb *like*")**, 30:24 (Cn,
  uncertain), 31:18, 31:26, 31:31 (uncertain), 31:33 (Or *as Adam did*), 32:3 (Or), 32:9 (Gk Syr Vg), 33:13 (Gk),
  33:26, 33:30 (Syr), 34:13, 34:14, 34:23 (Cn), 34:33 ("Meaning of Heb of 34.29–33 uncertain"), 35:15 (uncertain),
  36:14, 36:27 (Cn), 36:33 (uncertain, twice), 37:4, 37:7 (uncertain), 38:7 ("Heb *sons of God*"), 38:14 (Cn), 38:36
  (uncertain, twice), 39:12, 39:13 and 39:18 (uncertain), 39:21 (Gk Syr Vg), 40:13, 40:24 (Cn), 41:1 and 41:9 (the
  Hebrew's numbering), 41:9–11 (Heb *me*, Gk), 41:13 (Gk), 41:15 (Cn), 42:11 ("Heb *a qesitah*"). The "Traditional
  rendering of Heb *Shaddai*" notes left aside. The small model that reads the page for me may have missed a note; the
  verses below were read in full.
- Every verse of 22–42 read in the preview against the BSB, and the verses below against the KJV, the WLC, the
  Clementine Vulgate and Brenton's LXX (`sources/parallel/`; the WLC and the Vulgate run in the Hebrew numbering in
  40–41). The NET was not read.
- The verse readers' "for the notes reader" lists (`r6.md`–`r10.md`), `../job1-42-draft-fixes.md` §5, `../job1-42-
  transcription.md` § For phase 2, `names.md`, `STATUS.md`.
- 1738's 122 footnotes in 22–42 (`%` rows of `data/witnesses/read-1738/Job1-42.tsv`, leaves 632–646, from s) on 632)
  and the asterisks the transcription lists, with **five places looked at on the page** (`sources/archive/crops/`,
  leaves 635, 637, 640, 642, 643, 644, 645: §G).
- **1573** (Basel, Perna): the hOCR of canvases 364–374 (`sources/mdz-1573/`), margins and *Annotationes* read; **two
  page images** looked at (canvas 373, 39:12; canvas 374, 42:3). **1554** (Basel, Oporinus; MDZ bsb10196330): the MDZ
  search API and the hOCR of canvases 314–321 and 835–838 (`api.digitale-sammlungen.de/ocr/bsb10196330/<n>`, read in my
  scratch folder, not stored): 30:18, 33:14, 34:9, 36:12, 39:12, 40:15, 41:1, 42:11, 28:18, 31:35's annotation, the
  preface.

The yield is **6 notes proposed in 21 chapters** (0.29 a chapter; with reader A's 5, 11 in 42, 0.26), one of them kind
A (30:18, as A's 7:20 and 9:19), one Castellio's reading of the Hebrew with the Vulgate against both modern Bibles and
the KJV (33:14, which his own 33:29 then contradicts), and four words a reader cannot place: two Hebrew words he kept
(28:18 *Ramot et gabis*, 42:11 *quessitas*, the latter as the settled note at Gen 33:19) and the two beasts of God's
second speech, whose Hebrew names every modern Bible prints and Castellio replaces (40:15 *elephās* for Behemoth, 41:1
*bālæna* for Leviathan, which his own 3:8 keeps as a name). One more note waits on a draft fix (36:12, §D). The NRSVue
calls much of 22–42 uncertain or emends it (most of 24, 30, 34:29–33, 36:33, 37:7, 38:36, 39:13–18); under §3 none of
those gets a note. Check result: `6 ok` for the proposed notes; the "only if" lines (§D 36:12, §E 23:2, 26:12, 31:35,
34:9, 37:23), which the tool does not parse in that form, checked on a scratch copy as plain Apply lines: `6 ok`.

**Found on the way, not a note (for Claude, §D 3):** 39:12 *fāta* is a misreading: 1738 prints *ſata* (leaf 644, the
long *s* without the crossbar that *referat*'s *f* has, seen at 3×), as 1573 (canvas 373, page image) and 1554 (*ſata*,
canvas 320, search API). The read lines, the printed text and the draft have *fata* (with Wikisource), which the
preview macronizes *fāta*, "the fates", where the Hebrew has זַרְעֶךָ "your seed".

## A. Modern Bibles follow the versions (kind A)

**Decision:** accept (Nathan, 2026-11-30, `job1-42-edition.md` point 2: "All 11")

1. **30:18** *Tanta mē vīs, tamquam meæ tunicæ ōra, circumcingit, ut mea vestis tentētur*: "so great a force girds me,
   like the collar of my tunic, that my garment is spoiled". The Hebrew בְּרָב־כֹּחַ יִתְחַפֵּשׂ לְבוּשִׁי כְּפִי כֻתָּנְתִּי יַאַזְרֵנִי, "by
   great force my garment is disfigured; it binds me like the collar of my tunic" (the KJV "By the great force of my
   disease is my garment changed: it bindeth me about as the collar of my coat"; the Vulgate *consumitur vestimentum
   meum, et quasi capitio tunicæ succinxerunt me*). The BSB "With great force He grasps my garment; He seizes me by the
   collar of my tunic" (note "LXX; Hebrew *He becomes like a garment to me* or *my garment is disfigured*"), the NRSVue
   "With violence he seizes my garment; he grasps me by the collar of my tunic" ("Gk: Heb *my garment is disfigured*";
   "Heb *like*"); Brenton's LXX Ἐν πολλῇ ἰσχύϊ ἐπελάβετό μου τῆς στολῆς. Both modern Bibles leave the Hebrew for the Greek;
   Castellio keeps it, and 1738's margin y) on *tentētur* (*adficiatur et putrescat*, 1573's, canvas 368) and u) on
   *vīs* (*morbi*) say the force is his disease. **Castellio's own**: 1554 *[tan]ta me uis tanquam meæ tunicæ ora
   circum[cingit]* with the margin *d. morbi* (canvas 316, hOCR), 1573 the same (canvas 368), 1738 the same.
   The sense changes: in the modern Bibles God seizes Job by the collar (and throws him into the mud, 30:19); in the
   Hebrew and Castellio the disease spoils his clothes and girds him like a collar.
   **Recommendation (Claude): accept** (near the bar, as A's 7:20: a verb and its subject; but both modern Bibles
   footnote it, the case decision 1A was made for).
   **Apply:** `Job.30.18` la: `ut mea vestis tentētur,` → `ut mea vestis tentētur\f + \fr 30:18 \ft Septuāgintā habent ‘multā vī vestem meam prehendit’.\f*,`

Considered and left out:
- **23:2** *ingravēscit meum vulnus meō gemitū*: the Hebrew יָדִי כָּבְדָה, "my hand (= the stroke on me) is heavy" (the
  KJV "my stroke is heavier than my groaning"); the BSB "His hand is heavy despite my groaning" (no note), the NRSVue
  "his hand" ("Gk Syr: Heb *my*"); the LXX ἡ χεὶρ αὐτοῦ. Kind A, as 30:18, but the BSB does not mark it, and the line
  says the same in each (Job's suffering, from God, grows despite his complaint): near the bar, left out.
  **Apply (only if accepted against the recommendation):** `Job.23.2` la: `ingravēscit meum vulnus meō gemitū.` → `ingravēscit meum vulnus\f + \fr 23:2 \ft Septuāgintā habent ‘manus ejus gravis est’.\f* meō gemitū.`
- **22:17** *quid fēcerit iīs omnipotēns*: the Hebrew לָמוֹ, "to them", reported speech; both modern Bibles "to us"
  (the NRSVue "Gk Syr: Heb *them*", the BSB silent), the wicked quoted directly. The same sense.
- **27:19** *Jacet dīves intumulātus*: the Hebrew וְלֹא יֵאָסֵף, "and he is not gathered" (the KJV), which Castellio reads
  "unburied"; both modern Bibles "but will do so no more" (the LXX's οὐ προσθήσει), neither with a footnote. The rich
  man's end is the same.
- The NRSVue alone (the BSB with the Hebrew): 22:9, 23:9, 23:12, 24:2, 24:21, 24:24, 28:13 (Castellio *quantī sit
  æstimanda* is the Greek's "its price", as the BSB's "its value"), 32:9 (*magistrī*, the Hebrew's "the great"), 33:13,
  33:30, 39:21.
- **28:11** *Ex lacrimā perscrūtantur fluviōs*: the BSB keeps the Hebrew ("He stops up", note "LXX and Vulgate *He
  searches*"), the NRSVue follows the versions ("probe", "Gk Vg: Heb *bind*"), as Castellio does (his 1573 annotation:
  where rock weeps, the miners dig). The modern Bibles divided: no note.

## B. Castellio's reading against the Hebrew (kind B)

**Decision:** accept (Nathan, 2026-11-30, `job1-42-edition.md` point 2: "All 11")

2. **33:14** *Sīquidem semel locūtus Deus, iterāre nescit*: "for once God has spoken, he does not repeat it". The Hebrew
   כִּי־בְאַחַת יְדַבֶּר־אֵל וּבִשְׁתַּיִם לֹא יְשׁוּרֶנָּה, "for God speaks once, and twice, [though] one does not perceive it": the
   BSB "For God speaks in one way and in another, yet no one notices", the NRSVue "For God speaks in one way and in two,
   though people do not perceive it" (no footnote), the KJV "For God speaketh once, yea twice, yet man perceiveth it
   not". Castellio reads with the Clementine Vulgate, *Semel loquitur Deus, et secundo idipsum non repetit*; Brenton's
   LXX differs again. **Castellio's own**, and meant: 1554 *Siquidem semel locu[tus] Deus iterare nescit* (canvas 317,
   hOCR), 1573 and 1738 the same; his annotation on 33:12 (1573, canvas 370; 1554 at the end of the volume) builds on
   it: God need not give account, *Itaque semel quod pronunciavit, non iterat*.
   **Why it passes**: what it says of God changes, and Elihu's argument with it. In the Hebrew and every modern Bible
   God speaks again and again (by dreams, 33:15–18, by pain, 33:19–28) and people miss it; 33:29 sums up "God does all
   these things two or three times with a man". In Castellio God speaks once and never repeats himself, and his own
   33:29 (*Hoc prōrsus modō agit nōn parum sæpe cum homine Deus*) then says the opposite. The tool's number candidate
   (Hebrew 2, Latin none) found it. Against it: Castellio has the Vulgate, which a Latin reader knows.
   **Recommendation (Claude): accept.**
   **Apply:** `Job.33.14` la: `iterāre nescit.` → `iterāre nescit\f + \fr 33:14 \ft Hebraicē כִּי־בְאַחַת יְדַבֶּר־אֵל וּבִשְׁתַּיִם לֹא יְשׁוּרֶנָּה, ‘semel loquitur Deus, et iterum, nec id animadvertitur’; Castelliō ‘iterāre nescit’ intellegit, ut Vulgāta.\f*.`

## C. Words that could confuse (decision 88)

**Decision:** accept (Nathan, 2026-11-30, `job1-42-edition.md` point 2: "All 11")

3. **28:18** *Ramot et gabis memoranda nōn sunt, gemmās præponderat sapientia*: two Hebrew words kept in Latin letters,
   רָאמוֹת וְגָבִישׁ (the BSB "Coral and quartz", the NRSVue "coral or … crystal", the KJV "coral, or of pearls"; the
   Vulgate *Excelsa et eminentia*). No Latin dictionary has them (the tool knows neither); 1738's footnotes i) *puto
   gemmas* and k) *cum ea conferenda* (1573's margins, canvas 367) show Castellio left them as names of stones he could
   not identify. 1554 the same (*gabis memoranda nō[n] sunt*, canvas 316, hOCR, with a margin by *gabis*). A reader meets
   two words he cannot look up, the capital of *Ramot* only opening the verse (`names.md`). Not "the meaning of a rare
   stone" (§2), which the note leaves open: the words themselves are not Latin. The same case as the settled note at Gen
   33:19 (*quessitis*), whose wording this follows.
   **Recommendation (Claude): accept.**
   **Apply:** `Job.28.18` la: `Ramot et gabis memoranda` → `Ramot et gabis\f + \fr 28:18 \ft Hebraicē רָאמוֹת וְגָבִישׁ, gemmārum nōmina incerta; Castelliō vōcēs retinet.\f* memoranda`

4. **42:11** *eīque singulās quessitas, singulāsque aureās armillās dōnārunt*: the Hebrew קְשִׂיטָה (the BSB "a piece of
   silver", note "Hebrew *a kesitah*; the value or weight of the kesitah is no longer known"; the NRSVue "a piece of
   money", "Heb *a qesitah*"; the Vulgate *ovem unam*). Castellio keeps the word, as at Gen 33:19 and Josh 24:32; Gen
   33:19 has a note (accepted from `../gen-exod-notes-1554.md` §3: Lewis & Short and the Neo-Latin Lexicon have no
   *quessita*), Josh 24:32 none. 1554 *singulas queſsitas* (canvas 321, hOCR), 1573 *quęſsitas* (canvas 374), 1738
   *quessitas*. Job is read on its own more than most books, and the reader of 42:11 has not met the Genesis note.
   **Recommendation (Claude): accept** (near the bar: a coin, which §2 leaves out, but it is the coinage exception, and
   the note only repeats Genesis's).
   **Apply:** `Job.42.11` la: `singulās quessitas, singulāsque` → `singulās quessitas\f + \fr 42:11 \ft Hebraicē קְשִׂיטָה, nummus incertī pretiī; Castelliō vōcem retinet, ut Gen. 33:19.\f*, singulāsque`

5. **40:15** *Ecce tibi elephās, quem ūnā tēcum fēcī*: the Hebrew בְהֵמוֹת, which the BSB, the NRSVue and the KJV print as a
   name, "Behemoth" (the Vulgate *Ecce behemoth*, its 40:10). Castellio identifies the beast as the elephant: 1573's
   margin *Elephas* (canvas 373) and his annotation on 40:17 (the tail is the trunk: *Caudam hic appellat
   promuscidem*); 1554 the same (*Elephas. Ecce tibi elephas*, canvas 320, hOCR, with the margin). And

6. **41:1** *An tū bālænam hāmō trahēs*: the Hebrew לִוְיָתָן (the Hebrew's 40:25), "Leviathan" in the BSB, the NRSVue, the
   KJV and the Vulgate. Castellio's whale (1554 *An balænam hamo tra[hes]*, canvas 320; 1573 and 1738 the same); his
   annotation on 3:8, where his text keeps the name *Leviāthānem*, says *Leviathan balena est, Iob. 40* (1554, canvas
   836, reader A's §G). So the edition calls the same beast *Leviāthān* in 3:8 and *bālæna* here, and nothing tells the
   reader they are one.
   **Why they pass**: decision 88 ("I don't want to leave out any name whatsoever … if it could lead to confusion in
   any way, please do add a note"). Behemoth and Leviathan are the best-known names in the book, printed as names by
   every modern Bible, and the reader looking for them in Castellio will not find them; 3:8 against 41:1 is the edition
   disagreeing with itself. Against it: §2's rule that the meaning of a rare animal gets no note (Castellio called his
   animal names guesses), and these notes do not say he was wrong. They give the Hebrew word and leave the
   identification his.
   **Recommendation (Claude): accept both.**
   **Apply:** `Job.40.15` la: `Ecce tibi elephās, quem` → `Ecce tibi elephās\f + \fr 40:15 \ft Hebraicē בְהֵמוֹת, bēluæ nōmen, ut Vulgāta ‘behemoth’; Castelliō elephantem intellegit.\f*, quem`
   **Apply:** `Job.41.1` la: `An tū bālænam hāmō trahēs` → `An tū bālænam\f + \fr 41:1 \ft Hebraicē לִוְיָתָן, ‘Leviāthān’, quod nōmen Castelliō 3:8 retinet; hīc bālænam intellegit.\f* hāmō trahēs`

## D. For Nathan with the draft fixes (the notes depend on them)

**Decision:**

1. **36:12** *sīn minus obœdiunt; pereunt annīs, et imprūdentēs intereunt*: §5.7 of the draft fixes (*armīs*), waiting
   on Nathan. **1554 also *armis*** (*pereunt armis*, canvas 318, search API: the two words side by side), as 1573
   (canvas 371) and 1750: 1738 alone has *annis*, "they perish by years", where the Hebrew בְּשֶׁלַח יַעֲבֹרוּ is "they pass
   away by the sword" (the BSB, the NRSVue, the KJV; the Vulgate *transibunt per gladium*; the BSB's note "Or *they will
   cross the river of death*"). Recommended: accept §5.7; no note then. **Only if §5.7 is rejected**:
   **Apply (only if §5.7 is rejected):** `Job.36.12` la: `pereunt annīs,` → `pereunt annīs\f + \fr 36:12 \ft Hebraicē בְּשֶׁלַח יַעֲבֹרוּ, ‘gladiō pereunt’.\f*,`

2. **26:11** *labefīant* (§5.5), **27:16** *Sī tantum argentī* (§5.6), **36:17** *Sed sī* (§5.8), **42:14** *Jemīam*
   (§5.9): **no note either way**. A mood (*labefīant* for *labefīunt*), an anticipated *tantum* and a *Sed* leave the
   sense whole, and *Jemīam* against *Jemīnam* is a name spelled his way or his printer's (the names reader's form,
   `names.md`), with no one confused over whose daughter she is.

3. **39:12** *An crēdēs fore, ut tibi fāta referat, et in tuam comportet āream?*, for Claude (a misreading in phase 1,
   not a note): **1738 prints *ſata*** (leaf 644, column 1, the line *An credes fore, vt tibi ſata referat,*: zoomed 3×,
   the *ſ* has only the left nub, the *f* of *referat* and *fore* the full crossbar), **1573 *ſata*** (canvas 373, page
   image, the same contrast with *fore*), **1554 *ſata*** (canvas 320, search API). *sata*, "crops" (Gaffiot, Whitaker),
   is the Hebrew's זַרְעֶךָ "your seed" (the BSB "your grain"; the Vulgate *sementem*); *fāta*, "the fates", makes no
   sense. The read lines (row `644 1 28`), `text/orig/JOB.usfm` (approved) and the draft follow the vote's *fata* (with
   Wikisource and 1573's hOCR, which cannot tell *ſ* from *f*). Recommended, as the edition corrects a word read on the
   page (CLAUDE.md, "read each page once"): the read line and a proposal against `text/orig/` (`../job-orig-fixes.md`),
   `Job.39.12` orig: `vt tibi fata referat` → `vt tibi sata referat`; and the draft, `Job.39.12` la: `ut tibi fata
   referat` → `ut tibi sata referat` (the preview's *fāta* → *sata*; r9's forms row for 39:12, if any carries *fāta*,
   follows). No note then.

**39:6** *salsās* and **39:10** *sulcīs*: settled (39:6 by 1738's own footnote o) *steriles. Nam salsa terra est
tæterrima*, 1573's margin, canvas 373; 39:10 corrected); nothing for the notes. **42:3** *Quī prōvidentiam tollit*: the
1573 page (canvas 374, page image) prints *Qui* with a superscript note call *a*, which the hOCR read as *Quia*; 1738,
1750 and Wikisource *Qui*. Nothing to note or fix.

## E. Places near the bar (recommended left out)

- **34:9** *et tamen dīcit, nihil profectūrum hominem, sī cum Deō cursū contendat*: "it profits a man nothing to race
  with God". The Hebrew בִּרְצֹתוֹ עִם־אֱלֹהִים, "in his being pleased with God" (רצה): the BSB "that he should delight in
  God", the NRSVue "to take delight in God" (no footnote), the KJV "that he should delight himself with God". Castellio
  reads רוּץ, "run", with the Vulgate (*etiam si cucurrerit cum eo*); 1554 *& cursu cõtendat* (canvas 318, hOCR). Elihu's
  charge against Job changes (that piety does not pay, against that racing God is useless); but the charge stands in
  Castellio's own 35:3 (*negāns tibi prōdesse aut condūcere innocentiam*) and 21:15, and the moderns' NET was not read.
  The closest left out.
  **Apply (only if accepted against the recommendation):** `Job.34.9` la: `sī cum Deō cursū contendat.` → `sī cum Deō cursū contendat\f + \fr 34:9 \ft Hebraicē בִּרְצֹתוֹ עִם־אֱלֹהִים, ‘sī Deō oblectētur’; Castelliō ‘cursū contendat’ intellegit, ut Vulgāta.\f*.`
- **37:23** *vīribus, æquitāte, et jūstitiæ præstantiā tantus, ut respondēre nōn dēbeat*: the Hebrew לֹא יְעַנֶּה, "he does
  not oppress" (the BSB, the NRSVue "he will not violate", no footnote; the KJV "he will not afflict"), read from ענה
  "answer": God need not answer, the theme of Castellio's annotations on 33:12 and 34:17. Elihu's last line about God
  changes, but both readings praise his justice.
  **Apply (only if accepted against the recommendation):** `Job.37.23` la: `ut respondēre nōn dēbeat.` → `ut respondēre nōn dēbeat\f + \fr 37:23 \ft Hebraicē לֹא יְעַנֶּה, ‘nōn opprimit’.\f*.`
- **31:35** *mea quidem cupiditās est, ut mēcum disputet omnipotēns*: the Hebrew הֶן־תָּוִי, "here is my mark" (the BSB and
  the NRSVue "Here is my signature", no footnote). His 1573 annotation (canvas 369; 1554 canvas 837) says he reads the
  word as תַּאֲוָתִי, "my desire", contracted (*sicut Esa. 43*), *Adde quod vertit vetus interpres, Desiderium*. The legal
  image (Job signs his defence) is lost; the wish that God answer him stays.
  **Apply (only if accepted against the recommendation):** `Job.31.35` la: `mea quidem cupiditās est,` → `mea quidem cupiditās\f + \fr 31:35 \ft Hebraicē הֶן־תָּוִי, ‘ecce signum meum’; Castelliō ‘cupiditās mea’ legit, ut Vulgāta ‘dēsīderium’.\f* est,`
- **26:12** *Cujus vī dissilit mare, cujus prūdentiā altum percellitur*: the Hebrew מָחַץ רָהַב, "he shattered **Rahab**" (the
  BSB and the NRSVue, no note), the sea monster; Castellio's *altum*, "the deep", keeps the sense of the half-line. The
  same as reader A's 9:13, left out there; if Nathan accepts 9:13, this follows.
  **Apply (only if accepted against the recommendation):** `Job.26.12` la: `cujus prūdentiā altum percellitur.` → `cujus prūdentiā altum\f + \fr 26:12 \ft Hebraicē מָחַץ רָהַב, ‘percussit Rahab’, bēluæ marīnæ nōmen, ut 9:13.\f* percellitur.`
- **22:20** *quippe quī fuerint ex rērum nātūrā sublātī*: the Hebrew קִימָנוּ, "our adversaries", the righteous speaking (the
  BSB "Surely our foes are destroyed", the NRSVue the same). Castellio's margin, 1738's footnote d) on *fuerint*, says so:
  *Per tertiam personam transtuli, vt postulat sententia, et Græcus habet ac Latinus interpres, quum tamen in Hebræo sit
  prima* (1573, canvas 365; 1554 *h. Per ter-*, canvas 314). One of the few places he says he left the Hebrew; but the
  sense is the same (the wicked are cut off, and the good rejoice).
- **41:9** *adeōque spēs tua fallāx erit*: the Hebrew תֹחַלְתּוֹ, "his hope" (the BSB "hope of overcoming him", the NRSVue
  "Any hope of capturing it", "Heb *of it*"). His 1573 annotation (canvas 373; 1554 canvas 838) explains it: *In
  Hebræo est, Spes eius. Sed cum prius usus esset secunda persona pro quauis … volui obscuritatem euitare*. The sense
  as the moderns'.
- **33:23–24** *sēsē invēnisse multam*: *multa*, a penalty, for the Hebrew כֹפֶר "ransom" (both modern Bibles "I have found
  a ransom"); 1738's margin x) *sibi illa hominis correctione satisfactum dicens*. A reader might take *multam* for
  "much", but nothing in the line lets it agree. The sense (God accepts a satisfaction) near the Hebrew's.
- **34:36** *Volō Jōbum eōusque exercērī, dum recantet apud hominēs improbōs*: the Hebrew עַל־תְּשֻׁבֹת בְּאַנְשֵׁי־אָוֶן, "for
  answering like wicked men" (the BSB, the NRSVue), read as "until he recants". Elihu's wish stands; its reason
  changes.
- **42:4** *Audī, quæsō, quæ ego dīcam, et mihi, quæ ex tē scīscitābor, expōnitō*: both modern Bibles add "You said", making
  Job quote God's words of 38:3 and 40:7; the Hebrew has no "you said", and Castellio, as the KJV, gives the words to
  Job. A construal the Hebrew allows.
- **33:6** *Ecce mē prō Deō, sīcutī postulābās*: the KJV's "I am according to thy wish in God's stead", against the BSB's
  "I am just like you before God" and the NRSVue's; the second half (*cum et ipse sim ex lutō fictus*) and 1738's margin
  s) (*homo sum vt et tu …*) keep the moderns' sense.
- **31:18** *ac nōn mēcum adolēvit misericordia, eamque ex uterō meæ mātris ēdūxī*: the Hebrew's "he" and "her" (the
  orphan, the widow; the NRSVue "Heb *him*", "Heb *her*") read as mercy, with the Vulgate (*crevit mecum miseratio*). Job's
  lifelong compassion either way.
- **24:22** *trahuntque generōsōs vī suā*: the Hebrew "he" (the NRSVue "God", "Heb *he*"; the BSB "God"), read as the
  wicked. Part of 24:18–24, which the moderns' readings of the Hebrew divide.
- **27:8** *quī quæstum fēcerit*: the Hebrew יִבְצָע, "gain" (the KJV "though he hath gained"), where both modern Bibles have
  "is cut off". The hope of the godless is gone in each.
- **The numbers** (the tool's candidates): 33:14 (above, item 2), 33:29 *nōn parum sæpe* (the Hebrew's "two or three
  times", rounded), 40:5 *semel locūtus … nec idem amplius iterābō* (once … twice), 42:12 (the flocks: *quattuordecim
  bālantum mīllia, camēlōrum sex mīllia, mīlle boum juga, et mīlle asinās*, all as the Hebrew; the tool counted "four"
  and "ten" of fourteen apart), 42:13 *septem fīliōs et trēs fīliās* (as the Hebrew's שִׁבְעָנָה, an odd form the tool did
  not count). 42:16 *centum quadrāgintā* and *ad quārtum genus*: as the Hebrew.

## F. Considered and left out

- **The verse readers' flags**, besides the items above: 22:30 *Regiōnem līberat innocēns* (the KJV's "island of the
  innocent"; the NRSVue "Meaning of Heb uncertain"); 26:5–6 *mānēs … orcus … Plūtō* and 28:22 *Plūtō lētumque* (the
  dead, Sheol, Abaddon: classical vocabulary, as A's *phœbus* at 9:7); 26:13 *teretem … anguem* (an animal); 28:21 and
  35:11 *āereīs / āeriīs volucribus* (a form, not a note: both mean "of the air", Gaffiot's *āĕreus* and *āĕrius*; the two
  places should match, as r8 asked); 30:4 *juniperinis rādīcibus* (a plant); 31:26–27 (the sun and moon kissed from the
  hand: as the Hebrew); 31:40 *Hāctenus Jōbī sermō* (the Hebrew's תַּמּוּ דִּבְרֵי אִיּוֹב, printed by every Bible; 1573 and 1554
  print it in the text too); 33:24 (above); 34:31 (in the NRSVue's uncertain 34:29–33); 36:14 *inter effēminātōs* (the
  Hebrew's קְדֵשִׁים, the NRSVue's note); 36:33 (uncertain); 37:22 *veniente ā septentriōnibus aurō* (the Hebrew's "gold",
  as the moderns' "golden splendor"; 1738's margin e) *aureo sereno*); 38:7 *ūniversōque dīvōrum genere* (the sons of
  God, as A's 1:6); 38:11 *pōnet* (a form); 38:31–32 *Vergiliārum, Ōrīōnis, Lūciferum, Arctūrum* (stars named
  classically; Mazzaroth unknown, the BSB "the constellations"); 39:9–10 *ūnicornis* (the wild ox: an animal, the
  Vulgate's and the KJV's unicorn); 39:13 *strūthiocamēlī … cicōniæ* (uncertain); 40:19 (as the BSB); 41:25 *formīdant
  dīvī* (the Hebrew אֵלִים, the NRSVue's "the gods").
- **The NRSVue's uncertain passages and conjectures** (§3): 22:30, 24:11, 29:24, 30:13, 30:24, 31:31, 34:23, 34:29–33
  (including 34:30, where Castellio's *Quī facit, ut rēgnet spurcus homō* says the opposite of the moderns), 35:15,
  36:27, 36:33, 37:7, 38:14, 38:36, 39:13, 39:18, 40:24, 41:15. In each Castellio's Latin was read beside the BSB: where
  he differs from both it is his construal of a hard line.
- **His construals that keep the sense or that the context sets right**: 22:18 (as 21:16), 23:6–7, 24:1 *Cūr … nōn sunt
  occultāta tempora* (his 1573 annotation), 24:12, 24:18, 24:21, 25:2, 27:15, 27:22 (*Deus* supplied, the NRSVue's "Or
  *He*"), 28:3–4 (mining read through Pliny, his annotation on 28:1), 29:4 *vērīs* (his annotation: the Hebrew has
  winter), 29:18 *arēna* (the BSB's sand), 30:11, 31:33 *sīcut Ādamus* (the BSB's; the NRSVue "as others do"), 32:3,
  34:13, 34:17 (his annotation on the verb), 36:5, 36:18 *multæ*, 36:30 (his annotation), 37:24, 38:13–14 (his
  annotation), 39:16.
- **Names**: the names reader's (`names.md`); none in 22–42 changes who did what. 32:2 *ex cognātiōne rāmiā* (Ram as an
  adjective) and 42:14's daughters are the names reader's.

## G. 1738's footnotes and asterisks in 22–42 (recommended: none printed)

**Decision:**

**The footnotes are 1573's margins.** 1738 prints 122 lettered footnotes in chapters 22–42 (leaves 632–646, s) on 632 to
c) on 646). Against 1573's hOCR margins (canvases 364–374; parts of some cut or garbled by the OCR) every one legible
matches, word for word with 1738's spelling and the letters run anew per page: for example 22:20 d) *Per tertiam
personam …* (1573 *[Per tertiam] persona[m] tra[n]stuli, vt pa[stulat senten]tia, & Græc[us] habet ac La[tinus
inter]pres, cùm ta[men in He]bræo sit pri[ma]*), 22:24 e) *tantum auri et Ophiris (id erat aurum præstantissimum)
habebis, vt id humi ponas aceruatim*, 23:7 h) 1738 *inontem*, 1573 *[in]sontem* (1738's misprint, kept in the printed
text), 26:2 z), 27:3–5 c) d), 28:18 i) k), 29:6 m), 30:1 q), 30:18 u) y), 30:22 c), 31:26 h), 31:35 l), 32:9–13 q) r),
33:4 s) (*homo sum vt et tu …*), 34:20 g) *diuinitus, nulla vi extrinsecus adhibita*, i) on leaf 641 *vt ita populum
multet* (1573 *multet* too: not 1738's slip for *mulctet*), 36:14 s), 36:21 y) *Vide cap. 34*, 38:2–7 a)–i), 38:31 m) *veris
amœnitatem, quæ fit per Vergilias*, 39:6 o), 39:13 p) *vt struthiocamelus formosior, sic ciconia sapientior est*,
40:13 u), 40:19 x), 41:8 z), 42:3 c) *te prudenter orbem regere negat* (1573 *b te pruden-ter orbem re-gere negat*,
page image). About eighty compared; no difference but spelling. 1738 leaves out three kinds of 1573's margin: the
**cross-references** (*Psal.107.41* by 22:19; *Psal.147.9* by 38:41; *Iere.50.44* by 41:10), the **topic heads** of God's
speeches (*Terræ creatio*, *Mare*, *Matutinum*, *Grando*, *Glacies*, *Pruina*, *Sidera*, *Hominis ingenium*, *Leæna*,
*Corui*, *Rupicapra*, *Ceruæ*, *Onager*, *Unicornis*, *Struthiocamelus*, *Ciconia*, *Aquila*, *Elephas*, the hOCR's
spellings normalized), and nothing else. 1554 has the same margins (*d. morbi* at 30:18, canvas 316; *Elephas*, canvas
320; *h. Per ter-*, canvas 314).

By kind, as in 1–21: almost all **glosses on the sense** (24:16 t) *interdiu dormit, sub noctem … surgit ad
latrocinandum*, 30:22 c), 36:14 s) *nam libido mortem accelerat*); some **say who is meant** (z) *Deo* on leaf 637, 32:9 q)
*vos*, and a) on leaf 646, *homines primarii*, which by its place glosses 41:25 *dīvī*, the Hebrew's אֵלִים: Castellio's
"gods" meant as the mighty, as the BSB's "the mighty"); a few **in God's defence** (38:2 c) *si volet cum Deo disputare homo, conficietur*, 38:7 f) *Deus
metuendus est, non cum eo disputandum*). None doctrinal in the way of 19:25–27's. **Recommendation (Claude):** print
none, as in 1–21 and the books before.

**The asterisks are 1573's Annotationes, and there are more than the transcription lists.** 1573 prints fifteen
annotations in 22–42, each after its chapter under *ANNOTATIO*/*ANNOTATIONES* (canvases 366–374), with these lemmas:
24:1 *Cur ab Omnipotente non sunt, &c.* (God's "days" are his deeds; the wicked prosper and die quickly, Ps 73), 24:18
*Celeres sunt in humore* (the wicked like rushes, quickly gone, which is their happiness), 27:8 *Quid enim sperandum erit
simulatori* (the righteous keep hope, the wicked none), 28:1 *Est* (the chapter's argument, wisdom sought in the mind,
not in mines, with Pliny 33.4, 34.1, 33.6 explaining the mining), 28:11 *Ex lacrima perscrutantur fluuios*, 29:4 *Qualis
eram mei veris tempore* (the Hebrew has winter; spring's first part, as Matt 24), 30:13 *Cui nullus subueniat* (a
Hebrew form explained: *למי sicut Gen. .. positum est pro לי, interposita litera*, as the hOCR reads it), 31:35 *Mea quidem cupiditas est* (§E), 33:12 *Si maior est homine Deus* (God gives no account;
*semel quod pronunciauit, non iterat*: §B), 34:17 *Fierine potest, vt qui, &c.* (the verb "bind up, heal", Greek
θεραπεύειν), 36:30 *In quas quidem suum lumen explicans maris radices tegit* (1573's 36:29: clouds hiding the light),
38:13 *Et ab ea disiiciantur impii* (the wicked shun the day, as 24:16–17), 40:17 *Ramosis summæ caudæ neruis* (the
trunk), 41:9 *Adeoque spes tua sit fallax* (the person changed, §E), 42:13 *Habuit et septem filios, et tres filias* (the
children were not doubled like the flocks, since the first ones still live with God: *latere mysterium resurrectionis
… Hanc rem me docuit Italus quidam*). 1554 prints the same annotations at the end of its volume (31:35 at canvas 837,
40:17, 41:9 and 42:13 at 838, hOCR).

The transcription lists ten asterisks in 22–42 (24:1, 24:18, 28:1, 28:11, 29:4, 31:35, 33:12, *ramosis*, *adeoque*,
42:13). Looked at on the page: **34:17** (leaf 640, *\*Fierine potest*), **36:30** (leaf 642, *\* in quas quidem*) and
**38:13** (leaf 643, *\*et ab ea disiiciantur*) have asterisks the readers did not list; **27:8** (leaf 635, *Quid enim
sperandum*) and **30:13** (leaf 637, *cui nullus subueniat*) show none, but both lines begin in the photograph's
gutter, where an asterisk may be lost. And the *adeoque* asterisk stands at **41:9** (*\*adeoque spes*, leaf 645 column
1, 1738's 40:28), not at 40:23 (*adeoque flumen*, no asterisk), where r10's report puts it; *ramosis* is 40:17 (*\*
ramosis*, leaf 645 column 0). So 1738 marks thirteen of 1573's fifteen annotations, perhaps all fifteen. For
`../job1-42-transcription.md`'s list (no text changes: asterisks are not printed). The edition prints no asterisks.

## H. For `docs/editions.md`: Job in 1573 and 1554, from this pass

All from the 1573 hOCR (canvases 364–374) and two page images (canvases 373, 374), the 1554 hOCR of canvases 314–321 and
835–838 and its search API, and 1738's pages where said; otherwise unverified on the page.

- **1554 (Basel, Oporinus)** prints Castellio's **preface to Job** (*IN IOBVM*, beginning *Qui hanc Iobi narrationem et
  disputationem fictam esse putant, id mihi nulla ratione facere uidentur*, with the margin *De Iobi libro*) at the end
  of the volume, at the head of Job's annotations (canvas 835, right column, after the annotations on Esdras and
  Nehemiah): the same text as 1573's *IN IOBVM PRAEFATIO* at the head of the book (reader A, canvas 355; not compared
  word for word). This answers reader A's open question: the preface is Castellio's own, from his lifetime, and 1573
  moved it, with the annotations, from the end of the volume into the book. Whether 1554 has the *Argumentum in totum
  Iobum* was not checked.
- **Annotationes**: 1573 has fifteen in Job 22–42 (§G), after the chapters they comment, so 23 in the whole book (A's
  eight in 1–21); 1554 has them at the end of the volume (canvases 835–838). The one on 42:13 ends *Hanc rem me docuit
  Italus quidam* (1573 canvas 374, 1554 canvas 838): an Italian taught Castellio that Job's children were not doubled
  because the first ten still lived. The 41:9 annotation and the 22:20 margin are two places where Castellio says he
  left the Hebrew's person, to follow the sense (22:20 with the Greek and the Vulgate).
- **Margins**: 1573 has lettered glosses (all in 1738 as footnotes), a few cross-references (Ps 107:41, Ps 147:9, Jer
  50:44 in 22–42) and, in God's speeches (38–41), topic heads naming each creature (*Leæna*, *Corui*, *Rupicapra*, …,
  *Elephas*); 1554 has them too (*Elephas*, canvas 320). 1738 prints only the glosses.
- **Readings** (in 22–42): **36:12** 1554 and 1573 *armis*, 1738 alone *annis* (§D 1); **39:12** *ſata* in 1554, 1573
  and 1738 alike (page images for 1573 and 1738), misread *fata* by Wikisource and the 1738 vote (§D 3); 33:14 *iterare
  nescit*, 34:9 *cursu contendat*, 30:18 *tunicæ ora circum[cingit]*, 40:15 *elephas*, 41:1 *balænam*, 42:11 *quessitas*,
  28:18 *gabis* in 1554 as in 1573 and 1738; **42:3** 1573 *Qui* with a note call (page image), not the hOCR's *Quia*.
  1554's text of Job 22–42: canvases about 314–321 (22:20's margin on 314, 28:18 and 30:18 on 316, 33:14 on 317, 34:9
  and 36:12 on 318, 39:12, 40:15 and 41:1 on 320, 42:11 on 321).
- **1738** (Leipzig) keeps the places of 1573's annotations with bare asterisks: at least thirteen of the fifteen in
  22–42 (§G).
