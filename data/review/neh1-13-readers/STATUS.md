# Nehemiah readers: where each range stands

*Begun 2026-11-27, after Ezra reached the end of phase 2 (Nathan's "Keep working until the weekly quota has been
exhausted"; 1 Chronicles is being done on the other workstation).* `pipeline lines Neh 1-13 --leaves 539-554`: 1,398
lines (rows 2–1399), voted with 1750 only (975 words the OCR's alone, 161 from 1750); 0 doubts; all thirteen `\c` rows
found; the vote ends at 13:24 (13:25–31 lost?); leaf 545 has only 67 rows. 99 reading sheets. Five readers
(`BRIEF.md`), at most two at a time, with the quota checked before each.

| Reader | Leaves | Rows | State |
|---|---|---|---|
| 01 | 539–541 | 2–236 | done (237 rows: none removed, 2 added (footnote c) on *vsque* 3:1, a catchword); 191 changed; footnote b) on *ANNO* 1:1; 1738 ch. 2 opens with KJV 1:11b *ERam autem regis prægustator.*; *homi-/minum* 2:12 printed twice; row 221 *Henadadì* (a grave, looked at by Claude on the sheet); 2:17–19, 3:1–9 numerals in the gutter; `reader-01.md`) |
| 02 | 542–544 | 237–523 | done (291 rows: 2 removed (ch. 6 summary), 6 added (footnotes d) on *decies* 4:12, e) on *prætorio* 5:14; two catchwords; two lines of 6:16 the vote had pasted onto col. 0); 222 changed; asterisk after *accolebant* 4:12; misprint *hostibns* 4:15 (row 328); 5:8, 5:9 placed at wide spaces a clause off the KJV; 4:13 lacks "on the higher places" (1750 too); `reader-02.md`) |
| 03 | 545–547 | 524–780 | done (290 rows: 2 removed (a running head, a rule), 35 added (the 30 lines the OCR lost at the foot of both columns of 545, footnotes f) *in illorum nomen* 7:63, g) *Atersatha* 7:65, h) *vmbracula* 8:15, catchwords, a signature); 214 changed; 1738 ch. 7 ends at KJV 7:73a; 1738 9:6 starts at KJV 9:5b; 7:55 *Barçoso* with a cedilla; 7:19 *duo millia sexcenti septem* (KJV 2,067; 1750 the same); `reader-03.md`) |
| 04 | 548–550 | 781–1075 | done (298 rows: 3 added (catchwords); 221 changed; footnotes i) on *debitum* 10:31, k) on *Pontifex* 10:38 split from one row; 1738's 9:8 = KJV 9:7–8, then as the KJV; 9:17, 9:26, 9:37 a clause off; *L. inquit Esdras, H.* at 9:7/8; 10:26 lacks *Hanan* (1750 too); `reader-04.md`) |
| 05 | 551–554 | 1076–1399 | done (357 rows: 33 added (the book's last 31 lines, at the top of 554 col. 1, which the vote lacked; two catchwords); 262 changed; 12:45 = KJV 12:44b; 13:19 = KJV 13:18b; **no 13:31 printed** (KJV 31 inside 1738's 30); 12:36 lacks *Gilalai* (1750 too); `reader-05.md`) |

Merged 2026-11-27 (`merge.py --write`: 1,473 rows, 1,110 changed, 79 added, 4 removed; no `FIXES`); `draft Neh 1-13
--from-ocr` → `text/draft/NEH.usfm`, `orig Neh 1-13 --read-lines` → `text/orig/draft/NEH.usfm`, in 1738's numbering.
Next: one aligner (`ALIGN.md`).

| Aligner | Chapters | State |
|---|---|---|
| 1 | 1–13 | done (41 edits: 19 split, 20 merge, 2 chapter; `align-1.md`) |

Applied 2026-11-27: `versify Neh --draft --apply`, the edits file renamed `Neh1-13.draft.edits.tsv`, `orig Neh 1-13
--read-lines` rebuilt; paragraph row `data/decisions/Neh.orig.tsv` (2:6 out). Summary: `../neh1-13-transcription.md`.
