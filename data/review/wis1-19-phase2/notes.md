# Wisdom 1–19: light notes

**Progress (2026-12-12):** all parts written. **§A** the head note on Castellio's *L.* … *G.* (1:1); **§B** one more proposed: 17:6
*nōn*, his reading against the Greek and the Clementine; **§C** left out near the bar; **§D** 1738's 44 footnotes and 1554's and 1573's
apparatus; **§E** `docs/editions.md`; the check.

Phase 2 of decision 85 (PLAN.md §4), under `notes-brief.md` here, on the model of `../jdt1-16-phase2/notes.md` and
`../tob1-14-phase2/notes.md`, with decision 88's bar. Verse ids are 1738's (decision 90). The Latin quoted is
`text/draft/WIS.preview.usfm` as it stood on 2026-12-12; the Apply lines are checked against it (each old text inside one line, no marker
in it) and must be checked again if the preview is rebuilt.

**Sources read:**
- `../wis-notes-candidates.md` (10 verses with marks; no BSB notes, no Hebrew), `maps.md` ("For the notes search") and `STATUS.md` here,
  the readers' files (`r1.md`–`r4.md`: no "for the notes reader" list; r2's and r4's names tables), `../wis1-19-transcription.md` items
  6–7, the `%` rows of `data/witnesses/read-1738/Wis1-19.tsv`.
- The preview and `text/orig/WIS.usfm`; the Clementine Vulgate and Brenton's Greek through `parallel.aligned(key, 'Wis')` (1738's ids) at
  the verses named.
- **1573** (MDZ bsb10141277): hOCR of canvases **446–457** (the end of the Song of Songs, Wisdom on 448–457 with its margins, Ecclesiasticus
  from 457) and **948** (the errata); canvases found by the search API (*conciliatio*, *calycibus*). **1554** (MDZ bsb10196330): hOCR of
  canvases **385–397** (Wisdom on 388–396) and **833–848** (the annotations, *IN IIII. LIB. REGVM* to *IN EZECHIELEM*); found by the search
  API (*conciliatio*, *calycibus*, *Cainus*). The *admonitio* (1554 canvas 7, 1573 canvas 16) as quoted by the Judith notes reader
  (`../jdt1-16-phase2/notes.md` §A), not fetched again. **No page image seen**; everything from the hOCR.
- Two web searches for another Latin witness of 1:15 (*iniustitia autem mortis est acquisitio*) and 17:6 (*deteriora esse quae non
  videbantur*): **nothing found**. No pre-Clementine Vulgate was read.

## A. The head note: Castellio's *L.* … *G.*

