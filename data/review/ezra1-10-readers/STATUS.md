# Ezra readers: where each range stands

*Begun 2026-11-26, after 2 Chronicles reached the end of phase 2 (Nathan's "Keep working until the weekly quota has been
exhausted"; 1 Chronicles is being done on the other workstation).* `pipeline lines Ezra 1-10 --leaves 529-539`: 1,004
lines (rows 2–1005), voted with 1750 only (625 words the OCR's alone, 164 from 1750); 0 doubts; the vote found no
`\c 4`. 72 reading sheets. Four readers, run one at a time with the quota checked before each (`BRIEF.md`).

| Reader | Leaves | Rows | State |
|---|---|---|---|
| 01 | 529–531 | 2–284 | done (280 rows: 6 removed (heading OCR, title, summaries), 3 added (footnote d) on *claritatis* 2:63, two catchwords); 211 changed; **`\c 4` found on 531 col. 1** (row 259, which the vote read as text); ch. 2 runs one or two behind the KJV in the middle (17 = Bezai and Jorah, 25 = Ramah and Michmas); 1:8/9, 3:13 = KJV 12b–13; row 11 *rex;* checked on the page by Claude; `reader-01.md`) |
| 02 | 532–534 | 285–576 | done (292 rows: 3 removed (summary lines), 3 added (catchwords); 221 changed; no `\c 4` on 532 (it is on 531); 1738 has no numeral at KJV 4:16, so 4:15–23 run one behind; 7:1–7 = KJV 7:1–10; asterisks after *Ecbatanis* (row 454), *eruditus* (560); misprint *prætora* 6:13; 5:3 *nos* (1750 *eos*); row 520 *et* checked on the page by Claude; `reader-02.md`) |
| 03 | 535–537 | 577–874 | done (300 rows: 2 removed (ch. 8 summary), 4 added (catchwords, a signature); 223 changed; ch. 7 ends at 1738 7:24 = KJV 7:26, ch. 8 starts at KJV 7:27 with 38 verses; footnote a) on *palum* 9:8; *G.* … *H.* at rows 669–670, 680; row 777 *omnia ad-* / *numerum* (a hyphen after the whole word *ad*: `orig` joins it as *adnumerum*, a question for gate 1); row 642 *dúbita-*; 8:34–36 numerals lost in the gutter, placed by sense and 1750; `reader-03.md`) |
| 04 | 538–539 | 875–1005 | done (135 rows: 2 removed (running head), 6 added (the five lines of 10:1 the vote lost, a catchword); 105 changed; ch. 10 has 44 verses, divided otherwise at 10:1/2, 10:5/6, 10:15/16; *Elionais*/*Elioenais* both printed; row 923 *Deo,gloriam* checked on the sheet by Claude; `reader-04.md`) |

Merged 2026-11-26 (`merge.py --write`: 1,007 rows, 760 changed, 16 added, 13 removed; no `FIXES`); `draft Ezra 1-10
--from-ocr` → `text/draft/EZR.usfm`, `orig Ezra 1-10 --read-lines` → `text/orig/draft/EZR.usfm`, both in 1738's
numbering. Next: one aligner (`ALIGN.md`, chapters 1–10) after the quota resets.

| Aligner | Chapters | State |
|---|---|---|
| 1 | 1–10 | done (62 edits: 31 split, 30 merge, 1 chapter (1738 8:1–2 = KJV 7:27–28); `align-1.md`) |

Applied 2026-11-27: `versify Ezra --draft --apply` (the draft renumbered; checks pass), the edits file renamed
`Ezra1-10.draft.edits.tsv` (all `applied`), `orig Ezra 1-10 --read-lines` rebuilt with them; paragraph rows
`data/decisions/Ezra.orig.tsv` (6:8 out, 6:13 in). Summary for Nathan: `../ezra1-10-transcription.md`.
