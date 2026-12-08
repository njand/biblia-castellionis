# Audit 16: leaves 990-992 (Ezekiel 40:46 to 43:19), second reading

Source: `data/witnesses/read-1738/Ezek1-48.tsv`, rows 4320-4613 (990: 4320-4418, 991: 4419-4517, 992: 4518-4613).
Method: for each column, bands of about 8-9 lines cropped from `sources/archive/crops/1738-page-0990/0991/0992.jpg`
and scaled **3x** (ffmpeg `crop=...,scale=iw*3:-1`), every line read and compared. Every stop where I was unsure, and
every faint letter, was re-cropped and scaled **6x to 8x** (single line). Calibration: at 8x, a full stop is a flat round
dot (compare "media." 990/1/55) and a comma has a tail below the line. At 3x the tail is small, so each sentence-end
stop was looked at again with that test. Footnote calls and unmatched asterisks were ignored as instructed (listed below).

## Discrepancies

| Leaf/col/line (row) | Merged text | Page shows | Corrected line | Confidence |
|---|---|---|---|---|
| 990/1/60 (4374) | `#9 ... tium. #9 Parietis` i.e. `tium. #9 Parietis autem, qui erat` | `tium,` with a tailed comma (8x), not a full stop; `*Parietis` follows | `tium, #9 Parietis autem, qui erat` | high |
| 991/1/95 (4507) | `templi dimensione, eduxi me ver-` | `eduxit me`: a faint, worn `t` stands between `eduxi` and `me` (6x/8x); the gap is the letter, not a space | `templi dimensione, eduxit me ver-` | medium (the t is pale but its shape is there; the sense, "eduxit me", agrees; the line is spaced to its width with the t) |
| 991/1/97 (4509) | `templum vndique dimensus est.` | `est,` tailed comma (8x), then `*Mensus est` (v. 16) on the next line | `templum vndique dimensus est,` | high |
| 991/0 footnote (4516) | `% n) profana,` | `profana.` with a flat round full stop (8x) | `% n) profana.` | medium-high |

Looked at and **left as merged** (not discrepancies):
- 990/0/16 (4332) `cubitos,`: at 6x the mark after `cubitos` is a comma with a speck above it that could read as `;`. The speck sits where paper noise is common on this page; kept as a comma. Low confidence either way.
- 991/0/12 `versuris, et`: at 3x it looked like `;`; at 8x it is a comma (the speck above is paper). Merged is right.
- 992/1/92 (4601) `suæ partibus #17 Area erit tum`: the page has a wide gap and **no stop** after `partibus` (printer's omission). Merged keeps no stop: correct.
- 990/0/51 (4366) `eircuitus:quod`: the page prints `e` for `c` in `eircuitus` (closed bowl with crossbar, 3x); merged keeps it: correct.

## Lines compared

- Leaf 990: 96 text lines (col 0: 4-20 and 23-51; col 1: 53-99) + `\c 41` + footnote `m)` + catchword `na,`.
- Leaf 991: 96 text lines + `\c 42` + footnote `n)` + signature/catchword `Mmm 3 Et`.
- Leaf 992: 93 text lines + `\c 43` + footnote `o)` + catchword `sacer-`.
- Total: 285 text lines compared, plus 9 non-text rows (294 rows). **Discrepancies found: 4** (2 high, 1 medium-high, 1 medium); plus 1 low-confidence doubt kept as merged.

## Paragraph indents seen

None inside chapters on leaves 990-992 (every line starts flush; the three chapter openings 41:1, 42:1, 43:1 carry drop capitals, `D` of `DEinde`, `I` of `ITem`, `T` of `TVm`). The headings *CAPVT XLI./XLII./XLIII.* and the italic summaries under them (990 col 0, 991 col 0, 992 col 0) are not in the merged rows, as they should not be. The large gap in 992/1/92 before `Area` (v. 17) is a missing stop, not an indent.

## Chapter starts and verse numbers

- `\c 41` after 990/0/20 (heading `CAPVT XLI.`), `\c 42` after 991/0/38 (`*CAPVT XLII.`), `\c 43` after 992/0/13 (`CAPVT XLIII.`): all correct on the page.
- Margin numerals checked and agreeing with the `#N`: 40:46-49 (990/0), 41:1-7 (990/0), 41:8-19 (990/1; the right margin shows the numerals' first digit `1` only for 10-19, a cut edge), 41:20-26 (991/0), 42:1-6 (991/0, sense), 42:7-17 (991/1, numerals `7 8 9 10 11 12 13 14 15 16 17` all visible), 43:1-8 (992/0, left margin `1 2 3 4 5 6 7 8`; 18-20 `18 19 20` at 992/0/3-8).
- **Not checkable:** 992/1: the page has no margin numerals visible in the right margin of col. 1 (cut at the page edge), so `#9`-`#19` there are placed by sense (they agree with the KJV). Merged row 4479 (`#10 in crassitudine septi atrii,orientem`, 991/1) has line number `900` (the catchword slot) instead of its real position after row 4478; the text and the order of the file are right, the line number is wrong.

## Notes (unmatched asterisks, calls, edges)

Footnote calls (small italic letters) taken out of the rows as instructed: 990 `m` after `quod` (`*ad quod ᵐ decem`), 991 `n` before `vulgaria.` (printed as a `»`-like mark at the line start), 992 `o` before `Quod si` (v. 11). Their footnotes: `m) Lat. octo.` (990 col 0 foot, ct ligature, `octo`), `n) profana.` (991 col 0 foot), `o) Res diuinæ redeuntibus ad frugem patefiunt.` (992 foot, full width). All three rows match the page (apart from the stop of `n)` above).

Asterisks without a matching footnote, left out of the rows (position, for the record):
- 990/0: `idque *vestibulum` (40:48), `*ad quod` (40:49), `* adpendices` (41:1), `*Ostii` (41:2), `Ipsius *penetralis` (41:4), `et *tabulata` (41:5), `*et ea trina` (41:6).
- 990/1: `*Quumque` (41:8), `*Parietis` (41:9), `*Ostia` (41:11), `*Ita` (41:12), `*Item` (41:13), `et *additamenta` (41:16).
- 991/0: `*CAPVT XLII.` (heading star), `Item * me` (42:1), `*contra viginti` (42:3), `* quæ quidem` (42:3), `*Ante cœnacula` (42:4), `*Erant autem suprema` (42:5), `*Erant enim` (42:6).
- 991/1: `*Quod septum` (42:7), `*Nam et cœ-` (42:8), `versus,*quæ` (42:10), `*et ante` (42:11), `fus,*ita` (42:12), `* Mensus est` (42:16).
- 992/0: `*ad disiungendum` (42:20, col. 0 line 12).

Edges/gutter: 991 col 0 sits next to the dark binding shadow; the first letters of lines 5-43 are visible and read (`ⁿa,` on the first line is a small raised `n`, the end of `huma-/na,`, matched by the catchword `na,` of leaf 990). Pen scratches cross `secus coassatio` (991/0/35) and a stroke from `In` (991/0/34); letters unharmed. 991 col 1, lines 85-96: a few left-edge letters are partly cut by the shadow but legible on the full-page view (`si sacerdotes`, `in exterius`, `suas`, `strauerint`, `vestes`, `vulgaria`, `templi`).

Printer's forms read on the page and agreeing with merged (kept): `eircuitus` (990/0/51), `cubi orum` and `cubi is` (gaps for a lost `t`, 990/0/26 and 34), `vnius` (991/0/58).

Zoom: bands at 3x for reading; 6x-8x for the stops and letters named above.
