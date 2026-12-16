# The Letter of Jeremiah and Baruch: light notes

**Progress (2026-12-14):** all parts written. **§A** the two head notes on Castellio's *G. L.* (Letter 1:1, Baruch 1:1); **§B** three more
proposed: the Letter 1:2 (his margin on *septem sæcula*), Baruch 3:3 (*ēnectōrum* for "the dead", his margin) and 3:36 (*quæ … compāruit*,
against the Vulgate's *vīsus est*); **§C** fixes (none to the words; one pointer); **§D** left out near the bar; **§E** order and place in
1554 and 1573 (decision 112); **§F** 1738's footnotes and 1554's and 1573's apparatus; **§G** `docs/editions.md`; the check.

Phase 2 of decision 85 (PLAN.md §4), under `notes-brief.md` here, which follows `../sir1-51-phase2/notes-brief.md` (and through it the
Wisdom and Judith briefs) with decision 88's bar; model `../sir1-51-phase2/notes.md`. Verse ids are 1738's (decisions 90, 112). The Latin
quoted is `text/draft/LJE.preview.usfm` and `text/draft/BAR.preview.usfm` as they stood on 2026-12-14; the Apply lines are checked against
them (each old text inside one line, no marker in it) and must be checked again if a preview is rebuilt.

**Sources read:**
- `../epjer-notes-candidates.md` (one mark, 33), `../bar-notes-candidates.md` (none), `maps.md` here ("For the notes search"), `r1.md`,
  `r2.md`, `PROOF.md` here (grepped), the phase 1 readers' files `../bar-epjer-readers/reader-01.md`–`03.md`,
  `../epjer1-bar1-5-transcription.md`, `../epjer-bar-draft-fixes.md` §1, the `%` rows of `data/witnesses/read-1738/EpJer1.tsv` and
  `Bar1-5.tsv`; the settled head notes of Tobit, 3 Esdras, Judith, Wisdom and Sirach and Lamentations' 1:0 (`text/*.usfm`).
- The Clementine Vulgate, Brenton's Greek and the WEB through `parallel.aligned(key, 'EpJer' | 'Bar')` (1738's ids) at the verses named.
- **1573** (MDZ bsb10141277): hOCR of canvas **16** (the *Ad lectores admonitio*) and **553–562** (Jeremiah's end to Ezekiel's start); canvases
  found by the search API (*furfuribus* 557, *marmorato* 558, *BARVCHVS* 558–559, *enectorum* 559, *comparuit* 560). **Page images seen**:
  557 (the Letter's head), 558 (Baruch's head, the *G.L.* in the margin).
- **1554** (MDZ bsb10196330): hOCR of canvases **7** (the *admonitio*) and **480–488**; search API (*furfuribus*, *marmorato* 484,
  *BARVCHVS* 484, *enectorum*, *comparuit* 486). **Page images seen**: 483 (the Letter's head), 484 (Baruch's head).
- **1738** leaf 940 (`sources/archive/crops/1738-page-0940.jpg`, whole page): Baruch's head, no *G. L.*; 1750's OCR
  (`sources/archive/1750/text.txt` ~121975) the same (OCR only).

## A. The head notes: Castellio's *G. L.*

