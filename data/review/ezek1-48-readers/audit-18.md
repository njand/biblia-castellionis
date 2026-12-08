# Audit 18: Ezekiel, leaves 996-998 and 999 column 0 (46:2 to 48:30)

Second reading against `data/witnesses/read-1738/Ezek1-48.tsv`. Method: every column cut into bands of about
8 lines, scaled 3x (crops of 760-820 px wide, shown at 2280-2340 px), and doubtful stops/letters re-cut at 8-10x.
Zoom factor used: 3x for all bands, 8x-10x for the doubtful places below.

## Discrepancies

| leaf/col/line | merged text | page shows | corrected line | confidence |
|---|---|---|---|---|
| 997/0/13 | `erat orientalis, quæ aqua sub tem-` | the second *aqua* of the line reads *aqna* (the u printed as an n-shaped body: solid bar across the top, no left foot; the *aqua* two lines up is a clear u). A printer's misprint, kept as printed | `erat orientalis, quæ aqna sub tem-` | medium |
| 997/1/80 | `septemtriones, confine Hemathæ.` | *Hemathæ* is followed by a comma (small blob with a tail down) at 8x, not a round point; *Atque* then starts the next line | `septemtriones, confine Hemathæ,` | medium |
| 997/1/87 | `erit latus orientale. #18 Meridianum` (the row text) | *orientale* is followed by a comma with a tail below the line (8x), then the gap and *Meridianum* | `erit latus orientale, #18 Meridianum` | medium |
| 997/1/90 | `Hoc erit meridianum latus. #19 Oc-` | *latus* is followed by a small comma with a short tail (8x); not a full stop | `Hoc erit meridianum latus, #19 Oc-` | medium |

Other places looked at hard and left as merged:
- 996/1/66 (line 77 in the merged file's row order, `qui erat ad portæ latus,`): the *u* of *latus* is ink-filled and could be read *latns*; 8x did not settle it (u-shape with a blot). Left as *latus* (low confidence that it is anything else).
- 997/1/73 `trionali,a mari Hethalonem versus,`: on the page *mari* and *Hethalonem* touch (*mariHethalonem*, no visible space, as *Hethalonem* starts with a wide H); *trionali,a* also has no space after the comma. The merged line spaces *a mari Hethalonem*. Low confidence that a space is missing; word division is not checkable at that width.
- 997/0/35 `uii ripam.`: the stop after *ripam* is very faint (a light point on the line); kept.
- 997/0/20 and similar `traiecit`, `eduxit` etc. all match.
- 996/0/13 `uiluniis` (page `uilumiis`-looking): 8x shows u i l u n i i s, merged is right.

## Items the rules already settle (listed, not discrepancies)

- Footnote calls taken out of the text: 997/0 *in x la-* (call *x*, line 40) and *vt y eum accolant* (call *y*, line 48). The footnote rows `x) scilicet Asphaltitem.` and `y) lacum,` match the page (the page's *y)* is the long-tail italic y).
- Asterisks with no matching footnote, taken out: 996/1 line 89 `circumduxit. * Erant au-` (an asterisk before *Erant*, no footnote on the page; the foot of leaf 996 col. 1 holds only the catchword *CAPVT*); 998 heading `*CAPVT XLVIII.` (heading, not text).
- Headings not text, correctly absent: 997 *CAPVT XLVII.* with its italic summary; 998 *CAPVT XLVIII.* with its summary; running heads *Cap. 46/47/48*, page numbers 922-924.
- Chapters: `\c 47` (997/0/4) and `\c 48` (998/0/4) are correct (CAPVT XLVII and XLVIII headings stand there). 996 has no chapter start (chapter 46 continues).
- Catchwords: 996 `CAPVT`, 997 `CAPVT`, 998 `Ben-` all as printed.
- Drop capitals: 997 *D* of *DEinde* and 998 *C* of *CEterum* (printed `DEinde`, `CEterum`, matches).

## Verse numbers

All `#N` seen in the margin agree with the merged placement (verse starts mid-line where the margin numeral stands at the line that holds the start, e.g. 996 `2` at line 1 though the verse begins at *ingressusque*, 998 `5`, `6`, `10`, `11`). On leaf 996 col. 0 the page numbers 2 to 14 run as in the KJV; 997 `1` to `22` and 998 `1` to `12` as in the KJV. 1738's numbering is the KJV's throughout this stretch. Margin numerals of column 1 (right edge) and of leaf 999's column 0 (left, in the gutter) are cut or clipped, see below.

## Not checkable

- 998 col. 1, right edge: the last letter or stop of several lines is cut (*habebun*, *Leuitarum.* margin, `sacræ.` final stop, `Ex` line end mark, `tribuum` end mark) and the margin numerals 13-23 are off the page; the merged `#13`-`#23` placement follows sense.
- 996 col. 1 and 997 col. 1: margin numerals on the right edge are partly clipped (12-22 at 997, 15-24 at 996 are only partly visible); placements agree with sense and what is visible.
- 999 col. 0: the left edge numerals (24-30) are in the gutter shadow and mostly cut; `#24`-`#30` follow the visible tick marks and sense. 999 column 1 and everything under the ornament (Daniel) was not read, as instructed.

## Counts

- Lines compared: 317 merged rows (996: 100 incl. catchword; 997: 102 incl. 2 footnote rows and catchword, plus the `\c` row; 998: 100 incl. catchword plus the `\c` row; 999 col. 0: 19), each against the page at 3x.
- Discrepancies: 4 (0 high, 4 medium); plus 3 low-confidence remarks left unchanged.
- Indents seen: none inside the text (the wide gaps after stops are verse-break spaces mid-line, already carried by `#N`). Chapter openers with drop capitals: 997/0/9 and 998/0/9.
