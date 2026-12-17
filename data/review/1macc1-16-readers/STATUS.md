# 1 Maccabees, phase 1: status

- **2026-12-16** Leaves found with `lines --heads --leaves 1094-1156`: 1 Maccabees on 1096–1129 (2 Maccabees begins on 1129,
  ends on 1154). `lines 1Macc 1-16 --leaves 1096-1129` voted 3,228 rows (1738 12,053 words, 1750 558, unknown 1,630; 0 doubts,
  no third witness); the vote missed the headings of chapters 10 (row 1804) and 12 (leaf 1120); leaf 1109 col. 1 has 31 rows
  (the OCR lost lines). Sheets rendering. Brief `BRIEF.md`, `merge.py` (after 4 Esdras's), 16 readers.
- **Launched**: 01–04 (2026-12-16 ~16:50Z; the page images 1099–1129 fetched by hand with curl after `archive.page_image` hung on 1099).
- **Done**: 01 (1096–1098), 02 (1099–1100), 03 (1101–1102), 04 (1103–1104), 05 (1105–1106), 06 (1107–1108), 07 (1109–1110: col. 1 not lost but run into col. 0 by the OCR, 19 rows split out), 08 (1111–1112), 09 (1113–1114, `\c 10` set), 10 (1115–1116), 11 (1117–1118), 12 (1119–1120, `\c 12` set; three indents on 1119 col. 1 to check on the page), 13 (1121–1122), 14 (1123–1124), 15 (1125–1126), 16 (1127–1129); `merge.py` dry run: no problems in their files, 1:1–16:24 continuous.
- **Launched**: 05 (~16:52Z), 06–08 (~16:57Z), before the 17:00Z reset.
- **Pacing** (Nathan, 2026-12-16): one reader at a time, except to fill a 5-hour window to ~99% just before its reset.
- **Merged** (~22:30Z): `merge.py --write`, no problems (3,222 rows); 2:26 placed by Claude (`reader-01.md`); `draft --from-ocr`,
  `orig --read-lines`, title set, `data/decisions/1Macc.orig.tsv` (five paragraph rows), summary `1macc1-16-transcription.md`.
- **Next**: Nathan's approval of the printed text, then phase 2.
