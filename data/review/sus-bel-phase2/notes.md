# Susanna and Bel: light notes

**Progress (2026-12-14):** all parts written. **§A** the two head notes on Castellio's *G. L.* (Susanna 1:1, Bel 1:1); **§B** one more
proposed, Susanna 45 (*animum* for "the holy spirit"); **§C** the titles; **§D** fixes for Claude (not notes: one verse start); **§E** left
out near the bar (the 46 margin, the trees' pun, the Vulgate's Bel 14:42 and the 39 against 42); **§F** place, order and apparatus in 1554,
1573 and 1738; **§G** `docs/editions.md`; the check.

Phase 2 of decision 85 (PLAN.md §4), under `notes-brief.md` here, which follows `../epjer-bar-phase2/notes-brief.md` (and through it the
Sirach, Wisdom and Judith briefs) with decision 88's bar; model `../epjer-bar-phase2/notes.md`. Susanna and Bel are books of their own
(Nathan, 2026-12-14; decision 116, `../sus-bel-split.md`), in 1738's numbering (decision 90). The Latin quoted is
`text/draft/SUS.preview.usfm` and `text/draft/BEL.preview.usfm` as they stood on 2026-12-14; the Apply lines are checked against them (each
old text inside one line, no marker in it) and must be checked again if a preview is rebuilt.

**Sources read:**
- `maps.md` here ("For the notes search"); `../sus-notes-candidates.md` and `../bel-notes-candidates.md` (`python -m pipeline notes Sus`,
  `notes Bel`: one mark, Susanna 1:1 *G.L.*, nothing else; no Hebrew); `../dan1-14-edition.md` item 6; `../dan1-14-transcription.md`;
  `../dan1-12-phase2/notes.md` §A (Daniel's *G.* … *CHAL.* / *H.* and the settled note at 3:23); the read lines
  `data/witnesses/read-1738/Dan1-14.tsv`, leaves 1017–1021 (the `%` rows: one footnote, leaf 1019 *a) in huius necem non consentio.*);
  `text/orig/SUS.usfm`, `BEL.usfm`, `HOS.usfm`; the settled head notes of 3 Esdras, Judith, Wisdom, Sirach, the Letter and Baruch, and
  Daniel's notes (`text/*.usfm`).
- The Clementine Vulgate (`sources/parallel/vulgate/Dan.tsv` 13–14), Brenton's Greek (Theodotion: `lxx/Sus.tsv`, `Bel.tsv`) and the WEB at
  the verses named.
