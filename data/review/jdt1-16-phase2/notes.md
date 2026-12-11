# Judith 1–16: light notes

**Progress (2026-12-11):** all parts written. **§A** the head note on Castellio's *L.* … *G.* (1:1); **§B** one more proposed: 7:17
*Mōabītæ*, his change of the Greek's Ammonites with his margin's reason; **§C** left out near the bar; **§D** 1738's six footnotes and
1554's and 1573's apparatus; **§E** `docs/editions.md`; the check.

Phase 2 of decision 85 (PLAN.md §4), under `notes-brief.md` here, on the model of `../tob1-14-phase2/notes.md` and
`../1esd1-9-phase2/notes.md`, with decision 88's bar. Verse ids are 1738's (decision 90). The Latin quoted is
`text/draft/JDT.preview.usfm` as it stood on 2026-12-11; the Apply lines are checked against it (each old text inside one line, no marker
in it) and must be checked again if the preview is rebuilt.

**Sources read:**
- `../jdt-notes-candidates.md` (94 verses with marks; no BSB notes, no Hebrew), `maps.md` ("For the notes search") and `STATUS.md` here,
  the readers' "for the notes reader" lists (`r1.md`, `r2.md`, `r4.md`; `r3.md` has none; `r2.md`'s names table), the `%` rows of
  `data/witnesses/read-1738/Jdt1-16.tsv`.
- The preview and `text/orig/JDT.usfm`; the marks counted in the latter by a scratch script: *L.* 119, *G.* 119, no *H.*; *L.* in **103
  verses** (1:4 to 16:27), about 1,800 of the book's 8,300 words inside *L.* passages.
- The Clementine Vulgate and Brenton's Greek through `parallel.aligned(key, 'Jdt')` (1738's ids) at the verses named.
- **1573** (MDZ bsb10141277): hOCR of canvases **338–348** (Judith, with its margins) and **16** (the *Ad lectores admonitio*), fetched to
  the scratchpad; canvases found by the search API (*Iuditha*, *Olofernes*, *Achior*). **1554** (MDZ bsb10196330): hOCR of canvases
  **290–300** (Judith), **7** (the *admonitio*) and **835–836** (the annotations). **No page image seen**; everything from the hOCR.

## A. The head note: Castellio's *L.* … *G.*

**Decision:** accept (Nathan, 2026-12-11: "Yes, as recommended")
1. **1:1, the marks.** The edited text drops the *L.* and *G.* marks (`../jdt1-16-draft-fixes.md` §1; Tobit's decision 92 applied to
   Judith). Castellio says what they mean in the *Ad lectores admonitio*, not in a preface (Judith has none in 1554 or 1573): **1573**
   (canvas 16, hOCR) *Vetus* [fœdus] *de Hebræo* [transtulimus]*, exceptis Iuditha, Sapientia, Ecclesiastico, tertio Esdræ … quæ cùm in
   Hebræo non extent, de Græco transtulimus*; after the rule for books extant in Hebrew (*G*, *L* or *G.L.* *vsque ad H.*): *Atque idem
   fecimus in libris de Græco translatis, si quid in Latino amplius inuenimus.* **1554** the same (canvas 7, hOCR, *exceptis Iuditha,
   Sapientia, Ecclesia- / stico …*). So in Judith the base is the Greek; *L.* opens what he added from the Latin (the Vulgate: every *L.*
   passage read in `maps.md` matches it), and *G.* returns to the Greek; there is no *H.*. The marks run from 1:4 to 16:27 (103 verses,
   about a fifth of the words); 16:27, the feast kept to this day, opens with *L.* and is the Vulgate's alone. 1554 and 1573 print the same
   marks where looked at (1:4, 1:6, 1:8, 1:9, 7:2, 14:13, 16:12, 16:27 in 1573; 1:6, 7:2, 8:4 in 1554). The printed text (*As printed*) keeps them.
   **Why it passes**: decision 92's model, as Tobit's 1:0 and 3 Esdras's 1:1 (both accepted): a reader with the Vulgate or a modern Judith
   meets a text longer than either, with nothing to say why. **Recommendation (Claude): accept.**
   **Apply:** `Jdt.1.1` la: `rēx fuit Ecbatanīs,` → `rēx fuit Ecbatanīs\f + \fr 1:1 \ft Castelliō in admonitiōne ad lēctōrēs hunc librum, quī Hebraicē nōn exstat, ex Græcō sē trānstulisse dīcit; quæ autem amplius in Vulgātā invēnit, ea interseruit et litterā L notāvit, ūsque ad G, quā ad Græcum redītur. Notæ in centum tribus versibus stant, ā 1:4 ad 16:27; hīc omittuntur, in textū, ut impressus est, servantur.\f*,`