**Decision:** accept (Nathan, 2026-12-12: "Yes, as recommended").
1. **1:1, the marks.** The edited text drops the 22 *L.* and *G.* marks (`../wis1-19-draft-fixes.md` §1; decision 92 as for Tobit and
   Judith). Castellio says what they mean in the *Ad lectores admonitio*, not in a preface: Wisdom is named among the books not extant in
   Hebrew and so translated from the Greek (*exceptis Iuditha, Sapientia, Ecclesiastico, tertio Esdræ … quæ cùm in Hebræo non extent, de
   Græco transtulimus*), and *Atque idem fecimus in libris de Græco translatis, si quid in Latino amplius inuenimus* (1573 canvas 16, 1554
   canvas 7; from the Judith notes). Wisdom has no preface and no annotation in either edition (§D). So the base is the Greek; *L.* opens
   what he added from the Latin, *G.* returns to the Greek; no *H.*. The marks stand in **eleven places**: 1:15, 2:8, 5:14, 5:17, 5:24–6:1
   (the Vulgate's 5:24 end and 6:1, which the Greek lacks), 8:13, 11:4, 11:6, 17:1 (twice: *Domine*, *verba*), 17:6 (*non*). **1554 and
   1573 print all eleven** (1554 canvases 388–395, 1573 canvases 448–455; hOCR: 1:15 *L. iniustitia autem, mortis est conciliatio. G.*;
   17:6 *quæ L.non G.cernebantur* in both). The printed text (*As printed*) keeps them.
   The note says *in Latīnō* (his own word) rather than Judith's *in Vulgātā*: two of the eleven (1:15, 17:6) are not in the Clementine
   (§B, §C), so "the Vulgate" would claim more than was seen.
   **Why it passes**: decision 92's model, as Tobit's 1:0 and Judith's 1:1 (both accepted): a reader with the Vulgate or a modern Wisdom
   meets clauses the Greek lacks (5:14, 6:1 whole verses) with nothing to say why. **Recommendation (Claude): accept.**
   **Apply:** `Wis.1.1` la: `animī quærentēs;` → `animī quærentēs\f + \fr 1:1 \ft Castelliō in admonitiōne ad lēctōrēs hunc librum, quī Hebraicē nōn exstat, ex Græcō sē trānstulisse dīcit; quæ autem amplius in Latīnō invēnit, ea interseruit et litterā L notāvit, ūsque ad G, quā ad Græcum redītur. Notæ ūndecim locīs stant, ā 1:15 ad 17:6; hīc omittuntur, in textū, ut impressus est, servantur.\f*;`

## B. One more proposed

**Decision:** accept (Nathan, 2026-12-12: "Yes, as recommended").
2. **17:6 *graviōra putābant, quæ nōn cernēbantur*: the sense reversed against both sources.** The Greek (Brenton 17:6): *ἐκδειματούμενοι
   δὲ τῆς μὴ θεωρουμένης ἐκείνης ὄψεως, ἡγοῦντο χείρω τὰ βλεπόμενα* (terrified by that sight not gazed upon, they thought **what they saw**
   worse); the Clementine (17:6) *et timore perculsi illius quæ non videbatur faciei, æstimabant deteriora esse quæ videbantur*: the same.
   Castellio renders the first half (*quō aspectū parum perspicuō perterritī*) and then makes **what was not seen** the worse, with *nōn*
   marked *L.* … *G.* as taken from the Latin: 1738 *quæ L. non G. cernebantur*, 1573 the same (canvas 455, hOCR *quæ L.non G.cernebantur*),
   1554 the same (canvas 395, *quæ L.non.G.cernebant.*). So the reading and its mark are his, in both lifetime-line printings, not a
   Leipzig change. The Clementine's *non* belongs to *faciei* (the unseen face), not to *quæ videbantur*; whether the Latin text he read had
   *quæ non videbantur* was not found (a web search for that wording returned nothing; no pre-Clementine Vulgate was read).
   **Why it passes**: as Judith 7:17 and 3 Esdras 1:38 (accepted): a departure from his source, silent in the edited text once the mark is
   dropped, which a reader with the Greek, the Vulgate or a modern Wisdom finds reversed. The head note says marked words come from the
   Latin; this is the one place where the mark changes the sense and the Latin at hand does not bear it out. **Against it**: no doctrine or
   plot turns on it (the Egyptians' terrors in the dark); the reversal is psychologically plausible either way. **Recommendation (Claude):
   accept**, short; Nathan may prefer to leave it to the head note.
   **Apply:** `Wis.17.6` la: `quæ nōn cernēbantur.` → `quæ nōn cernēbantur\f + \fr 17:6 \ft Vulgāta: ‘æstimābant dēteriōra esse quæ vidēbantur’, et Græcus sīc; ‘nōn’ Castelliō ut ex Latīnō notāvit.\f*.`
   *Claude, 2026-12-12: the note quoted the Vulgate as ‘graviōra’; its words are ‘æstimābant dēteriōra esse quæ vidēbantur’ (`sources/parallel/vulgate/Wis.tsv` 17:6), the Greek ἡγοῦντο χείρω τὰ βλεπόμενα the same: the Apply line now quotes the Vulgate exactly.*

## C. Left out near the bar

- **1:15 *injūstitia autem mortis est conciliātiō*** (marked *L.*, in 1554 canvas 388 and 1573 canvas 448): neither the Clementine (*Justitia
  enim perpetua est, et immortalis*) nor Brenton has it. A clause of this kind (*iniustitia autem mortis est acquisitio*) is said to stand in
  part of the Latin tradition, but **no witness of it was seen** (one web search, nothing). It adds no new thought (the antithesis of
  *jūstitia immortālis*, and 1:16 goes on with death courted by the wicked), and the head note covers it as a marked passage from the
  Latin, worded *in Latīnō*. **No.** If Nathan wants it, a note could say only "nec Græcus nec Vulgāta nostra habet".
- **The chapter seam 7/8**: 1738 ends chapter 7 with *quīn ea ab extrēmō ad extrēmum valentior pertingat, et cūncta probē administret*,
  the Vulgate's and the Greek's 8:1; **1573 the same** (canvas 451: verse 30, then *CAPVT VIII.* with *Hanc ego à teneris adamans*). The
  famous *attingit a fine usque ad finem fortiter, et disponit omnia suaviter* is easily found at 7:30 by its words; with 1738's own
  numbering everywhere (decision 90) a reader cannot use the Vulgate's numbers here anyway. **No**; the head note could take a clause
  (*Caput septimum cum versū, quī aliīs 8:1 est, fīnit*) if Nathan wants it (questions, 2).
- **Vulgate 6:23** (*diligite lumen sapientiæ, omnes qui præestis populis*): not in Castellio or the Greek; the Vulgate's own doublet of
  6:21. Something absent, not a departure. **No.**
- **maps.md's small differences**, each Castellio with the Greek against the Vulgate, no sense a reader would miss:
  - 1:14 *fueritque mundī orīgō incolumis* = the Greek *σωτήριοι αἱ γενέσεις τοῦ κόσμου* (the Vulgate *sanabiles fecit nationes*). **No.**
  - 12:4 *cruentās scelerōsāsque dapēs* ≈ the Greek *θοῖναν* (the Vulgate's *devoratores sanguinis a medio sacramento tuo* absent). **No.**
  - 17:14 *ab impotentis orcī recessibus* = the Greek *ἐξ ἀδυνάτου ᾅδου μυχῶν* (the Vulgate *ab infimis et ab altissimis inferis*). **No.**
  - 19:15 *Jam vērō quōnam suppliciō pūniendī …*: the Greek's *ἥτις ἐπισκοπὴ ἔσται αὐτῶν* turned into a question; the Vulgate *alius
    quidam respectus illorum erat*. **No.**
- **The famous places** (decision 88), read against both sources: none departs from the Vulgate's familiar sense in a way a reader would
  want told.
  - 2:12–20 (the just man): *Īnsidiēmur jūstō* (Greek *Ἐνεδρεύσωμεν*; Vulgate *Circumveniamus*), 2:13 *sēsē Dominī nātum nōminat* (Greek
    *παῖδα Κυρίου*; Vulgate *filium Dei*), 2:17 *sī jūstus est Deī fīlius* (Greek *ὁ δίκαιος υἱὸς Θεοῦ*; Vulgate *verus filius Dei*), 2:18,
    2:20 *Hæc cōgitant, et falluntur*: the Greek's words; 1554's margin at 2:17 cites *Mat. 27* (canvas 388), so the reading of
    Christ is in his own apparatus, not lost. **No.**
  - 2:23 (the others' 2:24) *diabolī invidiā mors in mundum intrāvit*: = both. **No.**
  - 3:1 *nec eōs cruciātus attingit*: the Greek (*βάσανος*); the Vulgate's *tormentum mortis* is fuller. **No.**
  - 7:25–26 *sincēra glōriæ omnipotentis effluentia … lūcis æternæ splendor, et intāminātum āctiōnis Deī speculum*: the Greek (*ἐνεργείας*)
    against the Vulgate's *Dei majestatis*; *splendor* is Hebrews 1:3's Vulgate word, and 1573's margin has *Heb. 1. 3.* at 7:26 (canvas
    451). **No.**
  - 11:19 (the Vulgate's 11:21b) *Vērum omnia modō numerōque et pondere temperāstī*: = both in sense. **No.**
  - 18:14–15 *quiētō silentiō omnia tenente … omnipotēns sermō tuus dē cælō ex rēgālī soliō … dēsiliit*: = both. **No.**
- **1738's explanatory footnotes** (§D: Castellio's margins): 16:22 *p) Manna, quæ nix quædam et glacies erat …* (snow and ice = the manna,
  as 19:21), 13:6–7 *g) Leuius peccant, qui Dei opera … colunt, quam qui simulacra*, 16:14 *o) mortem inferre potest …*: glosses on a sense
  the context gives; decision 67 (1738's footnotes are not printed as such). **No.** The 16:22 gloss is the nearest: Nathan may want it as
  Tobit's 3:7 (questions, 3).
- **Names**: the book names nobody in chapters 10–19 (Adam, Cain, Noah, Jacob, Joseph, Moses, Aaron, Lot are all *the just man*, *the
  first-formed* …), and 1738's footnotes (Castellio's margins) name some of them (*b) Cainus.*, 18:21 *b) Aaron.*, 19:16 *e) Loti.*). This
  is the book's own manner in every text; no one is confused with another. **No.**