**Decision:** items 1 and 2 accepted (Nathan, 2026-12-14, "Yes, as recommended", on `data/review/epjer1-bar1-5-edition.md`; decision 114).
1. **The Letter 1:1, *G. L.* and the one *L.* … *G.*** 1738 prints an italic *G. L.* on a line of its own above the title (`text/orig/LJE.usfm`
   `\mt2 G. L.`), and one pair inside, 33 *sunt L. istorum numina G. lignea*; the edited text drops both (`../epjer-bar-draft-fixes.md` §1;
   the preview's title is the edited one). **They are Castellio's**: **1554** (canvas 483, image) *G.L. EXEMPLVM EPISTOLAE, quam Ieremias …*,
   the mark on the title's first line; **1573** (canvas 557, image) the same, *G. L. EXEMPLVM EPISTOLAE, QVAM …*; the pair at 33 in both
   (1554 canvas 484 *Listorum numina G.lignea*, 1573 canvas 557 *33 … L. iſtorum numina G. lignea*, hOCR).
   **What they mean.** The *admonitio* (1573 canvas 16, hOCR; 1554 canvas 7, hOCR, the same list): *Vetus de Hebræo, exceptis Iuditha,
   Sapientia, Ecclesiastico, tertio Esdræ, epistola Ieremiæ, Barucho, Machabeis, parte Esdræ* [= Esther] *Danielis: quæ cùm in Hebræo non
   extent, de Græco transtulimus*; and for books extant in Hebrew, what he found in the Greek or the old Latin and not in the Hebrew he
   inserted, *& Græca prænotauimus litera G, Latina aut litera L. aut vtraque, ambabus, G.L. vsque ad H.*; *Atque idem fecimus in libris de
   Græco translatis, si quid in Latino amplius inuenimus.* So the *G. L.* before the title, with no *H.* after it (Baruch follows, then
   Ezekiel), marks the whole Letter as extant in Greek and Latin, not in Hebrew: the same use as 3 Esdras's *G. L.* (settled note at 1Esd 1:1)
   and Lamentations' *G. L.* … *H.* round the prooemium the Hebrew lacks (settled note at Lam 1:0). It matters here because 1554 and 1573 print
   the Letter inside Jeremiah's book, under the running head *IEREMIAS* (§E), so it is marked as an addition to a Hebrew book. Inside, the
   Letter is translated from the Greek (`maps.md`: 34, 35, 39, 57 follow the Greek against the Vulgate), and 33's *L.* … *G.* is the second
   rule: *istorum numina* is the Vulgate's *dii illorum* (6:38), which the Greek (*τὰ ξύλινα*) lacks.
   **Anchor 1:1**: the title is the edition's own (`\mt1`), and a note cannot hang on it; 1:1 as the other head notes.
   **Why it passes**: decision 92's model, as 3 Esdras 1:1 and Sirach 1:1 (accepted): the edition drops marks the printed text keeps, and a
   reader meets a book no Hebrew Bible has. **Recommendation (Claude): accept.**
   **Apply:** `EpJer.1.1` la: `ā Babylōniæ rēge Nabūchodonosōre,` → `ā Babylōniæ rēge Nabūchodonosōre\f + \fr 1:1 \ft Castelliō tōtī epistolæ notam G. L. præposuit: Græcē et Latīnē exstat, nōn Hebraicē. In admonitiōne ad lēctōrēs eam ex Græcō sē trānstulisse dīcit; quæ autem amplius in Latīnō invēnit, ea interseruit et litterā L notāvit, ūsque ad G, quā ad Græcum redītur: hīc ūnō locō, 1:33. Notæ hīc omittuntur, in textū, ut impressus est, servantur.\f*,`
2. **Baruch 1:1, the *G. L.* 1738 leaves out.** **1554** (canvas 484, image) sets *G.L.* on the line of *CAPVT I.*, right of it, above the
   drop capital *VERBA*; **1573** (canvas 558, image) *G.L. 1* in the left margin beside 1:1. **1738** (leaf 940, image) prints *BARVCHVS.*,
   *CAPVT I.*, the summary and *VERBA* with no mark (the phase 1 readers' "no marks in Baruch" is right for 1738); 1750's OCR shows none
   either. So Castellio marked Baruch as he marked the Letter, and the Leipzig editors (or an earlier printer: 1681–1726 not checked) dropped
   it. The *admonitio* names *Barucho* among the books from the Greek. Neither the printed text (1738) nor the edited text has a mark to
   explain, so this is a lighter call than item 1: the note says where the book comes from (as Lamentations' 1:0 did for its prooemium) and
   that Castellio marked it.
   **Why it passes (narrowly)**: with item 1 accepted, the Letter would carry a note on its source and Baruch, the longer book from the same
   lost-Hebrew status, none; and the mark is Castellio's, missing only from the base edition. **Against it**: no word of the text depends on
   it. **Recommendation (Claude): accept**, short.
   **Apply:** `Bar.1.1` la: `quem scrīpsit Bārūchus,` → `quem scrīpsit Bārūchus\f + \fr 1:1 \ft Castelliō tōtī librō notam G. L. præposuit, quam ēditiō Lipsiēnsis omittit: Græcē et Latīnē exstat, nōn Hebraicē. In admonitiōne ad lēctōrēs eum ex Græcō sē trānstulisse dīcit.\f*,`

## B. Three more proposed

**Decision:** items 3, 4 and 5 accepted (Nathan, 2026-12-14, "Yes, as recommended", on `data/review/epjer1-bar1-5-edition.md`; decision 114).
3. **The Letter 1:2 *ad septem sæcula*: his margin, *sæculum vocat decem annōs*.** 1738's footnote *c)* (leaf 938, call before *sæcula*).
   It is **Castellio's margin**: **1554** (canvas 483, image) *a. seculum / uocat decé / annos.*; **1573** (canvas 557, hOCR) *a feculú vo- /
   cat decé an- / nos.* The Greek *ἕως γενεῶν ἑπτά* and the Vulgate *usque ad generationes septem* (both aligned to 1:2) say seven
   generations; Castellio's *sæcula* read as centuries would make the exile seven hundred years, and his margin makes it seventy, the term
   Jeremiah gives (the settled Jer 29:10 *simul ac complēverit Babylōn annōs septuāgintā*). **Why it passes**: as Sirach 45:31 and Tobit's
   margin (accepted): his own one line keeps a reader from misreading a number. **Against it**: the reader of the Latin may take *sæcula*
   loosely anyway. **Recommendation (Claude): accept.**
   **Apply:** `EpJer.1.2` la: `ad septem sæcula;` → `ad septem sæcula\f + \fr 1:2 \ft Græcē et Vulgāta ‘generātiōnēs septem’; Castelliō in margine: ‘sæculum vocat decem annōs’.\f*;`
4. **Baruch 3:3 *precēs ēnectōrum Isrāēlītārum*: "the prayer of the dead".** The Greek *τῆς προσευχῆς τῶν τεθνηκότων Ἰσραὴλ*, the Vulgate
   *orationem mortuorum Israël*, the WEB *the prayer of the dead Israelites* (all aligned to 3:3, 1738's verse; `maps.md` calls it 3:4).
   Castellio has *ēnectōrum* (worn out, done to death) and a margin, 1738's *ff) calamitosorum, et pæne exstinctorum*: **1554** (canvas 486,
   hOCR) *a. calamito- / forú, & pe- / nè extin-* [*ctorum*]; **1573** (canvas 559, hOCR) *a calamito- / forum, & pe- / ne extincto- / rum.*
   So he reads "the dead" as the living exiles, as good as dead, and says so. The verse is a known place (prayers of or for the dead in the
   sixteenth-century debates: background, not from a source read here). **Why it passes**: decision 88's theological weight: Castellio's
   Latin departs from the Vulgate's familiar words exactly where a reader would want to know, and his margin gives the reason. **Recommendation
   (Claude): accept.**
   **Apply:** `Bar.3.3` la: `precēs ēnectōrum Isrāēlītārum` → `precēs ēnectōrum\f + \fr 3:3 \ft Græcē et Vulgāta ‘mortuōrum’; Castelliō in margine: ‘calamitōsōrum, et pæne exstīnctōrum’.\f* Isrāēlītārum`
5. **Baruch 3:36 *quæ deinceps compāruit in terrīs, et apud hominēs versāta est*.** The Vulgate (its 3:38, aligned to 3:36) *Post hæc in
   terris visus est, et cum hominibus conversatus est*, masculine, after its 3:36–37 *Hic est Deus noster … Hic adinvenit omnem viam
   disciplinæ*: God is seen on earth (the verse long read of the incarnation: background, not from a source read here). The Greek *Μετὰ τοῦτο
   ἐπὶ τῆς γῆς ὤφθη* has no expressed subject; the WEB *Afterward she appeared upon earth*. Castellio's *quæ* (feminine) refers it to *omnem
   scientiæ viam* of 3:35: the way of knowledge, given to Jacob, appeared on earth. **1554** (canvas 486, hOCR) and **1573** (canvas 560,
   hOCR) the same words; no margin. **Why it passes**: decision 88: a famous verse where his grammar takes a side the Vulgate's reader would
   not expect. **Against it**: he follows the Greek's sense as modern versions do; no margin of his. **Recommendation (Claude): accept.**
   **Apply:** `Bar.3.36` la: `apud hominēs versāta est.` → `apud hominēs versāta est\f + \fr 3:36 \ft Vulgāta ‘vīsus est … conversātus est’, virīlī genere, dē Deō; Græcē subjectum nōn exprimitur; Castelliō ‘quæ … versāta est’, dē scientiæ viā.\f*.`

## C. Fixes (not notes)

None to the words. 1554 and 1573 agree with 1738's words wherever compared here (the Letter 1–3, 7 apart, 33, 52, 57; Baruch 1:1, 3:3, 3:36,
5:6). One pointer: the preview's Letter title is `\mt1 Jeremiae epistola`, without the edition's spelling (`Jēremīæ`, as Lamentations'
`\mt2 Jēremīæ`); titles are Claude's (`PROOF.md`).

## D. Left out near the bar

- **The Letter 52 *nec ut lūna lūcent***: the Greek (67) and the Vulgate (6:66) have both "nor shine as the sun" and "nor give light as the
  moon"; Castellio only the moon. **1554** (canvas 484, hOCR) *nec ut luna lucēt* and **1573** (canvas 558) *nec vt luna lucent*: his own
  shortening, not 1738's. Nothing turns on it. **No.**
- **The Letter 7 *Meus enim angelus***: **1554** (canvas 483, hOCR) *Meus enim genius uobis adest*; **1573** (canvas 557) *angelus*, as 1738.
  The edited text follows 1738; an edition fact (§G), not a note.
- **The Letter 34, 35, 39, 57** (the Greek against the Vulgate: *nec … possunt … relinquere*, *furfuribus*, *artifices*, *marmorātō*): he
  follows the Greek, his base; the head note says so. **No.** 57's footnote *a) tectorio* (1554 canvas 484 *c.tectorio*, 1573 558 *c
  tectorio*) glosses *marmorātō*. **No.**
- **The Letter 40 *Ostendunt enim … quam falsī sint et probrōsī***: the Greek (47) and the Vulgate (6:47) say they left lies and reproach to
  those after; a free rendering, no doctrine. **No.**
- **Baruch 1:1 *Asadiæ*, footnote *b) Latinus legit, Sadei*** (1554 canvas 484 image *a.Latinus legit, Sadei.*; 1573 558 image): a name's
  variant (the Vulgate *Sedei*). **No.**
