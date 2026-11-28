# Esther 1–10, phase 1: the transcription (read; versification waiting on you)

*2026-11-27. Decision 85's phase 1 (PLAN.md §4), begun after Nehemiah reached the end of phase 2, on Nathan's "Keep
working until the weekly quota has been exhausted". Every line of 1738's Esther has been read on the page; the
versification has **not** been made, because Castellio's Esther holds the Greek additions inside his chapters, and
where they go is your call. The readers' notes: `esth1-10-transcription-readers.md`; their rows, the brief, `STATUS.md`
and the merge script: `esth1-10-readers/`.*

**Decision:** (Nathan, 2026-11-28: "None, go ahead", after Claude's walk-through of the questions and its revision after the pull of the other workstation's 2026-11-28 work) Point 1: **(a)**, the Greek additions kept where Castellio set them, inside the KJV verse each follows, with their marks in the printed text; the same as the Prayer of Manasses. Point 2: Castellio's note and the colophon printed as an unnumbered paragraph after the last verse; *ESTERAE FINIS* a `%` row. Point 3: the aligner next (after the weekly reset of 2026-12-03).

## For you

1. **Where do the Greek additions go?** Castellio translated the Greek Esther's additions and set them inside his
   book, marked from the Greek (*G. … H.*) except the last (an asterisk and a note):
   - **B, the king's first letter**: 3:13–18 in 1738's numbering (*G. Est autem hoc epistolæ exemplum. REX MAGNVS
     ARTAXERXES … tranquillasque præstent. H.*), after the Hebrew's 3:13 and before *Hac perscripta* (KJV 3:14–15).
   - **A phrase in 4:1**: *G. insontem nationem deleri vociferans, H.*
   - **C, the prayers of Mordecai and Esther**: 4:17–38 (*G. Deumque tot eius opera recordans … meque hoc metu libera.
     H.*), at the end of chapter 4.
   - **D, Esther before the king**: 5:1–9, Greek and Hebrew interleaved (*G.*, *L.*, *H.* marks), ending *Cui Estera: G.
     hodiernus mihi dies, inquit, insignis est, quod, H. si tibi rex …*.
   - **E, the king's second letter**: 8:13–27 (*G. Est autem eius epistolæ exemplum …*, with an *L.* at 8:17 and a *G.* at
     8:18), before *H. Igitur veredarii* (KJV 8:14).
   - **A and F, Mordecai's dream and its interpretation**: 10:4–18, after the Hebrew's 10:3, flagged by an asterisk and
     Castellio's footnote (*Quod sequitur, id in Græca lingua partim principium est totius libri, partim finis. In
     Hebræa non exstat, … huc adiecimus.*); then *ESTERAE FINIS.*, Castellio's small-type note (*Quod sequitur, ab
     auctore scriptum non est, sed ab his, qui libros in Ptolomæi Bibliothecam inferebant …*) and the colophon (*Anno
     quarto regni Ptolemæi et Cleopatræ … Lysimachum Ptolemæi filium, hierosolymitanum.*), unnumbered. 1750 and
     Wikisource lack the note and the colophon.

   1738's chapters therefore run 21, 22, 19, 38, 18, 14, 11, 30, 29, 18 verses, against the KJV's 22, 23, 15, 17, 14,
   14, 10, 17, 32, 3. The options, as for the Prayer of Manasses (`2chr1-36-transcription.md` point 2, still open):
   - **(a) Keep Castellio's book whole**, each addition inside the KJV verse it follows (B in 3:13, C in 4:17, D in
     5:1–2, E in 8:13, A and F in 10:3, the note and colophon after 10:3), its marks printed; the edited text sets each
     apart (paragraphs, a note saying it is from the Greek). Faithful to Castellio; makes some KJV verses very long
     (10:3 would hold fifteen of 1738's verses).
   - **(b) The Hebrew Esther in its place, the additions in the Apocrypha** (decision 55's section, in Castellio's
     order), with pointers where he set them. Matches most modern Bibles; breaks up the book Castellio made.
   - **(c) The additions numbered as the Vulgate's Esther 10:4–16:24** (the Clementine's chapters), as a continuous
     appendix to Esther here. Gives them verse ids of their own; departs from Castellio's placement.
   Recommended: **(a)**, as recommended for Manasses, if you take (a) there; the choice should be the same for both.