## D. 1738's footnotes; 1554's and 1573's apparatus

- **The 44 footnotes are Castellio's margins**, in 1573 and (where read) 1554, not the Leipzig editors': checked in 1573 (hOCR) at 1:3 *a
  Deus potens*, 1:5 *b fugatur & homini inutilis redditur*, 1:6 *c affectionum & cupiditatum*, 1:13 *d ne errate aut peccate, quæ res vobis
  mortem afferat* (canvas 448), 2:7 *a neque frustra præterire patiamur amœnissimam æui partem*, 2:19 *c apparebit an sit patiens & ad
  extremum beatus, quemadmodum prædicat* (448–449), 4:1 *a vide Ecclesiastici 16.* (449; lettered *a* in 1573, 1738's *b* a relettering),
  *b adepta certaminis immortalia præmia*, *c perinde* [*ac si diu*] *vixisset*, *Impiorum conditio*, *Piorum exitus*, *Impiorum pœnæ*
  (449), *Ad principes admonitio*, *Sapientiæ natura* (450), 10:1–3 *a quoniam metuit Adamus Deum (quæ vera est sapientia) non periit*,
  *b Cainus* (452), 12:5–6 *a suorum liberorum*, *b Chananæis* (453), 13:7 *a Leuius peccant qui Dei opera, vt ignem, vt aquam* [*colunt*],
  *quàm qui simulacra* (453), 14:2–4 *a artem nauigandi*, *b scilicet diluuio* (454), 15:6 *a talib. dijs, in quib. spem habeant* (454), 16
  *impura vocat, vitarique iubet, vt est in Mosis lege*, *a quod illa animalia omnia vorabant ac fœdabant …*, *b serpentem æneum*, *d Manna
  …*, *c mortem inferre potest, sed non item vitam reddere aut animam quam à corpore seiunxerit, dissoluere. At tu omnia potes.* (455), 17
  *d grauius* [*vrunt quum*] *mens est sibi malè conscia*, *a magi qui se prudentes iactabant* (455), 18 *a Aegyptij*, *b Israelitæ*, *c
  Aegyptij*, *a pascales agnos* (456), 19 *a Aegyptios* (456), *b Sodomi*[*tæ*], *Loti* (457). **1554** has the first four in the same words
  (canvas 388: *a Deus potens*, *b … utilis redditur*, *c affectionum & cupiditatum*, *d ne errate aut peccate, quæ res uobis mortem
  afferat*) and 2:7's *a neque frustra præter ire patiamur ame-/nissima…*. 1738 letters a few of 1573's unlettered margin summaries (*k*,
  *l*, *o*, *p*, *q*) and drops the rest (§ below).
- **No annotations on Wisdom.** 1554's annotations pass from *IN ECCLESIASTEM* (chapters 1, 3, 8) to *IN ECCLESIASTICVM* (chapter 15) and *IN
  ESAIAM* (canvas 842), with nothing on the Song of Songs or Wisdom; 1573 prints no *ANNOTATIO* in Wisdom (canvases 448–457). 1738 has no
  asterisk in Wisdom (`../wis1-19-transcription.md` item 7).
- **No preface.** 1554 sets *SOLOMONIS SAPIENTIA.* and *CAPVT I.* after the Song of Songs (canvas 388) with no argument or chapter summary
  at chapter 1; 1573 prints *SOLOMONIS SAPIENTIA.*, then *IN SOLOMONIS SAPIENTIAM Argumentum.* (*… Solomon sapientiam petens à Deo. Gesta in
  Israele per sapientiam. Iouana clementia … Aegyptiorum damna à Ioua. Hebræorumque salus ex Aegypto.*) and a summary under each *CAPVT*
  (canvas 448: *Iouæ iustitia quærenda. Obtrectatio vitanda, & mors.*), which 1738 keeps in part (its italic summaries; not compared) except
  the *Argumentum*.
- **1573's other margins**: cross-references (1:1 *3. Reg. 3.3*, *Esa. 56.1*, 2:23 *Eccles. 17.3*, 7:26 *Heb. 1. 3.*, 10:… *Gen.*,
  *Exod.*, *Num.*) and summary words (*Solomo sapientiam petit à Deo*, *Noa*, *Iosephus*, *Iacobus*, *Nauigatio*,
  *Simulacrorum origo*); 1738 drops them. None is a note.
