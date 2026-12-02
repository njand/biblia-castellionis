# Proverbs in the printed text: three readings corrected after its approval

*2026-12-02.* Found in phase 2 (by Claude, and item 3 by notes reader A), after the printed text was approved for now (2026-12-02). Each was seen by
Claude on the page image. The read lines are corrected with it (`prov1-31-readers/merge.py` `FIXES`,
`data/witnesses/read-1738/Prov1-31.tsv`), and so is the draft (`prov1-31-draft-fixes.md` §1.7, §1.8, §1.10). To apply once
accepted: `python -m pipeline review apply data/review/prov-orig-fixes.md --to text/orig/PRO.usfm --write`.

**Decision:** accept all (Nathan, 2026-12-02, "Accept all, settle", `prov1-31-edition.md` point 4); applied to `text/orig/PRO.usfm`

1. **Proverbs 2:7** *referuat* → *reseruat*: found by Claude's phase-2 sweep of every *f*-word of the read lines whose
   *s*-form is a known word, with *u*/*v* folded. Leaf 719, column 0, line 36: seen by Claude at 6×, the letter is a
   long *ſ*, its nub on the left only and no crossbar to the right, *reſeruat*; the phase-1 reader read it as *f*. 1573
   prints *reſeruat* too (canvas 426, seen on the page image); KJV "he layeth up". The sweep found no other.
    **Apply:** `Prov.2.7` la: `profectum referuat, protegens` → `profectum reseruat, protegens`
2. **Proverbs 22:12** *ocu lis* → *oculis*: 1738 breaks the word at the end of leaf 733, column 1, line 61 with no
   hyphen printed (*ocu* / *lis scientiam*; read lines rows 1332–1333, reader 06), and the printed text kept the two
   pieces as words. The printed texts join a word the page breaks at a line end with nothing printed (Job 26:3
   *insipienti*, 2 Chronicles' *Solomo*, Nehemiah's *liberos*). Claude searched every line end of Proverbs' read lines
   for another such break: none but this.
    **Apply:** `Prov.22.12` la: `suis ocu lis scientiam` → `suis oculis scientiam`
3. **Proverbs 10:1** *Solomonis sententiæ.*: found by notes reader A (`prov1-31-phase2/notes-a.md` §D). 1738 sets the
   line in italic under *CAPVT X.* (leaf 724, column 1, line 67; seen by Claude at 2.5×), where its chapter summaries
   stand, so the phase-1 reader took it for a summary and left it out (summaries are not printed, decision 50). It is
   Castellio's 10:1a, the Hebrew's "The proverbs of Solomon", printed as text in 1554 (which has no summaries) and in
   1573. The margin's 1 stands beside *FIlius*, whose drop capital begins a paragraph, as after the headings at 25:1,
   30:1 and 31:1; the line is set as its own paragraph, as 24:23's.
    **Apply:** `Prov.10.1` la: `\v 1 Filius sapiens` → `\v 1 Solomonis sententiæ. \p Filius sapiens`
