# Sirach 1–51, phase 1: the transcription

*2026-12-13. Decision 85's phase 1 (PLAN.md §4), the fifth book of the Apocrypha, the next in 1738's own order after Wisdom
(decision 93). Gate: the printed text → `text/orig/SIR.usfm`. Readers' notes, brief and merge: `sir1-51-readers/`. **Approved by Nathan 2026-12-13** ("Approve, phase 2"), moved to
`text/orig/SIR.usfm` (decision 107).*

## Questions for you

1. **Approve the printed text** (`text/orig/draft/SIR.usfm`, 1,570 verses: the prologue's 9, chapters 1–51's 1,559, and two
   headings as verse 0) for `text/orig/SIR.usfm`. Decision 90 settles the base (1738) and the numbering (1738's own, maps in
   phase 2; not versified). **Recommended**: approve.
2. **The translator's preface as `\c 0`** (item 3). 1738 prints it under *INTERPRETIS GRAECI PRAEFATIO.* with its own margin
   numbers 1–9; the Vulgate and the Greek fold it into 1:1. Both drafts set it as chapter 0, verses 1–9 (ids `Sir.0.1`–`Sir.0.9`),
   the heading as `\ms` before it. The alternative is USFM's introduction markers (`\is`/`\ip`, as the WEB's own files do), which
   cannot carry the numbers. **Recommended**: keep `\c 0`, as the page numbers it. The site, EPUB and PDF do not yet show a
   chapter 0; that is phase 3's to add (noted in `HUMAN.md`).
3. **Two headings as verse 0** (item 4): *Sapientiæ laudatio.* above 24:1 and *Iosuæ Sirachi filii precatio.* above 51:1, each a
   roman line on its own between the chapter's summary and its drop capital, unnumbered. Set as verse 0, which the edited text
   makes `\d`, as Tobit's 1:0 and the Psalms' titles. **Recommended**: as set.
4. **Verse numbers placed where the scan hides 1738's margin** (item 6). **Recommended**: keep them; a second copy of 1738 could
   confirm them later.

**Decision:** approved as recommended, items 1–4 (Nathan, 2026-12-13, "Approve, phase 2"; decision 107).

## What was done

