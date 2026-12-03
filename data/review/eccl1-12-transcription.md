# Ecclesiastes 1–12, phase 1: the transcription

*2026-12-03. Decision 85's phase 1 (PLAN.md §4), begun on Nathan's "Start the next book (Ecclesiastes)." and
continued on "I hit my usage limit while you were working, but it has reset now. Please continue from where you left
off." Gate: the printed text `text/orig/draft/ECC.usfm` approved → `text/orig/ECC.usfm`. The readers' own notes, with
Claude's settlements at their head: `eccl1-12-transcription-readers.md`; their rows, the brief, `STATUS.md` and the
merge script: `eccl1-12-readers/`.*

**Decision:** approved for now (Nathan, 2026-12-03: "Yes, approve", after the summary below, with its recommendations: the versification (point 2), the title (point 3), *angui.* as the page shows it (point 4)); `text/orig/draft/ECC.usfm` moved to `text/orig/ECC.usfm`, its title set to `\mt1 ECCLESIASTES,`, `\mt2 HOC EST,`, `\mt1 CONCIONATOR.` as the page prints it (`\h Ecclesiastes` kept).

## For you

1. **Approve the printed text for now?** `text/orig/draft/ECC.usfm`: every word comes from the lines read on the page,
   on the KJV's numbering. Every chapter has the KJV's verse count (222 verses), and the words match the draft verse
   for verse (`versify` checks: same words, KJV verse counts). It has 13 paragraphs: each chapter's start, and 1:2
   after the heading line of 1:1 (below). The footnotes are not printed (65, kept as `%` rows of the read lines for
   phase 2). There are no *G.*, *L.* or *H.* marks in Ecclesiastes.
2. **The versification** (23 edits, `data/versification/Eccl1-12.draft.edits.tsv`: 9 split, 14 merge; applied to the
   draft and the printed text; decision 30's standing rule). Claude made them, reading every verse of both texts
   against the KJV (no aligner was needed for twelve chapters). Both texts pass the checks. 1738 divides otherwise in
   chapters 1, 2, 3, 5, 6, 7, 8, 9 and 10:
   - **Merged** where 1738 numbers the end of a KJV verse as its own: 2:14 (*Sed hoc quoque scio ego*), 2:21 (*qui
     homini*), 2:26 (*Hoc quoque vanitas est*), 3:22 (*Quis enim eum perducat*), 7:14 (*siquidem utriusque*), 9:9
     (*Nam istud est*), 10:20 (*nec in penetralis*).
   - **Split** where a KJV verse begins inside one of 1738's: 2:25 (the parenthesis *(quis enim plus quam ego …?)*),
     5:9 (*omniumque in terra summus est ipse rex agri colendi*), 6:5 (*et ne solem quidem vidit*), 10:7 (*vidi
     servos in equis*).
   - **Moved** (a split and a merge) where 1738's verse starts a clause from the KJV's: 1:17 (*sed quum mentem*, where
     1738's margin has *meque animo*), 2:9 (*adeoque magnus evasi*; 1738's 9 begins at *Comparavi cantores*, the
     KJV's 8b), 7:22 (*quippe quum tute*), 7:26 (*invenio ego morte acerbiorem feminam*), 7:28 (*quam adhuc animo
     quaero*), 8:17 (*animadverti, ejusmodi*, a line above the margin's 17).
   - **Left as Castellio divides**: 2:19–20, where the KJV's "This is also vanity" (19 end) opens 1738's 2:21 (now
     20), *Quod etiam vanum quum esset, eo me converti …*, a causal clause bound into the sentence of KJV 20.
   - **Chapter 6**: the scan cuts every margin numeral of leaf 746's col. 1 (6:3 to the chapter's end), so reader 02
     placed 1738's verses there by the sense and 1750's one legible numeral (11 at *Quis enim nouit*). The KJV's
     starts decide the edition's numbering in any case; 1738's own numbering in 6:4–11 is unverified.
3. **The title**: leaf 742 prints, under the head rule, ***ECCLESIASTES,*** / ***HOC EST,*** (small capitals) /
   ***CONCIONATOR.*** (seen). Recommended, as for Revelation's *APOCALYPSIS / IOHANNIS THEOLOGI, / HOC EST,
   PATEFACTIO.* and 1 Chronicles' title (2026-11-28, `orig-titles.md`): the printed text gets `\mt1 ECCLESIASTES,`,
   `\mt2 HOC EST,`, `\mt1 CONCIONATOR.`; the draft keeps `\h`, `\toc1`/`\toc2`, `\mt1 Ecclesiastes` as built (phase 2
   decides the edition's title and its macrons). **Accept?**
4. **10:8 *angui*** (1738's 10:7, leaf 749 col. 1): the page shows *eum mordebit angui.*, the *i* dotted
   as *mordebit*'s and no *s* to be seen at 4–7×, then a point with a speck above it (Claude; reader 03 had read
   *anguis.*). 1750 prints *anguis.*, which the sense wants (*serpens* is the subject). The printed text now has
   *angui.* as the page shows it (an *s* dropped or not inked), and phase 2 restores *anguis* in the edition. If you
   would rather print *anguis* here as a letter the type lost, say so.
5. Nothing else waits on you in phase 1. Phase 2 has the misprints, the 65 footnotes, the three asterisks and the
   wording against 1750 (below).

## How the lines were read

- **Leaves**: 1738 (archive.org `bibliasacraexseb01cast`) leaves **742–751** (pages 670–679). The book begins on leaf
  742 with the title, the heading *IN ECCLESIASTEM TOTVM ARGVMENTVM.* and an italic summary of the whole book (*Rerum
  omnium vanitas, in copia, in structuris. … Qui tandem omnium finis.*), then *CAPVT I.* and its italic summary; every
  chapter has one. None of these is text (decision 67). 1:1 *Dicta concionatoris, Dauidis filii, Hierosolymæ regis.*
  is printed in roman with the margin's 1, as a heading line with a hanging indent, then the drop capital of *VANA
  vanitas* (1:2). The book ends on leaf 751 col. 1 with 12:14 *… tum bonum, tum malum.*; *CANTICVM CANTICORVM* begins
  beside it. Wikisource has chapter 1 only (and no 1726), so 1750 was the other witness throughout.
- **Voted** with `python -m pipeline lines Eccl 1-12 --leaves 742-751`: 798 lines; 3,553 words from the OCR alone, 103
  from 1750, 3 from Wikisource, 439 unknown; 7 doubts (chapter 1, all OCR slips: *nee*, *cos*, *carlo*, *banc*,
  *defectis*, *sc*). All twelve `\c` rows were found in the right places.
- **Read** on the page by three readers (three or four leaves each; reader 02 stopped by the 5-hour limit and resumed
  at the reset). **Result**: `data/witnesses/read-1738/Eccl1-12.tsv`, 839 rows: 12 chapter rows; 65 footnotes (lettered
  in runs: *c* on 743, *d–f* 744, *a–l* 745, *m–s* 746, *u, x–z, a–d* 747, *d–h* 748, *i–q* 749, *s, t, v, x–z, a–p*
  750, *p* 751, as printed: no *t* on 746–747, no *r* between 749 and 750, *v* for *u* on 750, and *p* twice); the
  signatures (745, 747, 749, 751: *Vv* to *Vv 4*) and the catchwords as `%` rows.
  `Eccl1-12.corrections.tsv` records 633 changed lines, 60 added and 19 removed. **Lines the vote lost or mixed,
  restored from the page**: leaf 747 col. 1's first five lines (run into col. 0's rows), leaf 748 col. 0's first five
  (mixed word by word into col. 1's), *ones.* (747); words: 2:21 *scientia* (1750 lacks it too; the Hebrew has the
  three nouns), 8:17 *homo*, *eadem*, 9:1 *meo*, 11:1's drop capital *I*, 12:5 *cicadæ*. The vote's verse numbers
  were placed again from 1738's margins throughout.
- **Long s read as f by the OCR**, corrected on the page by the crossbar: 3:2 *serendi*, *sata*; 5:3 *somnium*; 8:14
  *sontes*, *sontibus*; 11:4 *serit*.

## Checked by Claude on the page

Every place the readers asked about that bears on a word or a stop was cut out of the page images at 2–7×. **One
correction** (`merge.py` `FIXES`): 10:8 *angui.* (point 4). Kept as the readers read them: 3:8 *tempus,* (a comma with
a short tail); 5:12 *paruum* (KJV 5:12; 1750 *parum*); 6:12 *transsigit* (a round *s*, then a long one); 11:2 *In
terris* (a tall capital *I*); notes *c)* on 743 (blotted; *c* by the sequence), *b) famet.* and *k) inepia.* on 745
(both printed so), *d) … hoc Dei munus* on 744.