2. **The end of the book**: *ESTERAE FINIS.* is kept as a `%` row (not printed, as the other books' running matter);
   Castellio's note and the colophon are text in the printed draft (run into 10:18 for now). Print them as an unnumbered
   paragraph after 10:18 (or, under (a), after 10:3)?
3. After your call: one aligner moves 1738's verses to the KJV's (or to the scheme chosen), and this summary is finished
   with the usual points (the printed text for approval, the title *Estera*, the paragraphs checked on the page).

## How the lines were read

- **Leaves**: 1738 (archive.org `bibliasacraexseb01cast`) leaves **606–618** (pp. 534–546). 1738 prints Esther after
  Judith (its Apocrypha follow Nehemiah: *Esdrae III*, Tobit, Judith); the book begins on leaf 606 under *ESTERA* and
  *CAPVT I.* (drop capital *ASSVERVS*) and ends on leaf 618 col. 1 line 25, above Job (*IOBVS*).
- **Voted** with `python -m pipeline lines Esth 1-10 --leaves 606-618`: 1,194 lines; 380 words the OCR's alone, 251 from
  1750, 83 from Wikisource; 83 doubts, every one read on the page by the readers. The vote found no `\c 4` (it read
  *CAPVT IIII.* as text).
- **Read** on the page by four readers (606–608, 609–611, 612–614, 615–618), two at a time, the quota checked before
  each (2026-11-27).
- **Result**: `data/witnesses/read-1738/Esth1-10.tsv`, 1,189 rows: 10 chapter rows, six footnotes (1:1 *c)* on
  *ASSVERVS*: *Hic Græcis vocatur Artaxerxes, Xerxis filius, auctore Iosepho.*; 3:12 *b)* on *decimo tertio*: *In Græco
  est decimo quarto, sed mendum esse ostendit tota historia.*; 5's *e)* on *quiesco*: *domi maneo.*; 8:16 *f)*: *aperta,
  et præsentia.*; 8:18 *g)* on *vere Macedo*: *apud Iosephum est Amalechita*; 10:3's asterisk note), signatures and
  catchwords as `%` rows. `Esth1-10.corrections.tsv`: 877 changed lines, 11 added, 16 removed (titles, summaries,
  running heads). The vote's verse numbers were placed again from 1738's margins throughout. Words the vote lost,
  restored: *intenta* (1:6; the vote *interna*), *quo* (2:20), *Itaque* (3:12), *ageret* (6:5), *concedatur* (7:3),
  *adferri* (7:4), *decretum* (8:30), *ac*, *regia*, *magnumque*, *experrectus* (ch. 10).
- **Margins lost in the gutter**: 1:20–21, 2:2–8, 8:15–16, 9:21–29: placed by slivers, the sequence, the sense, 1750 and
  Wikisource.
- **Accents printed** (kept): 1:21 *Mamuchán*, 7's *régi*, 8's *soliî*, 9's *fierî*.

## For phase 2 (found in phase 1, not decided here)

- **Wording**: 1:5 *rex idem* (1750 and Wikisource without *rex*); 8:10 (KJV 8:9) *decimo tertio die mensis tertii*,
  the 13th of Sivan, where the Hebrew and the Vulgate have the 23rd (1750 and Wikisource the same as 1738); 10:10 *idque
  regi indicauit* (1750 *regi idque*); 9:7 *Phoratam* (1750's OCR *Phoratim*). Wikisource differs from the page in many
  places (4:1, 4:4, 4:14, 4:20, 4:22, 4:33, 4:36, 9:14, 9:17 …); the page is kept every time.
- **The footnote at 3:12** says Castellio corrected the Greek's "fourteenth" to "thirteenth" from the whole story.
