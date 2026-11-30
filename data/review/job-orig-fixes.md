# Job in the printed text: eight readings corrected after its approval

*2026-11-30.* Found in phase 2 (by the verse readers, the notes reader, a proofreader and Claude), after the printed text was approved for now (2026-11-29). Each
was seen by Claude on the page image, and the read lines are corrected with it (`job1-42-readers/merge.py` `FIXES`,
`data/witnesses/read-1738/Job1-42.tsv`); the draft is corrected too (`job1-42-draft-fixes.md` §1.7–14). To apply once
accepted: `python -m pipeline review apply data/review/job-orig-fixes.md --to text/orig/JOB.usfm --write`.

**Decision:** accept, all eight (Nathan, 2026-11-30, `job1-42-edition.md` point 4: "Apply all eight"); applied to `text/orig/JOB.usfm`

1. **Job 26:3** *insipien ti* → *insipienti*: found by verse reader r6 (`job1-42-phase2/r6.md`). 1738 breaks the word at
   the end of leaf 634, column 1, line 86 with no hyphen printed (*insipien* / *ti videlicet*; read lines rows
   1546–1547), and the printed text kept the two pieces as words. The printed texts join a word the page breaks at a
   line end with nothing printed (2 Chronicles' *Solomo*, Nehemiah's *liberos*: commit dc9a3ed). Claude searched every
   line end of Job's read lines for another such break (a last word with no hyphen or stop whose join with the next
   line's first word is a known word, or whose pieces are both unknown): none but this; 6:4 *me / cum* and the like
   are two words.
    **Apply:** `Job.26.3` la: `consulis? insipien ti videlicet` → `consulis? insipienti videlicet`
2. **Job 39:6** *falsas* → *salsas*: found by verse reader r9 (`r9.md`: the footnote on the word reads *steriles. Nam
   salsa terra*; Hebrew "salt land", Vulgate *in terra salsuginis*). Leaf 644, column 0, line 94 (row 2291): seen by
   Claude at 4×, both *s*-shapes of the word are long *ſ* with the nub on the left only and no crossbar through the
   stem, *ſalſas*; the phase-1 reader read the first as *f*. 1573's OCR has *falsas* too, but its OCR does not tell *f*
   from *ſ*.
    **Apply:** `Job.39.6` la: `cui falsas adsignaui` → `cui salsas adsignaui`
3. **Job 39:10** *fulcis* → *sulcis*: found by verse reader r9 (1573's OCR *in sulcis*; KJV "in the furrow"). Leaf 644,
   column 1, line 24 (row 2299, *ſul-* / *cis*): seen by Claude at 4×, a long *ſ*, no crossbar, as 39:6's.
    **Apply:** `Job.39.10` la: `ligabis in fulcis, vt` → `ligabis in sulcis, vt`
4. **Job 39:12** *fata* → *sata*: found by notes reader B (`job1-42-phase2/notes-b.md`; 1554 and 1573 *sata*; Hebrew
   "your seed", KJV "thy seed"). Leaf 644, column 1, line 28 (row 2303): seen by Claude at 4×, a long *ſ*, no crossbar
   to the right, against the crossed *f* of *referat* in the same line. (3:23 *quorum fata*, leaf 620, has a true *f*.)
    **Apply:** `Job.39.12` la: `vt tibi fata referat` → `vt tibi sata referat`
5. **Job 10:7** *fontem* → *sontem*: found by Claude, sweeping the draft for words with an *f* whose *s*-form is a word
   the settled books know (Wikisource *sontem*; KJV "I am not wicked"). Leaf 624, column 1, line 71 (row 577): seen by
   Claude at 4×, a long *ſ* with no crossbar. Of the four words the sweep found, the other three (13:25 *folium*, 21:10
   *fecundi*, 30:12 *ferun-tur*) have the crossed *f* on the page. 623's footnote y) (on 9:20 *insontem*) is *ſontem.*
   too, corrected in the read lines (footnotes are not in the printed text).
    **Apply:** `Job.10.7` la: `non esse fontem, nec` → `non esse sontem, nec`
6. **Job 5:20** *adferet* → *adseret*, 7. **9:22** *fontes* → *sontes*, 8. **15:32** *furculi* → *surculi*: found by
   proofreader p1 (`job1-42-phase2/p1.md`; 1573 *aſſeret* at 5:20; the sense "redeem", "the wicked", "his branch").
   Leaf 621 col. 1 line 64 (row 301), leaf 624 col. 0 line 21 (row 529), leaf 628 col. 0 line 44 (row 906, *ſur-* /
   *culi*): each seen by Claude at 3×, a long *ſ* with no crossbar, against the crossed *f* of *conficit* beside
   *ſontes*. Then every word with an *f* in Job's read lines was checked against 1573's hOCR (which keeps *ſ* apart
   from *f*) and against the settled books' words: no other in the text; two footnotes (632 p), 643 k) *ſontes*) are
   corrected in the read lines.
    **Apply:** `Job.5.20` la: `te adferet a morte` → `te adseret a morte`
    **Apply:** `Job.9.22` la: `æque ac fontes conficit` → `æque ac sontes conficit`
    **Apply:** `Job.15.32` la: `eiusque furculi non` → `eiusque surculi non`
