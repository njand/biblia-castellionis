# Esther readers: where each range stands

*Begun 2026-11-27, after Nehemiah reached the end of phase 2 (Nathan's "Keep working until the weekly quota has been
exhausted").* `pipeline lines Esth 1-10 --leaves 606-618`: 1,194 lines (rows 2–1195), voted with 1750 and Wikisource
(380 words the OCR's alone, 251 from 1750, 83 from Wikisource); 83 doubts; no `\c 4` found. 85 reading sheets. Four
readers (`BRIEF.md`), two at a time, the quota checked before each. **Castellio's Esther holds the Greek additions**
inside his chapters: the versification waits for Nathan's call on where they go (phase 1 stops after the reading).

| Reader | Leaves | Rows | State |
|---|---|---|---|
| 01 | 606–608 | 2–283 | done (283 rows: 1 removed (the title), 2 added (catchwords); 196 changed; footnote c) on *ASSVERVS* 1:1 (*Hic Græcis vocatur Artaxerxes …*); no additions on these leaves (the first, the king's letter, begins on 609); ch. 1 has 21 verses, ch. 2 22; *Mamuchán* 1:21 with an accent; 2:3 placed by sense; `reader-01.md`) |
| 02 | 609–611 | 284–582 | done (296 rows: 7 removed (summaries), 4 added (footnotes b) on *decimo tertio* 3:12 (*In Græco est decimo quarto …*), e) on *quiesco* 5:?; catchwords); 231 changed; `\c 4` at row 344 (the vote read it as text); ch. 4 has 38 verses; **additions**: B the king's letter 3:13–18 (*G.* … *H.*), a *G.* phrase in 4:1, C the prayers 4:17–38 (*G.* … *H.*), D Esther before the king from 5:1, *G.*, *L.*, *H.* interleaved; `reader-02.md`) |
| 03 | 612–614 | 583–876 | done (294 rows: 3 removed (a summary line, a running head), 3 added (catchwords, footnote g) on *vere Macedo* 8:18); 219 changed; footnote f) on *quæ ante pedes posita* 8:16; **additions**: D ends at 5:9 *H.*; E the king's second letter from 8:13 (*G.*, with *L.* at 8:17 and *G.* at 8:18), going on to 615; accents *soliî*, *régi*; 8:10 *decimo tertio die mensis tertii* (Hebrew 23rd; 1750 the same); `reader-03.md`) |
| 04 | 615–618 | 877–1195 | done (316 rows: 5 removed, 2 added; 231 changed; **additions**: E ends at 8:27, *H.* at 8:28; ch. 10 has no marks: an asterisk after *consulens.* (10:3) with the footnote ** Quod sequitur, id in Græca lingua partim principium est totius libri, partim finis. In Hebræa non exstat, … huc adiecimus.*: 10:4–9 Mordecai's dream (A), 10:10–12 the eunuchs' plot, 10:13–18 the interpretation (F); then *ESTERAE FINIS.*, Castellio's small-type note *Quod sequitur, ab auctore scriptum non est …* and the colophon (Lysimachus), unnumbered (1750 and Wikisource lack all three); ch. 8 has 30 verses, 9 29, 10 18; `reader-04.md`) |

Merged 2026-11-27 (`merge.py --write`: 1,189 rows, 877 changed, 11 added, 16 removed); `draft Esth 1-10 --from-ocr` →
`text/draft/EST.usfm`, `orig Esth 1-10 --read-lines` → `text/orig/draft/EST.usfm`, both in **1738's numbering**
(ch. 1–10: 21, 22, 19, 38, 18, 14, 11, 30, 29, 18 verses; the KJV's 22, 23, 15, 17, 14, 14, 10, 17, 32, 3). Stopped
here: the versification waits for Nathan's call on the Greek additions (`../esth1-10-transcription.md`).

**2026-11-30**: the versification made and applied (`align-1.md`); the printed draft rebuilt, its paragraphs checked on
the page. Phase 1 waits on Nathan's approval of the printed text (`../esth1-10-transcription.md`, points 11–13).
Approved for now 2026-11-30: `text/orig/EST.usfm`. Phase 1 is done.