- **Baruch 5:6 *ut fīliōs rēgiōs***: the Vulgate's *sicut filios regni* against the Greek's *ὡς θρόνον βασιλείας* (WEB *on a royal throne*):
  here he takes the Latin unmarked; footnote *o) honorifice gestatos* (1554 canvas 487 *a. honori-*, hOCR) glosses *sublīmēs*. A reader loses
  nothing. **No**; near the bar.
- **Baruch 2:22 *Jōvæ dictō*** for *Κυρίου* / *Domini Dei vestri*: his name for God, once in the book; the front matter's matter. **No.**
- **Baruch 4:30–31 *īnfēlīcēs*** (the Greek's *Δείλαιοι*) against the Vulgate's *Nocentes peribunt*: the Greek. **No.**
- **The other footnotes** (Baruch d)–n): *a Domino ius est …*, *in cuius tutela sit*, *Israelitarum*, *potestatem*, *inuisus fœdusque vt
  mortui*, *vita*, *viuant*, *posteri …*, *curat: nam quos nominamus, nouimus …*, *Babylon*; the Letter's *d) simulacrorum*): glosses on a
  clear text; decision 67. **No.**

## E. Order and place in 1554 and 1573 (for decision 112 and `docs/editions.md`)

- **Both print the Letter, then Baruch, by Jeremiah**, not among the Apocrypha: Jeremiah, Lamentations, the Letter, Baruch, Ezekiel.
  **1554**: Lamentations ends on canvas 483 (*instaura tempora nostra, qualia fuere quondam.*) and the Letter follows in the same column,
  with no *CAPVT*, under the running head *IEREMIAS.* (483–484); Baruch begins on 484 (*BARVCHVS*, *CAPVT I.*, *G.L.*), running head
  *BARVCHVS.* on 485–486; Ezekiel from 487. **1573**: Lamentations ends at the top of 557; the Letter on 557–558 (running head *IEREMIAS* on
  557, pages 1069–1070); *BARVCHVS* on 558 (running head *BARVCHVS* 558–560), chapter V on 561, where Ezekiel begins.