1. **What was read.** 1738 leaves **772–818**. Leaf 772, below Wisdom's end and an ornament, prints the title *ECCLESIASTICVS, /
   SIVE / SAPIENTIA IOSVAE / SIRACHI FILII.*, Castellio's notice on parentheses, *INTERPRETIS GRAECI PRAEFATIO.* and the preface;
   chapter 1 begins on 773. Sirach ends on 818 with 51:32, the footnotes q)–s), a woodcut tailpiece, and the catchword *VATES.*
   (Isaiah begins on 819); no FINIS, colophon or signature. `pipeline lines Sir 1-51 --leaves 772-818` voted 4,140 rows from 1738's
   OCR (16,859 words) and 1750 (583), with 2,226 unknown and **0 doubts, since there was no third witness** (no Wikisource, no 1726):
   every line rested on the readers. Sixteen readers read about three leaves each, one after another, every line on the page;
   `sir1-51-readers/merge.py` merged them into `data/witnesses/read-1738/Sir1-51.tsv`: **4,406 rows**, `\c 0`–`\c 51` in order;
   `.corrections.tsv` lists 3,353 changed rows, 316 added and 50 removed.
   - **Removed**: chapter summaries the vote kept as text, running heads, junk rows by drop capitals.
   - **Restored**: the whole preface and title (the vote had put them in Wisdom's file; reader 01 read them on 772); leaf 815,
     where the OCR has only 24 lines of column 0 (reader 15 read the other 18 lines of column 0, all 49 of column 1, three footnotes,
     the catchword and the signature on the image); `\c 47` (row 3807, voted `\c 46` again: *CAPVT XLVII.*), `\c 18` (row 1366,
     voted `\c 16`) and `\c 48` (on 815, not in the vote); lines the vote ran from one column into the other (on 800, 803, 809 and
     others: 19 lines on 800 alone); lines it dropped (32:1–4's first six, 48:25–27's eight at the top of 816, a line on 808); words
     dropped or garbled inside lines throughout (*clementia* four times for the vote's *dementia*, 51:8 *pæne*, 51:17 *delectatus*,
     42:5 *liberum*, 49:14 *manu*, 50:11 *ad nubes* …); many footnotes the vote lacked (each reader lists them); long ſ the vote read as f (*sit* for
     *fit* dozens of times, *silere*, *sidentium*, *sere*).
   - **Verse numbers**: the vote's were wrong almost everywhere; every `#N` was placed again from the margin.
2. **Draft and printed text.** `draft --from-ocr` → `text/draft/SIR.usfm`; `orig --read-lines` → `text/orig/draft/SIR.usfm` and
   `data/orig/Sir.pages.tsv` (every verse has its leaf). Title set by hand as the page prints it, in its three sizes:
   `\mt1 ECCLESIASTICVS,` / `\mt2 SIVE` / `\mt2 SAPIENTIA IOSVAE` / `\mt2 SIRACHI FILII.` (as Ecclesiastes' three lines);
   `\h`/`\toc` *Ecclesiasticus*, to be set in phase 2. Two changes to the builders, with tests (245 pass):
   - `ocrdraft.draft_from_ocr` and `orig.from_read_lines` keep a book's `\c 0` when chapter 1 is asked for (Sirach's preface);
   - a drop capital *O* before *Mn* is one word (*OMnis*, 1:1 → *Omnis*), not the interjection *O* (*ODeus* → *O Deus*):
     `ocrdraft._word_start` no longer counts *mn* as an onset, and `orig.opening_word` asks it.
3. **The preface** (`\c 0`, verses 1–9, 1738's margin numbers): the grandson's prologue, *QVVM multa nobis et magna per legem atque
   vates …* to *… qui vellent in exsilio studiosi esse …*, in two columns on 772–773. Its first word *QVVM* is kept in capitals in
   the printed text (a book's first word, as the builder keeps *PRINCIPIO*). Castellio's **notice**, printed between the title and
   the heading (three roman lines with a hanging indent), is a `%` row of the read lines, not in the printed text, like the
   footnotes: *Quæ sunt inclusa his duabus notis (.) non in omnibus exstant græcis exemplaribus. Neque tamen id vbique notauimus,
   præsertim vbi eadem latine exstant.* (*his*, not the brief's *bis*). For phase 2: a head note giving it, as Tobit's.
4. **Headings**: *Sapientiæ laudatio.* (24:0; 1750 the same; the Greek's *Σοφίας αἶνος*) and *Iosuæ Sirachi filii precatio.*
   (51:0, indented). Reader 14 found none above 44:1 (*Laudemus*), only the *CAPVT* line and its summary.
5. **Numbering: 1738's own** (decision 90; maps in phase 2). It follows the Vulgate's order of chapters (the Greek's 30–36 stand in
   another order), and 24 of its 51 chapters have the Vulgate's count of verses, often divided differently inside; only 4 have the
   Greek's (Brenton) count. The readers' notes map each chapter's verses to the Vulgate and Greek where they differ (for instance
   1738 begins chapters 42 and 45 where the Greek does: its 41:29 is the Vulgate's 42:1a, its 45:1 the Vulgate's 44:27; its 50:32
   *Prædicetur Deus in perpetuum) etiam atque etiam.* is in neither).

   | | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
   | 1738 | 38 | 23 | 34 | 35 | 18 | 38 | 37 | 22 | 24 | 34 | 36 | 19 | 32 | 27 | 22 | 29 | 31 | 33 | 28 | 32 | 29 | 33 | 36 | 47 | 33 | 35 |
   | Vulgate | 40 | 23 | 34 | 36 | 18 | 37 | 40 | 22 | 25 | 34 | 36 | 19 | 32 | 27 | 22 | 31 | 31 | 33 | 28 | 33 | 31 | 33 | 38 | 47 | 36 | 28 |
   | Greek | 30 | 18 | 31 | 31 | 15 | 37 | 36 | 19 | 18 | 31 | 34 | 18 | 26 | 27 | 20 | 30 | 32 | 33 | 30 | 31 | 28 | 27 | 27 | 34 | 26 | 29 |

   | | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 | 40 | 41 | 42 | 43 | 44 | 45 | 46 | 47 | 48 | 49 | 50 | 51 | all |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
   | 1738 | 32 | 30 | 35 | 27 | 37 | 25 | 33 | 28 | 27 | 28 | 34 | 39 | 39 | 30 | 29 | 25 | 35 | 26 | 32 | 23 | 30 | 27 | 19 | 32 | 32 | 1,559 |
   | Vulgate | 33 | 30 | 35 | 27 | 42 | 28 | 33 | 31 | 26 | 28 | 34 | 39 | 41 | 32 | 28 | 26 | 37 | 27 | 31 | 23 | 31 | 28 | 19 | 31 | 38 | 1,592 |
   | Greek | 30 | 26 | 28 | 40 | 26 | 20 | 12 | 31 | 24 | 31 | 31 | 34 | 35 | 30 | 24 | 25 | 33 | 23 | 26 | 20 | 25 | 25 | 16 | 29 | 30 | 1,392 |

   (Greek = Brenton's chapters as `sources/parallel/lxx/Sir.tsv` numbers them.)
6. **Verse numbers from 1750.** The gutter or the image's edge hides 1738's margin over long runs (most leaves lose one column's
   numbers: the readers list every run, e.g. 7:23–37, 17:3–18, 19:1–19, 24:32–25:20, 34:5–22, 38:12–39:5, 43:4–24, 45:1–18,
   50:13–27). There the numbers come from 1750's margin, whose pages are set line for line like 1738's (checked wherever 1738's
   numeral shows whole or in part), always at a sentence start. Where a numeral stands beside a line holding no sentence start, or
   between two lines, the readers placed it at the sense break and listed each place (e.g. 4:23, 7:32,
   10:10, 17:27–30, 21:6, 23:26, 28:19, 33:11, 37:9, 39:20, 43:32, 49:15, 50:15–21, 51:11); the words are unchanged.
7. **Paragraphs.** One at each chapter's opening (the drop capitals) and **48:17** *Ezechias muniuit*, indented (reader 15; 1750
   does not indent it): every reader checked every column's left edge and found no other indent. The hOCR's eleven false indents
   (6:1, 8:2, 9:3, 11:15, 13:18, 19:1, 21:2, 27:10, 30:19, 31:10, 36:25: column tops and lines beside drop capitals) are taken away
   and 48:17's added (815's column has no hOCR) by `data/decisions/Sir.orig.tsv`.
8. **Castellio's marks.** *L.* … *G.* throughout: about 255 *L.* and 251 *G.*, in more than 150 verses (the readers list each by
   verse), and one *H.* (3:5 *exaudietur. H. Et qui matrem*). As in Wisdom, passages from the Latin (the Vulgate) inside his
   Greek-based text. Unbalanced as printed, and kept: 24:27 *G.* closing nothing; 29:30–31 two *G.*, 29:32–34 two *L.* with no
   *G.*; 31:8 *L.* with none. 51:16: a faint uninked *L.*-like impression after *petii:* (no *G.* follows, 1750 nothing): left out.
   Parentheses (62, the notice's "(.)"): kept where printed. For phase 2, as Tobit, Judith and Wisdom (decision 92): the edited text
   drops the marks, a head note explains them and the parentheses.
9. **Footnotes.** 144, lettered in series by leaf, kept as `%` rows of the read lines, their calls taken out of the text. Most gloss
   a word; some give the Hebrew or Latin (*k) Latinus, fenestram.*, *p) Latine Seir.*), some cross-refer (*m) Malach, vlt. de Iohanne
   Baptista,*; *q) Messiæ, quem Dominum suum vocat, vt Dauid Psal. 110. et Dan. 9.*), and 45:31's *i)* is Castellio's own remark
   that he put the passage together from the Greek and the Latin because the text is badly corrupted. 1750 prints no footnotes, so
   they rest on 1738 alone. Footnote *l)* on 808 is cut by the image's edge after *strepit, et*: a second copy could show more.
   Asterisks with no footnote: 15:8 and 43:26, taken out. Catchwords and signatures as `%` rows.
