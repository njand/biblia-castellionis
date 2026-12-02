# Proverbs 16–31: light notes (Old Testament search), reader B

Built 2026-12-02 in phase 2 of decision 85 (PLAN.md §4), beside `propose`, by `notes-brief.md`, the process in
`../ot-notes-process.md` (decisions 1A–4A) and decision 88's wider bar, on the model of Job's notes readers
(`../job1-42-phase2/notes-b.md`) and Esther's notes (`../esth1-10-phase2/notes.md`). Kind A when the NRSVue and the BSB
both leave the Hebrew for an ancient version and Castellio keeps it; kinds B and C where his reading or his text departs
from the Hebrew against the NRSVue, the BSB and the Hebrew agreeing, and nobody calls the passage uncertain; under
decision 88, a word that could confuse; and, under the brief, a note for each of Castellio's Greek additions, whose
*G.*, *L.*, *H.* the draft drops (`../prov1-31-draft-fixes.md` §2). Chapters 16–31 in the KJV's numbering. Latin quoted
from `text/draft/PRO.preview.usfm` (rebuilt after the verse readers' merge); the Apply lines are checked against it
(`python -m pipeline review check data/review/prov1-31-phase2/notes-b.md --to text/draft/PRO.preview.usfm`; the result
is at the end of the yield paragraph). Note wording checked with `pipeline latin macron-check` (one word to check,
*Hebraicē*, as the settled notes have it; unknown to the tool: *Castelliō*, and *Græcō*, *Hebræō*, which it knows only
spelled with *ae*). The form of the Greek additions' notes is the settled one: *Castelliō ex Græcō addit, ut Vulgāta;
Hebraicē nōn est.* where his *G. L.* marks a reading the Vulgate has too (1 Samuel's notes, in `text/`), with Esther's
parenthesis where the versions number the verse otherwise. Reader A's `notes-a.md` did not exist when this was written,
so its wording could not be matched: the two should agree before the edition summary.

**Sources read:**
- `../prov-notes-candidates.md` (`python -m pipeline notes Prov`): in 16–31 the BSB *against MT* 25:22, *with MT* 26:23,
  *other* 22:8, 24:5; the numbers 17:6, 20:29, 24:22, 27:3, 30:15, 30:18, 30:21, 30:24, 30:29; no short verse;
  Castellio's marks at 17:16, 22:9, 23:30, 24:16, 24:22, 25:10, 25:22, 27:21.
- **Every BSB footnote** of 16–31, from `sources/parallel/bsb/files/21-PROengbsb.usfm` (43; besides the candidates,
  only "Or", "Hebrew" and "Literally" notes, none naming a version but 22:8, 24:5, 25:22, 26:23).
- **The NRSVue** (Bible Gateway, read 2026-12-02, not stored), all footnotes of chapters 16–31, in four passes (16–19,
  20–23, 24–27, 28–31) and a second pass of 16–17 that found the same two: 16:30 (Gk Syr Vg Tg: Heb *to plan*), 17:7
  (Or), 18:1, 18:19, 18:24 (×2), 19:7, 19:19, 19:27 (uncertain or Cn), 20:28 (Gk), 21:6, 21:20, 21:21, 21:26 (Gk),
  21:29 (Or), 22:14 (Heb), 22:17 (Cn Compare Gk), 22:20 (Cn), 23:1, 23:3, 23:7 (uncertain), 23:11, 23:26, 23:27,
  23:34 (uncertain), 23:35 (Gk Syr Vg Tg), 24:5 (Gk), 24:21 (Gk), 25:8 (Cn), **25:20 (two: "Gk: Heb …", and "Gk Syr Tg:
  Heb lacks *Like a moth … human heart*")**, 26:10 (uncertain), 26:23 (Cn; Gk), 27:9 (Gk), 27:13 (Vg), 27:16
  (uncertain), 27:17, 27:21 ("Heb lacks *is tested*"), 28:2, 28:18 (Syr), 29:21 (Vg: uncertain), 29:24 (uncertain),
  29:25, 30:1 (uncertain), 30:3, 30:28, 30:31 (uncertain), 31:4 (Cn), 31:8. The small model that reads the page for me
  may have missed a note; the verses below were read in full in the BSB, the KJV and the Latin.
- **Every verse of 16–31** read in the preview against the KJV, the BSB and the Clementine Vulgate, and the verses below
  against the WLC and Brenton's Septuagint (`sources/parallel/`; Brenton's file `lxx/files/21-PROgrcbrent.usfm` for
  his lettered verses, since `lxx/Prov.tsv` runs in the Greek's own numbering). The NET was not read.
- The verse readers' "for the notes reader" lists (`r5.md`–`r8.md`), `STATUS.md`, `../prov1-31-transcription.md` (§ For
  phase 2 and the table of additions), `../prov1-31-draft-fixes.md`, `../prov-orig-fixes.md`.
- **1738's 140 footnotes** in 16–31 (the `%` rows of `data/witnesses/read-1738/Prov1-31.tsv`, leaves 729–741, from *a)*
  on 729 to *b)* on 741) and the asterisk at 24:16 (§G).
