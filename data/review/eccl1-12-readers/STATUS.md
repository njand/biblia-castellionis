# Ecclesiastes readers: where each range stands

*Begun 2026-12-03 (Nathan: "Start the next book (Ecclesiastes).").* `pipeline lines Eccl 1-12 --leaves 742-751`:
798 lines (rows 2–799), voted with 1750 and Wikisource (chapter 1 only; no 1726): 3,553 words the OCR's, 439 unknown,
103 from 1750, 3 from Wikisource; 7 doubts (chapter 1); all twelve `\c` rows found. 57 reading sheets. Three readers
(`BRIEF.md`), the quota checked before each. Reader 01 took about 11% of the 5-hour window (68% → 79%) and 2% of the week; reader 02 launched at 79%, reader 03 to wait for the reset (2026-12-03 02:30 UTC). Reader 02 was stopped by the 5-hour limit and resumed at the reset (2026-12-03, 5-hour 2%, week 88%), with reader 03 beside it.

| Reader | Leaves | Rows | Sheets | State |
|---|---|---|---|---|
| 01 | 742–744 | 2–246 | 001–018 | done (2026-12-03; 241 rows: 10 removed (the book summary 28–32, 744's running head 157, three fragments of the lines beside 3:1's drop capital 174/177/179, ch. 4's summary 245), 6 added (catchwords *ta sa-*, *vt*; footnotes c–f), 183 changed; 1:1–3:22; `\c 1`–`\c 4` right; 1738's 1:17 at *meque animo*; ch. 2 has 28 verses (9 = KJV 8b, 15 and 23 split KJV 14 and 21, 26 = KJV 24–25, 27–28 = KJV 26), ch. 3 has 23 (23 = KJV 22b); 2:22 *scientia* restored (lost by the vote; 1750 lacks it); asterisks at 3:1 and 3:11 taken out; checked by Claude on the page and kept: 195 *tempus,* (a comma with a tail, 2×), 743's note letter *c)* (blotted, c or e by its shape; c by the sequence d–f on 744), 744 note d) *Dei* (a filled e); `reader-01.md`) |
| 02 | 745–747 | 247–511 | 018–036 | done (2026-12-03, after the quota stop at the 5-hour limit, resumed at the reset; 286 rows: 5 removed (747's running head 425–426, 295 and 476 joined to the row above, 463 *ones.* put back in col. 1 as a `+` row), 26 added (747 col. 1's first five lines the vote ran into rows 427–431, *ones.*, 20 footnotes), 214 changed; 4:1–8:1; `\c 4`–`\c 8` right; ch. 5 has 19 verses (8 = KJV 8–9); ch. 6's col.-1 numerals cut off by the scan at the gutter, its 11 verses placed by sense (4 = KJV 4–5?); ch. 7 has 30 (15 = KJV 14b, shifts at 21–22, 26, 28); no t) note on 746–747 (the letter skipped); checked by Claude on the page and kept: notes b) *famet.* and k) *inepia.* (both printed so, 4×), 343 *paruum* (printed so), 417 *transsigit* (a round s, then a long s); g) *impiorum sacra Deum irritant.* is row 336; `reader-02.md`) |
| 03 | 748–751 | 512–799 | 036–057 | done (2026-12-03; 312 rows: 4 removed (748's running head 553, ch. 11's summary 707, 751's running head 774 and the Song's title 787), 28 added (748 col. 0's first five lines, mixed by the vote into col. 1's rows 554–558; 21 footnotes; catchwords), 236 changed; 8:2–12:14; `\c 8`–`\c 12` right; ch. 9 has 19 verses (9–10 = KJV 9), ch. 10 20 (6 = KJV 6–7, 19–20 = KJV 20); restored *cicadæ* 12:5, *IAce*'s I, *meo*, *homo*, *eadem*; notes: no r), v) for u), p) twice, f) *Hierosolyma.* with no call (an asterisk at 8:10); checked by Claude: 672 *anguis.* → ***angui.*** (`FIXES`), 713 *In*, 531 *et* kept; `reader-03.md`) |

**All three readers done 2026-12-03. Merged** (`merge.py --write`): 839 rows in `data/witnesses/read-1738/Eccl1-12.tsv`;
633 changed, 60 added, 19 removed in `.corrections.tsv`; `MOVED` the `%` rows the readers put in page order; `FIXES`
672. All twelve `\c` rows; every chapter's verses run 1…n. Drafts built in 1738's numbering (`draft Eccl 1-12
--from-ocr`, `orig Eccl 1-12 --read-lines`): seven chapters differ from the KJV's count. **Aligned by Claude** (no
aligner agent): 23 edits (9 split, 14 merge) in `data/versification/Eccl.draft.edits.tsv`, tested on copies of both
drafts, every boundary read beside the KJV; `versify Eccl --draft --apply` (checks passed: same words, KJV counts),
the file renamed `Eccl1-12.draft.edits.tsv`; `orig Eccl 1-12 --read-lines` rebuilt on the KJV's numbering (222
verses). Paragraph at 1:2 in `data/decisions/Eccl.orig.tsv`. Ledger: Eccl.1–12 `corrected`. **Phase 1 ends**:
`eccl1-12-transcription.md` (summary) and `eccl1-12-transcription-readers.md` (the readers' notes) for Nathan.