10. **Kept as printed** (decision 58), for phase 2 to read in the edited text: 1:11 *Hac*; 5:4 *finet* (f with its crossbar, for
    *sinet*; checked by Claude on the page); 13:11 *stultiam* (checked) (for *stultitiam*); 14:21 *eins* (a turned u; checked); 19:12 *stuki*
    (the page prints k for *lt*; checked by Claude and corrected in the read lines from the readers' *stulti*); 19:24 *èaque*
    (the grave is printed; checked); 24:27 *cmnes*, 24:30 *sit ant* (checked); 27:5 *cibro*; 38:38 *tribunalibns*; 40:5
    *nocturnus*; footnote k) *lacrum*; 50:1 *SImcn* (the c open on the page; checked); 47:27 *ex semi* / *ne suo* with no hyphen;
    11:7 *Priu quam* (a wide gap, perhaps an uninked ſ). **39:22 *iussũ***: the page sets a tilde-like mark over the final u
    (checked by Claude); written so, as 2 Chronicles' *superincũmbebat*.
11. **Long ſ and f.** Every *f* and ſ checked by the readers on enlarged crops (the OCR reads ſ as f, above all in *sit*); kept f where
    the crossbar shows (34:21 *mactus fit*, 50:15 *fertum*).

## Doubts the readers left, and their calls

Each reader's notes (`sir1-51-readers/reader-NN.md`, "Doubts") give the place and the evidence; all are kept as the readers
placed or read them. Letters: 33:32 *eo* (faint e), 34:5 *et* (broken t), 40:14 *summa* (broken m), 22:13 *careat* (stop
worn), 23:24 *conquiescit,*, 18:1, 18:19, 35:17, 35:23 (stops read as the readers saw them); footnote letters lost (791 *e)*, 808
*l)*, 813 *e)*). 51:11 *inuocans* has a raised stray mark after it, left out.

## Checks

- Every verse 1–N present in each chapter (0–51), no duplicates; 1,570 verses in both drafts; 53 paragraphs; no `\f` in the
  printed text.
- `data/orig/Sir.pages.tsv`: no verse without a leaf.
- Tests: 245 pass.