- **1573** (Basel, Perna; MDZ bsb10141277): the hOCR of canvases 432–439 (cached in `sources/mdz-1573/`), margins and the
  one *ANNOTATIO*; **two page images** looked at (canvas 436, 24:16 and its annotation; canvas 435, 23:30–31 and the
  margin *k*). **1554** (Basel, Oporinus; MDZ bsb10196330): the hOCR of canvases 373–380 (fetched to
  `sources/mdz-1554/`; reader A cached 365–373), 838–842 (the annotations after Job), the MDZ search API, and **two page
  images** (canvas 377: 24:16, `z377-24_16.jpg`; 25:7–8, `z377-25_7-8.jpg`). §F.

The yield is **7 notes proposed in 16 chapters** (0.44 a chapter), all for Castellio's Greek additions (kind C): 17:16,
22:9, 23:30, 24:22, 25:10, 25:22, 27:21. The eighth marked place, 24:16's *in diē*, is two words in a line, not found in
Brenton's Greek or the Clementine Vulgate, and does not change the sense: recommended left out, with an Apply ready (§A,
end). No note of kind A, B or decision 88 passes in 16–31: the places the moderns read otherwise are disputed (the NRSVue
calls them uncertain or emends: 18:1, 18:19, 18:24, 19:19, 19:27, 22:20, 23:7, 26:10, 26:23, 27:16, 29:21, 29:24, 30:1,
30:31), or Castellio keeps the Hebrew where the NRSVue alone leaves it, or his construal keeps the sense (§C, §E). **1554
has no annotations on Proverbs** (its Psalms annotations run straight into *IN ECCLESIASTEM*, canvas 842), and **1573 has
one, on 24:16** (§F, §G). Check result: `7 ok` for the proposed notes; the "only if" line (24:16), which the tool does
not parse in that form, checked on a scratch copy as a plain Apply line: `1 ok`.

## A. Castellio's Greek additions (kind C)

**Decision:** accept (Nathan, 2026-12-02, "Accept all, settle", `prov1-31-edition.md` point 2)

Each addition stands where Castellio set it, inside the KJV verse it follows (`../prov1-31-transcription.md`, point 2;
Nathan's rule for Esther), and the draft drops his marks (`../prov1-31-draft-fixes.md` §2), so the reader of the edition
cannot tell these lines from the Hebrew's. In each, the Hebrew (WLC), the KJV, the BSB and (except 25:22's) the NRSVue
have nothing of it. All eight places carry the marks in **1554, 1573 and 1738** alike (canvases and leaves below; 1554
and 1573 from their hOCR, 23:30 in 1573 from the page image): they are Castellio's own, from his lifetime edition,
except 24:16's *in diē*, which 1554 lacks (§F). His 1554 preface says what the marks mean (canvas 7, search API): what
he found in the Greek or the old Latin version of a book extant in Hebrew, and not in the Hebrew, *id interseruimus, &
græca prænotauimus litera G. latina autem litera L. aut utraque*, with *H.* for the return to the Hebrew.

**Why they pass**: the brief, and Nathan's Esther (`../esth1-10-edition.md` point 2: a note for each Greek addition) and
the settled notes of 1 Samuel (*‘…’ Castelliō ex Græcō addit, ut Vulgāta; Hebraicē nōn est.*): a reader comparing a
modern Bible would otherwise take these lines for the Hebrew's. Each is a whole proverb or more, with its own sense, not
a word. **Recommendation (Claude): accept all seven.**

1. **17:16** *Quī altam facit domum suam, quærit ruīnam: et quī disciplīnam dētrectat, incidet in mala.* Brenton's
   17:16a ὃς ὑψηλὸν ποιεῖ τὸν ἑαυτοῦ οἶκον, ζητεῖ συντριβήν· ὁ δὲ σκολιάζων τοῦ μαθεῖν, ἐμπεσεῖται εἰς κακά; the Clementine
   Vulgate's 17:16 has it (*Qui altum facit domum suam quærit ruinam, et qui evitat discere incidet in mala*). *G. L.* …
   *H.* in 1554 (canvas 373), 1573 (canvas 433, its verse 17) and 1738 (its 17:17, *H.* opening 17:17).
   **Apply:** `Prov.17.16` la: `dētrectat, incidet in mala.` → `dētrectat, incidet in mala\f + \fr 17:16 \ft ‘Quī altam … in mala’ Castelliō ex Græcō addit, ut Vulgāta; Hebraicē nōn est.\f*.`