## Paragraphs

1738 sets Ecclesiastes as running prose in two columns, with no indented line inside a chapter (the three readers,
each column's edge checked). The one set-off is 1:1, the heading line above the drop capital of 1:2, as Proverbs'
25:1 above 25:2. `data/decisions/Eccl.orig.tsv` sets a paragraph at 1:2 (*VANA*). Phase 2 lays out the edition from
the BSB.

## For phase 2 (found in phase 1, not decided here)

- **Footnotes**: 65, kept as `%` rows after their columns (the readers name the word each hangs on). Among them
  Castellio's own word on 12:6's four figures, *p) Hæc quatuor ego non intelligo.* (750), and glosses on the figures
  of old age in 12:3–6 (*c)–o)*, reader 03). Misprinted or battered: *b) famet.* (for *semet*?), *i) scilieet*, *k) inepia.* (745), *x) inuria* (747),
  *b) meter dubitet* (750). Note *d)* on 745 cites *Prou. 23, 36.* (the KJV's Proverbs 23 has 35 verses). Note *f)*
  *Hierosolyma.* on 748 has no call in the text; an asterisk at 8:10 (*abierant, * commendari in vrbe*) stands where
  it would.
- **Asterisks without a footnote** (taken out, for the notes): 3:1 before the drop capital *SVa*; 3:11 *qui etiam
  * in eorum corda*; 8:10 (above).
- **Misprints and odd forms kept in the printed text** (for the draft's fixes): 5:12 *paruum* (KJV numbering; 1750
  *parum*), 6:12 *transsigit*, 10:8 *angui.* and *sæpem* (1750 *sepem*), 11:2 *In terris*, 9:15 *ejus* (with *j*,
  against 9:16's *eius*), 11:3 *ptemtriones* (line-end, as printed).
- **Wording against 1750** (1738 kept throughout; 1750 read in its OCR): 1:6 *abit* (1750 and Wikisource *abiit*);
  1:9 *nec est quidquam* (1750 and Wikisource *nec quidquam*); 2:21 *sapientia, scientia officioque* (1750 lacks
  *scientia*); 7:2 *insinuat* (1750 *insinuet*); 8:17 *inueniat* (1750 *inuenit*); 9:1 *eis* (1750's OCR *eius*).
- **Omissions against the Hebrew**: the readers' verse-by-verse checks against the BSB and KJV found none.
