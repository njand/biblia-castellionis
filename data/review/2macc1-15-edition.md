# 2 Maccabees, phase 2: the edition

*2026-12-18. Decision 85's phase 2 (PLAN.md §4), after phase 1's approval (`2macc1-15-transcription.md`, decision 142). Gate 2:
the book settled → `text/2MA.usfm`. The work: `2macc1-15-phase2/` (`STATUS.md` every call; `maps.md`; `BRIEF.md`, `r1.md`–`r4.md`;
`notes-brief.md`, `notes.md`; `PROOF.md`, `p1.md`, `p2.md`; `quantity.md`; `merge.py`, `names-forms.tsv`),
`2macc1-15-draft-fixes.md` (fixes 1–40, applied to the draft), `2macc-orig-fixes.md` (the printed text, for you).*

## State

- **The edition** (`text/draft/2MA.preview.usfm` until settled; `data/decisions/2Macc.layout.tsv` 558 rows, `2Macc.forms.tsv` 347):
  1738's own numbering (decision 90; 558 verses; the margin has no 7:7, numbered at *Hōc pactō* as 1750 and 1573, draft fix 1).
  **Prose** throughout, as 1738 and the WEB set it. 118 paragraphs: 1738's indents, mostly the WEB's breaks, a change of speaker,
  and breaks inside long passages (2:25 in the preface; 5:27, 6:23, 7:26, 8:16).
  - **The two letters at the head of the book** (1:1–2:19) unquoted, each salutation opening its letter, as a document that is
    the text itself; **the preface** (2:20–33) unquoted, with a paragraph at 2:25.
  - **Quoted**: speech given in the first person (Eleazar 6:24–28 from *Neque enim*; the seven brothers and their mother);
    the letters inside the story. **Each letter after its frame is a paragraph of its own** (9:19 Antiochus's letter; in
    chapter 11 the four letters at 11:16, 11:22, 11:27, 11:34, opened inside their frame's verse), as 1 Maccabees' ruling of
    2026-12-17 and the settled Ezra 4:11–22. r3 had kept chapter 11's letters in their frames' paragraphs (3 Esdras' way);
    proofreader p2 set them apart, matching 9:19 in this book. Addresses in ordinary case (*Lȳsiās populō Jūdæō salūtem*; r3, as
    Acts 23:26). `propose`'s quotation check flags 11:16, 11:21, 11:22, 11:26, 11:27 and 11:34's pair: false alarms, the
    checker not following a quotation opened in a paragraph inside a verse (checked); 7:6's ‘…’ is the brothers' quotation of
    Moses inside their speech (meant).
  - **Unquoted**: speech reported in the accusative and infinitive or with *ut* (Jeremiah 2:1–3, 2:7–8; Moses 2:11).
- **Castellio's three footnotes** (1738 6:1, 7:24, 13:15) are all his own margins, at the same words in 1554 and 1573
  (`notes.md` §C). Kept in the read lines and the printed text's sources; none becomes a note (decision 88's bar). No
  *G.*/*L.*/*H.* marks in the book.
- **Numbering maps** (`maps.md`): the Vulgate, Brenton and the WEB mapped to 1738's ids, each checked through `parallel.aligned`.
  1738 divides some of the Vulgate's verses (2:16–19, 2:30–33, 4:19–25, 11:36–12:1: the Vulgate's 11:38 opens 1738's 12:1).
- **Proofread** (p1 chapters 1–8, p2 9–15, every verse): every word difference from 1738 an approved rule or a listed fix; each
  chapter's first word checked; 58 forms rows and 4 layout rows. Names scanned across the book: none of them is marked two ways.
- **The second pass** (`quantity.md`, the audit's finder for length-only homographs, decision 146, run on the preview since the
  book has no gold yet): 7 candidates, all real, fixed: 5:3 *mōtūs*, 6:12 *adversōs cāsūs*, 7:37 *inter cruciātūs* (accusative
  plurals); 6:31 *Hōc ille pactō*, 7:7 *Hōc pactō*, 9:22 *ex hōc morbō*, 14:46 *hōc modō* (ablatives). The proofreaders found 13
  more of the same kinds the finder missed (*cōnflīctūs*, *concursūsque*, *jactūs* in 5:3's list; 7:13, 13:18 and 13:26 *hōc*; 9:16
  *sūmptūs*, 10:21 *exercitūs*, 13:3 *prīncipātūs*; the perfects 5:5 *fūgit*, 6:28 and 8:35 *vēnit*, 12:35 *effūgit*), each
  checked against its sentence.
- **Title** (to set on settling): `\mt1 Māchabæōrum` / `\mt2 Liber Secundus`, beside 1 Maccabees' `\mt2 Liber Prior`
  (`\h Māchabæōrum II`, `\toc1 Māchabæōrum Liber Secundus`, `\toc2 Māchabæōrum II`; the preview has `Machabaeorum liber 2`).
  1738 heads it *MACHABAEORVM LIBER II.* (question 4).

## Calls made (for Nathan's later reading)

1. **Draft fixes** (`2macc1-15-draft-fixes.md`, 40, each checked against the read lines and 1750, applied to `text/draft/2MA.usfm`):
   1. 7:7 numbered.
   2. OCR misprints left in the read lines (*Domlnum*, *uldens*, *omnls*, *IgiturNicanor*, *capiteNicanoris* and others).
   3. 8:8 *hominum* → *hominem*, after the Greek and 1750.
   4. 13:2 and 14:14, whose verse starts fell inside a word (29–30; the printed text the same, below).
   5. The draft's own u/v and i/j slips: 7:10 *exservit* → *exseruit*, 13:23 *quasuis*, 3:13 *adjudicabat*, 12:11 *adjuturos*.
2. **Rules** (decision 30 under decisions 37 and 42): six rows, siblings of approved ones:
   - *contemtionem* → *contemptionem*;
   - *adparuisse* → *apparuisse*;
   - numerals and ordinals written apart: *octogintaquinque*, *trigintaquinque*, *vicesimoquinto*, *vicesimaquinta* (this book's
     own 11:33 has *vīcēsimā quīntā*).

   The approved rules already gave *appāritūrum*, *cōnsūmpsisset*, *absūmpsisset* and *bēluīs*. 6:23 *cāniciē* is Castellio's form
   of *cānitiē* (with macrons only; respelling it would be a rules question). 5:3 *āere* (the air), not the ae rule's *ære*.
3. **Forms** (readers, proofreaders, the second pass):
   - first- and second-declension ablatives the preview left short;
   - fourth-declension plurals and genitives;
   - perfects it took for presents;
   - the adverb *hīc* (7:3, 7:39 *Hīc rēx*, as the settled books; 9:11, 15:40, after the Greek's ἐνταῦθα; 3:32 *Hīc pontifex*);
   - adverbs in *-ē* and vocatives in *-e* (7:9 *furiōse*, 7:34 *impie*, 14:36 *ō sāncte*);
   - 6:21 *ūtī*, the infinitive of *ūtor*;
   - 9:5 *vīscerum*;
   - 11:9 *cōnfodere*, the infinitive.
4. **Names**:
   - *Onias* without macrons, as the settled 1 Maccabees and Sirach (no dictionary marks it; r1's *Onīās* undone, 13 rows), the
     ablative *Oniā*.
   - *Nīcānor* and *Eupator* with short obliques (*Nīcānoris*, *Eupatoris*, after Gaffiot); *Māchabæus* with the long a.
   - Kept in Castellio's spelling, book by book, as printed: *Cælēsyria*/*Cœlēsyria*, *Chasleu*/*Casleu*, *Sennacheribum*,
     *Berrœam*, *Zacchæō*.
   - *fustigio* and *per mare medium* as printed (1750 the same).
5. **14:9** (`notes.md` §G 3): the notes reader proposed moving the verse start to *Hīs omnibus perspectīs*, where 1573 has it. On
   leaf 1150, column 2, the margin's *9* stands beside the line *…bens Nam eorum, quos dixi, im-*, and *His omnibus perspectis*
   opens a line with no number. So 1738 itself starts 9 at *Nam eōrum*. This is not a number set beside the wrong line, as at
   13:2 and 14:14. **Kept** under decision 90, as at 4:35 and 6:22, where 1573 also differs (question 3).
6. **Edition history** (`docs/editions.md`, "2 Maccabees"): the three footnotes are his margins in 1554 and 1573; 1573 numbers
   7:7, which 1738's margin lacks; 1554 and 1573 set the second part of his Josephus history after this book, which 1738 leaves
   out; 1573 starts 14:9 at *His omnibus perspectis*. From the MDZ hOCR; the 1738 pages seen for 13:2, 14:9 and 14:14.

## For Nathan

1. **Four notes** (`2macc1-15-phase2/notes.md`, 4 Apply lines ok against the preview):
   1. A head note at 1:1, shortened so as not to repeat 1 Maccabees' (*Hunc quoque librum, ut priōrem, Castelliō ex Græcō
      trānstulit; in ejus ēditiōnibus inter Testāmenta stat, ante historiam quam ex Jōsēphō addidit. Ēditiō Lipsiēnsis eum Veteris
      Testāmentī postrēmum pōnit.*).
   2. 4:40 *tyrannō*: the Greek gives it as the man's name, *Tyrannus*; Castellio follows the Vulgate.
   3. 12:24 *Sōsitheō*: Castellio's own reading in 1554, 1573 and 1738, where the Greek has *Dositheus*.
   4. 12:36 *Gorgiānīs*.

   **Recommended: accept all four.**
2. **The printed text, 13:2 and 14:14** (`2macc-orig-fixes.md`): `text/orig/2MA.usfm` starts both verses inside a word. The read
   lines took the margin numbers at the line where they stand, mid-word. On the page (leaf 1149, column 1, line 31; leaf 1151,
   column 1, line 6) the numbers stand beside the lines that hold *et cum eo Lysiam* and *Tum extranei*, and 1573 (canvas 699)
   starts the verses there. To apply by hand:
   - 13:1 ends *in Iudæam,* and 13:2 begins *et cum eo Lysiam*;
   - 14:13 ends *summi templi.* and 14:14 begins *Tum extranei*.

   **Recommended: accept.**
3. **14:9**: keep 1738's start at *Nam eōrum* (decision 90; the page prints it so), or move it to *Hīs omnibus perspectīs* as 1573
   and the notes reader proposed? **Recommended: keep 1738's**, with 1573's place recorded here and in `docs/editions.md`.
4. **The title**: `\mt1 Māchabæōrum` / `\mt2 Liber Secundus`, matching 1 Maccabees. **Recommended.** In passing: 1 Maccabees'
   head note spells *Machabæōrum* without the long a that its title and text give. That is a fix for `text/1MA.usfm`, not made
   here (another workstation's book).
5. **The letters in chapter 11** as paragraphs of their own after their frames (p2; as 9:19 and 1 Maccabees), or inside their
   frames' paragraphs (r3)? **Recommended: their own paragraphs** (applied in the preview; dropping p2's four layout rows restores
   r3's).
6. **Settle**:
   - the notes applied, with 13:2/14:14 and 14:9 and the title as decided;
   - the book moved into `text/2MA.usfm`, the draft and preview removed;
   - gold rebuilt; ledger `settled`; a site build.

   **Recommended.**

**Decision:** Nathan, 2026-12-18: "Yes, as recommended". All four notes accepted (the head note shortened); 13:2 and 14:14 corrected by hand in `text/orig/2MA.usfm`; 14:9 kept at *Nam eōrum* (1738); the title `\mt1 Māchabæōrum` / `\mt2 Liber Secundus`; chapter 11's letters in paragraphs of their own; the book settled → `text/2MA.usfm` (decision 150).