2. **22:9** *Victōriam honōremque parit, quī dōna dat: sed īdem animam aufert accipientium.* Brenton's 22:9a νίκην καὶ τιμὴν
   περιποιεῖται ὁ δῶρα δοὺς, τὴν μέντοι ψυχὴν ἀφαιρεῖται τῶν κεκτημένων; the Vulgate's 22:9 has it (*Victoriam et honorem
   acquiret qui dat munera; animam autem aufert accipientium*). *G. L.* … *H.* in 1554 (canvas 375), 1573 (canvas 435,
   its verse 10) and 1738 (its 22:10). The BSB's 22:8 note gives the Greek's other line there (22:8a, "God blesses a
   cheerful and generous man"), which Castellio does not add.
   **Apply:** `Prov.22.9` la: `sed īdem animam aufert accipientium.` → `sed īdem animam aufert accipientium\f + \fr 22:9 \ft ‘Victōriam … accipientium’ Castelliō ex Græcō addit, ut Vulgāta; Hebraicē nōn est.\f*.`

3. **23:30** *Nōlīte vīnō inēbriārī, sed cum bonīs virīs et sē probē gerentibus, cōnsuētūdinem habēte ac versāminī.* The end
   of Brenton's 23:30, μὴ μεθύσκεσθε ἐν οἴνοις, ἀλλὰ ὁμιλεῖτε ἀνθρώποις δικαίοις καὶ ὁμιλεῖτε ἐν περιπάτοις; not in the
   Vulgate; marked *G.* only. Inside it Castellio marks *H.* … *G.* round ***et sē probē gerentibus***, and his margin says
   why: 1573 *k Hoc in Hebræo parum aptè positũ, interposui Græco* by those words (canvas 435, page image), 1554 the same
   (canvas 376, hOCR *Hoe in … positu, inter-*), 1738 footnote *f)* (leaf 734). The words render the Hebrew's 23:31
   בְּמֵישָׁרִים ("in uprightness", the KJV's "aright", of the wine going down), which he moved into the Greek's sentence.
   1554 (canvas 376), 1573 (canvas 435, its verse 31) and 1738 (its 23:31) the same. The note says both.
   **Apply:** `Prov.23.30` la: `cōnsuētūdinem habēte ac versāminī.` → `cōnsuētūdinem habēte ac versāminī\f + \fr 23:30 \ft ‘Nōlīte … versāminī’ Castelliō ex Græcō addit, ‘et sē probē gerentibus’ ex Hebræō 23:31 hūc trānsferēns; Hebraicē hīc nōn est.\f*.`

4. **24:22** *Præcepta servāns fīlius erit extrā perniciem, … Mea dicta, fīlī, reverētor, iīsque admissīs mōrēs corrige.*
   (ten lines in the preview): Brenton's 24:22a–f, all six (22a Λόγον φυλασσόμενος υἱὸς ἀπωλείας ἐκτὸς ἔσται … 22f τοὺς ἐμοὺς
   λόγους υἱὲ φοβήθητι, καὶ δεξάμενος αὐτοὺς μετανόει; the transcription's table says 22a–e, but Brenton letters six). The
   Clementine Vulgate has only the first line, and elsewhere: at the end of its 29:27, *Verbum custodiens filius extra
   perditionem erit*. Marked *G.* only, closed by *H.* after *corrige*, in 1554 (canvas 377), 1573 (canvas 436, its
   verses 23–26) and 1738 (its 24:23–26). The longest addition in the book: the king's tongue a sword "not of flesh".
   **Apply:** `Prov.24.22` la: `iīsque admissīs mōrēs corrige.` → `iīsque admissīs mōrēs corrige\f + \fr 24:22 \ft ‘Præcepta … corrige’ Castelliō ex Græcō addit (Septuāgintā 24:22a–f); Hebraicē nōn est.\f*.`

5. **25:10** *Grātia et amīcitia dēfendunt, quās tibi comparā, nē fīās īnfāmis.* Brenton's 25:10a χάρις καὶ φιλία ἐλευθεροῖ, ἃς
   τήρησον σεαυτῷ, ἵνα μὴ ἐπονείδιστος γένῃ (and a further clause Castellio does not render); the Vulgate's 25:10 has it
   (*Gratia et amicitia liberant: quas tibi serva, ne exprobrabilis fias*). *G. L.* … *H.* in 1554 (canvas 377), 1573
   (canvas 436, its verse 11, *H.* opening 12) and 1738 (its 25:11, *H,* opening 25:11).
   **Apply:** `Prov.25.10` la: `nē fīās īnfāmis.` → `nē fīās īnfāmis\f + \fr 25:10 \ft ‘Grātia … īnfāmis’ Castelliō ex Græcō addit, ut Vulgāta; Hebraicē nōn est.\f*.`

6. **25:22** *Ut tinea pannum et terēdō lignum, sīc hominis trīstitia mentem lædit.* Brenton's **25:20a** ὥσπερ σὴς ἐν ἱματίῳ
   καὶ σκώληξ ξύλῳ, οὕτως λύπη ἀνδρὸς βλάπτει καρδίαν; the Vulgate's **25:20** (*Sicut tinea vestimento, et vermis ligno, ita
   tristitia viri nocet cordi*). Castellio sets it after 25:22, not after 25:20 where both versions have it (r7; the
   aligners kept it there, `../prov1-31-transcription.md`). *G. L.* in 1554 (canvas 377), 1573 (canvas 437, its verse 24)
   and 1738 (its 25:24), with no *H.* after it in any (1573's next verse *25 Vt aquilo* unmarked, hOCR). The **NRSVue
   prints the line in its 25:20** ("Like a moth in clothing …", footnote "Gk Syr Tg: Heb lacks"), the BSB not: so a
   reader may meet it in a modern Bible, two verses earlier. The note gives the place.
   **Apply:** `Prov.25.22` la: `sīc hominis trīstitia mentem lædit.` → `sīc hominis trīstitia mentem lædit\f + \fr 25:22 \ft ‘Ut tinea … lædit’ Castelliō ex Græcō addit, ut Vulgāta (Septuāgintā et Vulgāta 25:20); Hebraicē nōn est.\f*.`

7. **27:21** *Improbī mēns sceleribus, proba mēns scientiæ studet.* Brenton's 27:21a καρδία ἀνόμου ἐκζητεῖ κακὰ, καρδία δὲ εὐθὴς
   ζητεῖ γνῶσιν; the Vulgate's 27:21 has it (*Cor iniqui inquirit mala, cor autem rectum inquirit scientiam*). *G. L.* …
   *H.* in 1554 (canvas 378), 1573 (canvas 437, its verse 23, *H.* opening 24) and 1738 (its 27:23, *H.* opening 27:22).
   **Apply:** `Prov.27.21` la: `proba mēns scientiæ studet.` → `proba mēns scientiæ studet\f + \fr 27:21 \ft ‘Improbī … studet’ Castelliō ex Græcō addit, ut Vulgāta; Hebraicē nōn est.\f*.`

**Recommended left out: 24:16 *in diē*** (*Nam licet septiēs in diē cadat jūstus, resurgit*). 1738 prints *septies G. L. in
die H. cadat* (leaf 735, phase 1), and 1573 the same (canvas 436, page image: *Nam ª licet ſepties G. L. in die H. cadat
iuſtus*). But **1554 has no *in die*** (canvas 377, page image: *Nam ª licet ſepties cadat iuſtus, reſurgit: cùm impij
corruant in malum.*): it came in after 1554, in 1556 (Castellio's last lifetime edition, not checked) or for 1573. Neither
Brenton's Greek (24:16 Ἑπτάκις γὰρ πεσεῖται δίκαιος καὶ ἀναστήσεται) nor the Clementine Vulgate (*Septies enim cadet
justus, et resurget*) has "in a day"; where the *G. L.* reading came from was not found. "Seven times a day" against
"seven times" changes nothing that happens or what is said of God; the *G. L.* claim cannot be checked; the brief's other
small additions (reader A's 3:28, 4:10, 9:6) are clauses with a sense of their own, this a phrase. If Nathan wants every
marked reading noted:
**Apply (only if accepted against the recommendation):** `Prov.24.16` la: `septiēs in diē cadat` → `septiēs in diē\f + \fr 24:16 \ft ‘in diē’ Castelliō addit; Hebraicē nōn est.\f* cadat`

## B. Kinds A, B and decision 88: none proposed

Read for each verse of 16–31. Kind A needs the NRSVue and the BSB both leaving the Hebrew for a version: in 16–31 the BSB
does so only at 25:22 ("LXX", for its own "in so doing", not a reading Castellio has or lacks). The NRSVue's "Gk" readings
(16:30, 20:28, 21:6, 21:20, 21:21, 21:26, 23:35, 24:5, 24:21, 25:20, 26:23 *smooth*, 27:9, 28:18 Syr) the BSB does not
follow; at 16:30 (*comminīscitur*), 21:6 (*mortem quærentium*), 21:20 (*unguenta*), 21:21 (*vītam, līberālitātem, et
glōriam*), 24:5, 24:21 (*cum incōnstantibus*), 27:9 and 28:18 (*semel cadet*) Castellio has the Hebrew with the BSB. No
name in 16–31 changes who did what (30:1 and 31:1 are the names reader's; 25:1 *Ezechiæ* is draft fix §4.1).

## C. Places near the bar (recommended left out)

- **22:20** *Nīmīrum præscrībō tibi magnopere cōnsīderātē atque scītē*: the BSB's "thirty sayings" (note "Or *excellent
  sayings* or *three times*"), the NRSVue's "thirty sayings" ("Cn: Heb *in the past* or *noble*"); the Hebrew's
  Kethiv שלשום ("formerly"), Qere שָׁלִישִׁים. Castellio's *magnopere* is the KJV's "excellent things" (the Vulgate
  *tripliciter*). The moderns head 22:17–24:22 "Thirty Sayings of the Wise", and Castellio has no thirty; but the
  number is a conjecture, as the NRSVue says (§3: no note). 1554 *magnopere* (canvas 375, hOCR), 1573 the same (canvas
  435). The closest left out.
- **21:12** *Moderātus ergā genus impium jūstus impiōs dēturbat in malum*: "the just man, moderate toward the wicked
  house, throws the wicked down into evil". The Hebrew צַדִּיק, "a righteous one": the BSB "The Righteous One" (God; note
  "Or *The righteous one*"), the NRSVue "The Righteous One" (no footnote), the KJV "The righteous man … but God
  overthroweth". 1738's footnote *f)* (leaf 733, 1573's margin) says how he reads it: *dum iniuriam non persequitur, fit, vt
  illos puniat Deus*. Who overthrows the wicked changes, but the BSB itself gives Castellio's reading as its alternative:
  the moderns divided.
- **19:19** *Tardus ad bīlem damnum faciet: nam sī sīveris ēvādere, iterandum tibi erit*, "one slow to anger does harm"
  (1738's footnotes *f)* *ad puniendum filium*, *g)* *impunitum*, *h)* *iterum peccabit, et tibi puniendus erit*: he reads
  it with 19:18, the father slow to punish his son). The Hebrew's Kethiv גרל־חֵמָה is unknown, the Qere "great of
  wrath": the BSB "A man of great anger", the NRSVue "A violent-tempered person" with "Meaning of Heb uncertain". Nearly
  the opposite, but uncertain (§3). 1554 *Tardus ad bilem* (canvas 374, hOCR).
- **20:25** *Dētrīmentōsum est hominī vorāre sacrum, deinde vōta quærere*: the KJV's "devoureth that which is holy, and
  after vows to make enquiry" (the Vulgate *devorare sanctos*); the BSB "to dedicate something rashly, only later to
  reconsider his vows" (no note), the Hebrew יָלַע קֹדֶשׁ "to say rashly, Holy!". Sacrilege against a rash vow; but the
  verse warns against careless dealing with what is vowed either way.
- **27:17** *Ut ferrum ferrō, sīc hominēs aliī aliīs conjunguntur*: Castellio reads יָחַד ("is joined") where every modern
  Bible and the KJV have "sharpens" (the BSB's note "Hebrew *sharpens the face of another*"); 1738's footnote *k)*
  *arctissima amicitiæ coniunctio*. A famous proverb reads otherwise; no plot or doctrine moves.
- **18:8 = 26:22** *Calumniātōris verba sunt quasi sē ipsum ferientis*: the rare כְּמִתְלַהֲמִים, "like choice morsels" (BSB,
  NRSVue), the KJV's "as wounds"; Castellio's "as of one striking himself". The meaning of a rare word.
- **24:16** *in diē*: §A, end.

## D. For Claude and the draft fixes (not notes)

1. **25:7** *quam ut tē apud prīncipem dējicī cernās ipse oculīs*: **1554 *cernas ipſe tuis oculis*** (canvas 377, page
   image), 1573 the same (canvas 436, r7 on the page image; hOCR *cernas ipſe tuis oculis*); 1738 and 1750 lack *tuis* (r7).
   A word 1738 drops where 1554 and 1573 agree, but 1750 sides with 1738, so not under `../prov1-31-draft-fixes.md` §5's
   rule; *ipse oculīs* reads, *ipse tuīs oculīs* is the fuller Latin. For the draft fixes, for Nathan. No note either
   way (the sense is the same).
2. **25:8** *Nē citō ad lītigandum prōcēde, nē tandem nesciās, quō tē vertās, turpātus ab alterō*: **1554 *ne poſtremò non
   habeas quod agas, turpatus ab altero*** (canvas 377, page image for *ne poſtremò*, hOCR for the rest), with the margin
   *b. turpiter uictus*; 1573 *ne tandem neſcias quo te vertas* (canvas 436, hOCR) as 1738. A wording changed after 1554
   (in 1556 or for 1573): for `docs/editions.md` (§H), nothing to fix.
3. **24:22** *eī quisquis trāditur* (1750 *et*): 1554 *ei quiſ-quis traditur* (canvas 377, hOCR), 1573 *ei* (draft fixes
   §5): 1738's word stands. **28:8** *beneficō*: 1554 *congerit benefico in pauperes* (canvas 379, hOCR), as 1573 and
   1738. **31:5** *nē pōtus*: 1554 *ne potus* (canvas 380, hOCR), as 1573 and 1738. **19:19** *Tardus*, **21:12**
   *Moderatus*, **22:20** *magnopere*: 1554 the same (hOCR).

## E. Considered and left out

- **The verse readers' flags**, besides §C: 17:7 *Nec stultum præstābilis … ōrātiō* (the KJV's "excellent speech"; the
  NRSVue's "Or *a noble*" concerns the second half); 17:8 *in oculīs suōrum* (the Hebrew "of its owner"; *dōnum* for the
  moderns' "bribe", as the KJV's "gift"); 18:1 (uncertain); 18:16 *reddit apud optimātēs quiētum* (the sense of "brings
  him before great men"); 18:24 (uncertain); 19:22 *Hominī cupienda est pietās* (the KJV's); 20:26 *equuleum* (a
  machine; the KJV's "wheel"); 20:27 *Jōvæ perspicuus est hominis spīritus* (the lamp of the LORD paraphrased; the second
  half keeps God searching the inmost parts); 21:4 *impiōrum lūminis piāculum* (נֵר "lamp", as the NRSVue; 1738's
  footnote *c)* *Lege autem Nereum Gr. et Lat. non Nir.*, his own reading with the versions, 1573's margin, canvas 434);
  21:18; 24:22 *eī* (§D); 25:7 (§D); 26:10 *Magister obit omnia* (uncertain); 26:23 *Argentī scōria* (the Hebrew as
  vocalized, with the KJV; the moderns' "glaze" is a conjecture, Cn); 27:16 (uncertain); 28:8 (§D); 28:17; 30:1 (the
  BSB's revocalization in a note; the NRSVue "Meaning of Heb uncertain"; names reader's); 30:28 *Arānea* (an animal);
  30:31 *gallus nōn ēlumbis* and *invictus rēx* (uncertain; 1738's footnote *p)* *Heb. Gallus lumborum, hoc est non
  castratus*); 31:1 *quō ōrāculō*; 31:3; 31:5 (§D); 31:25 *futūrum tempus ēlūdit* (the BSB's "laugh at the days to come").
- **The BSB's version notes**: 22:8 (the Greek's 22:8a, which Castellio does not add: a version's reading he does not
  follow, §2), 24:5 (the BSB keeps the Hebrew, as Castellio), 25:22 (§B), 26:23 (above).
- **The numbers** (the tool's): 17:6 and 20:29 (*senum* read as *sēnī*), 24:22 *utrīusque* and 27:3 *utrōque* (the
  Hebrew's "both"), 30:15, 30:18, 30:21, 30:29 *tria quattuorve* (the tool did not count *quattuorve*) and 30:24
  *Quattuor*: all as the Hebrew.
- **His construals that keep the sense**: 16:4 *propter sē ipsum* (the KJV's "for himself"), 16:26, 18:19, 19:7, 19:24
  and 26:15 *in sinū* (the KJV's "bosom" for the moderns' "dish"), 20:4, 21:8, 21:24, 22:16, 23:7, 23:31–33, 24:12
  (reported speech), 25:20, 26:2, 26:6, 26:13 *Pardus* (an animal), 27:19, 28:2, 28:3 *Vir pauper* (the Hebrew; the BSB's
  "destitute leader"), 28:12, 29:4, 29:10, 29:18 *ōrācula*, 29:21 (uncertain), 31:2, 31:21 *coccō*.

## F. Castellio's 1554 annotations and margins on Proverbs 16–31

**Decision:** (nothing to decide: no note from 1554)

**No annotation.** 1554 prints Castellio's annotations at the end of the volume (as for Job, canvases 835–838). After Job
come *IN PSALMOS* (from canvas 838, hOCR: *Antequam ad fingulorum locorum explicationem ueniamus …*) and the Psalms'
notes to *EX PSAL. CXXXVIII.*, then directly *De Ecclesiaste libro … IN ECCLESIASTEM* (canvas 842, hOCR), and *IN
ECCLESIASTICVM* after it. There is no *IN PROVERBIA*: the MDZ search API finds *PROVERBIA* only in the running heads of
canvases 366–379. So Castellio wrote no annotation on Proverbs for 1554; 1573's one annotation (24:16, §G) is later.

**The text of 1554** (hOCR of canvases 373–380; my chapters run from canvas 372, reader A's, to 380: 17 and 18 begin on
373, 19 and 20 on 374, 21 and 22 on 375, 23 and 24 on 376, 25 on 377, 26 and 27 on 378, 28–30 on 379, 31 on 380). Every
Greek addition of 16–31 stands there with its marks (§A), except that **24:16 has no *in die*** (canvas 377, page image).
A rough collation of 1738's printed text of 16–31 against 1554's hOCR (every word of a verse looked for in the hOCR of the
nine pages, *f*/*ſ*, *u*/*v*, *i*/*j* and *æ* folded; Claude's script, not stored) flagged 25 verses; all but **25:8**
(§D 2) are the OCR's misreadings or spellings (*duntaxat*, *paulisper*, *adsentatur*, …). It cannot see a word moved or
dropped: **25:7 *tuis*** (§D 1) was found by r7 in 1573.

**The margins** are 1738's footnotes: 1554 prints lettered glosses (*a.*, *b.*, … per page) beside the text, and those
compared match 1738's: 24:16 *a. ex omnibus pericu[lis] emer[gunt]* (page image; 1738 *h) ex omnibus periculis emergunt
boni*), 25:2 *magister rem [celat]*, 25:8 *b. turpiter uictus*, 23:30 *Hoc in …* (above), 21:4 *Nir.*, 30:1 *Agur.*,
30:17 *in cruce*, 30:31 *h. Heb. Gal[lus]* … *nó castra[tus]*, *e. abundat* in 31, 20:16 *g. sponsor* (hOCR, canvases
375–380); cross-references (*Supra 19.*, *2. Pet. 2.*, *Ecclesia[stici] 14.*) beside them. So 1738's footnotes in 16–31
are Castellio's own margins from 1554, as in Job.

## G. 1738's footnotes and the asterisk in 16–31 (recommended: none printed)

**Decision:** none printed (Nathan, 2026-12-02, "Accept all, settle", `prov1-31-edition.md` point 6)

**The footnotes are 1573's (and 1554's) margins.** 1738 prints 140 lettered footnotes in 16–31 (leaves 729–741, *a)* on
729 to *b)* on 741, the letters run anew by page, one *(u)* on 738). Against 1573's hOCR margins (canvases 432–439, often
garbled) those compared match: 24:16 *a ex omnibus periculis emergunt [boni]* (page image), 24:26 *d scilicet aliorum. Hoc
est, alij eum deosculabuntur præ amore*, 25:2 *a Deus vt magister rem celat, quo discipulos exerceat. Rex tanquam
discipulus rem scrutatur*, 25:8 *turpiter victus*, 25:9–10 *tuum aliquod peccatum, dum consilium petis ab amico*, *tuum
arcanum patefaciendo. Quomodo enim celabis alienum, cùm tuum non celes?*, 25:14 *promittit neque præstat*, 25:15 *placatur,
eiusq; frangitur vel ossea durities*, 25:20 *vt aceto nitrum redditur asperius, sic mæstus animus …*, 25:22 *in causa
eris vt Ioua illum vrat ac puniat*, 21:4 *… Lat. non Nir.*, 23:30 *k Hoc in Hebræo parum aptè positũ, interposui Græco*
(page image), 30:31 *h Heb. Gal[lus] … non castratus … na[m] capo non …*, 30:15 *hirudi[ni]*, *e abundat* (1738's *x) abundat opibus domesticis*). 1738
leaves out 1573's cross-references (for example *Pfal.82.10* by 24:11, *Leuit.19.15* by 24:23, *Suprà 20.22* by 24:29,
*Rom.12.* by 25:22, as the hOCR reads them).

By kind: glosses on the sense (most), a few that say who is meant (30:1 *h) scilicet Agur*, 31:3 *r) mulieres quæ sunt regibus
perniciosæ*), and **four where Castellio speaks of his text**: 21:4 *c)* (reads נֵר with the Greek and Latin), 23:30 *f)*
(the Hebrew's words moved into the Greek), 30:31 *p)* (*Heb. Gallus lumborum*), 31:10 *u) Hæc vsque ad finem scripta
sunt Hebraice ordine litterarum* (the acrostic). None doctrinal. **Recommendation (Claude):** print none, as in Job and
the books before. (25:22 *s) in caussa eris, vt Ioua illum vrat ac pnniat* reads the coals of fire as God's punishment,
against the reading of Rom 12:20 many give; it is a gloss, and the edition prints none.)

**The asterisk is 1573's one annotation on Proverbs.** 1738's asterisk at 24:16 before *Nam licet septies* (phase 1) marks
the place of 1573's *ANNOTATIO* after chapter 24 (canvas 436, page image), the only one in Proverbs (no other in the hOCR of
canvases 424–439):

> 16 Nam licet ſepties.) *Ita alicubi interpres hunc locum explicuit. Etiamſi in plurima pericula cadant iuſti (qualia
> eis impij creare ſolent) tamen euadunt. Itaque fruſtra eis inſidiêre. In qua notione caſus nomen in ſequenti verſu
> ponitur, id eſt, non pro peccato accipitur, ſed malum aliquod Dei ira illatum ſignificat: ita quoque Latini res
> aduerſas Caſus appellant.*

("Even if the just fall into very many dangers, they escape; so it is in vain to lie in wait for them. *Casus* in the
next verse is used in this sense, not of sin but of some evil brought by God's anger, as the Latins call adversity
*casus*.") Commentary on the sense, the margin *a)* said short: the edition's text already says *resurgit* and 24:17
*cāsū*; no departure from the Hebrew (יִפֹּל "falls"; the moderns "fall"). No note. 1554 has neither the annotation nor *in
die* (§F): both are later than 1554. The edition prints no asterisk.

## H. For `docs/editions.md`: Proverbs 16–31 in 1554 and 1573, from this pass

All from the 1573 hOCR (canvases 432–439) and two page images (canvases 435, 436), the 1554 hOCR of canvases 373–380 and
838–842, its search API and two page images (canvas 377); otherwise unverified on the page.

- **No 1554 annotations on Proverbs**: the Psalms' notes run into *IN ECCLESIASTEM* (canvas 842).
- **1573 has one annotation**, on 24:16 (*Nam licet septies.) Ita alicubi interpres hunc locum explicuit …*: the just
  "fall" into dangers, not sin; canvas 436, page image), set after chapter 24 under *ANNOTATIO*; 1738 keeps its place
  with an asterisk.
- **24:16 *in die*** (*septies G. L. in die H. cadat*) is in 1573 (page image) and 1738, not in 1554 (*Nam ª licet ſepties
  cadat iuſtus*, page image): added after 1554, in 1556 or for 1573 (1556 not checked). Brenton's Greek and the Clementine
  Vulgate lack it.
- **25:8** 1554 *ne poſtremò non habeas quod agas*, 1573 and 1738 *ne tandem nescias quo te vertas*: changed after 1554.
- **25:7** 1554 and 1573 *cernas ipſe tuis oculis*, 1738 (and 1750, r7) without *tuis*.
- **The Greek additions of 16–31** (17:16, 22:9, 23:30, 24:22, 25:10, 25:22, 27:21) stand with their *G.*/*G. L.* … *H.*
  in 1554 (canvases 373–378), 1573 (canvases 433–437) and 1738 alike; 23:30's *H. et se probe gerentibus G.* with the
  margin *Hoc in Hebræo parum aptè positum, interposui Græco* in all three. 1554's preface (canvas 7, search API) explains
  the marks.
- **Margins**: lettered glosses (1738's footnotes, Castellio's from 1554) and cross-references (1554 and 1573; not in 1738).
- **Kept by all three** (1554 hOCR): 19:19 *Tardus ad bilem*, 21:12 *Moderatus*, 22:20 *magnopere*, 24:22 *ei quisquis*,
  28:8 *benefico*, 31:5 *ne potus*. 1573 sets 16–31 on canvases 432–439 (16 and 17 begin on 432, 31 on 439, then *IN
  ECCLESIASTEM*).