- **1573** (MDZ bsb10141277): hOCR of canvases **16** (the *admonitio*), **22** (the list of books), **611–615**; canvases found by the
  search API (*Susanna* 612–613, *Ioacimus* 612, *Habacucus* 614, *consentio* 613). **Page images seen**: 612 (Susanna's head, the *G. L.*),
  613 (verse 46 and its margin; Bel's head), 614 (Hosea's head, the *H.*).
- **1554** (MDZ bsb10196330): hOCR of canvases **7** (the *admonitio*), **10** (the list of books), **525–530**; search API (*Susanna*
  527–528, *Habacucus* 529, *consentio*: no hit near Daniel). **Page images seen**: 527 (Susanna's head, the *G. L.*), 528 (Bel's head),
  529 (Hosea's head, the *H.*).
- **1738** leaves 1017 (foot: *CAPVT XIII.* and its summary) and 1018 (head: the summary's end, *G. L.*, 1:1–6, the margin numerals)
  (`sources/archive/crops/1738-page-1017.jpg`, `-1018.jpg`, cropped by the reader).

## A. The head notes: Castellio's *G. L.*

**Decision:** items 1 and 2 accepted (Nathan, 2026-12-14, "Yes, as recommended", on `data/review/sus1-bel1-edition.md`; decision 117).
1. **Susanna 1:1, *G. L.*** 1738 prints an italic *G. L.* on a line of its own between chapter 13's summary and 13:1 (leaf 1018, image;
   `text/orig/SUS.usfm` `\mt2 G. L.`); the edited text drops it. **It is Castellio's, and it runs to Hosea**: **1554** (canvas 527, image)
   *CAPVT XIII.*, then *G. L.* centred above the drop capital; **1573** (canvas 612, image) *CAPVT XIII*, the summary, *G. L.* centred above
   *VIr quidam*. Neither prints any mark at Bel (1554 canvas 528, 1573 canvas 613, images: *CAPVT XIIII.* and the drop capital *A*). The
   return comes at Hosea: **1554** (canvas 529, image) *CAPVT I. H.*, **1573** (canvas 614, image) *H. 1* in the margin beside Hosea 1:1.
   1738 prints Hosea 1:1 without it (read lines leaf 1021; `text/orig/HOS.usfm`). So the one *G. L.* covers Susanna and Bel together, as
   Daniel's chapters 13 and 14, until the Hebrew resumes with Hosea.
   **What it means.** The *admonitio* (1554 canvas 7, 1573 canvas 16, hOCR): the Old Testament *de Hebræo*, except a list ending *Machabæis,
   & parte Esteræ & Danielis: quæ cum in Hebræo non extent, de Græco transtulimus*; and what he found in the Greek or the old Latin and not
   in the Hebrew of a book extant in Hebrew, *id interseruimus, & Græca prænotauimus litera G, Latina aut litera L. aut vtraque, ambabus,
   G.L. vsque ad H.* (1573's wording; 1554's the same in substance). Susanna and Bel are the largest such passage: the same use as the
   *G. L.* at Daniel 3:23 (settled note there) and at Lamentations' prooemium (settled note at Lam 1:0). The text is Theodotion's Greek
   (`maps.md`: the trees *σχῖνον* and *πρίνον*, Bel opening with Astyages' death, Bel 23, 35, 39 with the Greek against the Vulgate).
   **The note says that 1738 prints them as Daniel 13–14** (and 1554 and 1573 with it, §F), since the edition does not.
   **Anchor 1:1**: the title is the edition's own (`\mt1`); 1:1 as the other head notes.
   **Why it passes**: decision 92's model, as 3 Esdras 1:1, the Letter 1:1 (accepted): the edition drops a mark the printed text keeps, and
   a reader meets a book no Hebrew Bible has, out of the place where Castellio printed it. **Recommendation (Claude): accept.**
   **Apply:** `Sus.1.1` la: `fuit nōmine Jōācimus.` → `fuit nōmine Jōācimus\f + \fr 1:1 \ft Castelliō hanc historiam et sequentem (Bēlum et Dracōnem) Daniēlis capita 13 et 14 facit, ut ēditiō Lipsiēnsis; eīs notam G. L. præposuit, ūsque ad H. ante Ōsēam: Græcē et Latīnē exstant, nōn Hebraicē. In admonitiōne ad lēctōrēs Daniēlis partem, quæ Hebraicē nōn exstat, ex Græcō sē trānstulisse dīcit. Nota hīc omittitur, in textū, ut impressus est, servātur.\f*.`
2. **Bel 1:1: the same *G. L.*, no mark of its own.** No edition marks Bel (item 1); the mark before Susanna reaches over it to the *H.* at
   Hosea, and 1738, which drops the *H.*, leaves a reader of the printed text no sign of it at all. With Susanna its own book, Bel would carry
   nothing on its source. **Why it passes (narrowly)**: as Baruch 1:1 (accepted, a mark 1738 lacks): the book comes from the Greek, and
   Castellio marked it so. **Against it**: no word of Bel depends on it; Susanna's note already names Bel. **Recommendation (Claude):
   accept**, short.
   **Apply:** `Bel.1.1` la: `Astyage rēge vīta dēfūnctō,` → `Astyage rēge vīta dēfūnctō\f + \fr 1:1 \ft Castelliō hanc historiam Daniēlis caput 14 facit, ut ēditiō Lipsiēnsis; nota G. L. ante Susannam posita hūc quoque pertinet, ūsque ad H. ante Ōsēam: Græcē et Latīnē exstat, nōn Hebraicē. In admonitiōne ad lēctōrēs eam ex Græcō sē trānstulisse dīcit.\f*,`

## B. One more proposed

**Decision:** item 3 accepted (Nathan, 2026-12-14, "Yes, as recommended", on `data/review/sus1-bel1-edition.md`; decision 117).
3. **Susanna 45 *excitāvit animum juvenis cujusdam puerī*: "the holy spirit" left out.** The Greek (Theodotion, 45) *ὁ Θεὸς ἐξήγειρε τὸ
   πνεῦμα τὸ ἅγιον παιδαρίου νεωτέρου*, the Vulgate (13:45) *suscitavit Dominus spiritum sanctum pueri junioris*, the WEB *God raised up the
   holy spirit of a young youth* (all aligned to 45; `maps.md`). Castellio has *animum* and no *sānctum*; the subject is the *Deus* of his
   44. **1554** (canvas 528, hOCR *necem , excitauit animum iuuenis cuiusdam*) and **1573** (canvas 613, hOCR *excitauit animum*) the same; no
   margin. **Why it passes**: decision 88: a place where what the passage says about God's working changes: a holy spirit stirred in the boy
   becomes his mind roused. **Against it**: Castellio renders *spiritus* by *animus* in many places, and his *excitāvit* keeps God as the
   cause. **Recommendation (Claude): accept**, short; near the bar.
   **Apply:** `Sus.1.45` la: `excitāvit animum juvenis` → `excitāvit animum\f + \fr 1:45 \ft Græcē et Vulgāta ‘spīritum sānctum’; Castelliō ‘animum’.\f* juvenis`

## C. The titles (for Nathan; titles are Claude's, `PROOF.md`)

No edition gives either a title. 1554, 1573 and 1738 print *CAPVT XIII.* and *CAPVT XIIII.* under the running head *DANIEL* (1738 *DANIEL.
Cap. 13*, leaf 1018, image), and 1573's list of books (canvas 22, hOCR) and 1554's (canvas 10) name *Daniel* and no Susanna or Bel. What
Castellio gives is a margin at each story's start: *De Susanna narratio.* (1554 canvas 527, 1573 612, images), *De Belo narratio.* (1554 528
hOCR, 1573 613 image) and *De dracone Babylonico.* beside Bel 22 (1573 614, hOCR; 1554 529 hOCR *…ne Babylo-*). 1738 drops the margins.
- **Susanna**: `\mt1 Susanna` (the preview's), the name as his text and summary give it, as *Tōbīās*, *Jūditha*, *Bārūchus*. No source
  knows a quantity for *Susanna* (`latin macron`: none; the Greek *Σουσάννα*'s ου would give *Sūsanna*, which no dictionary prints): left
  plain, as the preview spells it throughout. Alternative from his margin: `\mt1 Dē Susannā Nārrātiō`. **Recommendation: `\mt1 Susanna`.**
- **Bel**: `\mt1 Bēlus et Dracō`, the two subjects of his margins in his text's forms (*Bēlus*, Gaffiot and W; *dracō*); the preview has
  `Belus et draco` without macrons or capital, and `\h`, `\toc1`, `\toc2` the same. **Recommendation: `\mt1 Bēlus et Dracō`** (and `\h` /
  `\toc` to match).

## D. Fixes (not notes): for Claude

- **Susanna 2/3, the verse start.** The read lines put 3 at *et ab iisdem in lege Mosis eruditam* (leaf 1018 line 16, `#3 et ab`), and the
  maps reader mapped by it. **1573** (canvas 612, image) numbers *3 bonisq; ortam parentibus, & ab ijsdem in lege Mosis eruditam.*, the
  numeral at the line's start; **1738**'s margin *3* stands on the line *bonisque ortam parentibus, et ab* (leaf 1018, image), so it fits
  either; the Vulgate's 3 is *parentes enim illius*, the parents, which is *bonisque ortam parentibus*. The verse starts on leaf 1018 were
  placed by sense (`../dan1-14-transcription.md` item 7). **Recommendation**: move 3 to *bonisque* in `text/orig/SUS.usfm` and the draft (a
  proposal against the approved printed text, decision 57), the maps rows unchanged (Vulgate 3 → 3 still). Words unchanged.
- Two other places where 1573 divides otherwise, **not** recommended: 9 (1573 *vt neque in cœlum*, 1738's reader *et oculos, vt neque*:
  1738's margin numeral is on the line *runt #9 et oculos*, either fits; the Vulgate's 9 begins *Et everterunt sensum suum, et declinaverunt
  oculos*, which supports 1738's reader) and 32 (1573 *(erat enim velata)*, 1738's reader *illi eam conscelerati*: 1738's right margin cut,
  leaf 1018 col. 1; the Vulgate's 32 *At illi iniqui* supports the reader). Bel: 1573 numbers **40** verses, its 40 *Deinde eum attraxit*
  (canvas 614, hOCR), which 1738 prints inside its 39 (leaf 1021): 1738's own numbering stands (decision 90).
- None to the words: 1554 and 1573 agree with 1738's words wherever compared (Susanna 1–3, 45–46, 53–59; Bel 1, 22–23, 32–39), apart from
  1554's *genius* (§F).

## E. Left out near the bar

- **Susanna 46, 1738's footnote *a) in huius necem non consentio.*** (leaf 1019, call before *In huius sanguine*). It is **Castellio's
  margin**: **1573** (canvas 613, image) *a in huius / necem non / consentio.* beside 46, the call *a* before *In*; **1554** (canvas 528,
  hOCR) *necem non* in the margin by the same line. It glosses a clear text (*ego mē extrā omnem culpam pōnō*): decision 67. **No.**
- **Susanna 54–59, the trees and the sentences.** Theodotion's pun, *ὑπὸ σχῖνον … σχίσει σε μέσον*, *ὑπὸ πρίνον … πρίσαι σε μέσον* (Brenton), which
  the Vulgate keeps by taking the Greek names (*sub schino … scindet*, *sub prino … secet*); Castellio names the trees (*sub lentīscō …
  discindet*, *sub īlice … dissecet*) and the pun goes. The story's point (the two elders name different trees) is untouched, and the
  pun's weight (the old argument that Susanna was written in Greek) is the head note's matter. A plant's name is below the bar
  (`ot-notes-process.md`). **No**; near the bar.
- **Bel: 39 verses against the Vulgate's, the Greek's and the KJV's 42.** `maps.md`: the difference is division (1738's 1 = the Greek's 1–2;
  its 29 = 30–31; its 39 = 41–42, as the Vulgate's 39–41), nothing lost, except **the Vulgate's 14:42** (*Tunc rex ait: Paveant omnes
  habitantes in universa terra Deum Danielis …*), which Castellio lacks, as Theodotion and the KJV do. He follows the Greek, which the head
  note says; the decree echoes Dan 6:26. **No note**; if Nathan wants it, a clause in Bel's head note: *Versum Vulgātæ 14:42 nōn habet, ut nec
  Græcus.*
- **Bel 1** (the Vulgate sets Astyages' death at 13:65, the end of Susanna), **Bel 2, 13, 23, 24, 35, 39** (the Greek against the Vulgate,
  `maps.md`): his base text. **No.**
- **Susanna 5** *dē quibus locūtus est Dominus* (an unknown oracle, as the Greek and Vulgate), **15** *suō mōre* for "as yesterday and the
  day before", **44** *Deus* for *Dominus*: paraphrase. **No.**

## F. Place, order and apparatus in 1554, 1573 and 1738 (for `docs/editions.md`)

- **Place**: all three print Susanna and Bel **inside Daniel**, as *CAPVT XIII.* and *CAPVT XIIII.*, under the running head *DANIEL*, after
  Daniel 12 and before Hosea; no title of their own, and no entry in the list of books (1573 canvas 22, 1554 canvas 10: *Daniel*, then
  *Osea*). **1554**: pp. 1040–1043 (canvases 527–529); Bel's end and *OSEA* on 529. **1573**: pp. 1179–1183 (canvases 612–614); Bel ends on
  614 under the running head *OSEA*, Hosea's *Argumentum* following.
- **The marks**: *G. L.* above Susanna's 1:1 in all three; *H.* at Hosea 1:1 in 1554 and 1573, not in 1738 (§A).
- **Summaries**: 1573 prints one under each *CAPVT* (*Ioacimus Babylonis incola Susannæ vir. …*; *Astyagis mors. Cyri regnum. …*), and 1738
  the same (leaves 1017–1018 image, Susanna's; removed from the read lines as summaries are); 1554 none (canvases 527, 528, images).
- **Margins**: 1573 *De Susanna narratio.*, *De Belo narratio.*, *De dracone Babylonico.*, cross-references *Exod. 23* (by Susanna 53) and
  *Deut. 19.19* (62), and the gloss at 46 (*a in huius necem non consentio.*, 1738's one footnote); 1554 the two *narratio* margins, *De
  dracone Babylonico* (hOCR, part), and the 46 gloss (hOCR). 1738 keeps only the gloss.
- **Numbering**: 1573 numbers Susanna 1–64 as 1738 (3 at *bonisque*, 9 at *vt neque*, 32 at *(erat enim velata)*: §D) and Bel 1–40 (1738
  1–39); 1554 prints no verse numbers.
- **Readings**: Bel 32, 34, 37: 1554 *Domini Genius*, *genius*, *Dei genius* (canvas 529, hOCR), 1573 and 1738 *angelus*: another *genius*
  revised after 1554, as the Letter 7. Susanna 55, 59 *Dei nuncius* in all three. Susanna 45 *animum* in all three.
- **No annotation** on either story found in 1573 (canvases 612–614) or in 1554's *IN DANIELEM* as the Daniel reader reported it
  (`../dan1-12-phase2/notes.md`, five lemmas, all in chapters 3–5).

## G. `docs/editions.md`

Added a section "Susanna and Bel in 1554, 1573 and 1738 (phase 2 notes search, 2026-12-14)" after "The Letter of Jeremiah and Baruch in 1554
and 1573": §F's facts with their evidence, the unverified marked (what is from the hOCR only).

## Questions for the edition summary

1. **§A**: the two head notes (Susanna 1:1, Bel 1:1); Bel's is the lighter call.
2. **§B**: Susanna 45 (*animum*), near the bar.
3. **§C**: the titles, `\mt1 Susanna` and `\mt1 Bēlus et Dracō`.
4. **§D**: Susanna 3's start at *bonisque*, a change to the approved printed text.
5. **§E**: the Vulgate's Bel 14:42: no note, or a clause in Bel's head note.

## Check

`python -m pipeline review check data/review/sus-bel-phase2/notes.md --to text/draft/SUS.preview.usfm` and `--to
text/draft/BEL.preview.usfm` (2026-12-14): 3 items, 3 Apply lines; against SUS the two `Sus` lines **ok**, against BEL the `Bel`
line **ok** (each run reports the other book's lines as missing, as expected). Proposed Latin through `python -m pipeline latin
macron-check`: *Hebraicē*, *ūsque*, *Lipsiēnsis* as the settled notes (the lexicon's W has *līpsiēnsis*); unknowns *Castelliō*, *Græcē*,
*Græcō*, *præposuit*, *Susannam* (as the settled notes; the lexicon does not take *æ*, nor know *Susanna*); *Ōsēam* as `text/HOS.usfm`.
Running `notes Sus` and `notes Bel` wrote `../sus-notes-candidates.md` and `../bel-notes-candidates.md` (as the brief asked).
