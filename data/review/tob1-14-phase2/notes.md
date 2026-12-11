# Tobit 1–14: light notes

**Progress (2026-12-09):** all parts written. **§A** the two notes decision 92 requires: the head note on Castellio's marks (1:0) and his
13:6 remark; **§B** three more proposed: 3:7 his margin on *Sara*/*Zara*, 4:19 his annotation on *sepulcra … perfunditō*, 14:14 *Achiacharus*
(= *Aquicar*, *Achior*; decision 88); **§C** left out near the bar; **§D** the passages only Castellio has; **§E** 1738's footnotes and
asterisks, 1554's and 1573's annotations; **§F** `docs/editions.md`; the check.

Phase 2 of decision 85 (PLAN.md §4), under `notes-brief.md` here, by `../ot-notes-process.md` with decision 88's bar, on the model of
`../esth1-10-phase2/notes.md` (kind C) and `../zech1-14-phase2/notes.md`. Verse ids are 1738's (decision 90: the draft's and the preview's).
The Latin quoted is `text/draft/TOB.preview.usfm` as it stood on 2026-12-09; the Apply lines are checked against it (each old text inside
one line, no marker in it) and must be checked again if the preview is rebuilt.

**Sources read:**
- `../tob-notes-candidates.md` (41 verses with marks; no BSB notes, no Hebrew, no numerals), `maps.md` and `STATUS.md` here, the verse
  readers' "for the notes reader" lists (`r1.md`–`r3.md`), `../tob1-14-transcription.md` items 5–6, `../tob1-14-draft-fixes.md` §1–2.
- The preview and `text/orig/TOB.usfm`; the marks counted in the latter by a scratch script: *G.* 40, *L.* 49 (and 11:24's misprinted *I.*),
  *H.* 73; marked passages in **76 verses** (1:6 to 13:2), about 1,400 of the book's 7,160 words.
- The Clementine Vulgate, Brenton's Greek and the WEB through `parallel.aligned(key, 'Tob')` (1738's ids) at the verses named.
- **1573** (MDZ bsb10141277): hOCR of canvases **329–338** (fetched to the scratchpad): *IN TOBIAM PRAEFATIO interpretis* and the
  *ARGVMENTVM* (329), the text with its margins and verse numbers (329–338), the two annotations under chapters 2 and 4 (331, 332).
- **1554** (MDZ bsb10196330): hOCR of canvases **282–290** (the preface on 282, the text to 290) and **835** (the annotations *IN TOBIAM*,
  after *IN ESDRAE LIB. III.*); canvases found by the search API (*Tobaeus*, *Aquicar*, *Achior*, *hactenus*). **No page image seen**;
  everything from the hOCR.
- The NRSVue was not read for Tobit (no Hebrew to weigh it against; the bar here is the recensions and Castellio's own apparatus).

## A. The two notes required by decision 92

**Decision:** accept (Nathan, 2026-12-10: "Accept all five"; HUMAN.md decision 93)

1. **1:0, the head note: Castellio's marks.** The edited text drops the *G.*, *L.* and *H.* marks (`../tob1-14-draft-fixes.md` §1, decision
   92). What they mean is said by Castellio himself, in a preface 1738 does not print: **1573** (canvas 329, hOCR) *IN TOBIAM PRAEFATIO
   interpretis. Hic liber Hebraicè, Græcè, & Latinè extat. Hebraicè nuper editus est: Latinum ex Chaldæo sermone transtulisse se testatur
   Hieronymus. Historiæ summa in his tribus linguis consentit, sed multis in locis varietas est. Nos ex Hebræo sermone, qui nobis visus est
   verior, sumus interpretati. Quas autem sententias in Græco aut Latino invenimus ad rem pertinentes, quæ in Hebræo non extarent, Græcas
   litera eius nominis prima, videlicet G, Latinas litera L significavimus. Quod sicubi propter personarum mutationem, aut aliquam aliam
   causam, minus cohærebant, eas his notis ( ) clausimus.*; **1554** the same (canvas 282, hOCR, *IN TOBIAM PRAEFAtio interpretis*). So:
   - *G.* and *L.* open what he added from the Greek and the Latin (the Vulgate); *H.* closes it (back to the Hebrew: not said in the
     preface, but every *H.* stands where a *G.* or *L.* passage ends);
   - **the parentheses** in the text are his too, where an added passage did not join smoothly: the long ones the verse readers found at
     6:19–20, 7:10–14, 8:4–6, 11:16–19 and 12:7–8 (r2, r3), each inside an *L.* or *G.* passage, and kept in the preview as parentheses
     spanning verses (each closed: 6:20 *gignantur)*, 7:14 *trāditūrus.”)*, 8:6 *cœpērunt.)*, 11:19 *revulsit.)*, 12:8 *injūstitiā.)*);
   - the marks run from 1:6 to 13:2 (76 verses, about a fifth of the words); after 13:6 the whole text is the Greek's (§A 2).
   The note says this in Esther's kind-C wording, adapted, and points to the printed text, which keeps the marks.
   **Why it passes**: decision 92 (Nathan: "Drop marks, one note"). A reader comparing the Vulgate or a modern Bible would otherwise find
   whole passages (1:24–29, 13:4–6) none of them has, and others nowhere marked as borrowed. **Recommendation (Claude): accept.**
   **Apply:** `Tob.1.0` la: `in hunc modum loquitur.` → `in hunc modum loquitur\f + \fr 1:0 \ft Castelliō in præfātiōne hunc librum ex Hebræō sermōne vertisse sē dīcit, quod vērior vīsus esset; quæ in Græcō aut Latīnō ad rem pertinentia invēnit nec in Hebræō erant, ea litterīs G et L notāvit (H, ubi Hebræus redit), et quæ minus cohærēbant, hīs notīs ( ) inclūsit. Notæ ūsque ad 13:2 in septuāgintā sex versibus stant; hīc omittuntur, in textū, ut impressus est, servantur.\f*.`

2. **13:6, Castellio's remark.** 1738 prints it inside the verse, in parentheses, after *amen, amen.* (`text/orig/TOB.usfm`); 1573 as a line of
   its own after *Amen, Amen.*, *Hactenus ex Hebræo. Quæ sequuntur præterea, habentur in Græca lingua, & partim in Latina.* (canvas 337,
   hOCR), 1554 the same (canvas 289, *Hactenus ex Hebreo. Quæ sequuntur preterea,*). Taken out of the edited text by
   `../tob1-14-draft-fixes.md` §2; given here as his, in the edited spelling and macrons (*hāctenus*, *præterea*: the macron-check; *Hebræō*,
   *Græcā* as the settled text spells them). Placed at the end of 13:6 (*Āmēn, āmēn.*), where he put it.
   **Why it passes**: decision 92. It is his own statement of his source and of where it ends. **Recommendation (Claude): accept.**
   **Apply:** `Tob.13.6` la: `Āmēn, āmēn.` → `Āmēn, āmēn\f + \fr 13:6 \ft Castelliō: ‘Hāctenus ex Hebræō. Quæ sequuntur præterea, habentur in Græcā linguā et partim in Latīnā’.\f*.`

## B. Three more proposed

**Decision:** accept (Nathan, 2026-12-10: "Accept all five"; HUMAN.md decision 93)

3. **3:7 *Zaram*, his margin.** *dīcentēs nōn Saram, sed Zaram dēbēre vocārī*: the taunt is a pun no Latin reader can follow (Sara's
   neighbours say she should be called not *Sara* but *Zara*). Neither the Vulgate nor the Greek has it (`maps.md`, 3:9 there; the Vulgate
   3:7 has Sara reproached by her father's maid). Castellio explains it in the margin: **1573** *a Sara, princeps: Zara, aduersaria.* beside
   the line, the call *a* at *Saram* (canvas 331, hOCR), **1554** the same (canvas 284, *a Sara, prin- / ceps: Zara,*), 1738's footnote *b)*
   (leaf 574). So the footnote is Castellio's, not the Leipzig editors'. The Hebrew words behind it, שָׂרָה (princess) and צָרָה (rival,
   adversary), are the standard ones; Castellio names neither, and the Hebrew Tobit he used was not seen.
   **Why it passes**: as Esther 9:26 (accepted: *ā sortis nōmine Phūræī*, "the reader could not see how the name follows"); here the reader
   cannot see the taunt at all. Castellio's own words, short. **Against it**: decision 67 (1738's footnotes are not printed as such); but this
   one is his, and the note gives it as his. **Recommendation (Claude): accept.**
   **Apply:** `Tob.3.7` la: `sed Zaram dēbēre vocārī,` → `sed Zaram\f + \fr 3:7 \ft Castelliō in margine: ‘Sara, prīnceps; Zara, adversāria’ (Hebraicē שָׂרָה et צָרָה).\f* dēbēre vocārī,`

4. **4:19 *jūstōrum sepulcra pāne vīnōque tuō perfunditō*, his annotation.** The Greek 4:17 *Ἔκχεον τοὺς ἄρτους σου ἐπὶ τὸν τάφον τῶν
   δικαίων* (WEB "Pour out your bread on the burial of the just"), the Vulgate 4:18 *Panem tuum et vinum tuum super sepulturam justi constitue*:
   food set on the graves of the righteous, a verse long read in the controversy over offerings for the dead. Castellio keeps the words but
   explains them in his only other annotation on Tobit: **1554** (canvas 835, hOCR) *Atque ita iustorum sepulchra pane uinoque tuo
   perfundito.) Cum iam iusserit, quicquid supererit, id in liberalitatem conferre, quo pacto iubet deinde sepulchra perfundi? nam beneficentia
   in uiuos exercetur, non in mortuos. Est igitur huiusmodi sententia: Vera sepulchrorum perfusio est, liberalitas in uiuos, quæ mortuis gratior
   est, quam si ipsorum sepulchra uino perfunderes.*, then Psalm 51's sacrifice (*animum afflictum*) and eight lines of the *Sibylline Oracles*
   book 8 (*Huic tu pone uolens puram sine sanguine mensam …*); **1573** prints it under chapter 4, lemma numbered 19, margin *Liberalitas
   in mortuos* (canvas 332, hOCR). His Latin *atque ita* already leans that way ("and so": giving the surplus *is* the pouring).
   **Why it passes**: theological weight (what the book asks for the dead), and his annotation settles how he meant his own words, as the
   accepted Daniel 3:25, Ezekiel 31:11 and Hosea 14:2 notes cite *Castelliō in annotātiōnibus*. **Against it**: no textual departure (the
   words are the Greek's and the Vulgate's); the context (*nēve improbīs datō*) is alms in every text. **Recommendation (Claude): accept**,
   short.
   **Apply:** `Tob.4.19` la: `pāne vīnōque tuō perfunditō,` → `pāne vīnōque tuō perfunditō\f + \fr 4:19 \ft Castelliō in annotātiōnibus: vēram sepulcrōrum perfūsiōnem esse līberālitātem in vīvōs, quæ mortuīs grātior sit quam sī ipsōrum sepulcra vīnō perfunderēs.\f*,`

5. **14:14 *Achiacharo*: one man, three names (decision 88).** In Castellio's Hebrew part he is *Aquicar* (1:31 *Aquicarem, Hananeēlis meī
   frātris fīlium*, Tobit's nephew, set over Assyria by Esarhaddon; 1:32; 2:13 *Aquicare … pāscente mē*); at 11:27 *Achior et Nabathus, Tōbīæ
   cōnsobrīnī* (the Vulgate's 11:20 *Achior et Nabath consobrini Tobiæ*; the Greek 11:18 *Ἀχιάχαρος, καὶ Νασβὰς ὁ ἐξάδελφος αὐτοῦ*); at 14:14,
   in the Greek part, *Achiacharus* (Greek *Ἀχιαχάρῳ*). The Greek has the one name throughout (1:21–22, 2:10, 11:18, 14:10). 1573 the same
   three forms (*Aquicarem* canvas 330, *Achior* 336, *Achiacharo* 338; hOCR), 1554 too (283, 289, 290). Castellio kept each part's form
   (STATUS.md, r3's call 5). And **Āmān** here, whom Achiacharus fostered (*nūtrītiō suō*, the Greek *τῷ θρέψαντι αὐτόν*), spelt as Esther's
   Haman (*Āmān* in `text/EST.usfm`), is another man; *Achior* is also the name of the Ammonite in Judith.
   **Why it passes**: decision 88, confusion over who is who: nothing tells the reader that the man of 1:31, 11:27 and 14:14 is one, and
   two of the names belong to better-known men elsewhere. As Esther 3:13 (*Artaxerxēs … īdem est quī Hebraicē Assuērus*, accepted).
   **Against it**: no plot turns on it in Tobit; the Aman clause could go if Nathan wants it shorter. **Recommendation (Claude): accept.**
   **Apply:** `Tob.14.14` la: `Āmān Achiacharō nūtrītiō suō,` → `Āmān Achiacharō\f + \fr 14:14 \ft Achiacharus, ut 11:27 Achior (ex Vulgātā), īdem est quī 1:31–32 et 2:13 Aquicar, Tōbæī frātris fīlius; Āmān, ejus alumnus, alius est quam Estēræ.\f* nūtrītiō suō,`

## C. Left out near the bar

- **10:17–19**, Raguel's farewell (r2): *Ita eōs deōsculātus et complexus dīmīsit, Tōbīam sīc adloquēns: “Jōva tē … mihique ex tē et Sarā fīliā
  meā līberōs … ostendat. Ecce Saram fīliam meam in potestāte tuā …”*, masculine, so Raguel speaks; the Greek (Brenton 10:12, aligned to 1738
  10:15) gives these words to Edna (*Ἔδνα εἶπε πρὸς Τωβίαν*); the Vulgate has neither speech. 1738 marks 10:17 *G.*, so he took it from the
  Greek and gave it to the father. Who says a blessing, no plot; the head note already says these passages are his compilation. **No.**
- **6:5, 6:7, 8:2, the heart and gall**: Castellio's angel keeps the fish's *cor et fel*, and Tobias burns the heart; the Greek has heart,
  liver and gall (6:4, 6:6, 8:2 *τὴν καρδίαν … καὶ τὸ ἧπαρ*), the Vulgate heart, gall and liver, and burns *partem jecoris* (8:2). An
  ingredient of the remedy, the plot the same. **No** (recorded for Nathan's later pass).
- **14:2, 14:17, 14:20, the ages** (58, eight years, 158; Tobias 127): the Greek's numbers; the Vulgate's 56, 60, 102 and 99 (`maps.md`).
  A difference between the recensions, not Castellio's own. **No.**
- **12:14, *ūnus dē septem prīncipibus … sānctōrumque precēs dēferunt*** (Raphael's self-revelation): the Greek's (12:15 *εἷς ἐκ τῶν ἑπτὰ ἁγίων
  ἀγγέλων οἳ προσαναφέρουσι τὰς προσευχὰς τῶν ἁγίων*), marked *G.* (`maps.md`); the Vulgate shorter. No departure. **No.**
- **4:17, the negative Golden Rule** (*quod tibi nōlīs fierī, aliīs nē facitō*): in the Greek (4:15) and the Vulgate (4:16) alike. **No.**
- **12:8, alms that deliver from death and purge sin** (*cum ā morte vindicet beneficentia, et omne peccātum expiet … perdūcat ad vītam
  æternam*): the Greek's and the Vulgate's sense; 13:5 *Beneficentia ā morte vindicat* (Castellio's Hebrew part) the same saying. No
  departure. **No.**
- **3:8 Asmodaeus** (*dæmonum rēx Asmodæus*), **chapter 6 the fish**: in every text. **No.**
- **2:11 *apud parietem***, his first annotation: 1554 (canvas 835) and 1573 (canvas 331) *In Hebræo est, Apud trabem. Sed malui Græcum &
  Latinum sequi, qui non קוב sed קיב legerunt.* He follows the Greek and Latin against his Hebrew in one word (wall, beam). A reading, no plot.
  **No**; recorded in `docs/editions.md`.
- **1738's footnote *c)*** (5:7): §E. **Names** (*Nanathiel*, *Nabathus*, *Acrim*): §E.

## D. The passages only Castellio has (`maps.md`)

1:13–17 (why the calamity came, Amos 6:6), 1:19 (his prayer while burying), 1:24–29 (Sennacherib's counsel, Abraham, the planned sacrifice of
his sons, 2 Kings 19:37), 2:10 (the bath, Jeremiah's words), 2:12 (four years blind), 3:5, 3:11, 4:12, 5:8, 8:21, 10:12, 13:4–6: none of the
Vulgate, the Greek or the WEB has them. **Recommendation: no note of their own.** They are what his preface says he did: he translated a Hebrew
Tobit (*Hebraicè nuper editus*), and these are its text, not his additions; the head note (§A 1) says so, and the 13:6 note says where that text
ends. A note at each would be a dozen notes saying the same thing; one more general note would repeat the head note. Which Hebrew Tobit (the
Constantinople text of 1516 as printed by Münster in 1542, or Fagius's of the same year, both "lately published" in 1551) is not verified here:
neither was seen, so the note does not name it.

## E. 1738's footnotes and asterisks; 1554's and 1573's apparatus

- **Footnote *b)*** (3:7, leaf 574): Castellio's margin in 1554 (canvas 284) and 1573 (canvas 331). §B 3.
- **Footnote *c)*** *L, et vnde nobis ades, bone iuuenis? inquit: Cui ille: ex Israelitis,* (leaf 577): Castellio's margin, the Vulgate's
  wording of the question and answer (Vulgate 5:7 *Unde te habemus, bone juvenis?* … *Ex filiis Israël*) beside his Hebrew *Vnde es, inquit,
  adolescens* (5:7). **1573** prints it in the margin at 5:7, call *a* before *Et angelus* (canvas 333, hOCR: *a L. & vnde nobis ades. bone
  iuue- / nis? inquit: Cui ille: ex / Israelitis.*), **1554** the same (canvas 285, *nobis ades* legible). So it stands at 5:7, not 5:5–6 as the
  brief had it. An alternative wording of a greeting: **no note.**
- **The two asterisks with no footnote** that the transcription took out (item 5: before *apud parietem*, 2:11; after *perfundito*, 4:19)
  **are the lemmas of Castellio's two annotations on Tobit** (1554 canvas 835; 1573 under chapters 2 and 4, canvases 331, 332): 1738 kept the
  calls but not the notes. §C (2:11), §B 4 (4:19).
- **1573's margins** besides: cross-references (1:3 *3.Reg.12.25*, 1:4 *Exod. 22.29*, *Deut. 12.6*) and summary words (*Sara Raguelis filia*,
  *cuius septem viri sunt ab Asmodeo necati*, 3:7; *Tobias Raphaelem invenit*, 5:5–6); 1738 drops them. None is a note.
- **Names with no lexicon answer.** *Nanathiel* (1:0, 1573 the same, canvas 329) is the head of Tobit's line; the Greek 1:1 has no such name
  (Tobiel, Ananiel, Aduel, Gabael, Asiel). *Nabathus* (11:27) is the Vulgate's *Nabath*, the Greek's *Nasbas*. *Acrim* (11:2) is the
  Vulgate's *Charan* (11:1); the Greek names no town there. *Achior* (11:27) **is** a known man under another known name: §B 5. None of the
  others is a different person under a known name. No notes.

## F. `docs/editions.md`

Added to the Tobit section: 1554's and 1573's preface (Castellio's account of his source and of the *G.*/*L.* marks and the parentheses), his
two annotations, the two margins 1738 prints as footnotes and the asterisks as their calls, 1573's verse numbers (the same as 1738's where
looked at), the 13:6 remark in both, the three forms of Achiacharus's name in both, the 1554 and 1573 canvases, and **Tobit's place: after
3 Esdras in 1554 and 1573 as in 1738** (1573 canvas 329 opens with the end of a *LIBER III.* numbered to verse 56, 3 Esdras 9; 1554
canvases 281–282 the same; 1554's annotations *IN ESDRAE LIB. III.* then *IN TOBIAM*, canvas 835), which corrects the 1573 order recorded
from the search API (3–4 Esdras after Malachi). Marked unverified: no page image seen; which Hebrew text.

## Questions for the edition summary

1. **The parentheses** (§A 1): Castellio's *notæ ( )* are kept in the preview as ordinary parentheses running over two to five verses
   (6:19–20, 7:10–14, 8:4–6, 11:16–19, 12:7–8), which a reader takes for asides. Whether to keep them (they are his marks, as the *G.*/*L.*
   are, which the edition drops) is Nathan's call. If they stay, the head note explains them; if they go, its clause *et quæ … inclūsit*
   comes out with them.
2. **The preface**: 1738 omits Castellio's *In Tobiam praefatio interpretis* (1554, 1573). The head note gives its substance; whether the
   edition should print it whole (as the front matter or the book's opening) is a question for Nathan.
3. **The Apocrypha's order** (decision 55): 1554 and 1573 put 3 Esdras, then Tobit and Judith, straight after Nehemiah, as 1738 does (§F),
   not 3–4 Esdras after Malachi as recorded from the search API. Worth settling before the Apocrypha section's order is fixed.

## Check

`python -m pipeline review check data/review/tob1-14-phase2/notes.md --to text/draft/TOB.preview.usfm` (2026-12-09): 5 items, 5 Apply
lines, **5 ok**. Proposed Latin through `python -m pipeline latin macron-check`: two words to check (*ūsque*, as the settled text's 22;
*Hebraicē*, as the settled notes), the unknowns names and Greek-derived forms spelt as the settled text (*Hebræō*, *Græcō*, *cohærēbant*,
*Estēræ*, *Tōbæī*).