- **1573's errata** (canvas 948) correct Wisdom once: *Sap. XVII. 18. murmur aquæ, pro murmura, que*. 1738 (`text/orig/WIS.usfm` 17:18
  *siue murmur aquæ violenter decurrentis*) and 1554 (canvas 395 *siue murmur aquæ uiolenter decurrentis*) have the right reading.
- **1573's verse numbers** where looked at are 1738's (1:9–16, 2:5–9, 2:23, 4:3–4, 5:14–15, 6:2, 6:10, 7:24–30, 8:13–17, 11:4, 17:6–7),
  and its chapter 7 ends at the same place (§C).

## E. `docs/editions.md`

Added a section "Wisdom in 1554 and 1573 (phase 2 notes search, 2026-12-12)" after "Judith in 1554 and 1573": the *admonitio*'s word on
Wisdom, the eleven marks in both (with 1:15 and 17:6 outside the Clementine), the 44 footnotes as his margins, no annotations and no
preface, 1573's *Argumentum*, summaries, margins and erratum, the place after the Song of Songs in both, the verse numbers and the 7/8
seam. Marked unverified: no page image seen.

## Questions for the edition summary

1. **17:6** (§B): a note, or left to the head note? And if Nathan knows the Latin text Castellio used for Wisdom (a pre-Clementine Vulgate
   with *quæ non videbantur* and 1:15's clause), the note could name it; not found here.
2. **The 7/8 seam** (§C): a clause in the head note, or nothing (recommended: nothing).
3. **16:22's margin** (*Manna, quæ nix quædam et glacies erat …*): left out under decision 67; the one gloss a reader might want.
4. **1573's *Argumentum in Solomonis Sapientiam***: as Judith's, 1738 omits it; whether to print it is Nathan's (not a note).

## Check

`python -m pipeline review check wis1-19-phase2/notes.md --to text/draft/WIS.preview.usfm` (2026-12-12): 2 items, 2 Apply lines, **2 ok**. Proposed Latin through
`python -m pipeline latin macron-check`: *Hebraicē*, *ūsque* as the settled notes; *ūndecim* as the lexicon; the unknowns are
*Castelliō*, *Græcō*, *Græcum*, *Græcus* (as the settled text) and *interseruit* (as Judith's head note).
