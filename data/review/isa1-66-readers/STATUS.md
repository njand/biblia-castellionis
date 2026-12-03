# Isaiah readers: where each range stands

*Begun 2026-12-03 (Nathan: "Start transcribing the next book. Pace yourself, so we don't run out of our quota before it
resets.").* The Apocrypha wait until after the 66 books (decision 55), so the next book is Isaiah. Its 1738 leaves:
**819–873** (`pipeline lines --heads`; the Song ends on 755, Wisdom and Ecclesiasticus fill 756–818; 819 opens with
*VATES.* / *ESAIAS.*, 873 ends with 66:24 and the catchword *IERE-*).

`pipeline lines Isa 1-66 --leaves 819-873` (3½ min): 5,079 lines (rows 2–5080); words: 1738 19,032, unknown 2,552,
1750 753, Wikisource 22; 28 doubts. **The vote found no `\c 34` and no `\c 37`.** `--sheets`: 358 reading sheets
(7 min). Page images for all 55 leaves in `sources/archive/crops/`.

Readers (`BRIEF.md`): one at a time, the 5-hour quota checked before each (stop before 95%: `pace-subagents`), each
saving `reader-NN.partial.*` after every column. About 93 rows a leaf; three leaves a reader, so about eighteen readers.

| Reader | Leaves | Rows | State |
|---|---|---|---|
| 01 | 819–821 | 2–255 | **done** 2026-12-03 (`reader-01.tsv/.md`; about 11% of the 5-hour quota): 265 rows (252 voted + 13 added, 2 running heads removed), 191 changed; 1:1–3:25. 1738's 3:1 = KJV 2:22, its 3:24–25 = KJV 4:1, its 1:25 begins at KJV 24b. For Claude to check: 820 col. 1's margin (scan cut at the gutter, 2:4–17 placed by sense, as 1750), 819 col. 0's (1:2–9); verse starts 2:20 (*vt subeant* vs *inque cuniculos*), 3:3 (*semi-* vs *diuinos*); the mark before *Oraculum* (taken as an asterisk); 819's note letter (t, only `)` seen); 821 a) *pendete*/*pendere*; 1:9 *reliquas* kept as a misprint |
| 02 | 822–824 | 256–527 | **done** 2026-12-03 (`reader-02.tsv/.md`; about 9% of the quota): 285 rows (272 voted, none removed, 13 added: 822 col. 0's last line, 6:3 *CVIVS GLORIA PLENVS EST*, two col.-1 halves joined in 367–368, notes d) g)–l), three catchwords), 218 changed; 4:1–7:24, `\c 4`–`\c 7` confirmed. 823 was scrambled in the vote (col. 1's first eight lines among col. 0's; 397/399 rewritten as col. 1's last two lines; notes 402–404 split). 1738 numbers 6, 30, 13, 24 verses in 4–7. For Claude to check: 822 col. 1 and 824 col. 1 margins cut off, 823 col. 0's fragments (placed by sense, 1750, Wikisource); verse starts 4:3 (*ii sancti* vs *videlicet*), 6:9 (*Atque ille* vs *i nuntiatum*), 6:5 *hei mihi*, 7:19 *quæ venient*; 823 note e) *hæc*/*hac*; row 310 *habeatis.*'s stop. Kept: 4:4 *Sioniarum*, 5:10 *reddent* |

Stopped after reader 02 at 83% of the 5-hour quota (resets 19:40 UTC, 2026-12-03). **Next**: reader 03 (leaves 825–827),
then one at a time; after all eighteen, merge (as `data/review/eccl1-12-readers/merge.py`), check the flagged places on
the page, versify, `draft --from-ocr`, `orig --read-lines`.
| 03 | 825–827 | 528–810 | |
| 04 | 828–830 | 811–1092 | |
| 05 | 831–833 | 1093–1376 | |
| 06 | 834–836 | 1377–1651 | |
| 07 | 837–839 | 1652–1937 | |
| 08 | 840–842 | 1938–2220 | |
| 09 | 843–845 | 2221–2498 | |
| 10 | 846–848 | 2499–2775 | |
| 11 | 849–851 | 2776–3064 | |
| 12 | 852–854 | 3065–3350 | |
| 13 | 855–857 | 3351–3640 | |
| 14 | 858–860 | 3641–3922 | |
| 15 | 861–863 | 3923–4194 | |
| 16 | 864–866 | 4195–4452 | |
| 17 | 867–869 | 4453–4733 | |
| 18 | 870–873 | 4734–5080 | |
