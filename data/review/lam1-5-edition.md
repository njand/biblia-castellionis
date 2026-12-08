# Lamentations 1–5, phase 2: the edition and its notes

*2026-12-07. Decision 85's phase 2 (PLAN.md §4), begun after the printed text was approved for now
(`lam1-5-transcription.md`) and finished the same day on Nathan's "Continue through the end of the book … apply your
best judgement for now". Gate 2: the book settled with its notes → `text/LAM.usfm`. Modelled on Jeremiah
(`jer1-52-edition.md`). The work: `lam1-5-phase2/` (briefs, the verse reader's `r1.md`, `notes.md`, the proofreader's
`p1.md`, `merge.py`), `lam1-5-draft-fixes.md`.*

**Decision:** every point below as Claude recommends, settled for now under decision 30 (Nathan's in-depth reading
comes later; each call stays reviewable). Points 6–9 are left for him.

1. **The book settled.** `text/LAM.usfm`: the draft with the approved spelling rules and the merged calls
   (`data/decisions/Lam.layout.tsv`, 155 rows; `Lam.forms.tsv`, 40). Verse on the BSB's lines, each verse a stanza in
   chapters 1, 2 and 4, a break every three verses in chapter 3, chapter 5's at 5:6, 11, 17, 19; each chapter opens on
   a `\q1`. Titles `\mt2 Jēremīæ` / `\mt1 Lāmentātiōnēs` (1738 prints IEREMIAE / LAMENTATIONES.).
2. **Verse 0** (the preamble *Postquam … his verbīs:*) set as the chapter's `\d`, as a psalm's title, with a note
   replacing Castellio's *G. L.* … *H.* marks (as the Psalms' 39). The printed text's verse 0 is likewise `\d`.
3. **Two notes** (`lam1-5-phase2/notes.md` A): **1:0** the preamble is Castellio's, from the Greek and the Vulgate, not
   in the Hebrew; **5:22** the verse repeats 5:21 (1573 prints it too, so it is Castellio's own). The note was reworded 2026-12-07
   (Nathan): the Hebrew text lacks the repeat; the Hebrew public reading repeats 21 after 22 so the book does not end on
   a harsh word (the usual account, not checked against a source in this repo); Castellio keeps it. **Left out near the bar:** 3:19 *acerbitātis* (Castellio's own emendation, announced in his 1554
   and 1573 annotation), 3:22, 4:7 *Nāzaræī*, 4:13, 1:14 *nisqad*, 1738's 14 footnotes, three of Castellio's own
   annotations (3:5, 3:19, 4:13: 1554 and 1573 print them, 1738 marks the places with asterisks only).
4. **Draft fixes** (`lam1-5-draft-fixes.md`): the Hebrew letters out of the edited text; seven words of 1738 (the six
   slips and 2:15 *quae*); one spelling rule (*consumptam*).
5. **The proofreader** (p1, every verse): no omission or unexplained change against 1738 (38 differing verses, all rules
   or listed fixes); 16 forms rows (ablatives *Jōvā*, *quantā*, *dextrā* …, *Hūs*), two layout rows (2:10 *Hierosolymitanae*,
   4:7 *sapphiro*). **Quotation:** only 2:15 (passers-by), 2:16 (enemies), 3:24 (*inquit animus meus*) and 4:15 (the
   cry); the rest unquoted as reported or lyric voice (2:12, 3:18, 3:57, 4:15b, 4:17–20, 2:18).
6. **The acrostic letters: done 2026-12-07 (Nathan's call).** `\qa א` lines in `text/LAM.usfm` before the verse each
   letter opens (88: chapters 1, 2 and 4 once per verse; chapter 3 once per three verses, where 1738 prints it on every
   verse). Built by `pipeline/publish.py` (block kind `qa`, like `\sp`), the site and EPUB (`p.qa`, Hebrew font), the PDF
   (`\Littera`, Ezra SIL), TXT (own line); the gold and `parallel.parse_usfm` skip them.
   1738's order ע before פ (2:16–17, 3:46–51, 4:16–17) follows the Hebrew chapter 1, not chapters 2–4.
7. **For Nathan: 5:22's tail**: kept as 5:22's last two lines, noted (the NRSV and most moderns drop it; you chose to keep Castellio's and fix the note).
8. **For Nathan: *ātrāvit*** (2:1, *ātrāvit īrātus Dominus puellam Sīōnem*): Castellio's coinage from *āter*, no source
   knows the verb; macrons by analogy. Also unresolved: 3:22 as *cōnsūmptam* (1738 *consumtam*).
9. **For Nathan: the printed text's footnotes** (14 lettered: m–z, a, b; none printed, decision 67).