- **Title**: both *G.L. EXEMPLVM EPISTOLAE, quam Ieremias ad abducendos Babylonem à Babyloniæ rege captiuos misit, vt eis exponeret quæ à
  Deo in mandatis habebat.* (images), as 1738. The *admonitio* calls it *epistola Ieremiæ*, listed before *Barucho*.
- **Numbering**: the Letter has no chapter in either. **1573** numbers it **1–58** as 1738 (hOCR: 2–58 in order, 9, 11 and 12 misread by the OCR; 1 by the
  drop capital), and Baruch in five chapters with 1738's numbers where seen (chapter 2 to 35, 3 to 36, 4 to 36, 5 to 9; chapter 1 to 20).
  **1554** prints no verse numbers (as in Ecclesiasticus).
- **Apparatus in 1573** (hOCR): *IN EPISTOLÆ EXEMPLVM Argumentum.* (*Peccatorum cumulus. Iudæorum captiuitas. … Idolorum exacta
  descriptio.*; 1738 prints it as the Letter's italic summary, per its vote, not compared word by word), *IN TOTVM BARVCHVM Argumentum.*
  (*Coactum argentum pro templo Iouæ. Liber legendus. …*; 1738 does not print it), a summary under each *CAPVT* (1738 keeps them), margin
  cross-references (the Letter *Esaie 44.9*, *Sap. 13.2*, *Esa. 46.6*; Baruch *Infra 2.6*, *Dan. 9.5*, *Deut. 28.15*, *Leuit. 26.14*,
  *Infra 5.6*) that 1738 drops. No annotation on either book found (canvases 557–561; 1554's annotations not searched beyond the search API:
  *BARVCHVM* no hit).
- **For Nathan (decision 112)**: Castellio's own order is the Letter before Baruch, both after Lamentations as part of the Jeremiah group,
  the Letter a separate piece with its own title and no chapter number (not Baruch 6). 1738 keeps that order; the edition's book of its own
  matches 1554 and 1573. Where the two stand in the edition (by Jeremiah, as Castellio, or in the Apocrypha section) is for Nathan.

## F. 1738's footnotes; 1554's and 1573's apparatus

- **1738's footnotes are Castellio's margins**: the Letter's *c)* (*sæculum vocat decem annos*: 1554 483 image, 1573 557), *d)*
  (*simulacrorum*: 1573 557 *b fimula- / crorum*), *a)* (*tectorio*: 1554 484, 1573 558); Baruch's *b)* (*Latinus legit, Sadei*: 1554 484, 1573
  558, images), *c)* (*quo nostra peccata agnoscamus …*: 1573 558), *d)* (*a Domino ius est …*: 1573 558), *ff)* (*calamitosorum …*: 1554 486,
  1573 559), *g)* (*potestatem*: 1573 559 *b poteſta.*), *i)*, *k)* (*vita*, *viuant*: 1573 560), *l)* (*posteri*: 1573 560), *o)* (*honorifice
  gestatos*: 1554 487). 1573 reletters by page (*a*, *b*, *c*), 1738 by leaf. The rest not compared one by one.
