# Proverbs readers: where each range stands

*Begun 2026-12-01 (Nathan: "Another workstation is currently working on Psalms. Start work on the next book.").*
`pipeline lines Prov 1-31 --leaves 718-741`: 1,984 lines (rows 2–1985), voted with 1750 only (no Wikisource or 1726
for Proverbs: 7,762 words the OCR's, 947 unknown, 233 from 1750); no doubts; no `\c 22` or `\c 23` found, row 1316's
`\c 21` and the double `\c 26` (1602, 1603) to check. Eight readers (`BRIEF.md`), two at a time, the quota checked
before each.

**Paused 2026-12-01 (UTC 03:30) at 80% of the 5-hour quota** (resets 06:30 UTC; the Psalms workstation shares it) with
readers 01–03 done (leaves 718–726, rows 2–778; Prov 1:1–13:8). A three-leaf reader cost about 12% of the window.
`merge.py` (readers 01–03): no problems; `FIXES` 259 *maleficio,* (a comma, Claude at 4×). Checked by Claude on the
page and kept as read: 465 *multornm*; 466 *copia.*, 468 *rens.* (this type's point with a small tail, sitting on the
line; a comma's tail drops below it, as *inferos,*); 16 no stop; 195 *gratiam,*; 322's 6:4 at *i, insta* (the
numeral's line); 774 *seri-*. Next: readers 04–08 (leaves 727–741, rows 779–1985), then merge, draft, versify, orig,
summary.

Resumed 2026-12-01 on Nathan's "Continue now, and go until you think the next run will send you past 95%. Then wait for
the quota reset, and resume then": reader 04's leaf 727 alone (82% → 89%, a leaf about 7% with the Psalms workstation
running). **Paused again at 89%** (UTC 03:38) until the 06:30 UTC reset; then reader 04's leaves 728–729 from
`reader-04.partial.*`, readers 05–08.

Resumed 2026-12-02 (UTC 06:30, the reset; Nathan: "Continue now."): reader 04's leaves 728–729 and reader 05.

| Reader | Leaves | Rows | Sheets | State |
|---|---|---|---|---|
| 01 | 718–720 | 2–262 | 001–019 | done (2026-12-01; 272 rows: 3 removed (2's summary 81, a doubled half 108, catchword 168 into 167 `% Ss 4 ratio-`), 14 added (719 col. 1's four lines the vote joined to col. 0, 900–903; footnotes n–p, s–u, x–a); 222 changed; 1:1–4:29; `\c 1`–`\c 4` right; ch. 1: 25 = KJV 25–26, 26–27 = 27, 29 = 29–30; ch. 4's 28–29 the *G. L.* addition after KJV 4:27; 165 *fluit*; to check: stops 259 *maleficio.*, 195 *gratiam,*, 16 none after *intelligendas*, notes r, s, t, o; `reader-01.md`) |
| 02 | 721–723 | 263–541 | 019–038 | done (2026-12-01; 286 rows: 5 removed (6's summary 315–316; 352, 402, 408 halves joined back), 12 added (722 col. 0's first three lines 900–902, 723 col. 1's two lines 900–901, footnotes b–e, k–m); 228 changed; 4:27–8:35; `\c 5`–`\c 8` right; ch. 6 has 40 verses (the Greek additions numbered in, 9–12 and 16), ch. 7 26 (19 = KJV 19–20; KJV 7:20 unnumbered, 1738's 20 = KJV 21); to check: 465 *multornm*, stops 466, 468, 491, note g *adulterare*'s stroke, 6:4's start (322; KJV at *ne concede*); `reader-02.md`) |
| 03 | 724–726 | 542–778 | 039–055 | done (2026-12-01; 295 rows: none removed, 58 added (11:1–4's seven lines on 725 col. 0, nine lines on 726 col. 0 (12:1, 11:29, 12:9–11), 13:1–8's eighteen on 726 col. 1, 23 footnotes n–s, t–c, d–m, a catchword; halves of 742 and 757 the vote joined); 201 changed; 8:35–13:8 (the vote's 779 on is leaf 727); `\c 9`–`\c 13` right (11–13 without summaries); 12:27's margin misprinted 26 (written 27); kept: 774 *seri-/nam* (misprint for *ferinam*: no crossbar, seen by Claude at 8×), 908 *adpetitus?*, 608 *re missa*; to check: 573 an upright *G.*, 695, 765 marks, stops 619, 678; 594 *vt alienam aquam* (1750 OCR *in*); `reader-03.md`) |
| 04 | 727–729 | 779–1012 | 055–071 | done (2026-12-02; 302 rows: none removed, 68 added (45 text lines lost under the chapter heads: 14:1–3, 15:1–8, 16:1–2, 17:1–9 on 729 col. 1; 21 footnotes; catchwords), 190 changed; 13:8–17:9; `\c 14`–`\c 17` right, no summaries; 729 col. 0's numerals cut by the gutter (16:1–21 placed by sense and 1750); *solium* 16:12; to check: 838 *mortem.*, 860 *entibus*, 14:22 at *Nimirum* (854), 16:1 no comma after *est*, 981 *participare*, 925's call (b or h), note a) on 729; `reader-04.md`) |
| 05 | 730–732 | 1013–1266 | 072–089 | done (2026-12-02; 299 rows: none removed, 45 added (10 text lines lost under the heads: 18:1–2, 19:1, 20:1–2, 21:1; 35 footnotes f–e), 213 changed; 17:9–21:11; `\c 18`–`\c 21` right (so row 1316's `\c 21` is 22 or later); ch. 17 has 29 verses (17 the *G. L.* addition); 1160 *si siueris*; to check: 1241 *canities.*, note r) *inexhausta,*, 19:11 unnumbered (1134), 20:19 at *Enuntiat* (1219), note c) *Nereum*; `reader-05.md`) |
| 06 | 733–735 | 1267–1522 | 089–107 | done (2026-12-02; 298 rows: none removed, 42 added (22:1–5's eleven lines, two col. 1 lines run into 1297–1298, six lines on 734, 24:1's two, footnotes f–k, catchword *bete*), 214 changed; 21:11–24:34; row 1316 `\c 21` → `\c 22`, `\c 23` at row 1372, `\c 24` right; margins misprinted 72 (22:27) and a second 5 (24:6); the Greek additions numbered in: 22:10, 23:31, 24:23–26 (1738's 23:32–36 = KJV 31–35, 24:27–34 = KJV 23–30); 24:27 at *HAbere*, the indented *Hæc quoqué sunt sapientum.* above it unnumbered; asterisk without note at 24:16; 735 signed *Tt 3* (as 733); to check: 1505 *quoqué*, 1285 no stop after *irritabili*, 1332–1333 *ocu/lis* no hyphen; `reader-06.md`) |
| 07 | 736–738 | 1523–1773 | 108–125 | done (2026-12-02; 289 rows: none removed, 38 added (11 lines lost under the heads: 25:1, 27:1–2, 28:1–2; 27 footnotes), 199 changed; 24:35–28:19; `\c 25`, `\c 26` (1603), `\c 27`, `\c 28` right; row 1602's `\c 26` was 736's catchword `% CAPVT`; 25:1 its own paragraph (hanging indent), the drop capital at 25:2; gutter cuts 25:14–30, 26:10–20 (placed by fragments, sense, 1750); kept: 1619 *sundæ*, 1693 *surrrexit*, 1683 *mi filii*, notes *frangiturr*, *pnniat*, *tire*, *consnmuntur*; to check: commas at verse ends 1538, 1556 *H,*, 1558, 1712; 1746 *interea*; 1692's call; `reader-07.md`) |
| 08 | 739–741 | 1774–1985 | 125–140 | done (2026-12-02; 259 rows: none removed, 47 added (29:1–9's 19 lines, 30:1's and 31:1's heading lines, 23 footnotes, catchwords *Ait*, *ECCLE-*), 175 changed; 28:19–31:31; `\c 29`–`\c 31` right; ch. 30: 2 = KJV 1b–2, 16 = 15b–16, 18 = 18–19, 21 = 22–23, 22–31 = 24–33; ch. 31: 6 = KJV 6–7, 7–30 = 8–31; the acrostic unmarked but for note u; to check: 1914 *rex* no stop, 1804, 1827 points; `reader-08.md`) |

**All eight readers done 2026-12-02. Merged** (`merge.py --write`): 2,300 rows in `data/witnesses/read-1738/Prov1-31.tsv`;
1,642 changed, 324 added, 8 removed in `.corrections.tsv`; `MOVED` the `%` rows the readers put in page order; `FIXES`
259. All 31 `\c` rows; every chapter's verses run 1…n. Drafts built in 1738's numbering: `text/draft/PRO.usfm`,
`text/orig/draft/PRO.usfm` (+ `data/orig/Prov.pages.tsv`), 10,385 words each; 13 chapters differ from the KJV's count.
Paragraphs from the hOCR checked on the page (Claude): 3:29, 3:31, 17:17 flush, 25:3 the third line beside 25:2's drop
capital: none a paragraph. **Aligners** (`ALIGN.md`): 1 (ch. 1–15) done (33 edits in `data/versification/Prov.draft.edits.tsv`: 13 split, 20
merge; the additions 4:28–29, 6:9–12, 6:16, 9:13–14, 9:19–20 merged into the KJV verse each follows; 1:20–21, 8:2–3
left as Castellio divides; `align-1.md`). **Paused at 85% of the 5-hour quota** (2026-12-02, UTC 07:05; resets 11:30
UTC). Next: aligner 2 (ch. 16–31), then `versify Prov --draft --apply`, `orig Prov 1-31 --read-lines`, the
paragraphs in `data/decisions/Prov.orig.tsv`, the summary `prov1-31-transcription.md`.

Resumed 2026-12-02 (UTC 11:30, the reset): **aligner 2** (ch. 16–31) done (23 edits: 9 split, 14 merge; the additions
17:17, 22:10, 23:31, 24:23–26, 25:11, 25:24, 27:23 merged into the KJV verse each follows; `align-2.md`). `versify Prov
--draft --apply` (56 edits; checks passed: same words, KJV counts), the edits file renamed
`data/versification/Prov1-31.draft.edits.tsv`; `orig Prov 1-31 --read-lines` rebuilt on the KJV's numbering (915
verses, both drafts the same markers). Paragraphs in `data/decisions/Prov.orig.tsv` (the four headings seen on the
page; 3:29, 3:31, 17:16, 25:2 *regibus* taken out): 36 in all. The readers' remaining asks checked on the page (all
kept). Ledger: Prov.1–31 `corrected`. **Phase 1 ends**: `prov1-31-transcription.md` (summary) and
`prov1-31-transcription-readers.md` (the readers' notes) for Nathan.