## B. One more proposed

**Decision:** accept (Nathan, 2026-12-11: "Yes, as recommended")
2. **7:17 *Ēsāīnī autem et Mōabītæ*: his change of the Greek, with his reason.** The Greek (Brenton 7:17, aligned to 1738's 7:17): *Καὶ
   ἀνέβησαν υἱοὶ Ἡσαῦ, καὶ οἱ υἱοὶ Ἀμμών, καὶ παρενέβαλον ἐν τῇ ὀρεινῇ* (the sons of Esau and the sons of Ammon went up into the hill
   country); the Vulgate has no such verse. Castellio puts the Moabites for the Ammonites, because the verse before (7:16, Greek and his
   alike) has just camped the Ammonites in the valley (*Tum Ammonītæ … castra sua in vallem trānstulērunt*). His margin says so: **1573**
   (canvas 342, hOCR) *Ammonitæ legit[ur], sed ij in valle castra posuisse dicuntur.* beside the line, **1554** the same (canvas 294, hOCR,
   *…tæ legitur, … fuisse dicu- / tur*), 1738's footnote *c)* (leaf 594). So the change and the footnote are his, not the Leipzig editors'.
   **Why it passes**: as 3 Esdras 1:38 (accepted): a departure from his source that changes who does what, silently in the edited text; a
   reader with the Greek or a modern Judith finds Ammonites here. His own margin gives the reason, short. **Against it**: the camps' placing
   is no turn of the plot. **Recommendation (Claude): accept.**
   **Apply:** `Jdt.7.17` la: `Ēsāīnī autem et Mōabītæ in montem` → `Ēsāīnī autem et Mōabītæ\f + \fr 7:17 \ft Græcē ‘fīliī Ammon’; Castelliō in margine: ‘Ammonītæ legitur, sed iī in valle castra posuisse dīcuntur’ (7:16).\f* in montem`

## C. Left out near the bar

- **7:2, the army's numbers, his margin.** Castellio: *peditum centum quīnquāgintā mīllia, equitum duodecim mīllia*; the margin (1573
  canvas 341, 1554 canvas 294, 1738's footnote *a) L. viginti. b) G. viginti duo.*), the calls at *quinquaginta* and *duodecim* (1573),
  gives the Latin's 120,000 foot (the Vulgate *centum viginti millia* ✓) and the Greek's 22,000 horse. But Brenton's Greek has 170,000
  foot and **12,000** horse (*δεκαδύο*), and the Vulgate **22,000** (*viginti duo millia*): the margin's *G.* matches the Vulgate, not the
  Greek seen here, and his 150,000 is in neither. Which Greek he read was not identified. A note would set three sets of numbers before the
  reader and a margin that does not fit them; numbers, as Tobit's ages and 3 Esdras's lists (left out). **No**; Nathan may want it
  (questions, 1). Likewise 2:9 (r1: 22,000 horse archers, the Vulgate's figure; the Greek 12,000) and the dates and sizes `maps.md` lists
  (1:2–3 the walls, 2:1 the eighteenth year, 7:20 thirty-four days, 8:4 three years and **four** months, all the Greek's).
- **14:15, the mice, his margin.** Beside the Greek's *servōs … ausōs esse dēscendere*, the Vulgate's *mures ex suis cauernis egressos*:
  **1573** (canvas 347, *L. mures ex / suis cauernis / egressos.*), **1554** (canvas 299, *a L. mures*): his. 1738's footnote misprints
  *muros*. A famous phrase, but an alternative wording of the same taunt, as Tobit's footnote *c)* (left out). **No.**
- **16:19, *lūstrātō exercitū*, his margin** *scilicet propter cædem* (1573 canvas 348, 1554 canvas 300; 1738's footnote *b*): a gloss
  (purified because of the slaughter); the Greek *ἐκαθαρίσθη ὁ λαός* the same. **No.**
- **8:1, the genealogy, his margin** *L. Achitobum, Melchiam, Enanem, Nathaniam, Salathielem, Simeonem, et Rubenem* (1573 canvas 342,
  1554 canvas 295 *L.Achito…*; 1738's footnote *d*): the Vulgate's later names (8:1 *filii Achitob, filii Melchiæ, filii Enan, filii
  Nathaniæ, filii Salathiel, filii Simeon, filii Ruben*) beside the Greek's in the text. Names in a line of descent, no person confused.
  **No.**
- **14:13, Achior's circumcision** (*suī membrī præpūtiō circumcīsō, adscītus est in nōmen Isrāēlīticum*, an Ammonite, against Deut
  23:3): in the Greek (14:10) and the Vulgate (14:6) alike; *cum omnī generis suī posteritāte* is the Vulgate's, marked *L.* No departure.
  **No.**
- **The famous places**: Achior's speech (5:5–24), Judith's prayer (9), the beheading (13:7–8), the song (16:1–18): his text is the Greek's
  with the Vulgate's words marked, no departure found in the verses read. **No.**
- **11:1 *aspectū prīmō captus oculīs*** (the Vulgate's 10:17, unmarked), **14:7–11** (Achior's scene in the Greek's place, the Vulgate's
  words of Judith added, marked), **Vulgate 8:14** (left out), **16:23 *tumulō*** (the Greek's cave), **Vulgate 16:26** (chastity, *diebus
  festis procedens*): the compilation the head note describes. **No.**
- **6:17 *Chabris Gothoniēlis*** (r2): *Gothoniēlis* is Castellio's (1573 canvas 341 *Chabris Gothonielis*; 1554 canvas 293 *Gotho…*),
  from the Greek *Γοθονιήλ*, the Septuagint's spelling of Othniel; but this is the father of a Simeonite elder of Judith's day, not the judge
  (Judg 3:9), and the reader has no reason to take him for the judge under this form. **No.**

## D. 1738's footnotes; 1554's and 1573's apparatus

- **All six footnotes are Castellio's margins**, in 1573 and (where read) 1554, not the Leipzig editors': 7:2 *a*/*b* (1573 canvas 341; §C), 7:17 *c*
  (§B 2), 8:1 *d*, 14:15 *a*, 16:19 *b* (§C). The transcription's note on 14:15 is right: 1738 misprints *mures* as *muros*.
- **No annotations on Judith.** 1554's annotations pass from *IN TOBIAM* (*apud parietem*, *perfundito*) to *IN IOBVM* on canvas 835
  (hOCR; no *IVDITH* there), as they pass over Esther; 1573 prints no *ANNOTATIO* block in Judith (canvases 338–348). 1738 has no asterisk
  in Judith (`../jdt1-16-transcription.md`).
- **No preface.** 1554 sets *IVDITHA.* and *CAPVT I.* straight after Tobit's last words in the same column (canvas 290), with no preface,
  argument or chapter summary; 1573 prints *IVDITHA*, an *ARGVMENTVM IN IVDITHAM* (*Nabuchodonosor, eius in Arphaxadum victoria. Olofernes à
  Rege missus …*) and a summary under each *CAPVT* (canvas 338), which 1738 keeps (its italic summaries) except the *ARGVMENTVM*.
- **1573's other margins**: summaries (*Arphaxadus Medorum rex Ecbatana munit*, *Nabuchodonosor Arphaxadum vincit*, *Assyrij ab Israelitis
  cæsi*); 1738 drops them. None is a note.
- **1573's verse numbers** where looked at are 1738's (1:2–15, 2:3–5, 7:2–3, 7:15–17, 8:2–4, 14:14–16, 16:7–19, 16:27).

## E. `docs/editions.md`

Added a section "Judith in 1554 and 1573 (phase 2 notes search, 2026-12-11)" after "Judith in 1738": the *admonitio*'s word on Judith and
on the *L.* marks in books from the Greek, the same marks in both, the six footnotes as his margins (with 1738's *muros*), no annotations
and no preface, 1573's *ARGVMENTVM* and summaries, the place after Tobit in both, the verse numbers; the 1738 section's two "not checked"
answered. Marked unverified: no page image seen.

## Questions for the edition summary

1. **7:2's numbers** (§C): left out; if Nathan wants Castellio's margin given, the note must say that its *G.* does not fit Brenton's
   Greek (12,000 horse) but the Vulgate (22,000), and that his 150,000 foot is in neither.
2. **1573's *ARGVMENTVM IN IVDITHAM***: as 3 Esdras's and Tobit's preface, 1738 omits it; whether to print it is Nathan's (not a note).

## Check

`python -m pipeline review check jdt1-16-phase2/notes.md --to text/draft/JDT.preview.usfm` (2026-12-11): 2 items, 2 Apply lines,
**2 ok**. Proposed Latin through `python -m pipeline latin macron-check`: *Hebraicē*, *ūsque* as the settled notes; *redītur* as the
lexicon (not *reditur*); *Ammon* as the preview; the unknowns are *Castelliō*, *Græcō*, *Græcum*, *Græcē*, *Ammonītæ* (as the settled
text) and *interseruit* (Castellio's *interseruimus*).