- **The *G. L.*** at the Letter's title in all three; at Baruch 1:1 in 1554 and 1573 only (§A).

## G. `docs/editions.md`

Added a section "The Letter of Jeremiah and Baruch in 1554 and 1573 (phase 2 notes search, 2026-12-14)" after "The Letter of Jeremiah and
Baruch in 1738": the place and order, the title, the *G. L.* (and Baruch's, which 1738 drops), the *admonitio*'s list, the numbering, the
apparatus, the footnotes as his margins, the Letter 7 *genius* in 1554. The 1738 section's "not yet checked" lines answered there. Marked
unverified: what is from the hOCR only.

## Questions for the edition summary

1. **§A item 2**: Baruch's head note on a mark only 1554 and 1573 print: accept, or leave Baruch without a note?
2. **§B**: the three notes (Letter 1:2, Baruch 3:3, 3:36).
3. **Decision 112**: the place of the Letter and Baruch in the edition, given Castellio's (§E).
4. **1573's two *Argumenta*** (1738 prints the Letter's as its summary, omits Baruch's): whether to print Baruch's is Nathan's (not a note).

## Check

`python -m pipeline review check data/review/epjer-bar-phase2/notes.md --to text/draft/LJE.preview.usfm` and `--to
text/draft/BAR.preview.usfm` (2026-12-14): 5 items, 5 Apply lines; against LJE the two `EpJer` lines **ok**,
against BAR the three `Bar` lines **ok** (each run reports the other book's lines as missing, as expected). Proposed Latin through `python -m pipeline latin macron-check`: *Hebraicē*, *ūsque* as the
settled notes; *Lipsiēnsis* as the front matter (*ēditiō Lipsiēnsis*; the lexicon's W has *līpsiēnsis*); unknowns *Castelliō*, *epistolæ*,
*Græcum*, *Græcē*, *Græcō*, *interseruit*, *præposuit*, *pæne* (as the settled notes; the lexicon does not take *æ*).
