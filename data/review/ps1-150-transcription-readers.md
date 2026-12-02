# Psalms 1–150, phase 1: the readers' notes

The 24 readers' notes as written (2026-12-01 to 2026-12-02), three leaves each (reader 24 two), for
`ps1-150-transcription.md`. Row numbers are those of `data/witnesses/read-1738/Ps1-150.voted.tsv` (and of the `row`
column of `Ps1-150.corrections.tsv`); verse numbers are 1738's. The readers' rows, the brief, `STATUS.md` and
`merge.py` are in `data/review/ps1-150-readers/`; the aligners' and checkers' briefs and reports (`ALIGN.md`,
`align-1.md` to `align-4.md`, `CHECK.md`, `check-1.md` to `check-3.md`) are there too.

## Settled by Claude after the merge (2026-12-02)

See `ps1-150-transcription.md`, *Checked by Claude on the page*, and the checkers' reports.

---

## Reader 01: rows 2–243 (Psalm 1:0 *G. Dauidis vatis* – 9:6 *… abolens æternita-*), leaves 647–649

Every row was read on the whole page images (`1738-page-0647/0648/0649.jpg`), each column cut into bands of about ten
lines at 1.4× with ffmpeg, and at 3–6× for doubtful letters, stops, footnote calls and letters, the margin numerals
(the gutter strips cut separately) and the foot of each page. The reading sheets were not needed: the vote's
leaf/column/line labels match the pages. 1750 (`sources/archive/1750/text.txt` lines 81915–82140) used only as a
check on wording.

### How 1738 sets the Psalms (for later readers)

- **Leaf 647** (p. 575, recto): an ornament band at the head, then across the page ***PSALMORVM*** in large capitals
  and below it ***LIBER I.*** in spaced capitals. Neither is in the vote. Below them the two columns begin.
- **A psalm's heading**: a rule across the column, then the heading centred: ***PSALMVS I.*** for the first, then
  ***PSAL. II.***, ***PSAL. III.***, ***PSAL. IIII.*** (sic, IIII), ***PSAL. V.*** … (a modern hand has pencilled the
  arabic number beside most headings: *4*, *5*, *6*, *7*, *8*, *9*; ignore it).
- **The italic summary**: 1–5 lines of small italic, set with a hanging indent (first line full, the rest indented),
  e.g. *Absalon in patrem. Senex ad Iouam contra coniuratos. Principes Israelis increpati. Preces ad Iouam contra
  hostiles insidias.* Not text; removed.
- **The title** (roman, text size): set flush left with its second line indented (*Præcinenda fidibus ad octauam /
  cantio Dauidis.*). **When the psalm counts the title as a verse (the Hebrew numbering), the margin prints *1* beside
  the title's first line** (Pss 3, 4, 5, 6, 7, 8, 9 here); the title is then written `#1`, the drop capital line `#2`.
  Psalm 1's title (*G. Dauidis vatis et regis carmen. H.*) has no number: `#0`. Psalm 2 has no title.
- **Verse 1 (or 2)**: a drop capital two or three lines high (*BEATVS* in capitals for Ps 1; elsewhere *QVid*,
  *INuocantem*, *VErbis*, *IOua*, *O Ioua*, *CElebrabo*); Ps 3's first verse (*O Ioua*) has an ordinary capital O
  with no drop (as I read it).
- **Prose, not verse lines**: every psalm is set as running prose in two justified columns, margin numerals beside
  the lines (outside each column: the gutter side is cut on 647 col. 0 and 649 col. 0). No verse lines, no
  paragraph indents within a psalm; capitals only at sentence starts. Phase 2 must take the poetry layout from the
  BSB. Numerals often stand between two lines (set low), so the start is placed by sense.
- **Catchword vs heading**: the *PSAL.* at the foot of 648 col. 1 is a **catchword** (set flush right under the last
  line *deat protinus.*; 649 opens with *PSAL. VII.*); added as `% PSAL.`. Likewise 647 col. 1 ends with the
  catchword *crepati,* (the summary of Ps 4 runs on to 648, which opens *crepati.*): row 70, written `% crepati,`.
- **Sela** printed in the text (3:3, 3:8, 4:3, 4:5, 7:4, as 1738 numbers them), roman, kept.

### Leaves and what is on them

- **647** (p. 575, recto): title as above. Col. 0: *PSALMVS I.* (`\c 1`, row 2) and its italic summary (*Proborum
  atque piorum felicitas, impiorum ærumnæ, beatorum gratia.*; not in the vote), title row 3, Ps 1 rows 4–19; rule,
  *PSAL. II.* (`\c 2`, row 20), summary (*Tyrannorum in Deum coniuratio. Ad reges Dauid vti Deo sint audientes. De
  Christo vaticinium.*; not in the vote), rows 21–35 (2:1–2:8). Col. 1: rows 36–45 (2:8 *fines* – 2:12); rule, *PSAL.
  III.* (`\c 3`, row 46), summary rows 47–48 (removed); title rows 49–50; rows 51–68 (3:2–3:9); rule, *PSAL. IIII.*
  (`\c 4`, row 69) and the first three summary lines (not in the vote); catchword *crepati,* (row 70). No footnotes,
  no signature seen.
- **648** (p. 576, verso): col. 0 rows 71–72 (the rest of Ps 4's summary: removed), title row 73, rows 74–95 (4:2–9);
  rule, *PSAL. V.* (`\c 5`, row 96), summary of four lines (rows 97–98 = its first two lines, removed; the other two
  not in the vote), title rows 99–100, rows 101–113 (5:2 – 5:7 *ego, pro tua singulari clementia,*). Col. 1 rows
  114–129 (5:7 *te, ædem* – 5:12); rule, *PSAL. VI.* (`\c 6`, row 130), summary (four lines, not in the vote), title
  rows 131–132, rows 133–155 (6:2–6:10); catchword *PSAL.* (added). Footnotes *d*–*h* across the page foot (not in the
  vote): *d*, *e*, *f*, *g* (calls in col. 0) added `+ 648 0 900–903`; *h* (call in col. 1) `+ 648 1 900`.
- **649** (p. 577, recto, running head *Ps. 7.8.9. LIBER I. 577*, not in the vote): col. 0 *PSAL. VII.* (row 156, the
  vote's `\c 44`: **renumbered `\c 7`**), summary (*Sperans Dauid in hostes ad Iouam. …*; not in the vote), title
  rows 157–159, rows 160–200 (7:2–16); notes *a*, *b* (calls in col. 0) = row 201 and an added row. Col. 1 *PSAL.
  VIII.* (`\c 8`, row 202), summary (not in the vote), title 203–204, rows 205–227 (with one added line); rule, *PSAL.
  IX.* (`\c 9`, row 228), summary (five lines, not in the vote), title 229–230, rows 231–241 (9:2 – 9:6 *æternita-*);
  note *c*; foot signature *O o* and catchword *tem* (row 242).

**`\c` rows**: all nine checked against the page's headings: 1, 2, 3, 4, 5, 6 right where the vote put them; the
vote's `\c 44` (row 156) is *PSAL. VII.*: written `\c 7`; 8 and 9 right. None added or moved.

### Titles and verse numbers (1738's margin; 1738 against the KJV)

| Ps | Title | Verse 1 (as numbered) | 1738's numbers | Against the KJV |
|---|---|---|---|---|
| 1 | *G. Dauidis vatis et regis carmen. H.* (row 3), `#0`, no margin number | 1 *BEATVS* (row 4) | 1–6 | = KJV 1–6 |
| 2 | none | 1 *QVid* (row 21) | 1–12 | = KJV; col. 0's numerals (1–8) wholly in the cut gutter, placed by sense and the sequence; 9 (*quos*) seen |
| 3 | *Cantio Dauidis, Absalomum filium suum fugientis.* (rows 49–50), margin **1** | 2 *O Ioua* (row 51) | 1–8 | 2–5 = KJV 1–4; **6 = KJV 5–6** (*quo quidem tutante me … non reformidem*); 7 = 7, 8 = 8 |
| 4 | *Præcinenda fidibus cantio Dauidis.* (row 73), margin **1** | 2 *INuocantem* (74) | 1–9 | Hebrew: 1738 n = KJV n−1 |
| 5 | *Præcinenda ad lyram cantio Dauidis.* (99–100), margin **1** | 2 *VErbis* (101) | 1–12 | **2 = KJV 1–2** (*VErbis … Te enim oro.*); 3–12 = KJV 3–12 |
| 6 | *Præcinenda fidibus ad octauam cantio Dauidis.* (131–132), margin **1** | 2 *IOua* (133) | 1–10 | Hebrew: n = KJV n−1 |
| 7 | *Defensio Dauidis, quam Iouæ cecinit ob Aethiopem Ieminiensem.* (157–159), margin **1** | 2 *IOua mi Deus, cui confido* (160) | 1–16 | **2 = KJV 1–2**; 3 = KJV 3 (*si id feci*); **4 = KJV 4–5** (*si malum malo … humi. Sela.*); 5–16 = KJV 6–17 |
| 8 | *Præcinenda ad Githith cantio Dauidis.* (203–204), margin **1** | 2 *O Ioua Domine* (205) | 1–10 | Hebrew: n = KJV n−1 |
| 9 | *Præcinenda ad Muthlabben cantio Dauidis.* (229–230), margin **1** | 2 *CElebrabo* (231) | 1–6 (to my range's end) | Hebrew: n = KJV n−1 |

Placed by sense within a line (numeral beside a line, the verse starting after a stop): 2:2 *Con-*, 2:8 *postula*,
2:9 *quos*, 2:10 *Quamobrem*, 2:12 *Osculamini*; 3:3 *quam multi negant*, 3:4 *Atqui*, 3:5 *Qui*, 3:6 *quo quidem*,
3:7 *Age*, 3:8 *Tuum*; 4:3 *O homi-*, 4:5 *Horrete*, 4:6 *Facite* (after *Sela.*, which ends 4:5), 4:7 *Verum*, 4:8 *qui
meum*; 5:7 *At* (line end), 5:9 *Nam in eo-*, 5:10 *Per-*, 5:12 *Nam tu*; 6:3 *Miserere*, 6:4 *re-* (line end), 6:5–6:10;
7:4 *si malum* (the *4* stands beside *manus habeo: si malum malo*; *manus habeo* ends 3), 7:5 *In-* (line end), 7:6
*po-* (line end), 7:7 *O*, 7:8 *Quæso*, 7:9 *Meum*, 7:10 *Qui quidem*, 7:11 *At iste*, 7:14 *Fossam*, 7:15
*Retorquebitur*, 7:16 *At ego*; 8:3 *per os*, 8:4 *Equidem*, 8:5 *quid est homo*, 8:6 *Atqui*, 8:7 *vt ope-*, 8:8 *non
solum*, 8:9 *volucres*, 8:10 *O Ioua*; 9:5 *Nam tu*, 9:6 *Tu gentes*. 649 col. 0's numerals are half cut by the
gutter (*3*, *4*, *5*, *ɔ* for 6, *7*, *3* for 8, *ɔ* for 9, *ɔ* for 10, *ı* for 11 and 12, *3* for 13, *4*, *5*, *6*
for 16): read from the visible halves and the sequence. In ch. 9 the numerals *3* and *4* stand between lines;
placed at *lætabor* and *quum retro* by the sense (KJV 2, 3).

### Misprints and odd forms kept as printed

- Row 3 *carmen.H.* (no space after the stop).
- Row 50 *Absalomum* (1750 OCR *Absalonium*).
- Row 61 *pergefio* (3:6): printed so (*ex-/pergefio*), a misprint for *expergiscor*; 1750 OCR *expergefio* too.
- Note *a* (649): ***Saulnm*** for *Saulum* (zoomed 6×: the *n* is clear): a misprint, kept.
- Note *d* (648): *scilicet* — the second *c* is battered and looks like *e* (*scilieet*); read as *scilicet*. Please look.
- Row 241 *æternita* with no hyphen printed at the line's end (catchword *tem*).
- Commas with no following space, kept: 11 *satæ,fructum*, 12 *tempore,foliis*, 56 *Ioua,meus*, *clipeus,et*, 66
  *est,Ioua,con-*, 81 *cognoscite,vt*, 85 *tantes,in*, 126 *confidunt:ouent,te*, 136 *tis,Ioua:*, 199 *celebrabo,Iouæ*;
  21 *gentes?po-*.
- Row 104 *Deus Te enim oro.* — no stop after *Deus* (zoomed 4×; a wide space only).
- Row 218 *auctoritate* (ct ligature; the vote *autoritate*).
- Row 164 *sontes* (long s: no bar; the vote and 1750 OCR *fontes*); the sense (*si sontes manus habeo*) agrees.
- Hyphens printed as a dot at line ends (*colloca.*, *lacten.*, *men.*, *defere.*, *acu.*, *cor.*): written as hyphens.

### Paragraph indents and drop capitals

No indented text line on the three leaves (each column's left edge checked); the titles' second lines are indented
(hanging), as are the summaries'. Drop capitals: 4 *BEATVS* (1:1, B over three lines), 21 *QVid* (2:1), 74
*INuocantem* (4:2), 101 *VErbis* (5:2), 133 *IOua* (6:2), 160 *IOua* (7:2), 205 *O* (8:2, O over three lines, *Ioua*
following), 231 *CElebrabo* (9:2).

### Footnotes

648 (across the page foot; no notes on 647):
- **d)** `scilicet conuertetis.` — call after **am** (*glori-/am*), before *in infamiam* (row 79, 4:3).
- **e)** `effice, vt intelligantur tua in eos beneficia, qui eis fruges præbeas, de quo equidem gaudeo.` — after
  *multi)*, before **collustra** (row 89, 4:7).
- **f)** `Confer cum Psalmo 14. et 53.` (printed *&*) — after Ps 5's title **dis.** (row 100). (Odd: Pss 14 and 53 are
  parallel to each other, not to Ps 5; as printed.)
- **g)** `mature.` (*ma-/ture.*) — after *Ioua,*, before **mane** (row 105, 5:3).
- **h)** `scil chordam.` (no stop after *scil*) — after **octauam** (row 131, 6:1 title).

649 (page foot):
- **a)** `Saulnm hominem nigrum, id est malum.` — before **Aethiopem** (row 158, 7:1 title). Written into row 201.
- **b)** `mentes et animi affectiones.` — before **corda** (row 182, 7:9). Added `+ 649 0 900`.
- **c)** `Adludit ad illud Gen. 1. Faciamus hominem, qui dominetur.` — before **vt** (row 218, 8:6 *ornasti, c vt
  ope-*). Written into row 243 (the vote's row 201 held *c*'s line and row 243 held *a* and *b*: swapped so each note
  sits after its call's column).

### G./L./H. marks and asterisks

- *G.* … *H.* around Ps 1's title (row 3: *G. Dauidis vatis et regis carmen.H.*): kept.
- Asterisk taken out: row 193 after **grauidus** (7:14 *facinore grauidus * nefas pariet*), no note.
- The vote's *deciduis\** (row 12) and *octauam\** (row 131): on the page *deciduis,* and the call *h*.

### Rows lost, added, removed

- **Removed (7)**: 47–48 (Ps 3's summary), 71–72 (Ps 4's summary on 648), 97–98 (Ps 5's summary), 232 (649/1/106,
  *mente*: the vote's split of *men-/te*; the line *te, narrans tua tot miracula:* is row 233).
- **Renumbered**: row 156 `\c 44` → `\c 7`.
- **Rewritten as `%` rows**: 70 (`% crepati,`), 201 (note *a*), 242 (`% O o tem`), 243 (note *c*).
- **Added (8)**: `+ 648 0 900–903` (notes *d*, *e*, *f*, *g*), `+ 648 1 900` (*h*), `+ 648 1 901` (`% PSAL.`), `+ 649
  0 900` (note *b*), `+ 649 1 900` **modum Deum fecisti, tantaque glo-** (8:6: the vote ran this col. 1 line into row
  171, col. 0's *surge, Ioua, in iram: incitare*; split, the col. 1 line added after row 217).
- Line labels out of order in the vote, kept: 133–134 (648/1/72–73, the drop-cap lines of Ps 6, placed in page order).

### Doubts (`Ps1-150.doubts.tsv`, my 35 rows), each read on the page

All settled as the other witnesses have them except where noted: 647/0/11–12 *nec*; 0/18 *omniaque*; 0/33 *eorum*;
0/34 *nexus*; 0/39 *in*; 0/41 *meus*; 0/42 *ego*; 1/44 *quos*; 1/50 *Osculamini*, *si*; 1/64 *Sela*; 648/0/10
*preces*; 0/20 *quis*; 0/21 *nobis*; 0/22 *vultus*; 0/25 *vini*; 0/40 *audis*; 0/43 *mali*; 0/44 *oculis*; 0/45
*maleficos*; 0/46 *perdis*; 1/50 *sacram*; 1/64 *eos*; 1/80 *cantio Dauidis*; 1/88 *quis*; 649/0/18 *manus*; 0/49
*caussam* (printed *causſam*, not 1750's *caufam*); 0/58 *frugi*; 0/83 *eius*; 1/103 *gentes*.

### Wording doubts (1738 against 1750, more than spelling)

- 3:6 *expergefio* (both): kept; Ps 3 title 1738 *Absalomum*, 1750 OCR *Absalonium* (OCR noise likely).
- 4:4 1738 *At cognoscite,vt*; 1750 OCR *Atcognofvite, vt*: same words.
- No other difference in wording found against 1750 in Pss 1–9:6.

### Omission check (against the BSB/KJV)

Every verse of 1:1–9:5 checked: nothing of the page lost in my reading. The page lacks nothing the Hebrew has;
Castellio merges verses as listed in the table (3:5–6, 5:1–2, 7:1–2, 7:4–5 of the KJV). The superscriptions of Pss
3–9 are present as titles; Ps 1 and 2 have none in the Hebrew (Ps 1's *G. … H.* title is Castellio's own).

### Uncertain readings (please look)

1. Row 207 *terrarum? qui quum* and row 214 *quum lunam et stellas*: a faint raised mark (like a broken colon or an
   inked space) before *qui* and before *et* (649 col. 1, lines 32 and 39); taken as stray marks, not written.
2. Note *d* *scilicet* (battered *c* looking like *e*).
3. Row 2:1–8 verse starts (647 col. 0's gutter numerals wholly lost): placed by sense, = KJV.
4. Row 164 *sontes* (long s vs f, no crossbar seen at 5×).

### Summary

243 rows written (235 of the vote's 242 rows in my range, 7 removed, 8 added); 202 of the kept rows changed from the
vote (verse numbers placed again, the OCR's letters, notes and catchwords rewritten, one `\c` renumbered).

## Reader 02: rows 244–509 (Psalm 9:7 *tem. O hostis* – 17:16 *… fuerit imago.*, and Psalm 18's heading), leaves 650–652

Every row was read on the whole page images (`1738-page-0650/0651/0652.jpg`), each column cut into bands of about ten
lines at 1.4× with ffmpeg, at 3–6× for doubtful letters, stops, footnote calls and the margin numerals (the gutter
and outer margins cut separately), and the foot of each page. The reading sheets were not needed: the vote's
leaf/column/line labels match the pages. 1750 (`sources/archive/1750/text.txt` lines 82170–82700) used only as a check
on wording.

### How 1738 sets these psalms

As reader 01 found: rule, centred heading *PSAL. X.* … (a modern pencilled arabic number beside each), italic summary
with a hanging indent, then the title in roman, **its first line indented** (*Præcinendum Dauidis.*, *Dauidis
segmentum.*, *Dauidis cantio.*; centred-looking under the summary), then a drop capital two or three lines high. The
psalms run as prose in two justified columns; no indents within a psalm; capitals only at sentence starts; numerals
in the outer margin (col. 0 of the recto 651 has them in the gutter, wholly lost). **The title is not always
numbered**: Pss 11, 12 (gutter; assumed), 13, 14, 16 have *1* beside the title; **Pss 15 and 17 have no numeral beside
the title** and *1* beside the drop-capital line (written `#0` for the title, `#1` at the drop capital, as the brief
says for an unnumbered title). Ps 10 has no title. In Ps 14 the *1* stands beside the title and the drop-capital line
(*COgitant*) has no number: the title and *Cogitant …* are one verse 1 (the Hebrew's 14:1), *2* at *Ioua de cælo*.
Full stops in this fount are small and tailed (look like commas at low zoom: *labiis.*, *æquitatem.*, *patiatur.*).
Hyphens at line end sometimes printed as a dot (*circumual.*): written as hyphens.

### Leaves and what is on them

- **650** (p. 578, verso; running head *578 PSALMORVM Pſ. 9. 10. 11.*, the vote's row 291 `Pf. 9-io. ii.`: removed).
  Col. 0: rows 244–279 (9:7–21); rule, *PSAL. X.* (`\c 10`, row 280), summary (four lines: *Ploratus adflicti pii. …
  Contra sceleſtos Dauid.*; not in the vote); rows 281–290 (10:1–4). Col. 1: rows 292–330 (10:4 *verum* – 10:18);
  rule, *PSAL. XI.* (`\c 11`, row 331), summary (three lines, not in the vote), title row 332, rows 333–337 (11:2–3);
  note *d* and catchword *vt* (added).
- **651** (p. 579, recto; running head *Pſ. 11. 12. 13. 14. LIBER I. 579*, not in the vote). Col. 0: rows 338–351
  (11:3 *vt clam* – 11:8); rule, *PSAL. XII.* (`\c 12`, row 352), summary (four lines, not in the vote), title rows
  353–354, rows 355–376 (12:2–9); notes *e*, *f* (rows 378–379); rule, *PSAL. XIII.* (`\c 13`, row 377) and its
  two-line summary (*Ad Iouam fere oblitum querela. Oratio vehementior.*; not in the vote) at the column's foot. Col. 1:
  Ps 13's title (row 380) at the head, rows 381–394 (13:2–6); rule, *PSAL. XIIII.* (row 395, the vote's second `\c 12`:
  **renumbered `\c 14`**), summary (two lines, not in the vote), title row 396, rows 397–415 (14:1–7); rule, *PSAL. XV.*
  (`\c 15`, row 416), summary (one line, not in the vote), title row 417, rows 418–421 (15:1–2); note *g* (added);
  signature and catchword *O o 2 … mo* (row 422).
- **652** (p. 580, verso; running head *580 PSALMORVM Pſ. 15. 16. 17.*, not in the vote). Col. 0: rows 423–432 (15:3
  *mo loquitur* – 15:6); rule, *PSAL. XVI.* (`\c 16`, row 433), summary (four lines, not in the vote), title row 434,
  rows 435–462 (16:2–11); note *h* (added); rule, *PSAL. XVII.* (`\c 17`, row 463) and the first line of its summary
  (*Ad Iouam Dauid in discrimine. Innocen-*; not in the vote). Col. 1: rows 464–466 = the rest of Ps 17's summary
  (*tia profugi. Impiorum insolentia, et potentia. Implorans opem rex. Pœnas dignas luens Dauid. Iouana facies.*):
  **removed**; title row 467, rows 468–508 (17:1–16); rule, *PSAL. XVIII.* (row 509, the vote's `\c 33`:
  **renumbered `\c 18`**) and its three-line summary (*Euasio Dauidis. Actio gratiarum ad Iouam. Iouana contra impios
  ira. Puritas Dauidis.*; not in the vote) at the column's foot: Ps 18's title begins on 653 (reader 03). Note *i*
  (added). No catchword or signature at the foot of 652.

**`\c` rows**: all nine checked against the page's headings: 10, 11, 12, 13, 15, 16, 17 right; the second `\c 12`
(row 395) is *PSAL. XIIII.*: written `\c 14`; `\c 33` (row 509) is *PSAL. XVIII.*: written `\c 18`. None added or
moved: Pss 19 and 20 (the missing headings) are not on my leaves.

### Titles and verse numbers (1738's margin; 1738 against the KJV)

| Ps | Title | Verse 1 (as numbered) | 1738's numbers | Against the KJV |
|---|---|---|---|---|
| 9 (cont.) | — | — | 7–21 | Hebrew: n = KJV n−1 (7 *O hostis* = KJV 6 … 21 *Statue* = KJV 20) |
| 10 | none | 1 *CVr* (row 281) | 1–18 | = KJV 1–18 |
| 11 | *Præcinendum Dauidis.* (332), margin **1** | 2 *QVum* (333) | 1–8 | Hebrew: n = KJV n−1 |
| 12 | *Præcinenda ad octauam cantio Dauidis.* (353–354); margin in the gutter, wholly lost: **1** assumed | 2 *SVccurre* (355) | 1–9 (all placed by sense) | Hebrew: n = KJV n−1 |
| 13 | *Præcinenda cantio Dauidis.* (380), margin **1** | 2 *QVousque* (381) | 1–6 | 2–5 = KJV 1–4; **6 = KJV 5–6** (*Ego vero … promeritum canens*) |
| 14 | *Præcinendum Dauidis.* (396), margin **1**; *COgitant* (397) unnumbered, same verse | 1 | 1–7 | = KJV 1–7 |
| 15 | *Dauidis cantio.* (417), **no numeral**: `#0` | 1 *IOua* (418) | 1–6 | 1–4 = KJV 1–4; **5 = KJV 5a** (*Non pecuniam … accipit*), **6 = KJV 5b** (*Hæc qui facit …*) |
| 16 | *Dauidis segmentum.* (434), margin **1** | 2 *CVstodi* (435) | 1–11 | 2–9 = KJV 1–8; **10 = KJV 9–10** (*Itaque … patiatur*); 11 = KJV 11 |
| 17 | *Dauidis precatio.* (467), **no numeral**: `#0` | 1 *AVdi* (468) | 1–16 | 1–12 = KJV 1–12; **13 = KJV 13a** (*exsurge … perdoma illos*), **14 = KJV 13b** (*defende hanc animam ab impiis, gladio tuo*); 15 = KJV 14; 16 = KJV 15 |

Placed by sense within a line (numeral beside the line, start after a stop and wider space): 9:7 *O hostis*, 9:8 *Sed
Ioua* (no numeral printed or visible: placed by sequence and sense), 9:9 *et mundum*, 9:12 *Cantate*, 9:13 *qui*, 9:14
*Miserere*, 9:15 *vt*, 9:16 *Demerguntur*, 9:17 *pa-*, 9:18 *Retro*, 9:19 *Neque*, 9:20 *Insurge*, 9:21 *Statue*; 10:4
*Impius*, 10:5 *Eius*, 10:6 *Et quoniam*, 10:7 *Periurio*, 10:9 *Insidiatur*, 10:10 *Contrahit*, 10:12 *Surge*, 10:13 *Cur*,
10:14 *Vides*, 10:15 *Frange*, 10:16 *Ioua*, 10:17 *Inopum*, 10:18 *pupillis*; 11:4 *Quod*, 11:5 *Ioua in suo*, 11:7 *in
impios*, 11:8 *Iustus* (no numeral visible, sequence); 12:3 *Nequiter*, 12:4 *Exscindat*, **12:5 *ita dicentium***
(gutter; KJV 4 *Who have said*; could be *nos linguis*), 12:6 *Propter*, 12:7 *Promissa*, 12:8 *Tu Ioua*, 12:9 *Vbique*;
13:3 *Quem* (numeral set low beside *subtrahes?*), 13:5 *ne meus*, 13:6 *Ego vero*; 14:2 *Ioua*, 14:3 *Vniuersi*, 14:4
*An*, 14:7 *Quis*; 15:2 *Qui sincere*, 15:3 *Qui lingua*, 15:4 *Qui improbos*, 15:5 *Non*; 16:3 *Quique*, 16:5 *At*, 16:6
*Tu Ioua*, 16:7 *Accidit*, 16:8 *Grates*, 16:10 *Itaque*, 16:11 *Sed*; 17:2 *A te*, 17:3 *Probes*, 17:4 *Quod*, 17:5
*Sustine*, 17:6 *Ego*, 17:7 *Vtere*, 17:8 *Custodi*, **17:9 *ob impios*** (numeral beside *… ob impios, qui*; the vote
had it at *qui*; KJV 9 *From the wicked*), 17:10 *et, ore*, 17:11 *iamque*, 17:13 *exsur-*, 17:14 *defende*, 17:15 *a
mortalibus*, 17:16 *At ego*. On 652 col. 1 the numerals 10–16 show only their first digit *1* (the second in the
fold): seven *1*s counted at 2× beside the lines ending *su-*, *gres-*, *in*, *exsur-*, *ab*, *mortalibus,*, *vul-*.
Ps 11 on 651 col. 0: *4*, *5* (half), *6* (half), *7* (half) seen at the gutter's edge; Ps 12's all lost.

### Letters lost in the gutter (651 col. 0, supplied, and the vote agrees)

Rows 368 *lutem* (*sa-/lutem*: the *l* half cut), 369 *res*, 370 *promissa*, 371 *exploratum* (*e* half), 372 *pties*,
373 *conserua*, 374 *tione*, 375 *uersantur* (*u* or *v* lost: written *u*, as medial after *ob-*; 1750 OCR *verſantur*),
376 *apud*; note *e*'s letter (row 378: only *)* visible; the call *e* in row 339 is clear).

### Misprints and odd forms kept as printed

- Row 253 *Et ibi Ioua confident* (9:11): printed ***ibi*** (zoomed 2×: no *t*); 1750 *Et tibi Ioua*. A misprint, kept.
- Row 265 *enarrem Demerguntur*: no stop after *enarrem* (wide space; 3×).
- Row 266 *capitur **carum** pes*: the first letter is an open *c* (no bar, 4×); 1750 *earum*. Kept; please look (battered
  *e*?).
- Row 246 *euertisti*: the *t* faint, its strokes visible at 6×.
- Row 289 ***gratulatu .*** (10:3): the *r* did not print, a blank the width of a letter before the stop (2.5×); kept
  with the blank, as Ruth 3:2 *ll is* and 2 Sam 22:50 *Iou mque*; 1750 *gratulatur*.
- Rows 289–290 *Impius, (qua est arro-/gantia, non solum*: no closing parenthesis printed after *gantia,* (4×: a very
  faint thin stroke after the comma, perhaps an uninked *)*); 1750 *Impius (qua est arrogantia) non*. Kept as seen.
- Row 288 *contemtor* (no *p*), row 368 *contemto-*: as printed.
- Row 322 ***impictas*** (10:15): the second letter after *imp* reads *c* at 4× (cf. *eorum* beside it with a barred
  *e*); 1750 *impietas*; kept, please look (battered *e*?).
- Row 349 *exantlanda*: *t* and *l* partly faint.
- Row 404 *(proh **scelu!**)* (14:3): no *s*; 1750 *scelus*. Kept. The opening parenthesis printed with a space after it
  (*( proh*): written *(proh*.
- Row 429 *fenerat* (vote *foenerat*); row 431 *Hæc* (vote *Hic*); row 447 *amœna*; row 448 *hereditas*.
- Tight commas, kept: 260 *mei,Ioua:*, 333 *confidam,cur*, 381 *Ioua,imme-* (and *tandemIoua* set tight: space written),
  392 *clementia,in*, 468 *AVdi,Ioua,*, 474 *cor,et*.
- Row 382 *mor eris* (*immemor eris*, as printed across the line).
- Row 439 *in ter-/ra* (two words, as printed).
- Row 333 *QVum*: a stray mark over the *u* (from the line above?), not written.
- Note *f* *Ios.* printed *Iof.* (long s); note *g* *Ps.* printed *Pſ.*; note *h* *4Esdr.* set tight: space written.
- Note *g* ***vide Ps. 4. et 53.*** under Ps 14 (cf. reader 01's note *f* under Ps 5: *Confer cum Psalmo 14. et 53.*):
  the two references look exchanged by the printer; both kept as printed.

### Paragraph indents and drop capitals

No indented text line on the three leaves (each column's left edge checked); the titles' first lines are indented
(Ps 11, 13, 14, 15, 16, 17) or the second (Ps 12, *Dauidis.*), and the summaries hang. Drop capitals: 281 *CVr* (10:1),
333 *QVum* (11:2), 355 *SVccurre* (12:2), 381 *QVousque* (13:2), 397 *COgitant* (14:1), 418 *IOua* (15:1), 435 *CVstodi*
(16:2), 468 *AVdi* (17:1).

### Footnotes

- 650 **d)** `vires, et (vt loquuntur Latini) neruos.` — call after *Frange*, before **brachium** (row 320, 10:15).
  Added `+ 650 1 900`.
- 651 **e)** `si ego qui tibi confido, tamen pereo: cui confident viri boni, hoc fiduciæ fundamento quasi
  labefactato.` — call after *Quod*, before **si** (row 339, 11:4). Row 378 (its letter lost in the gutter).
- 651 **f)** `Adludit ad Ios. 10.` — call after *prosequens,*, before **in impios** (row 346, 11:7). Row 379 (the vote's
  row held *f* and *g*: split, *g* added).
- 651 **g)** `a Ioua ali, vide Ps. 4. et 53.` — call after *sese*, before **panem** (row 407, 14:4). Added `+ 651 1 900`,
  after col. 1's last text row and before the catchword.
- 652 **h)** `vt meæ nocturnæ coerceantur libidines: nam renes pro cupiditate dicuntur et 4 Esdr. 5.` — call after
  *consulit,*, before **vt** (row 449, 16:8). Added `+ 652 0 900`.
- 652 **i)** `per Christi resurrectionem, qui Dei imago est, plenam consecuturus iustitiam et felicitatem.` — call
  after *videbo,*, before **tum** (row 507, 17:16). Added `+ 652 1 900`.

The notes of 651 col. 0 (*e*, *f*) and 652 col. 0 (*h*) are placed after the column's last text row and before the
`\c` row of the heading at that column's foot (13, 17), so they stay with the psalm that calls them.

### G./L./H. marks and asterisks

No *G.*/*L.*/*H.* marks on these leaves. Asterisks taken out (no note): row 348 before **hæc** (11:7 *depluet, * hæc
sors est*); row 427 before **quodque** (15:4 *honorat: * quodque iurauit*).

### Rows lost, added, removed

- **Removed (6)**: 282 (`CV`, the drop capital's OCR fragment), 285 (`It`, a fragment), 291 (running head *Pf. 9-io.
  ii.*), 464–466 (Ps 17's summary continued at the head of 652 col. 1).
- **Renumbered (2)**: row 395 `\c 12` → `\c 14`; row 509 `\c 33` → `\c 18`.
- **Rewritten as `%` rows**: 378 (note *e*), 379 (note *f*), 422 (`% O o 2 mo`, signature and catchword).
- **Added (5)**: `+ 650 1 900` (note *d*), `+ 650 1 901` (`% vt`, catchword), `+ 651 1 900` (note *g*), `+ 652 0 900`
  (note *h*), `+ 652 1 900` (note *i*).
- Reordered: rows 378–379 (notes) placed before 377 (`\c 13`).

### Doubts (`Ps1-150.doubts.tsv`, my 27 rows), each read on the page

As the other witnesses have them: 650/0/8 *iudicium*; 0/23 *tuas*; 0/28 *suarum*; 0/33 *pauperes*; 0/45 *abes*; 0/54
*CVr*; 0/46 *tes* (*la-/tes*); 0/49 *sua*; 1/59 *atrocia*; 1/61 *tuis*; 1/63 *est*, *se*; 1/83 *redigas*; 651/0/39
*linguis*; 0/44 *salutem*; 1/67 *sic*; 652/0/21 *sic*; 0/22 *tu*, *sis*; 0/26 *eorum*; 0/28 *libo*; 0/29 *labiis*; 0/34
*sic*; 1/69 *præbe*; 1/71 *clementia*. **Against them, as printed**: 650/0/13 ***ibi*** (others *tibi*); 650/1/87
***impictas*** (others *impietas*).

### Wording doubts (1738 against 1750, more than spelling)

- 9:11 1738 *Et ibi Ioua*, 1750 *Et tibi Ioua*; 9:16 1738 *carum*, 1750 *earum*; 10:15 1738 *impictas*, 1750 *impietas*;
  14:3 1738 *scelu!*, 1750 *scelus*: 1738's misprints (or battered letters), kept.
- 10:3 1738 *gratulatu .* (uninked *r*), 1750 *gratulatur*.
- 10:4 1738 *Impius, (qua est arrogantia, non solum*, 1750 *Impius (qua est arrogantia) non solum*.
- 11:5 1738 *Ioua in suo sacro palatio, Ioua in cælis habens solium*; 1750 OCR *Ioua in suo sacro palatio, in caelis
  habens solium* (no second *Ioua*): 1738 read clearly at 1.4×; kept.
- 15:6 1738 *Hæc qui facit* (vote *Hic*): 1750 *Haec*.
- No other difference in wording found.

### Omission check (against the BSB/KJV)

Every verse of 9:6–17:15 (KJV) checked: nothing of the page lost in my reading. The page lacks nothing the Hebrew has;
Castellio merges or divides verses as in the table (13:5–6, 16:9–10 joined; 15:5 and 17:13 divided). The
superscriptions of Pss 11–17 are present as titles; Ps 10 has none (none in the Hebrew).

### Uncertain readings (please look)

1. Row 266 *carum* and row 322 *impictas*: open *c* where the sense wants *e* (battered *e*?).
2. Row 290 *gantia,*: a faint stroke after the comma, perhaps an uninked closing parenthesis.
3. Ps 12's numerals (651 col. 0, wholly in the gutter): all placed by sense and the sequence; 12:5 at *ita dicentium*
   could be *nos linguis*; the title's *1* assumed from Pss 11 and 13.
4. 9:8 *Sed Ioua*: no numeral seen beside *perierit. Sed Ioua* (outer margin, not cut); placed by sequence.
5. Ps 17:10–16: only the first digit of each numeral visible; the count (seven) gives 16 verses, 13–14 dividing KJV 13.
6. Pss 15 and 17: titles with no margin numeral (`#0`), unlike 11–14 and 16.

### Summary

265 rows written (260 of the vote's 266 rows in my range, 6 removed, 5 added); 204 of the kept rows changed from the
vote (verse numbers placed again, the OCR's letters, notes and catchwords rewritten, two `\c` renumbered).

## Reader 03: rows 510–797 (Psalm 18's title – 22:24 *… inopiam non*), leaves 653–655

Every row was read on the whole page images (`1738-page-0653/0654/0655.jpg`), each column cut into bands of about ten
lines at 1.2–1.3× with ffmpeg, and at 2–4× for doubtful letters, stops, the footnotes, the signatures and the gutter
margins. The reading sheets were not needed: the vote's leaf/column/line labels match the pages. 1750
(`sources/archive/1750/text.txt` lines 82770–83230) used only as a check on wording and numbering.

### How 1738 sets these psalms

As readers 01–02 found: rule, centred heading *PSAL. XIX.* (a modern pencilled arabic number beside each), italic
summary with a hanging indent (2–5 lines), the title in roman with its first line indented, then a drop capital two
or three lines high (*A*, *C*, *E*, *I*, *M*). Prose in two justified columns; no indents within a psalm; capitals
only at sentence starts (and *Iouæ*, names). Margin numerals outside each column: on the rectos (653, 655) col. 0's
numerals stand in the gutter and are lost but for fragments; on 654 (verso) both columns' numerals are clear. On 654
col. 1 (Ps 20) the numerals sit half a line to a line **below** the line where the verse begins (1 between the title
and *EXaudiat*, 2 beside *uersis*, 3 beside *lium tibi*, … 10 beside *gem defendente*): each verse placed on the line
above at the sense break. Full stops in this fount are often small and tailed, hard to tell from commas (see
uncertain readings).

### Leaves and what is on them

- **653** (p. 581, recto; running head *Pſ. 18. LIBER I. 581*, not in the vote). Col. 0: the end of Ps 18's summary
  (two lines, *uidis. Benignitas in probos Iouæ. Irre-/prehensibilis Ioua. Celebrandus Deus.*: rows 510, 512
  **removed**, with row 511 `/rw-`, an OCR fragment); title rows 513–517; rows 518–560 (18:2–17); note *k* at the
  column's foot (its call is in col. 1). Col. 1: rows 561–610 (18:17 *curauit* – 18:40); signature and catchword
  *O o 3 … Tu* (row 611); note *k* added after 610.
- **654** (p. 582, verso; running head *582 PSALMORVM Pſ. 18. 19. 20.*, not in the vote). Col. 0: rows 612–638
  (18:41–52); rule, *PSAL. XIX.* (row 639, OCR `PS A I.. XIX. (J`: **removed, `\c 19` added** as a `+` row in its
  place), summary three lines (rows 640–642, *Iouanam gloriam celebrantia sidera. Legis absolutio. Veniam scelerum
  postulans rex.*: **removed**), title row 643, rows 644–659 (19:2–7 *… extremum, nec*); note *l* at the foot (row 660;
  its call is in col. 1). Col. 1: rows 661–682 (19:7 *quidquam* – 19:16); rule, *PSAL. XX.* (row 683, OCR `P8AL,
  XX.£<>`: **removed, `\c 20` added** in its place), summary two lines (rows 684–685, *Populi ad Iouam preces pro rege.
  Populi spes ingens in hostes.*: **removed**), title row 686, rows 687–707 (20:2–10); note *l* (row 660, moved here);
  catchword *PSAL.* (added). No signature on 654.
- **655** (p. 583, recto; running head *Pſ. 21. 22. LIBER I. 583*, row 708: **removed**). Col. 0: rule, *PSAL. XXI.*
  (`\c 21`, row 709) at the head, summary three lines (*Populi de victoria gratiarum actio ad Iouam. Rex æquus Iouæ
  donum. Impiorum exitus qualis*; not in the vote), title row 710, rows 711–742 (21:1–13); rule, *PSAL. XXII.*
  (`\c 22`, row 743), summary five lines (*Ad Iouam in angustiis Dauid. Christi languentis imago. Vulgi et principum
  contumeliæ. In Deo spes omnis. Hostium copiæ, atque vis. IEsu Christi vota. Quæ regni iouani amplitudo.*; not in the
  vote), title rows 744–745, **three lines the vote lost** (22:2 *MI Deus, mi Deus, cur me de-/reliquisti? cur a meis
  verbis/querulis remota salus est?*, the drop-capital lines: added `+ 655 0 900–902`), row 746 (22:3 *Ego voco …*);
  note *m* at the foot (row 747; its call in col. 1). Col. 1: rows 748–797 (22:3 *tu exaudis* – 22:23 *… inopiam non*);
  note *m* (row 747, moved here); signature and catchword *Q o 4 … de-* (added).

**`\c` rows**: 21 and 22 right. **Psalms 19 and 20 had no `\c` row**: the vote kept their headings as text rows (639,
683); those rows and the summaries under them are removed and `\c 19` (`+ 654 0 31`) and `\c 20` (`+ 654 1 87`) added
where the headings stand (line number = the heading's line in the vote). Ps 18's heading is reader 02's row 509.

### Titles and verse numbers (1738's margin; 1738 against the KJV)

| Ps | Title | Verse 1 / first numbered verse | 1738's numbers | Against the KJV |
|---|---|---|---|---|
| 18 | *Præcinendum cultoris Iouæ Dauidis, qui … tum a Saulo,* (513–517), margin **1** (fragment in the gutter) | 2 *ADamo* (518) | 1–52 | 2–22 = KJV 1–21; **23 = KJV 22–23** (*Quin eius omnia iura … abstinueram*); 24–30 = KJV 24–30; **31 = KJV 30b** (*qui omnibus sibi fidentibus est quasi clipeus*); 32–35 = KJV 31–34; **36 = KJV 35a** (*Tu mihi defensionis tuæ clipeum subministras*), **37 = KJV 35b** (*Tu me tua et dextra …*); 38–52 = KJV 36–50 |
| 19 | *Præcinenda cantio Dauidis.* (643), margin **1** | 2 *CAeli* (644) | 1–16 | 2–10 = KJV 1–9a; **11 = KJV 9b** (*Iouæ sententiæ veræ simul et æquæ sunt*); 12–16 = KJV 10–14 |
| 20 | *Præcinenda cantio Dauidis.* (686), margin **1** (set low, between title and drop capital) | 2 *EXaudiat* (687) | 1–10 | Hebrew: n = KJV n−1 |
| 21 | *Præcinenda cantio Dauidis.* (710), margin **1**; *IOua* (711) **unnumbered**: title and *IOua … in modum* one verse 1 (as Ps 14, reader 02) | 1 | 1–13 | = KJV 1–13 (1738's 1 = title + KJV 1) |
| 22 (to v. 23) | *Præcinenda super auroræ cerua, cantio Dauidis.* (744–745), margin lost in the gutter: **1** assumed (as 18–21) | 2 *MI Deus* (+ row; numeral lost) | 1–23 on my leaves | 2–7 = KJV 1–6; **8 = KJV 7–8** (*Quicumque … tam cupidus est*); 9–23 = KJV 9–23 |

**Margin numerals lost in the gutter (653 col. 0, 655 col. 0), placed by sense, the sequence and the KJV**: 18:2–17
(only fragments: *1* beside the title, beside *ADamo*, *Ioua mea*, *umque propugnaculum*, *fendor*, *orci*, *quei*);
21:1–13 (fragments: the tail of *2* beside *maiorem in modum*, of *3* beside *Nam eum*, of *4* beside *suisti coronam*,
and of 10–13 beside *consumes*, *hominum*, *lus*, *eos tuis*; **nothing beside the *IOua* line**: hence the title and
*IOua* are one verse 1; 1750 numbers this psalm the same way: 2 at *vt cui*, 6 at *etiam*, 13 at *Insurge*); 22:1–3
(wholly lost).

Placed by sense within a line (numeral beside the line, start after a stop and wider space, or by the KJV): 18:4
*Quem*, 18:5 *Quum*, 18:7 *in hac*, 18:8 *Tum commota*, **18:9 *fumum*** (*namque iratus ille,* closes 8: KJV 7 *because
he was wroth*; wide space before *fumum*), 18:10 *proclinato*, 18:11 *in Cherubo*, 18:13 *Quibus*, 18:14 *Tum Ioua*,
18:15 *Telaque*, 18:16 *Ad has*, 18:17 *Tum ille*, 18:18 *me libe-*, 18:19 *Illi*, **18:20 *me in apertum*** (numeral
beside *me in apertum eduxit, et pro suo*, no wider space before *et*; KJV 19 *He brought me forth*; the vote had it
at *et pro*), 18:21 *Re-*, 18:22 *Nam*, 18:23 *Quin*, 18:24 *Ergo*, 18:25 *Tu te*, **18:26 *puris purum*** (numeral beside
*puris purum, peruersis intractabi-*; KJV 26 *With the pure*; the vote had it at *peruersis*), 18:27 *Nam*, 18:28
*Etenim*, 18:29 *Ergo*, 18:30 *cuius Dei*, 18:31 *qui omnibus*, 18:32 *Nam*, 18:34 *qui meos*, 18:35 *qui manus*, 18:37
*Tu me*, 18:40 *et eos*; 18:43 *Inuocan-*, 18:44 *dum*, 18:45 *Tu me*, 18:46 *adeo*, 18:47 *Genus*, 18:49 *Deus, qui*, 18:50
*qui me*, 18:51 *Quare*, 18:52 *Qui tantas*; 19:3 *Cuius*, 19:5 *quorum*, **19:6 *qui quasi sponsus*** (numeral beside
*tabernaculum posuit solis, qui*; wide space before *qui*; KJV 5), 19:7 *Atque*, 19:8 *Iouæ lex*, 19:10 *Iouæ castus*,
19:11 *Iouæ sententiæ*, 19:12 *longe*, 19:13 *Et*, 19:14 *Sed*, 19:15 *tum etiam*; 20:3 *Mittat*, 20:4 *Memor*, 20:5 *Det*,
20:6 *Nos*, 20:8 *Alii*, 20:9 *Illi*, 20:10 *Ioua re-* (all one line above their numerals); 21:2 *vt cui*, 21:4 *et,
vitam*, 21:5 *Magna*, **21:6 *etiam faustitatem*** (no fragment; KJV 6 *For thou hast made him most blessed*; 1750's 6
beside the same line; could be *qui præter decus*), 21:7 *Nam Ioua*, 21:8 *At*, 21:9 *eos-*, 21:10 *eorumque*, 21:11
*Moliun-*, 21:12 *Nam tu*, 21:13 *In-*; 22:4 *Atqui*, 22:6 *Te in-*, 22:7 *At ego*, 22:12 *Tot*, 22:13 *Diffluo*, 22:14
*Arescunt*, 22:15 *Circumsistunt*, 22:16 *Enu-*, 22:17 *me-*, 22:19 *eripe*, 22:20 *Defende*, 22:21 *Prædicabo*, 22:22
*Qui*. **Misprinted numeral**: 653 col. 1 prints **35 twice** (beside *qui manus* and beside *Tu mihi defensionis*);
the second written #36 by sequence (37 follows).

### Letters lost in the gutter (655 col. 0, supplied; 1750 agrees)

Row 739 *eos* (*e* half), 741 *nos* (*n* half: could be *Nos*; after a colon, lower case assumed; 1750 *nos*), 742
*tabimus* (*t* half), 744 *Præcinenda* (*P* lost), 746 ***Ego*** (*E* lost; the vote *govoco*), 738 *eis* (*e* half); note
*m*'s letter (only *)* visible; call clear in row 769).

### Misprints and odd forms kept as printed

- Row 517 title ends ***Saulo,*** (a tailed mark, comma at 2×; 1750 also *Saulo,*), and the drop capital follows.
- Row 621 ***liberas,et*** (tight comma, kept); row 769 ***circumsident,faucibus*** (tight comma, kept); row 765
  *mihiDeus* set tight: space written.
- Row 638 ***æterna,*** at the end of Ps 18 (tailed, comma-like at 2×; *cantans.* in the same column is a round dot;
  1750 *aeterna.*). Kept as seen; please look.
- Row 667 ***oculos,*** (tailed mark at 3×; 1750 *oculos.*). Kept as seen; please look.
- Row 671 *nectare.*: a faint full stop (3×).
- Row 729 ***deprehendes;*** (a semicolon at 4×; 1750 *deprehendes:*). Please look.
- Row 789 *leo* / 790 *nis*: no hyphen printed at the line end (1750 *leo-*); kept.
- Row 793 *collaudans.*: faint stop. Row 796 ***israelitica*** lower case (the vote *ieraelitica*); row 750
  *Israelitarum* with no accent (vote *Israélitarum*; 4×).
- Row 610 *pedes collapsi*: the *s* of *pedes* heavy, words set tight; space written.
- Row 559 *Tum*: the *m* battered (reads *Tuin*).
- Row 718 *et, vitam* (comma after *et*, as printed); 1750 *et vitam*.
- Row 784 *sortem* (long s; the vote *fortem*).
- Stray marks not written: a tilde-like mark before *in hac* (529), a dot in *de suo* (532), a short dash between
  *manes,* and *laus* (750) and before *Prædicabo* (791).
- Signature 655: ***Q o 4*** (the first letter has a tail like a *Q*; 653 has *O o 3*): kept as seen; probably a battered
  *O*.
- Hyphens printed as a dot or comma at line end (*cognitio.*, *tu.*, *in.*): written as hyphens.

### Paragraph indents and drop capitals

No indented text line on the three leaves (each column's left edge checked); the titles' first lines are indented
(18, 19, 20, 21, 22), the second line of 22's title (*cantio Dauidis.*) also indented; the summaries hang. Drop
capitals: 518 *ADamo* (18:2), 644 *CAeli* (19:2), 687 *EXaudiat* (20:2), 711 *IOua* (21:1), + 655 0 900 *MI* (22:2).

### Footnotes

- 653 **k)** `auxilium fers.` — call before **lucem** (row 587, 18:28 *Etenim tu mihi k lucem accendis*). Printed at
  the foot of col. 0; added `+ 653 1 900` after col. 1's last text row, before the catchword.
- 654 **l)** `hoc est, ea placetur.` — call after *tuam*, before **vertat** (row 692, 20:4). Row 660 (vote col. 0)
  moved after row 707, column set to 1. *ea*: the first letter's eye is filled (3×): could be read *ca*; written *ea*.
- 655 **m)** `pingues, quales fert basana regio.` — call before **basanici** (row 769, 22:13). Row 747 moved after row
  797, column set to 1.

### G./L./H. marks and asterisks

No *G.*/*L.*/*H.* marks. Asterisks taken out (no note): row 600 before **ferreos** (18:35 *edocet, * ferreos*); row 744
before **super** (22:1 title, *Præcinenda * super auroræ cerua*).

### Rows lost, added, removed

- **Removed (11)**: 510, 512 (Ps 18's summary), 511 (`/rw-`, fragment), 639 (*PSAL. XIX.* as text), 640–642 (Ps 19's
  summary), 683 (*PSAL. XX.* as text), 684–685 (Ps 20's summary), 708 (running head of 655).
- **Added (8)**: `+ 653 1 900` (note *k*), `+ 654 0 31` (`\c 19`), `+ 654 1 87` (`\c 20`), `+ 654 1 901` (`% PSAL.`,
  catchword), `+ 655 0 900–902` (22:2, three lines lost by the vote), `+ 655 1 901` (`% Q o 4 de-`).
- **Moved**: 660 (note *l*) after 707; 747 (note *m*) after 797.
- Row 611 rewritten `% O o 3 Tu`.

### Doubts (`Ps1-150.doubts.tsv`, my 16 rows), each read on the page

As the other witnesses have them: 653/0/33 *meus*; 0/39 *lora*; 0/45 *suo*; 1/76 *rauit* (*libe-/rauit*); 1/78 *meo*;
1/81 *suo*; 1/87 *nec*; 1/113 *me*; 654/0/6 *terga*; 0/10 *eos*, *quasi*; 0/19 *tibi*; 0/27 *cantans*; 0/36 *enarrant*;
0/47 *ostendit*; 1/99 *perficiat*. None against them.

### Wording doubts (1738 against 1750, more than spelling)

None found: 1750 (lines 82770–83230) agrees word for word in Pss 18–22:24 as far as its OCR can be read; differences
only in stops (*Saulo,*/*Saulo,*; *æterna,*/*aeterna.*; *oculos,*/*oculos.*; *deprehendes;*/*deprehendes:*; *et,
vitam*/*et vitam*; 20:7 *Nunc intelligimus, Iouam, de suo* with two commas, 1750 none).

### Omission check (against the BSB/KJV)

Every verse of KJV 18:title–50, 19:title–14, 20:title–9, 21:title–13 and 22:title–24a checked against my reading:
nothing of the page lost (the vote's loss of 22:2's three lines restored). The page lacks nothing the Hebrew has;
Castellio merges or divides verses as in the table.

### Uncertain readings (please look)

1. Stops that may be tailed full stops: 517 *Saulo,* (end of the title), 638 *æterna,* (end of Ps 18), 667 *oculos,*;
   729 *deprehendes;* (1750 colon).
2. Note *l* *ea* (filled eye: *ca*?).
3. Gutter verse starts: 18:2–17 and 21:1–13, 22:1–3 by sense; 21:6 at *etiam* (or *qui præter decus*); Ps 21's title
   and *IOua* taken as one verse 1 (no fragment beside *IOua*, 2 beside *maiorem in modum*; as 1750).
4. 18:20 at *me in apertum* (not *et pro suo*), 18:26 at *puris purum* (not *peruersis*): numerals beside those lines.
5. Ps 20's numerals stand a line low; every verse placed one line above its numeral.
6. Signature *Q o 4* (Q or battered O). 741 *nos* or *Nos* (gutter).

### Summary

285 rows written (277 of the vote's 288 rows in my range, 11 removed, 8 added); 244 of the kept rows changed from the
vote (verse numbers placed again, the OCR's letters, notes and catchwords rewritten, two notes moved).

## Reader 04: rows 798–1069 (Psalm 22:23 *despiciat* – 30:8 *… abscondente,*), leaves 656–658

Every row read on the whole page images (`1738-page-0656/0657/0658.jpg`), each column cut into six bands of about ten
lines at 1×, and at 2–3× for doubtful letters, stops, accents, the footnotes and the signature. The reading sheets were
not needed: the vote's leaf/column/line labels match the pages. 1750 (`sources/archive/1750/text.txt` lines
83240–83620) used only as a check on wording.

### How 1738 sets these psalms

As readers 01–03 found: rule, centred heading *PSAL. XXIII.* (a modern pencilled arabic number beside most), italic
summary with a hanging indent (2–4 lines), the title in roman, then a drop capital three lines high. Prose in two
justified columns; no indents within a psalm; capitals at sentence starts and for *Ioua/Iouæ* and names (also *In
graminosis* after a colon, 822). Titles: the one-line titles *Dauidis cantio.* / *Dauidis.* (23, 24, 25, 26, 28) are
centred; **the two-line titles of 27, 29 and 30 begin flush left, their second line indented** (*geretur, H.*,
*bernaculi, H.*, *mus Dauidis.*). Margin numerals stand outside each column; on these three leaves all are legible,
even 657 col. 0's in the gutter. On 657 col. 1 (Ps 27:2–11) and 658 col. 1 (Ps 30:3–8) the numerals stand **half a
line low**, between the line where the verse begins and the next: each verse placed on the upper line at the sense
break. Full stops in this fount are small and often tailed, easily taken for commas (see uncertain readings).

### Leaves and what is on them

- **656** (p. 584, verso; running head *584 PSALMORVM Pſ. 22. 23. 24.*, not in the vote). Col. 0: rows 798–818
  (22:23 end – 22:30); rule, *PSAL. XXIII.* (`\c 23`, row 819), summary two lines (*Pastor et grex. Iouana
  prouidentia. Aeterna misericordia clementiaque.*; not in the vote), title row 820, rows 821–837 (23:1–6); rule,
  *PSAL. XXIIII.* (`\c 24`, row 838) and its summary, three lines (*Creatura omnis Dei est. Sionis gratia apud Iouam,
  et populi felicitas. Templi cupita constructio.*; not in the vote), at the column's foot. Col. 1: Ps 24's title
  (839) at the head, rows 840–863 (24:1–10); rule, *PSAL. XXV.* (`\c 25`, row 864), summary three lines (*Vexatus
  Dauid ad Iouam vt instituatur. Diuina bonitas, viæ. Piorum beatitudo. Veniam scelerum postulat Dauid.*; not in the
  vote), title row 865, rows 866–883 (25:1–8); catchword *itaque* (884). Notes *n* and *o* at the page's foot (row
  885, joined by the vote): **split**, both set after col. 1's text (their calls are there). No signature.
- **657** (p. 585, recto; running head *Pſ. 25. 26. 27. LIBER I. 585*, not in the vote). Col. 0: rows 886–915
  (25:8 *itaque* – 25:22); rule, *PSAL. XXVI.* (`\c 26`, row 916), summary two lines (*Ad Iouam Dauid, vt iudicet
  caussam suam. Innocentia perculsi, sacrificiaque.*: the second line is row 917, **removed**; the first not in the
  vote), title row 918, rows 919–932 (26:1–7); note *p* at the foot (**added**, `+ 657 0 900`). Col. 1: rows 933–943
  (26:7 *rem miracula* – 26:12); rule, *PSAL. XXVII.* (`\c 27`, row 944), summary four lines (*Ex discrimine Dauid ad
  Iouam. Regis in Deum studium, desiderium reditus ad cœtum piorum. Implorat opem a Ioua rex. Cohortatio ad Iouam
  inuocandum.*: rows 945–947, the last three lines, **removed**; the first not in the vote), title rows 948–949, rows
  950–980 (27:1–11); signature and catchword *O o 5 … ma-* (**added**, `+ 657 1 900`).
- **658** (p. 586, verso; running head *586 PSALMORVM Pſ. 28. 29. 30.*, not in the vote). Col. 0: rows 981–992
  (27:11 *materque* – 27:15); rule, *PSAL. XXVIII.* (row 993: **`\c 26` corrected to `\c 28`**), summary three lines
  (*Exsul Dauid, ad Iouam preces in impios. Implorata contra hostes vindicta. Gratiarum actio de liberatione.*; not in
  the vote), title row 994, rows 995–1022 (28:1–9); rule, *PSAL. XXIX.* (`\c 29`, row 1023) and its summary, two lines
  (*Ad reges Dauid, vti bona Iouæ accepta referant. Dei omnipotentia.*; not in the vote), at the column's foot. Notes
  *q*, *r* (**added**, `+ 658 0 900–901`; set before the `\c 29` row, as reader 02 did at such feet). Col. 1: Ps 29's
  title (1024–1025) at the head, rows 1026–1048 (29:1–10); rule, *PSAL. XXX.* (`\c 30`, row 1049), summary three
  lines (*Ad Iouam gratiarum actio, laudes. Excitati mortales ad Iouæ laudes. Rerum immutationes multarum.*; not in
  the vote), title rows 1050–1051, rows 1052–1068 (30:1–8 *… abscondente,*); notes *s* (row 1069) and *t* (**added**,
  `+ 658 1 900`; the vote had both on one line); catchword *per-* (**added**, `+ 658 1 901`). No signature.

**`\c` rows**: 23, 24, 25, 26, 27, 29, 30 right; **the second `\c 26` (row 993) is Psalm 28** (*PSAL. XXVIII.*):
corrected. The headings of 24 and 29 stand at a column's foot with their summaries; their titles open the next column.

### Titles and verse numbers (1738's margin; 1738 against the KJV)

Every title in my range has **1** in the margin beside its first line (`#1`). In 23–29 the drop-capital line has **no
numeral**: the title and the opening clause are one verse 1 (as the Hebrew, and as reader 03's Ps 21); in 30 the
drop-capital line is numbered 2.

| Ps | Title (row) | Verse 1 / 2 | 1738's numbers | Against the KJV |
|---|---|---|---|---|
| 22 (from v. 23) | — | — | 23 (end)–30 | 24 *A te mea laudatio* = KJV 25 … 30 *venientque* = KJV 31 (1738 n = KJV n+1; see uncertain readings, 1) |
| 23 | *Dauidis cantio.* (820) | 1 = title + *PAstor … deest:*; 2 *In graminosis* (822) | 1–6 | = KJV 1–6 |
| 24 | *Dauidis cantio.* (839) | 1 = title + *IOuæ … incolæ.*; 2 *Nam ipse* (842) | 1–10 | = KJV 1–10 |
| 25 | *Dauidis.* (865) | 1 = title + *AD te … attollo,*; 2 *tibi, mi Deus* (867) | 1–22 | = KJV 1–22 |
| 26 | *Dauidis.* (918) | 1 = title + *PAtrocinare … habens.*; 2 *Experire* (921) | 1–12 | = KJV 1–12 |
| 27 | *Dauidis, G. cantio priusquam vngeretur, H.* (948–949) | 1 = title + *IOua … formidem?*; 2 *si me* (953) | 1–15 | 1–4 = KJV 1–4a; **5 = KJV 4b** (*Iouæ contemplans … perlustrans*); 6–15 = KJV 5–14 |
| 28 | *Dauidis.* (994) | 1 = title + *TE … barathrum.*; 2 *Exaudi* (999) | 1–9 | 1–3 = KJV 1–3; **4 = KJV 4a** (*His tu … remunerare:*), **5 = KJV 4b–5** (*his dignam … euertendi*); 6–9 = KJV 6–9 |
| 29 | *Dauidis cantio, G. incentionis tabernaculi, H.* (1024–1025) | 1 = title + *TRibuite … potentiam.*; 2 *Tribuite Iouæ nomini* (1028) | 1–10 | 1–6 = KJV 1–6; **7 = KJV 7–8** (*Iouæ sonitus flammas … saltum Cadem.*); 8–10 = KJV 9–11 |
| 30 (to v. 8) | *Cantio carminis dedicationis domus Dauidis.* (1050–1051) | 1 = title alone; 2 *EXtollam* (1052) | 1–8 on my leaves | Hebrew: 1738 n = KJV n−1 (8 *(quandoquidem* = KJV 7) |

Placed by sense within a line (numeral beside the line; start after a stop and a wider space): 22:25 *Comedent*,
22:26 *Iouæ memores*, 22:27 *Ioua regnum*, 22:28 *Comedent*, 22:29 *eorumque*, 22:30 *venientque*; 23:2 *In
graminosis*, 23:3 *meum*, 23:4 *Itaque*, 23:5 *Tu*, 23:6 *Quin*; 24:2 *Nam*, 24:3 *Quis*, 24:5 *Is*, 24:6 *Hoc*, 24:7
*Attóllite*, 24:8 *Quis*, 24:9 *Attollite*, 24:10 *Quis*; **25:2 *tibi*** (numeral beside *attollo, tibi, mi Deus,
con-*; KJV 2 *O my God, I trust in thee*), 25:3 *Et sane*, 25:4 *Vias*, 25:5 *Dirige*, 25:7 *Meæ*, 25:8 *Bonus*, 25:9
*inopes*, 25:10 *Omnes*, 25:11 *Propter*, 25:12 *Si quis*, 25:13 *Et ipse*, 25:14 *Iouæ*, 25:15 *Iouam*, 25:16
*Respice*, 25:17 *Ingentibus*, 25:18 *adspice*, 25:19 *Adspice*, 25:20 *Serua*, 25:21 *Conseruent*, 25:22 *Vindica*;
26:2 *Experire*, 26:3 *Equidem*, 26:4 *Non ago*, 26:5 *Odi*, 26:6 *Lauo*, **26:7 *vt laudes*** (numeral beside *ram
tuam, Ioua, circumdo, vt lau-*; KJV 7 *That I may publish*), 26:8 *Ioua, amo*, 26:9 *Noli*, 26:10 *quorum*, 26:11
*Ego*, 26:12 *Pes*; 27:2–11 (numerals half a line low: 2 *si me*, 3 *Si contra*, 4 *Vnum*, **5 *Iouæ contemplans***
(numeral between *meam habitem; Iouæ contem-* and *plans*), 6 *Is enim*, 7 *Iamque*, 8 *Exaudi*, 9 *Sic animo*, 10
*Noli*, 11 *Nam etiamsi*), 27:12 *Doce*; 28:2 *Exaudi*, 28:3 *Noli*, 28:4 *His*, **28:5 *his dignam*** (numeral beside
*rum actiones, remunerare: his*), 28:6 *Gratias*, 28:7 *Ioua meæ*, 28:8 *Ioua suorum*, 28:9 *Serua*; 29:2 *Tribuite*,
29:3 *Iouæ sonitus*, 29:4 *Iouæ sonitus robore*, 29:5 *Iouæ sonitus frangit*, **29:6 *efficitque*** (numeral beside
the line it opens; the vote had it at *vt*), 29:7 *Iouæ sonitus flammas*, 29:8 *Iouæ sonitus ceruas*, 29:9 *Ioua
manet*; 30:3–8 (half a line low: 3 *Ioua mi Deus*, 4 *tu Ioua*, 5 *Cantate*, 6 *cuius*, 7 *Equidem*, **8
*(quandoquidem*** (numeral between *ctandus viderer, (quandoquidem* and *tu, Ioua*)). No numeral misprinted or lost.

### Misprints and odd forms kept as printed

- Row 1002 ***impiornm*** (28:3): the *u* looks turned (an *n*) at 3×; 1750 *impiorum*. Kept; please look.
- Row 854 ***Attóllite*** (24:7), an acute on the *o* (3×); the second *Attollite* (859) has none.
- Tight commas kept: 856 *terni,rex*, 922 *Ioua,meos*, 979 *relinque,Deus*, 981 *tu me,Ioua*, 1004
  *loquentes,malitiam*, 1018 *est,et*.
- Row 886 ***sontes*** (25:8): long s with no crossbar at 3× (the vote and 1750's OCR *fontes*; KJV *sinners*). A stray
  vertical mark between *sontes* and *viam* (like a turned semicolon) not written.
- Row 822 *In graminosis*: capital after the colon, as printed. Row 953 *si me*: lower case after *formidem?*.
- Row 829 *am,* (*metu-/am*): the *m* battered (reads *aın*).
- Row 998 *quales, qui* (comma; 1750 none). Row 1056 *tu Ioua,* (comma after *Ioua*, none before).
- Row 914 *Israelitas*, no diaeresis (3×).

### Paragraph indents and drop capitals

No indented text line on the three leaves (each column's left edge checked). Titles of 23–26 and 28 centred; titles of
27, 29, 30 flush left with the second line indented; summaries hang. Drop capitals: 821 *PAstor* (23:1), 840 *IOuæ*
(24:1), 866 *AD* (25:1), 919 *PAtrocinare* (26:1), 950 *IOua* (27:1), 995 *TE* (28:1), 1026 *TRibuite* (29:1), 1052
*EXtollam* (30:2).

### Footnotes

- 656 **n)** `mare fluminaque supereminentem.` — call after **mari** (rows 842–843, 24:2 *super ma-/ri n fundauit*).
  Printed at the foot of col. 0; row 885 (vote, col. 1) rewritten as note *n*, after col. 1's last text row.
- 656 **o)** `Huius carminis versus in Hebræo scripti sunt ordine litterarum.` — call before **AD** (row 866, the drop
  capital of Ps 25: the note is on the whole psalm, an acrostic). Printed across the foot (its second line under note
  *n*); added `+ 656 1 900`.
- 657 **p)** `adfectus atque mentem.` — call before **renes** (row 922, 26:2 *meos p re-/nes*). Added `+ 657 0 900`.
- 658 **q)** `se ipsum adloquitur.` — call before **Spem** (row 990, 27:15). Added `+ 658 0 900`.
- 658 **r)** `moriar.` — call before **fiam** (row 997, 28:1 *a te r fi-/am*). Added `+ 658 0 901`.
- 658 **s)** `hoc est tonitru.` — call before **sonitus** (row 1031, 29:3 *Iouæ / s sonitus*). Row 1069 rewritten.
- 658 **t)** `me in tuto monte.` — call before **meum** (row 1066, 30:8 *fauore t meum*). Added `+ 658 1 900`.

Each note's letter taken out of the text.

### G./L./H. marks and asterisks

*G. … H.* kept in the titles of 27 (948–949, *G. cantio priusquam vngeretur, H.*) and 29 (1024–1025, *G. incentionis
tabernaculi, H.*). Asterisks taken out (no note): row 800 before **A** (22:24, printed *24\* A te*), row 847 before
**qui** (24:4, *præditus est: \* qui non animo*).

### Rows lost, added, removed

- **Removed (4)**: 917 (Ps 26's summary, second line), 945–947 (Ps 27's summary, last three lines).
- **Added (7)**: `+ 656 1 900` (note *o*), `+ 657 0 900` (note *p*), `+ 657 1 900` (`% O o 5 ma-`), `+ 658 0 900–901`
  (notes *q*, *r*), `+ 658 1 900` (note *t*), `+ 658 1 901` (`% per-`).
- **Rewritten**: 884 `% itaque` (catchword); 885 note *n* (split from *o*); 1069 note *s* (split from *t*); 993
  `\c 26` → `\c 28`.
- The vote lost *Deus* in 979 (*relinque,Deus meæ*): restored from the page. No text line lost.

### Doubts (`Ps1-150.doubts.tsv`)

None on leaves 656–658.

### Wording doubts (1738 against 1750, more than spelling)

None: 1750 agrees word for word in 22:23–30:8 as far as its OCR reads, except 28:3 *impiornm* (1750 *impiorum*; a
misprint, kept) and stops (*quales, qui* / *quales qui*; *remunerare:* / *remunerare;*; *Quin etiam* / *Quinetiam*).

### Omission check (against the BSB/KJV)

Every verse of KJV 22:24–31, 23–29 and 30:title–7 checked against my reading: nothing of the page lost; the page lacks
nothing the Hebrew has. Castellio divides or merges verses only as in the table.

### Uncertain readings (please look)

1. **Ps 22's numbering (reader 03's range)**: on 656 the margin gives 24 at *A te mea laudatio* (KJV 25) … 30 at
   *venientque* (KJV 31). Reader 03's table says 9–23 are in step with the KJV after 8 = KJV 7–8; but their 21
   *Prædicabo* is KJV 22. From their rows, **1738 12 *Tot me tauri … leones rapaces et rugientes* = KJV 12–13**, so
   22: title = 1, 2–7 = KJV 1–6, 8 = KJV 7–8, 9–11 = KJV 9–11, 12 = KJV 12–13, 13–30 = KJV 14–31. Reader 03's table
   should be corrected (numbering in the rows is fine).
2. Small tailed stops written as full stops: 928 *versor.* (26:4 end; 1750 *versor.*), 956 *suri.* (27:2 end), 971
   *Iouam.*, 1069 note *s* *tonitru.*; 862 *gloriosus,* before *Sela.* written as a comma (a larger mark; 1750 comma).
3. 978 *præsidium:* (two round marks; could be a battered semicolon; 1750 colon). 1008 *remunerare:* (lower dot slightly
   tailed; 1750 *;*). 823 *stabulat:* (colon at 2×).
4. 1002 *impiornm* (turned *u*?). 886 *sontes* (long s, not *f*).
5. Verse starts placed where the numerals stand half a line low: 27:5 at *Iouæ contemplans* (not *Is enim*), 30:8 at
   *(quandoquidem*; and 25:2 *tibi*, 26:7 *vt laudes*, 28:5 *his dignam*, 29:6 *efficitque*.

### Summary

275 rows written (268 of the vote's 272 rows in my range, 4 removed, 7 added); 220 of the kept rows changed from the
vote (verse numbers placed again, the OCR's letters, notes and catchwords rewritten, one `\c` corrected).

## Reader 05: rows 1070–1334 (Psalm 30:8 *perturbatus essem* – 35:20 *… tantum*), leaves 659–661

I read every row on the whole page images (`1738-page-0659/0660/0661.jpg`). I cut each column into four bands at 1×
and zoomed the doubtful letters, stops, gutter numerals and footnotes at 2.5–6×. I did not need the reading sheets,
but the vote's line labels on 661 are muddled (see below). I used 1750 (`sources/archive/1750/text.txt` lines
83680–84060) only to check the wording. None of the 75 doubts (`Ps1-150.doubts.tsv`) falls on leaves 659–661.

### How 1738 sets these psalms

The setting is the one readers 01–04 found. Each psalm has a rule, a centred heading (*PSAL. XXXI.*), an italic
summary with a hanging indent (3–5 lines), a title in roman and a drop capital two or three lines high. The text is
prose in two justified columns, with no indents within a psalm. Titles: 31 (*Præcinenda … ec-/stasis, H.*) and 34
(*Dauidis, quum … / Abimelechum … / ita ab eo …*) begin flush left with their later lines indented. The one-line
titles of 32 (*Dauidis institutio.*), 33 (*G. Dauidis cantio. H.*) and 35 (*Dauidis.*) are centred.

Margin numerals stand outside each column. On the verso (660) they are legible: col. 0's on the left, col. 1's on the
right. On the rectos (659, 661), col. 0's stand in the gutter and are mostly fragments.

### Leaves and what is on them

- **659** (p. 587, recto; running head *Pſ. 31. 32. LIBER I. 587*, not in the vote).
  - Col. 0: rows 1070–1084 (30:8 end – 30:13); rule, *PSAL. XXXI.* (`\c 31`, 1085); summary, four lines (*Ad Iouam
    Dauidis in solitudine precatio, liberati gratiarum actio. Angustia circumuallati. In prauos imprecatio. Ad Iouam
    colendum cohortatio.*; not in the vote); title rows 1086–1087; rows 1088–1108 (31:2–9).
  - **The vote lost col. 0's last five lines** (31:10–11, *Miserere mei, Ioua, … et ætas: mihi*). I added them as
    `+ 659 0 900–904`.
  - Col. 1: rows 1109–1151 (31:11 *carpuntur* – 31:27); rule (row 1152, garbage, **removed**); *PSAL. XXXII.*
    (`\c 32`, 1153); summary, three lines (*Dauidis ægrotatio, preces ad Iouam. Quis iustus. Veniam exorans rex.
    Impiorum et selectorum discrimen.*; not in the vote).
  - Ps 32's title *Dauidis institutio.* was **missing from the vote**: added `+ 659 1 901`. The catchword *Beatus,* was
    also missing: added `+ 659 1 902`.
  - Note *u* (at the foot under col. 0; its call is in col. 1) was missing: added `+ 659 1 900`, after col. 1's text
    and before the `\c 32` row, as readers 02 and 04 did at such feet. No signature.
- **660** (p. 588, verso; running head *588 PSALMORVM Pſ. 32. 33. 34.*, not in the vote).
  - Col. 0: rows 1154–1186 (32:1–11); rule, *PSAL. XXXIII.* (`\c 33`, 1187); summary, five lines (*Inflammat ad Iouam
    celebrandum Dauid omnes. … Refugium probis Ioua.*; not in the vote).
  - Ps 33's title *G. Dauidis cantio. H.* was **missing from the vote**: added `+ 660 0 900`. Then rows 1188–1196
    (33:1–5 *… plenus est*).
  - Notes *x*, *y*, *z*: the vote's row 1197 (garbage) is rewritten as *x*, and *y* and *z* are added (`+ 660 0
    901–902`). All three calls are in col. 0.
  - Col. 1: rows 1198–1235 (33:5 *orbis* – 33:22); rule, *PSAL. XXXIIII.* (`\c 34`, 1236); summary, three lines
    (*Euasio Dauidis a rege Achis. …*; not in the vote); title rows 1237–1239; rows 1240–1242 (34:2–3 *… ia-*).
  - **Rows 1242 and 1243 were one line split in two by the vote** (*De Ioua me la* / *kpcns in ore.*). Row 1242 now
    holds the whole line *bens in ore. #3 De Ioua me ia-*, and 1243 is **removed**.
  - Note *a*: row 1245 is rewritten as the whole note (two printed lines, *or-/dine* joined), set after col. 1's text.
  - Catchword *ctabo,* (row 1244, kept as `% ctabo,` after the note, as reader 04 ordered note and catchword).
- **661** (p. 589, recto; running head *Pſ. 34. 35. LIBER I. 589*, not in the vote).
  - Col. 0: rows 1246–1288 (34:3 end – 34:23); rule, *PSAL. XXXV.* (`\c 35`, 1289); summary, three lines (*Ad Iouam
    rex. Caussæ iudex Ioua. Hostium prauitas. Regis innocentia. Hilaritatem procurans Dauid.*).
  - Rows 1290–1291 (the summary's last two lines) are **removed**. The first line was not in the vote.
  - Title *Dauidis.* (1292).
  - **The vote joined nine lines of col. 1 onto col. 0's rows 1265–1273** (*Iouæ metum doceo. … luit, eo delapsum ad
    exitium. Tum 9* and so on). I gave col. 0's rows their own text and added col. 1's nine lines (35:8 end – 35:12,
    *luit, eo delapsum … Mihi ma-*) as `+ 661 1 900–908`, in place after row 1311. The vote's line numbers for
    1265–1273 (44–52) are kept as they were, though they are col. 0's lines 20–28.
  - Col. 1: rows 1293–1334 (35:1–20 *… tantum*).
  - **Rows 1327 and 1328 were one line split in two by the vote** (*sæuitia, a leonibus hanc vnicam.*). Row 1327 now
    holds the whole line, and 1328 is removed.
  - Notes *b*, *c*, *d*: added `+ 661 1 909–911`.
  - Catchword *abest,*: added `+ 661 1 912`. No signature.

**`\c` rows**: 31, 32, 33, 34 and 35 are all right, each where the page's *PSAL.* stands.

### Titles and verse numbers (1738's margin; 1738 against the KJV)

Every title in my range is verse 1. Ps 32's numeral 1 stands half a line low, between the title and the catchword.
Ps 35's numeral is lost in the gutter, so I placed its 1 by the pattern and by the 2 at *Cape*.

| Ps | Title (row) | Verse 1 / 2 | 1738's numbers | Against the KJV |
|---|---|---|---|---|
| 30 (from v. 9) | — | — | 9–13 | n = KJV n−1 (9 *Inuocaui* = KJV 8 … 13 *Itaque* = KJV 12) |
| 31 | *Præcinenda cantio Dauidis, G. ecstasis, H.* (1086–1087) | 1 = title alone; 2 *TIbi* (1088; fragment of 2 in the gutter) | 1–27 | 2–12 = KJV 1–11a (n−1); **12 = KJV 11a** (*Omnibus … vicinis:*), **13 = KJV 11b** (*abhorrent … recedunt.*); 14–27 = KJV 12–24 (n−2) |
| 32 | *Dauidis institutio.* (+ 659 1 901) | 1 = title + *BEatus … peccatum.*; 2 *Beatus homo* (1156) | 1–11 | = KJV 1–11 |
| 33 | *G. Dauidis cantio. H.* (+ 660 0 900) | 1 = title + *OVate … laudatio.*; 2 *Celebrate* (1189) | 1–22 | = KJV 1–22 |
| 34 | *Dauidis, quum gestum suum … discessisset.* (1237–1239) | 1 = title alone; 2 *AGam* (1240) | 1–23 | n = KJV n−1 (Hebrew) |
| 35 (to v. 20) | *Dauidis.* (1292) | 1 = title + *COntende … oppugnatoribus.*; 2 *Cape* (1296) | 1–20 on my leaves | = KJV 1–20 |

**Placed by sense within a line** (the numeral stands beside the line; the verse starts after a stop):

- Ps 30: 9 *Inuocaui*, 10 *quodnam*, 11 *Exaudi*, 12 *Tum*, 13 *Itaque*.
- Ps 31: 3 *Præbe*, 4 *Nam tu*, 5 *qui me ex reti*, 6 *Tibi*, **9 *neque*** (*angoribus: ne-*; KJV 8 *And hast not
  shut me up*), **11 *Me præ*** (numeral lost in the gutter: placed by sense, KJV 10 *my life is spent with grief*),
  12 *Omnibus*, 13 *abhorrent*, 14 *Animi*, 15 *Nam*, 16 *Ego*, 17 *Cuius*, 18 *Illustra*, 19 *Ioua, ne*, **20
  *frustrentur*** (KJV 17b), 22 *O quam*, 23 *Tu eos*, 25 *qui quum*, 26 *Amate*, 27 *Este*.
- Ps 31, col. 0 (659): the numerals stand in the gutter as fragments. 1, 2, 3, 4, 5, 6, 7, 8, 9 and 10 are readable as
  their last strokes, each beside the expected line; 11 is not seen.
- Ps 32: 3 *Equidem*, 6 *Hanc ob rem*, 7 *Tu mihi*, 8 *Erudiam*, 9 *Nolite*, 10 *Multis*.
- Ps 33: 2 *Celebrate*, 3 *Hunc*, 4 *Nam*, 5 *Amat*, 6 *Ad Iouæ*, 8 *Ergo*, 9 *Nam quod*, 10 *Ioua gentium*, 11
  *Iouæ consilium*, 12 *Felix*, 13 *De cælis*, 15 *quorum*, 16 *Non rex* (16 takes both *Non rex … non miles*, as the
  KJV; the vote had 12 at *non miles*), 17 *Fallax*, 18 *Enimuero*, 19 *vt*, 20 *Anima*, 22 *Vtere*.
- Ps 34: 3 *De Ioua*, 4 *Magnificate* (printed tight, *pes.Magnificate*), 7 *Hunc inopem*, 9 *Gustate*, 10
  *Reueremini*, 11 *Etiam*, 13 *Si quis*, 14 *contine*, 15 *Abstine*, 16 *Habet*, 17 *Habet*, 19 *Adest*, 20 *Quamuis*,
  21 *eorum membra*, 22 *Perimet*, 23 *Adferet*. 661 col. 0's numerals are clear except 10–23, which show their last
  digit only.
- Ps 35: 3 *Hastam*, 4 *Turpiter*, 6 *Sit*, 7 *Nam*, 9 *Tum*, 10 *Omnia*, 12 *Mihi*, 13 *Atque*, 14 *Perinde*, 16
  *et impurorum*, 19 *Effice*, 20 *Qui quidem* (the numeral stands a little low, beside the catchword *abest,*).

No numeral is misprinted.

### Misprints and odd forms kept as printed

- Row `+ 661 1 907` ***iniurii***: the second letter is battered, and at 6× it looks like an *o* (*ioiurii*).
  Written *iniurii*. Please look.
- Tight commas kept: 1083 *Deus,me*, 1109 *vires,et*, 1132 *tua,quæ*, 1194 *recta,et*, 1325 *Domine,ecquando*.
  Tight stop: 1247 *pes.#4 Magnificate*.
- 1078 ***præbe,*** with a comma before *Tum* (a new verse; 1750 *præbe.*). The comma is clear at 2.5×. Kept.
- 1176 ***dum, ostendam. vobis***: a stray raised mark between *dum* and the comma (not written). After *ostendam* the
  stop looks like a full stop at 2.5× (1750 *ostendam,*). Written as a full stop; please look.
- 1094 *es,* is followed by a faint stray mark, not written. Row `+ 659 0 900` *Ioua,* has a stray mark before its
  comma, not written. Note *a*'s *Hebræos* has a stray apostrophe-like mark before the *s*, not written.
- 1081 *gaudio.*: a small low stop with a tail, written as a full stop (sentence end); it could be read as a comma.
- 31's title *ec-/stasis*; 34:3 *iactabo* split *ia-/ctabo* (catchword *ctabo,*). 1173 *uersis* (u). 1225 *Enim-/uero*.
- Note *c* *heluones* (h, as the text's *heluonum*).

### Paragraph indents and drop capitals

No indented text line on the three leaves (I checked each column's left edge). The second lines of the titles of 31
(1087) and 34 (1238–1239) are indented. Drop capitals: 1088 *TIbi* (31:2), 1154 *BEatus* (32:1), 1188 *OVate*
(33:1), 1240 *AGam* (34:2), 1293 *COntende* (35:1). The OCR read the last three as *Mbi*, *Gam* and *Ontende*.

### Footnotes

- 659 **u)** `rerum status.`: call before **tempora** (row 1122, 31:17 *Cuius in manu u tempora sunt mea*). Printed at
  the foot under col. 0; its call is in col. 1, so it is set after col. 1's text. Added.
- 660 **x)** `res aduersæ.`: call before **fluctus** (row 1170, 32:6 *redundent x flu-/ctus*; the vote read it as
  `*`). Row 1197, rewritten.
- 660 **y)** `cura.`: call before **oculo** (row 1176, 32:8 *vobis y oculo meo*). Added.
- 660 **z)** `æqua.`: call before **vera** (row 1195, 33:4 *facta omnia / z vera sunt*; the vote read it as `*`).
  Added.
- 660 **a)** `Et hoc carmen apud Hebræos scriptum est ordine litterarum.`: call before **AGam** (row 1240, the drop
  capital of Ps 34; the note is on the whole psalm, an acrostic, as note *o* on Ps 25). Row 1245, rewritten.
- 661 **b)** `apud me.`: call before **in** (row 1315, 35:13 *preces b in / sinu meo*). Added.
- 661 **c)** `vt heluones cibum, sic illi me mordent.`: call before **et** (row 1323, 35:16 *dentes, c et impurorum
  heluonum*). Added.
- 661 **d)** `inter sese gaudeant.`: call before **oculis** (row 1333, 35:19 *ne d oculis significent*). Added.

I took each note's letter out of the text.

### G./L./H. marks and asterisks

*G. … H.* are kept in the titles of 31 (1086–1087, *G. ec-/stasis, H.*) and 33 (*G. Dauidis cantio. H.*). There are no
asterisks: the vote's `*` at 1170 and 1195 are the calls *x* and *z*.

### Rows lost, added, removed

- **Removed (5)**: 1152 (the rule under 31, garbage), 1243 (half of the line rejoined in 1242), 1290–1291 (Ps 35's
  summary), 1328 (half of the line rejoined in 1327).
- **Added (24)**:
  - five lost lines of 659 col. 0 (`+ 659 0 900–904`);
  - note *u* and Ps 32's title and catchword (`+ 659 1 900–902`);
  - Ps 33's title (`+ 660 0 900`);
  - notes *y* and *z* (`+ 660 0 901–902`);
  - col. 1's nine lines that the vote had joined to col. 0 (`+ 661 1 900–908`);
  - notes *b*, *c*, *d* and the catchword *abest,* (`+ 661 1 909–912`).
- **Rewritten**: 1197 (note *x*), 1244 (catchword `% ctabo,`), 1245 (note *a*), 1242 (whole line), 1265–1273 (col.
  0's text only), 1327 (whole line).

### Wording doubts (1738 against 1750, more than spelling)

None. 1750 agrees word for word in 30:8–35:4 as far as its OCR reads; its pages after 35:4 were not checked. The only
differences are stops: *præbe,* / *præbe.*; *ostendam.* / *ostendam,*; *Turpiter frustrentur,* / no comma in 1750.

### Omission check (against the BSB/KJV)

I checked every verse of KJV 30:8–12, 31, 32, 33, 34 and 35:1–20 against my reading. Nothing on the page is lost (the
vote had lost 31:10–11's five lines and Ps 32's and 33's titles; all are restored), and the page lacks nothing the
Hebrew has. Castellio divides verses only as in the table (31:11 into 12–13).

### Uncertain readings (please look)

1. `+ 661 1 907` *iniurii*: the second letter is battered (*ioiurii*?).
2. Stops: 1176 *ostendam.* (or a comma), 1081 *gaudio.* (or a comma), 1300 *frustrentur,* (the comma is clear, but
   1750 has none), 1078 *præbe,*.
3. The gutter numerals of 659 col. 0 (31:1–11) and 661 col. 0: 31:11 *Me præ* is placed by sense, and Ps 35's title
   numeral 1 is not seen.
4. Ps 31's numbering: 12 *Omnibus* and 13 *abhorrent* split KJV 11, so 14–27 = KJV 12–24.

### Summary

284 rows written: 260 of the vote's 265 rows in my range (5 removed), 24 added. 206 of the kept rows changed from the vote
(verse numbers placed again, the OCR's letters, the joined and split lines put right, notes and catchwords
rewritten).

## Reader 06: rows 1335–1610 (Psalm 35:20 *abest* – 40:10 *… tuam le-*), leaves 662–664

I read every row on the whole page images (`1738-page-0662/0663/0664.jpg`), cut into column bands at 1× and zoomed
at 3–5× on doubtful letters, stops, gutter numerals and the footnotes. 1750 (`sources/archive/1750/text.txt` lines
84130–84560) has **the same line breaks** as 1738 on these pages, so I used its margin numerals to confirm the ones
the 1738 scan loses in the gutter (663 col. 0) and at the right edge (664 col. 1); I took no word from it. None of the
75 doubts falls on leaves 662–664.

### How 1738 sets these psalms

As readers 01–05 found: rule, centred *PSAL. XXXVI.*, italic summary (3–4 lines, hanging indent), roman title, drop
capital two or three lines high; prose in two justified columns, no indents within a psalm. The titles of 36 and 39
run to a second line, indented (*uidis.*); 38's second line *de sabbato, H.* is indented; 37 *Dauidis.* and 40
*Præcinenda Dauidis cantio.* are one-liners (37's centred). Margin numerals: on the versos (662, 664) col. 0's at the
left, col. 1's at the right (664 col. 1's cut by the scan's edge, fragments only); on the recto 663 col. 0's in the
gutter (fragments), col. 1's at the right, clear. Numerals often stand half a line high (662 col. 1) or low (663
col. 1).

### Leaves and what is on them

- **662** (p. 590, verso; running head *590 PSALMORVM Pſ. 36. 37.*, not in the vote).
  - Col. 0: rows 1335–1357 (35:20 *abest* – 35:28); rule, *PSAL. XXXVI.* (`\c 36`, 1358); summary, three lines
    (*Impius Iouam negligens. Iouana clementia in feras etiam. Implorans clementiam Dauid. Impiorum qui finis.*):
    only its last line was in the vote, **row 1359, removed**; title 1360–1361; rows 1362–1380 (36:2–9 *… cir-*).
  - Col. 1: rows 1381–1391 (36:9 end – 36:13); rule, *PSAL. XXXVII.* (`\c 37`, 1392); summary, four lines (*Ad pios
    rex consolandos. … Malorum interitus.*; not in the vote); title 1393; rows 1394–1423 (37:1–14); catchword *Eorum*
    (1424, `% Eorum`).
  - Notes *e*, *f* across the foot (both calls in col. 1): *e* added `+ 662 1 900`; row 1425 (garbage) rewritten as
    *f*; set after col. 1's text, before the catchword (reader 05's order).
- **663** (p. 591, recto; running head *Pſ. 37. 38. LIBER I. 591*): row 1426 (*Pf.37-3?.*) and row 1478 (*<Tp*, col.
  1 line 3, a fragment of the head) are **removed**.
  - Col. 0: rows 1427–1477 (37:15–38 *… consi-*). The scan's fold has eaten all or part of the first letter of the
    lines at the foot: 1470 *[I]ouam*, 1471 *[h]et*, 1472 *[o]sque*, 1473 *[r]ocem*, 1474 *[r]e*, 1475 *[p]ræteritus*,
    1476 *[r]entique*, 1477 *[O]bserua*. I wrote the letters the words need (1750, same lines, prints
    them); they are printed, only lost in the fold.
  - Col. 1: rows 1479–1488 (37:38 end – 37:41); rule, *PSAL. XXXVIII.* (`\c 38`, 1489); summary, three lines (*In
    morbo Dauid excruciatus. … Ad Iouam confugit implorans opem.*; not in the vote); title 1490–1491; rows 1492–1523
    (38:2–15 *Sumque,*); catchword *per-*, missing from the vote: added `+ 663 1 900` (`% per-`). No notes, no signature.
- **664** (p. 592, verso; running head *592 PSALMORVM Pſ. 38. 39. 40.*; the vote's row 1567 *Pf. 38- 39-40.*, set as
  col. 1 line 3, **removed**).
  - Col. 0: rows 1524–1541 (38:15 end – 38:23); rule, *PSAL. XXXIX.* (`\c 39`, 1542); summary, three lines (*Mala
    æquo animo ferenda. …*; not in the vote); title 1543–1544; rows 1545–1566 (39:2–8). Note *g* added `+ 664 0 900`.
  - Col. 1: rows 1568–1583 (39:9–14); rule, *PSAL. XL.* (`\c 40`, 1584); summary, three lines (*Dauidis ad Iouam
    gratiarum actio. …*; not in the vote); title 1585; rows 1586–1609 (40:2–10 *… tuam le-*); notes *h*, *i*, *k* added
    `+ 664 1 900–902`; catchword *gem* (row 1610, voted *geco*, written `% gem`).
  - **Row 1589** was voted *luto, meos.* (half a line): the line is *gine,ex cænoso luto extraxit, meos-*; rewritten.
  - Rows 1537–1538: the vote had *mihi ad-* / *(net, …*; printed *mihi aduer-* / *santes, …*.

**`\c` rows**: 36, 37, 38, 39, 40 all right, each where the page's *PSAL.* stands.

### Titles and verse numbers (1738's margin; against the KJV)

| Ps | Title (rows) | Verse 1 / 2 | 1738's numbers | Against the KJV |
|---|---|---|---|---|
| 35 (from 20) | — | — | 20–28 | in step (21 *et, diducto*, 22 *Vides*, 23 *Excitare*, 24 *Iudica*, 25 *ne sic*, 26 *Pudeat*, 27 *Ouent*, 28 *Et mea*) |
| 36 | *Præcinendum cultoris Iouæ Dauidis.* (1360–1361) | 1 = title alone; 2 *IMpii* (1362) | 1–13 | n = KJV n−1 throughout (3 *Adeo*, 4 *Eius*, 5 *Improba*, 6 *O Ioua*, 7 *iustitia*, 8 *Tam*, 9 *tuæ domus*, 10 *Nam te*, 11 *Extende*, 12 *Ne me*, 13 *Eo*) |
| 37 | *Dauidis.* (1393) | 1 = title + *NOli … inuidere.*; 2 *Nam gramine* | 1–41 | 1–28 in step; **29 *G. Improbi vero dabunt pœnas, H. et semen impiorum exscindetur.* = KJV 28b**; 30–38 = KJV 29–37; **39 *quum improbi simul pereant, sitque …* = KJV 38**; 40–41 = KJV 39–40. So 29–41 = KJV n−1 |
| 38 | *Cantio Dauidis admonitoria. G. de sabbato, H.* (1490–1491) | 1 = title alone; 2 *IOua* (1492) | 1–23 | n = KJV n−1 |
| 39 | *Præcinenda Ieduthuni cantio Dauidis.* (1543–1544) | 1 = title alone; 2 *STatueram* (1545) | 1–14 | n = KJV n−1 (5 *ostende* = KJV 4; 13 *Exaudi* = KJV 12, 14 *Relaxa* = 13) |
| 40 (to 10) | *Præcinenda Dauidis cantio.* (1585) | 1 = title alone; 2 *IOuam* (1586) | 1–10 on my leaves | 2–4 = KJV 1–3a (4 *et ori meo*), **5 *Quo viso* = KJV 3b**, 6–10 = KJV 4–8 (n−2) |

**Placed by sense within the line** (numeral beside the line, verse after a stop): 35:21–28; 36:3–13; 37:3–14, 17,
18, 20–25, 27–41; 38:3–23; 39:5–7, 10, 12, 14; 40:3–10. 37:39 begins at the line start *quum improbi* (beside the
numeral), not at *sitque*.

**Gutter and edge**: 663 col. 0 (37:15–38): 15–19 clear; 20–22, 24, 27–38 seen as fragments beside the expected lines;
23, 25, 26 not seen, placed by sense (*Eiusmodi*, *Puer fui*, *Quotidie*) and by 1750's numerals on the same lines.
664 col. 1 (39:9–40:10): numerals cut at the page edge (39:10–14, 40:10 show one stroke); placed by sense and 1750.
662 col. 1 (36:10–13): the tens' 1 only, standing half a line high.

**Numeral printed oddly**: 39:3's numeral (beside *Sed quum*, 1549) looks like *8* at 5×; written 3 by sequence.

### Misprints and odd forms kept as printed

- 1352 ***Ouent et gaudeant*** (35:27): so printed; 1750 has the same *Ouent*. Kept (the line is flush with the
  others; nothing lost before it).
- 1363 ***eum nullam ob oculos habere*** (36:2): *eum*, clear at 4×; 1750 *eum* too. Kept.
- 1362 *peruersitas*: the *u* is battered (looks *pertuersitas*); written *peruersitas*.
- 1466 ***eumque studet necare*** (37:32): looks *eumque* at 2×; 1750 *cumque*. Kept; please look.
- 1558 ***concessissti*** (39:6): printed *concesſisſti* (an extra s); kept.
- 1589 ***cænoso***: the *c* is faint and the ligature half printed; *æ* or *œ*? Written *cænoso* (1750 *caenoso*);
  please look.
- 1533 *ostendo*: the *n* is a blot (OCR *osteudo*); written *ostendo*.
- 1447 *a Ioua*: a stray mark after *a* (not written). 1431 *lacerti*: a reddish stain after it, not ink (not
  written). 1427 *ipsorum*: a blot over the *i*.
- Stops kept: 1465 ***titubat,*** (comma, clear at 4×, before 37:33; 1750 *titubat.*); 1482 ***exitium,*** (a raised
  mark at the line end, read as a comma; 1750 comma); 1480 *felicem:*; 1420 *diem.* (raised point).
- Tight commas: 1344 *iustitia,Ioua*, 1376 *conseruas,Ioua.*, 1546 *re,vt*, 1579 *obsurdesce,qui*, 1589 *gine,ex*.
- Words set tight, written with the space: 1370 *Improba in*, 1607 *libri volumen*, 1388 *pes adgrediatur*.

### Paragraph indents and drop capitals

No indented text line on the three leaves. Indented title lines: 1361 *uidis.*, 1491 *de sabbato, H.*, 1544 *uidis.*
Drop capitals: 1362 *IMpii* (36), 1394 *NOli* (37), 1492 *IOua* (38), 1545 *STatueram* (39), 1586 *IOuam* (40).

### Footnotes

- 662 **e)** `viuimus.`: call before **lumen** (1384, 36:10 *in lumine tuo e lumen videmus*). Added.
- 662 **f)** `Huius cantionis alterni versus in Hebræo scripti sunt ordine litterarum.` (*lit-/terarum* joined): call
  before the drop capital **NOli** (1394; on the whole psalm, an acrostic). **The call is printed like *c* or *e***
  (zoomed 4×), not *f*; the note's letter is clearly *f)*. Row 1425 rewritten.
- 664 **g)** `confer hoc carmen cum 90.`: call before **STatueram** (1545, on the whole psalm). Added after col. 0.
- 664 **h)** `æui breuis. Hæc vita mihi propria, hoc est, diuturna non est, sicut nec peregrino terra, in qua
  habitat.` (*di-/uturna* joined): call before **peregrinus** (1579, 39:13 *qui h peregrinus*). Added.
- 664 **i)** `me familiariter mones.`: call before **mihi** (1604, 40:8 *aurem i mihi vellis*). Added.
- 664 **k)** `de tua lege cogitans, eique obediens.`: call before **mecum** (1607, 40:9). Added.

Each note's letter is taken out of the text.

### G./L./H. marks and asterisks

*G. … H.* kept at 37:29 (*G. Improbi vero dabunt pœnas, H.*, 1458–1459; Castellio's addition from the Greek) and in
38's title (*G. de sabbato, H.*). **Asterisks with no note, taken out**: 1398 *et * benefac* (37:3), 1429 **Multo*
(37:16), 1458 *G.* Im-* (37:29).

### Rows lost, added, removed

- **Removed (4)**: 1359 (36's summary, last line), 1426 (663's running head), 1478 (fragment of 663's head), 1567
  (664's running head).
- **Added (6)**: note *e* (`+ 662 1 900`), catchword *per-* (`+ 663 1 900`), note *g* (`+ 664 0 900`), notes *h*, *i*,
  *k* (`+ 664 1 900–902`).
- **Rewritten**: 1425 (note *f*), 1424 (`% Eorum`), 1610 (`% gem`), 1589 (the whole line), 1537–1538.

### Wording doubts (1738 against 1750)

1750 has the same words line for line; only: 1466 *eumque* / 1750 *cumque*; stops 1465 *titubat,* / *titubat.*.
*Ouent* (35:27) and *eum* (36:2) are in both.

### Omission check (against the KJV/BSB)

Checked 35:20–28, 36, 37, 38, 39 and 40:1–8 (KJV) against my reading: nothing lost, and the page lacks nothing the
Hebrew has. 37:29's *G. … H.* clause is Castellio's addition (no KJV counterpart; it divides KJV 28).

### Uncertain readings (please look)

1. 1466 *eumque* (1750 *cumque*).
2. 1589 *cænoso* or *cœnoso* (ligature half printed).
3. Note *f*'s call printed like *c*/*e* before *NOli* (1394).
4. 39:3's numeral printed like *8*.
5. 663 col. 0 numerals 23, 25, 26 not seen (gutter); 664 col. 1 numerals cut at the edge.
6. 1482 *exitium,* (raised mark: comma or point?).

### Summary

278 rows written: 272 of the vote's 276 rows in my range (4 removed), 6 added. 215 of the kept rows changed from the
vote (verse numbers placed again, the OCR's letters, notes and catchwords rewritten).

## Reader 07: rows 1611–1879 (Psalm 40:10 *… gem* – 46:12), leaves 665–667

I read every row on the whole page images (`1738-page-0665/0666/0667.jpg`), cut into column bands at 1× and zoomed
at 2.5–3× on doubtful letters, stops, gutter numerals and the footnotes. 1750 (`sources/archive/1750/text.txt` lines
84550–85015) has **the same line breaks** as 1738 on these pages; I used its margin numerals only to confirm the ones
1738's gutter loses (665 lower col. 0, 667 col. 0); no word was taken from it. None of the 75 doubts falls on leaves
665–667.

### How 1738 sets these psalms

As readers 01–06 found: rule, centred *PSAL. XLI.*, italic summary (2–4 lines, hanging indent), roman title (second
line indented), drop capital three lines high; prose in two justified columns, no indents within a psalm. The margin
prints **1 beside the title** in 41, 42, 44, 45, 46 (each title verse 1 alone; the drop-capital line is 2). **Psalm 43
has no title**: its margin 1 stands beside the drop capital *PAtrocinare* (verse 1). Margin numerals: on the recto
665 and 667, col. 0's are in the gutter (fragments or lost), col. 1's at the right, clear; on the verso 666, col. 0's
at the left (clear), col. 1's at the right edge (partly cut). They often stand a line low (44:23 beside *tidie*, 44:24
beside *lanienæ*).

### Leaves and what is on them

- **665** (p. 593, recto; running head *Pſ. 40. 41. 42. LIBER I. 593*, not in the vote). The page is in two tiers:
  - Upper col. 0: rows 1611–1640 (40:10 end – 40:19); rule, *PSAL. XLI.* and its two-line summary (*Beati qui,
    cordi mærentium salus. Ad Iouam oratio. Hostium prauitas.*; not in the vote) at the column's foot. `\c 41` (1641)
    kept there. Note *a* added after 1640 (`+ 665 0 900`), before `\c 41`.
  - Upper col. 1: title 1642, rows 1643–1674 (41:2–14, the doxology *Collaudetur … etiam atque etiam.* its last
    verse). Note *b* added (`+ 665 1 900`).
  - **Across the page under a rule: *PSALMORVM LIBER II.*** (Book II's title; not in the vote, nothing to remove).
  - Lower col. 0: *PSAL. XLII.* (`\c 42`, 1675), summary four lines (*Absalon in parentem. … Liberatio speranda ex
    ærumnis.*; not in the vote), title 1676–1677, rows 1678–1683 (42:2–4 *Lacri-*).
  - Lower col. 1: rows 1684–1696 (42:4 end – 42:8 *… in me*); note *c* added (`+ 665 1 901`); catchword *se*
    (`+ 665 1 902`, `% se`) and signature *Pp* (`+ 665 1 903`, `% Pp`), both missing from the vote.
  - I kept the vote's order (upper col. 0, upper col. 1, lower col. 0, lower col. 1) and its line numbers; the
    added note rows' 900s therefore sit between the tiers.
- **666** (p. 594, verso; running head *594 PSALMORVM Pſ. 42. 43. 44.*, not in the vote).
  - Col. 0: rows 1697–1717 (42:8 end – 42:15); rule, *PSAL. XLIII.* (`\c 43`, 1718), summary two lines (*Dauidis
    angustiæ, …*; not in the vote); no title; rows 1719–1736 (43:1–6); rule, *PSAL. XLIIII.* (`\c 44`, 1737), summary
    four lines (*Iouana erga patres benignitas. …*; not in the vote); title 1738 + its second line *tutio.*, lost by
    the vote, **added** `+ 666 0 900`. Note *d* added `+ 666 0 901`.
  - Col. 1: rows 1739–1788 (44:2–23 *… pro ouibus*); catchword *lanienæ*, missing from the vote, added
    `+ 666 1 900` (`% lanienæ`).
- **667** (p. 595, recto; running head *Pſ. 44. 45. 46. LIBER II. 595*; the vote's row 1789 *Pf.44-45-4\*\*.*,
  **removed**).
  - Col. 0: rows 1790–1797 (44:23 end – 44:27); rule, *PSAL. XLV.* (`\c 45`, 1798); summary four lines (*Solomonis
    laudes per patrem. … Seruatoris gloria.*): its last line was in the vote as `#1 uatoris gloria.`, **row 1799,
    removed**; title 1800–1801; rows 1802–1834 (45:2–13 *… quique tibi*). Row 1835 (the two notes joined, garbage)
    **rewritten as note *e***.
  - Col. 1: rows 1836–1849 (45:13 end – 45:18); rule, *PSAL. XLVI.* (`\c 46`, 1850); summary three lines (*Dauid de
    liberata Hierosolyma. …*; not in the vote); title 1851–1852; rows 1853–1879 (46:2–12); the last line ***Sela.***
    lost by the vote, **added** `+ 667 1 900`; note *f* added `+ 667 1 901`; signature and catchword *Pp 2 … PSAL.*
    added `+ 667 1 902` (`% Pp 2 PSAL.`; the catchword is Psalm 47's heading).

**`\c` rows**: 41, 42, 43, 44, 45, 46 all right, each where the page's *PSAL.* stands.

### Rows rewritten from the vote (main ones)

- 1692–1693: the vote split the line *iicis, anime mi, et in me turbaris?* into *et in me turbans* (1692) and
  *iicu,animemi, \_.* (1693): 1692 rewritten as the whole line, **1693 removed**.
- 1702 *siones et fluctus obruunt*: the vote had *et et* (lost *fluctus*). 1699 *Hermone* (vote *Hennone*).
- 1708–1709 *cur ita mei immemor es? cur pul-* / *latus incedo,hoste sæuiente?* (vote garbage).
- 1719 *PAtrocinare* (vote *TkAtrocinare*); 1739 `#2 DEus, auditione, et maiorum` (the vote put #2 after *auditione*).
- 1755–1756 *defen-* / *dunt enses.* (vote lost *dunt*). 1740–1742 rebuilt (*accepi-/mus*, *eo-/rum temporibus*).
- 1802 *DIctat* (vote *j I"\Ic"tat*): so printed, drop *D* and *Ictat* (1750's OCR *E Yictat*; see doubts).
- 1620 *sericordia* (vote *ferkorcha*).

### Titles and verse numbers (1738's margin; against the KJV)

| Ps | Title (rows) | Verse 1 / 2 | 1738's numbers | Against the KJV |
|---|---|---|---|---|
| 40 (from 10) | — | — | 10–19 | 11 *Iustitiam frequenti* = KJV 9, 12 *Iustitiam tuam* = 10, 13 *Tu Ioua* = 11, 14 *Nam me* = 12, 15 *Placeat* = 13, 16 *Frustrentur* = 14, 17 *Euertantur* = 15, 18 *Exsultent* = 16, 19 *Me vero* = 17 (n−2, as reader 06's 6–10) |
| 41 | *Præcinenda cantio Dauidis.* (1642) | 1 = title alone; 2 *BEatus* (1643) | 1–14 | n = KJV n−1 (14 *Collaudetur* = KJV 13) |
| 42 | *Præcinenda institutio Coranida-/rum.* (1676–1677) | 1 = title alone; 2 *QVemadmodum* (1678) | 1–15 | 2–5 = KJV 1–4; **6 *Quid te abiicis* + 7 *spem habe* = KJV 5**; 8 *O mi Deus* = 6, 9 *Vnda* = 7, 10 *Solebat* = 8; **11 *Nunc mihi* + 12 *cur ita* = KJV 9**; 13 *Aduersariis* = 10; **14 *Quid te* + 15 *Spem habe* = KJV 11** |
| 43 | none | 1 *PAtrocinare* (1719) | 1–6 | 1–4 in step; **5 *Quid te* + 6 *Spem habe* = KJV 5** |
| 44 | *Præcinenda Coranidarum insti-/tutio.* (1738, + 900) | 1 = title alone; 2 *DEus* (1739) | 1–27 | n = KJV n−1 throughout (21 *Quod si* = 20, 22 *esset* = 21, 27 *Agedum* = 26) |
| 45 | *Præcinenda ad rosas. Coranidarum / institutio. Carmen amatorium.* (1800–1801) | 1 = title alone; 2 *DIctat* (1802) | 1–18 | n = KJV n−1 throughout (6 *tela ista* = KJV 5, 12 *et tuæ pulchritudinis* = 11, 13 *Tum puella Tyrus* = 12) |
| 46 | *Præcinendum Coranidarum ad / Alamoth carmen.* (1851–1852) | 1 = title alone; 2 *DEus* (1853) | 1–12 | n = KJV n−1 (4 *tantaque* = KJV 3, 12 *Ioua nobis* = 11) |

**Placed by sense within the line** (numeral beside the line, verse after a stop): 40:12–19; 41:3–9, 12–14; 42:3–5,
6, 8–13, 15; 43:2–4, 6; 44:3–10, 12–18, 20–27; 45:3–9, 11–13, 14–16; 46:3–6, 8, 10–12. 45:6 begins after *stupen-/das,*
(*tela ista acuta*), 45:12 after *domum:* (*et tuæ*), 46:4 after *rantur:* (*tantaque*), 44:26 after *calamitatis:*
(*qui, humi*), 44:22 after *porrigeremus:* (*esset*).

**Gutter and edge**: 665 upper col. 0: 11, 12, 13 (*(3*), 14 (*4*), 15–19 seen (tens cut). 665 lower col. 0 (42:1–4):
1 and fragments of 2, 3 seen; 4 not seen, placed by sense (*Lacri-*) and 1750's *4* on the same line. 666 col. 1: 10–23
partly cut at the edge, all fragments match. 667 col. 0: 24–27, 45:2–7 clear; 8, 9 fragments; **10, 11, 12, 13 lost in
the gutter**, placed by sense (*Regiæ*, *Audi*, *et tuæ*, *Tum*) and 1750's numerals on the same lines.

**Numeral printed oddly**: 45:6's numeral (beside *das,*, 1814) looks like a *5* with a rounded body (zoomed 3×; the
true 5 beside 1810 is the same shape but sharper): written 6 by sequence; 1750 prints 6.

### Misprints and odd forms kept as printed

- 1747 ***neque suis eis lacerti*** (44:4): printed tight *ſuiseis*, clear at 3×; written *suis eis* (space added).
  1750 OCR *fui cis* (= *sui eis*). Please look: possibly *sui eis* misprinted with an extra *s*.
- 1751 ***Iacobeos*** (44:5): so printed (no æ; zoomed); the vote and 1750 *Iacobaeos*. 1870, 1879 *Iacobeorum*.
- 1802 ***DIctat*** (45:2): so printed (*Dictat meus animus*; Vulgate *Eructauit*); 1750's OCR garbles it.
- 1699 *Hermone*; 1698 *iordanensi* (lower-case i), as printed.
- Tight commas kept: 1638 *perem,Ioua,curato:*, 1660 *mei,mihi*, 1664 *bam,meus*, 1709 *incedo,hoste* (space before
  the comma, none after; written without the space before), 1732 *deiicis,anime*, 1817 *diue,in*, 1818
  *tatem,sceptrum*, 1840 *phrygiis,eamque*. Note *f* *76,9.*
- 1618 *celans.Tu* set tight: written *celans. #13 Tu* (the verse start needs the space).
- Words set tight, written with the space: 1623 *vitia opprimunt*, 1647 *nec eum libidini*, 1854 *in aduersis*.
  1720 and 1787 *caussam*, *caussa* (printed *causſ-*).
- 1640 *ne cunctare* (two words, as printed; vote *necunctare*).
- Stray marks, not written: 1611 a vertical mark between *imis* and *habenti*; 1631 one between *malum* and
  *cupiunt*; 1640 a small ornament after *cunctare.*; 1781 faint dots before *in*; 1873 a mark after *la*. They look
  like type furniture or dirt, not letters.
- 1830 *obliuiscare*: the first *i* is battered (looks *obll-*); written *obliuiscare*.
- 1792 *Cur*: the C is blotted.

### Paragraph indents and drop capitals

No indented text line on the three leaves. Indented title lines: 1677 *rum.*, `+ 666 0 900` *tutio.*, 1801
*institutio. Carmen amatorium.*, 1852 *Alamoth carmen.* Drop capitals: 1643 *BEatus* (41), 1678 *QVemadmodum* (42),
1719 *PAtrocinare* (43), 1739 *DEus* (44), 1802 *DIctat* (45), 1853 *DEus* (46).

### Footnotes

- 665 **a)** `mihi insultant.`: call before **de** (1632, 40:17 *qui a de me sic dicunt: oho, oho*). Added after upper
  col. 0.
- 665 **b)** `hoc fit persanato morbo.`: call before **laborantis** (1649, 41:4). Added after upper col. 1.
- 665 **c)** `composito gressu, in numerum.` (*in / numerum* joined): call before **numerose** (1689, 42:5). Added
  after lower col. 1.
- 666 **d)** `præsidium.`: call before **lucem** (1725, 43:3 *Mitte d lucem*). Added after col. 0.
- 667 **e)** `tuorum.` (its letter half lost in the gutter: *·)*): call before **regis** (1815, 45:6 *in hostium e
  regis*). Row 1835 rewritten.
- 667 **f)** `confer cum Psalm 76,9.` (*Pſalm*, no stop): call before **illo** (1867, 46:7 *citentur, f illo*). Added
  after col. 1.

Each note's letter is taken out of the text.

### G./L./H. marks and asterisks

No *G. … H.* marks on these leaves. **Asterisks with no note, taken out**: 1744 *\* ceterisque* (44:3), 1844
*\*Parentibus* (45:17), 1865 *\*Deo ei* (46:6).

### Rows lost, added, removed

- **Removed (3)**: 1693 (half of 1692's line), 1789 (667's running head), 1799 (45's summary, last line).
- **Added (11)**: notes a, b, c (`+ 665 0 900`, `+ 665 1 900–901`), `% se`, `% Pp` (665), *tutio.* (44's title, `+ 666
  0 900`), note d (`+ 666 0 901`), `% lanienæ` (`+ 666 1 900`), *Sela.* (46:12, `+ 667 1 900`), note f, `% Pp 2 PSAL.`
  (`+ 667 1 901–902`).
- **Rewritten**: 1835 (note e), 1692, 1708–1709, 1719, 1739–1742, 1755–1756, 1802 and most lines' letters.

### Wording doubts (1738 against 1750)

1750 has the same words line for line; only: 1747 *suis eis* (printed *suiseis*) / 1750 *sui eis*; 1751 *Iacobeos* /
1750 *Iacobaeos*; 1645 *liberauit* / 1750 *liberabit* (1738 clearly *liberauit*, kept). Nothing else beyond spelling.

### Omission check (against the KJV/BSB)

Checked 40:9–17, 41, 42, 43, 44, 45, 46 (KJV) against my reading: nothing lost, and the page lacks nothing the Hebrew
has. 46:11's *Selah* is the added row *Sela.*

### Uncertain readings (please look)

1. 1747 *neque suis eis* (printed *ſuiseis*; 1750 *sui eis*).
2. 1814 45:6's numeral printed like *5*.
3. 667 col. 0 numerals 45:10–13 lost in the gutter (placed by sense and 1750); 665 lower col. 0 42:4 not seen.
4. Stray marks at 1611, 1631, 1781, 1873 (taken as dirt or furniture).
5. 1655 *peribit?* (the query is heavy, like *?* with a dot; written *?*).

### Summary

277 rows written: 266 of the vote's 269 rows in my range (3 removed), 11 added. 215 of the kept rows changed from the
vote (verse numbers placed again, the OCR's letters, notes and catchwords rewritten).

## Reader 08: rows 1880–2154 (Psalm 47 – 53, 54's heading), leaves 668–670

I read every row on the whole page images (`1738-page-0668/0669/0670.jpg`), cut into column bands at 1.3× and zoomed
at 3–4× on doubtful letters, stops, numerals and the footnotes. 1750 (`sources/archive/1750/text.txt` lines
85030–85480) has **the same line breaks** as 1738 on these pages; I used its margin numerals only to confirm placings
(51:3–6); no word was taken from it. None of the 75 doubts falls on leaves 668–670.

### How 1738 sets these psalms

As readers 01–07 found: rule, centred *PSAL. XLVII.*, italic summary (2–5 lines, hanging indent), roman title (second
and later lines indented; 50's one-line title *Asaphi cantio.* centred), drop capital three lines high; prose in two
justified columns, no indents within a psalm. The margin prints **1 beside the title** in every psalm here. In 47, 48,
49, 51, 52, 53 the title alone is verse 1 (the drop-capital line is 2); in **50** the title and the opening clause
*DEus deorum … ad occasum.* together are verse 1 (the margin's 2 stands beside *ab ortu solis … Ex*, verse 2 *Ex Sione*).
Numerals: on the verso 668 and 670, col. 0's at the left edge (on 670 partly cut), col. 1's at the right; on the recto
669 col. 0's in the gutter (clear), col. 1's at the right edge, set half a line to a line low at the column's foot
(51:3–6).

### Leaves and what is on them

- **668** (p. 596, verso; running head *596 PSALMORVM Pſ. 47. 48. 49.*, not in the vote).
  - Col. 0: *PSAL. XLVII.* (`\c 47`, 1880), summary two lines (*Solomonis exhortatio ad Deum laudandum. Nationes cum
    Abrahamo coactæ.*; not in the vote); title 1881; rows 1882–1900 (47:2–10); rule, *PSAL. XLVIII.* (the vote's row
    1901 *sTai. XLVIII.*, **removed**, and **`\c 48` added** `+ 668 0 28` in its place); summary three lines (*Iouana
    magnificentia. Victor Dauid. Seruator missus. Ecclesiæ magnitudo, et splendor.*; rows 1902–1904, **removed**);
    title 1905–1906; rows 1908–1928 (48:2–10 *… laus per-*); 1907 and 1909 (drop-capital garbage *IK\. Ili UK*, *mi»*)
    **removed**. Note *g* added `+ 668 0 900`.
  - Col. 1: rows 1929–1938 (48:10 end – 14); rule, *PSAL. XLIX.* (`\c 49`, 1939); summary four lines (*Mortalium
    adhortatio ad verbum. Christi imago. Locupletum studia et casus. Cum Christo piorum exsuscitatio. Diues non timendus
    propter opes.*; rows 1940–1942, **removed**); title 1943; rows 1944–1976 (49:2–15 *… et*). Notes *h*, *i* added
    `+ 668 1 900–901`; catchword *eorum* added `+ 668 1 902` (`% eorum`).
- **669** (p. 597, recto; running head *Pſ. 49. 50. 51. LIBER II. 597*; the vote's row 1977 *Pf. 49- $0.51-*,
  **removed**).
  - Col. 0: rows 1978–1993 (49:15 end – 21); rule, *PSAL. L.* (`\c 50`, 1994); summary five lines (*Christi aduentus.
    … Impiorum abstinentia a sancto verbo.*; not in the vote); title 1995; rows 1996–2021 (50:1 *DEus* – 11).
  - Col. 1: rows 2022–2051 (50:12–23); rule, *PSAL. LI.* (`\c 51`, 2052); summary five lines (*Adulter Dauid, dolens,
    obsecrans iouanam clementiam. …*; not in the vote); title 2053–2055; rows 2056–2066 (51:2–6 *… in vitio*).
    Signature and catchword *Pp 3 … geni-* added `+ 669 1 900` (`% Pp 3 geni-`). No notes on 669.
- **670** (p. 598, verso; running head *598 PSALMORVM Pſ. 51. 52. 53. 54.*, not in the vote).
  - Col. 0: rows 2067–2100 (51:6 end – 20); rule, *PSAL. LII.* (`\c 52`, 2101; a brown stain before *PSAL.*, not a
    mark); summary two lines (*Prauitas Doeg. Ab impio pius addiscit. Proborum spes in iouana benignitate.*): its second
    line in the vote as `#1 Probontm spes …`, **row 2102, removed**; title 2103–2106; rows 2107–2111 (52:2–4 *Malum*).
    Notes *k*, *l* added `+ 670 0 900–901`.
  - Col. 1: rows 2112–2129 (52:4 end – 9); rule, *PSAL. LIII.* (the vote's `\c 2`, row 2130, **renumbered `\c 53`**);
    summary two lines (*Infidelium ingenia. Prædictum impiorum excidium. Seruator desideratus tandem.*; not in the
    vote); title 2131–2132; rows 2133–2152 (53:2–7). Notes *m*, *n* added `+ 670 1 900–901`, before 54's heading;
    rule, *PSAL. LIIII.* (`\c 54`, 2153), summary three lines (*Ad Iouam confugiens Dauid. … gratiarum actio.*; not in
    the vote); catchword *Præ-* flush right: row 2154 (`#1 Præ-`) **rewritten `% Præ-`** (54's title begins on 671,
    reader 09's).

**`\c` rows**: 47, 49, 50, 51, 52, 54 right where the page's *PSAL.* stands; **48 added** (`+ 668 0 28`, replacing the
removed heading row 1901); the vote's **`\c 2` = 53** (2130).

### Titles and verse numbers (1738's margin; against the KJV)

| Ps | Title (rows) | Verse 1 / 2 | 1738's numbers | Against the KJV |
|---|---|---|---|---|
| 47 | *Præcinenda Coranidarum cantio.* (1881) | 1 = title alone; 2 *Omnes* (1882) | 1–10 | n = KJV n−1 (4 *qui nobis ceteras* = KJV 3, 10 *Populorum* = 9) |
| 48 | *Coranidarum cantionis carmen. G. / secunda sabbati. H.* (1905–1906) | 1 = title alone; 2 *MAgnus* (1908) | 1–14 | 2–4 = KJV 1–3; **5 *Nam quum reges … trepidi,* = KJV 4–5**; 6 *tremore correpti* = KJV 6; 7–14 in step |
| 49 | *Præcinenda cantio Coranidarum.* (1943) | 1 = title alone; 2 *AVdite* (1944) | 1–21 | n = KJV n−1 throughout (9 *tanti est* = KJV 8, 10 *Iterumque* = 9, 16 *At meam* = 15, 21 *Homo* = 20) |
| 50 | *Asaphi cantio.* (1995) | **1 = title + *DEus … occasum.***; 2 *Ex Sione* (1998) | 1–23 | in step |
| 51 | *Præcinenda cantio Dauidis, quum / eum … vates, / congressum cum Bethsaba.* (2053–2055) | 1 = title alone; 2 *MIserere* (2056) | 1–20 | n = KJV n−1 (6 *Equidem in vitio* = KJV 5, 20 *Tunc* = 19) |
| 52 | *Præcinenda Dauidis institutio, / … / venisse ad Abimelechum.* (2103–2106) | 1 = title alone; 2 *QVid* (2107) | 1–9 | 2–6 = KJV 1–5; **7 *Quo viso … prauitate.* = KJV 6–7**; 8–9 in step |
| 53 | *Præcinendum ad Mahalat Dauidis / institutio.* (2131–2132) | 1 = title alone; 2 *COgitant* (2133) | 1–7 | n = KJV n−1 |

**Placed by sense within the line** (numeral beside the line, verse after a stop): 47:3, 4, 5, 6, 7, 9; 48:3, 4, 5,
6, 7, 8, 10–13; 49:4, 5, 7, 8, 10–15; 49:16, 17, 18, 19, 20, 21; 50:2, 3, 4, 6, 7, 8, 9, 10, 11, 13–16, 17, 18, 19, 21,
23; 51:3, 5, 6, 7, 10, 12–17, 19, 20; 52:3, 4, 5, 6, 7, 8; 53:3–7.

- **48:6** *tremore correpti* (1919): the numeral 6 stands beside *bati, trepidi, tremore correpti*; I put the verse
  after the wide space following *trepidi,* (KJV 6 *Fear took hold upon them*), so 5 holds KJV 4–5 in one sentence
  (*quum … processissent, simul ac … viderunt, attoniti, perturbati, trepidi*). The alternative, 6 at *simul ac vrbem*
  (KJV 5) two lines higher, would need the numeral two lines low; 7 and 8 stand on their own lines here. 1750 has the
  same line and numeral. Please look.
- **51:3–6** (669 col. 1's foot): the numerals sit a line low (3 beside *vitio … purga me.* for *Ablue* on the line
  above; 4 beside *umque … ob-* for *Nam meam*; 5 beside *caui … dictorum* for *In te*; 6 beside the catchword line for
  *Equidem in vitio*); placed by sense, the sequence (6 = KJV 5) and 1750, whose numerals 3, 4, 6 stand beside *xam.
  Ablue*, *Nam meam* and *tas adpareat. Equidem*.
- **53**: col. 1's numerals stand between lines (3 between *sunt … Deus* and *de cælo*, 4 between *ligiosus* and *tate*):
  placed at the stops (*Deus de cælo*, *Omnes pari*, *An ignorant*, *aliquando*, *Vtinam*).
- 670 col. 0's numerals partly cut at the left edge (*1 1*, *1 2*, *3 8*, *2 0* fragments); all match the sequence.

### Misprints and odd forms kept as printed

- 2124 ***olca*** (52:8, *quasi virens olca*): at 4× the letter after *l* is a *c* (no bar visible); 1750 *olea*. Kept
  *olca*; perhaps a worn *e*. Please look.
- 2127 ***in tua tam miti … nomine*** (52:9): clearly *tua*; 1750 *in tuo*. Kept (the agreement wants *tuo*).
- 2151 *Iacobei* (53:6; the *b* battered; 1750 *Iacobaei*); 1889 *Iacobeorum* (47:5), as reader 07's *Iacobeos*.
- 2082 *tuæ* (51:12): the *u* battered (looks *titæ*).
- 2135 *corrupti*: the final *i* has a mark like a grave or circumflex over it (zoomed 4×); written plain *corrupti*,
  taken for a battered dot. Please look.
- 1911 *Amœnus*; 1895 *Regnat* (vote *Regnet*); 2050 *diuinam* (vote *diuinatu*); 2143 *sumtores*; 1958 *redemtio*,
  1957 *emtionis*; 1925 *Sela.*, 1973 *lectantur. Sela.* (the stop after *lectantur* faint but there).
- 2107 *praue factis* (two words, as printed).
- Tight commas kept: 1928 *nomen,Deus,*, 1929 *terras,qui*, 1931 *Sion,exsultant*, 1935 *propugnaculum,notate*, 1938
  *piternus,perpetuo*, 1963 *perire,aliis*, 2011 *commonefacio,De-*, 2012 *us,Deus*, 2058 *misericordia,dele*, 2117
  *tabernaculo,exstirpabit*, 2143 *vesci,quem*; note *k* *esse,puram*.
- Words set tight, written with the space: 1883 *voce Deo*, 1910 *in vrbe Dei*, 1905 *Coranidarum cantionis*, 1931
  *exsultant Iudææ*, 1945 *omnes orbis*, 1958 *est cuiusque*, 2037 *ris cum eo: et cum*, 2108 *o ferox*.
- Spaces before colons and queries dropped (*Sionem :*, *incolæ :*, *inuocato :*, *ferox ?*).

### Paragraph indents and drop capitals

No indented text line on the three leaves. Indented title lines: 1906 *secunda sabbati. H.*, 2054–2055, 2104–2106,
2132 *institutio.*; 1995 *Asaphi cantio.* centred. Drop capitals: 1882 *Omnes* (O, rest lower case), 1908 *MAgnus*,
1944 *AVdite*, 1996 *DEus*, 2056 *MIserere*, 2107 *QVid*, 2133 *COgitant*.

### Footnotes

- 668 **g)** `quod verbis promissum erat a Deo, id re nobis præstitum est.`: call before **Qualia** (1922, 48:8). Added
  after col. 0.
- 668 **h)** `ciuitates.`: call after **Iudææ** (1931, 48:12 *Iudææ h puellæ*). The letter, in the call and the note,
  looks like an italic *b* (closed bowl); written *h* by sequence (g, h, i) as the italic *h* of this face. Added after
  col. 1.
- 668 **i)** `quum reuiuiscent mortui.`: call after **probi** (1976, 49:15 *probi i ad matutinum*). Added after col. 1.
- 670 **k)** `ostendit sapientiam esse,puram habere religiosamque mentem.`: call before **sapientiam** (2070, 51:7
  *culte k sapientiam*). Added after col. 0.
- 670 **l)** `a cæde et scelere.`: call after **me** (2086, 51:15 *Vindica me l a sanguine*). Added after col. 0.
- 670 **m)** `confer et Ps. 14, 4.` (*Pſ.*): call before **se** (2143, 53:5 *consumtores, m se Dei victu*). Added after
  col. 1.
- 670 **n)** `se ipsum adloquitur, vt et Ps, 55, 22.` (*Pſ,* the stop after it looks like a comma; written so):
  call after **membra** (2146, 53:6 *membra n tuorum*). Added after col. 1.

Each note's letter is taken out of the text. No notes on 669.

### G./L./H. marks and asterisks

**G. … H.** in 48's title: *Coranidarum cantionis carmen. G. / secunda sabbati. H.* (1905–1906), kept. **Asterisk
with no note, taken out**: 1952 *bus,\* circumstante* (49:6). 1886 *ceteras*, 1887 *nostris*: the vote's `*` were
the OCR's *s*.

### Rows lost, added, removed

- **Removed (11)**: 1901 (*PSAL. XLVIII.*, replaced by the added `\c 48`), 1902–1904 (48's summary), 1907, 1909
  (drop-capital garbage), 1940–1942 (49's summary), 1977 (669's running head), 2102 (52's summary, second line).
- **Added (10)**: `\c 48` (`+ 668 0 28`), notes g, h, i, k, l, m, n, `% eorum` (668), `% Pp 3 geni-` (669).
- **Rewritten**: 2130 `\c 2` → `\c 53`; 2154 `#1 Præ-` → `% Præ-`; 1937–1938 (the vote had *sempiternus* whole on
  1937; split back *sem-* / *piternus,perpetuo*); 2117 (*exstirpabit* lost by the vote); 1995 (*I Asaphi*); most lines'
  letters.

### Wording doubts (1738 against 1750)

1750 has the same words line for line, except: 2124 *olca* / 1750 *olea*; 2127 *in tua tam miti* / 1750 *in tuo*;
2151 *Iacobei* / 1750 *Iacobaei*; 1961 *Adparet* / 1750 *Apparet*, 1967 *adpellantes* / *appellantes*, 2066 *adpareat* /
*appareat* (spelling). Nothing else beyond spelling.

### Omission check (against the KJV/BSB)

Checked 47, 48, 49, 50, 51, 52, 53 verse by verse: nothing lost from my reading, and the page lacks nothing the Hebrew
has (*Selah* at 47:4, 48:8, 49:13, 15, 50:6, 52:3, 5 all printed *Sela*).

### Uncertain readings (please look)

1. 1919 48:6's start (*tremore correpti* vs *simul ac vrbem*).
2. 2124 *olca* (1750 *olea*).
3. 2135 the mark over *corrupti*'s last *i*.
4. 668 note letter *h* printed like *b*.
5. Note *n* *Ps,* (comma or stop after *Pſ*).

### Summary

274 rows written: 264 of the vote's 275 rows in my range (11 removed), 10 added. 215 of the kept rows changed from the
vote (verse numbers placed again, the OCR's letters, `\c 53`, the catchword).

## Reader 09: rows 2155–2417 (Psalm 54's title – 60:6), leaves 671–673

I read every row on the whole page images (`1738-page-0671/0672/0673.jpg`), cut into column bands at 1.3× and zoomed
at 2.5–8× on doubtful letters, stops, numerals and the footnotes. 1750 (`sources/archive/1750/text.txt` lines
85450–85930) has nearly the same line breaks; I used its numerals only to confirm placings; no word taken from it. None
of the 75 doubts falls on leaves 671–673.

### How 1738 sets these psalms

As readers 01–08 found: rule, centred *PSAL. LV.*, italic summary (3–4 lines, hanging indent), roman title (second and
later lines indented), drop capital two or three lines high; prose in two justified columns, no indents within a
psalm. The margin prints **1 beside the title's first line in every psalm here** (54–60), and in every one the title
alone is verse 1 (the drop-capital line is 2). Numerals: on the recto 671 and 673 col. 0's in the gutter (clear),
col. 1's at the right edge; on the verso 672 col. 0's at the left edge (partly cut: *2*, *3*, *4*), col. 1's at the
right.

### Leaves and what is on them

- **671** (p. 599, recto; running head *Pſ. 54. 55. 56. LIBER II. 599*, not in the vote).
  - Col. 0: 54's title (2155–2158; its heading and summary on 670, reader 08's `\c 54`); 54:2–7 (2159–2174); rule,
    *PSAL. LV.* (`\c 55`, 2175); summary four lines (*Dauid ad Iouam contra hostes vrgentes. Contra Iudæos precatio.
    Proditor amicus. Rerum omnium gubernator Deus. Impii qui finis.*): its lines 2–4 in the vote as rows 2176–2178,
    **removed**; title 2179–2180; 55:2–9 (2181–2199). Row 2200 (the footnotes' line, OCR garbage) **removed**: the
    notes o–s all have their calls in col. 1 and are added there.
  - Col. 1: 55:9 end – 23 (2201–2241); rule, *PSAL. LVI.* (`\c 56`, 2242); summary three lines (*Ad Iouam Dauid. Ab
    hostibus Dauidis discrimen. Sauli artes, et fraus. Celebratus a Dauide Ioua.*; not in the vote); title's first
    line 2243; notes o–s added `+ 671 1 900–904`; signature and catchword *P p 4 … muta*: row 2244 rewritten
    `% P p 4 muta`.
- **672** (p. 600, verso; running head *600 PSALMORVM Pſ. 56. 57. 58.*; the vote's row 2288 *?r.^.-y.;9.* (col. 1
  line 3), **removed**).
  - Col. 0: 56's title end (2245–2247); 56:2–14 (2248–2279); rule, *PSAL. LVII.* (`\c 57`, 2280); summary three lines
    (*Dauidis angustiæ, preces pro euasione. Hostium atrocitas. Iouana vis imploratur. Laudes ad Iouam bene
    merentem.*; not in the vote); title 2281–2283; 57:2 (2284–2286). Notes: row 2287 (the footnotes' first line, OCR
    garbage) **rewritten as note t**, whole: its second half *Vide animaduersa in Psalmo 138.* stands on the same
    printed line, at the right, and was the vote's row 2330 (col. 1 line 99), **removed**. Note u added `+ 672 0 900`.
  - Col. 1: 57:2 end – 12 (2289–2316); rule, *PSAL. LVIII.* (`\c 58`, 2317); summary four lines (*Adsentatorum
    pernicies. Qui finis adsentantium. Vindictam in istos implorat adflictus. Piorum gaudia, impiorum ærumnis.*; not in
    the vote); **title lost by the vote**, added `+ 672 1 900–901` (*Præcinendum ne corrumpe Daui- / dis
    segmentum.*); 58:2–6 (2318–2329); catchword *in* (no signature) added `+ 672 1 902` (`% in`). No notes in col. 1.
- **673** (p. 601, recto; running head *Pſ. 58. 59. 60. LIBER II. 601*, not in the vote).
  - Col. 0: 58:6 end – 11 (2331–2344); rule, *PSAL. LIX.* (`\c 59`, 2345); summary three lines (*In discrimine Dauid
    ad Iouam. Hostium rabies. Dauidis candor. Spes in Ioua certa. In hostes dissipandos preces.*; not in the vote);
    title 2346–2349; 59:2–12 (2350–2373). **The line *strepunt, vt canes, vrbemque cir-* (59:8) was lost from col. 0:
    the vote joined it to col. 1's row 2408** (*ttrepunt, vt canes, vrbemque cit- hanc impressionibus" concussisti.*);
    split back: col. 0's line added `+ 673 0 900` after 2365; 2408 is now col. 1's line alone. Notes x, y added
    `+ 673 0 901–902`.
  - Col. 1: 59:12 end – 19 (2374–2396); rule, *PSAL. LX.* (`\c 60`, 2397); summary four lines (*Ad Iouam gratiarum
    actio. Populus propter peccata multatus, ad frugem rediens, confirmatus. Victoriæ spes. Iouanæ promissionis
    constantia.*; not in the vote); title 2398–2404; 60:2–6 (2405–2416); signature and catchword *P p 5 … che-*: row
    2417 rewritten `% P p 5 che-`.

**`\c` rows**: 55, 56, 57, 58, 59, 60 all right where the page's *PSAL.* stands; nothing added or renumbered.

### Titles and verse numbers (1738's margin; against the KJV)

| Ps | Title (rows) | Verse 1 / 2 | 1738's numbers | Against the KJV |
|---|---|---|---|---|
| 54 | *Præcinenda fidibus Dauidis institu- / tio, quum Ziphæi … / latitare.* (2155–2158) | 1 = title alone; 2 *DEus* (2159) | 1–7 | 2–4 = KJV 1–3; **5 *En Deus … aduersariis.* = KJV 4–5a; 6 *Eos tu … celebrans:* = KJV 5b–6**; 7 = KJV 7 |
| 55 | *Præcinenda fidibus Dauidis insti- / tutio.* (2179–2180) | 1 = title alone; 2 *AVsculta* (2181) | 1–23 | 2–5 = KJV 1–4; **6 *timor … euolarem.* = KJV 5–6**; 7–23 in step (7 *Equidem* = KJV 7) |
| 56 | *Præcinendum de columba procul / muta Dauidis segmentum, / … cepissent.* (2243, 2245–2247; across 671/672) | 1 = title alone; 2 *MIserere* (2248) | 1–14 | n = KJV n−1 |
| 57 | *Præcinendum ne corrumpe Daui- / dis segmentum, quum Saulum / fugeret in spelunca.* (2281–2283) | 1 = title alone; 2 *MIserere* (2284) | 1–12 | n = KJV n−1 |
| 58 | *Præcinendum ne corrumpe Daui- / dis segmentum.* (added, `+ 672 1 900–901`) | 1 = title alone; 2 *VEre* (2318) | 1–11 | 2–4 = KJV 1–3; **5 *Venenum … periti.* = KJV 4–5**; 6–11 in step |
| 59 | *Præcinendum ne corrumpe Daui- / … caussa.* (2346–2349) | 1 = title alone; 2 *DEfende* (2350) | 1–19 | 2–4 = KJV 1–3; **5 *Nullo meo vitio … parant.* = KJV 4a; 6 *Tu vero age … armipotens.* = KJV 4b–5a; 7 *Deus Israelitarum … Sela.* = KJV 5b**; 8–19 = KJV 6–17 |
| 60 | *Præcinendum ad rosam, oraculum, / … / millia.* (2398–2404; the Hebrew's 1–2) | 1 = title alone; 2 *DEus* (2405) | 1–6 (on these leaves) | 2–4 = KJV 1–3; **5 *Præsta … exoratus.* = KJV 4–5**; 6 *Promittit* = KJV 6 (continues on 674) |

**Placed by sense within the line** (numeral beside the line, verse after a stop and a wider space): 54:3, 5; 55:3,
4, 5, 7, 8, 9, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23; 56:3, 4, 5, 6, 8, 10, 11, 12, 13, 14; 57:3, 4, 5, 6, 7,
10, 11, 12; 58:3, 4, 5, 6, 7, 8, 9, 10, 11; 59:3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19; 60:3, 4, 5, 6.

- **55:10** at *quæ eam per muros* (numeral beside that line; KJV 10 *Day and night they go about it*); **55:11** at
  *versatur inhumanitas* (KJV 11 *Wickedness is in the midst thereof*); **55:18** at *vitamque* (the line's end).
- **59:9** at *et heu qualia* (the 9 beside *cumeunt, et heu*, after the wide space); **59:12** at *Deo erga me*
  (after *meo,* and a wide space; 1750 *meo. Deo*).
- **60:4–5**: the numerals stand between lines (4 between *nim. Tuos …* and *vinum bibere*, 5 between *vinum …
  Præsta* and *tui metuentibus*); placed at *Tuos duriter* (KJV 3) and *Præsta* (KJV 4).
- 672 col. 0's numerals cut at the left edge (*2*, *3*, *4* fragments); all match the sequence and 1750's.

### Misprints and odd forms kept as printed

- 2193 ***vt eolumba,qui-*** (55:6): at 3× the first letter has the bar of an *e* (note s prints *columba* with a
  clear *c*); kept *eolumba*. Please look.
- 2362 ***vindicantes gentes*** (59:7): clear at 2.5×; 1750 *vindicandas*. Kept (the sense wants *vindicandas*).
- 2236 ***béfactari*** (55:22, *la-/béfactari*): an acute over the *e*, clear at 4×; kept, like reader 04's
  *Attóllite*.
- 2304 *cauant ante me scrobem in quam* (57:7): no comma after *scrobem* (a wide space only; 1750 *scrobem, in quam*).
- 2349 *caussa*; 2384 *Iacobidas* (vote *Iacobides*); 2263 *Deiice* (vote *Delice*); 2277 *a casu sic* (vote *ile*);
  2267 *tuum sacculum* (vote *tium*); 2261, 2355 *Coeunt*, *coeuntes* (no diaeresis seen).
- Battered letters written whole: 2205 *humanitas* (the *t* barely printed: *humani as*), 2216 *eos* (the *o* broken,
  looks *ecs*; vote and 1750 *cos*), 2221 *exaudiet* (*t* broken), 2189 *santes* (*t* battered), 2160 *patrocina-*,
  2173 *eripueris*, 2167 *vitam* (the *t* short).
- Tight commas kept: 2193 *columba,qui-*, 2227 *tatio,quique*, 2249 *homines,adsidue*, 2274 *Deus,vota*, 2325
  *habent,quale*, 2349 *rent,eius*, 2383 *redige,vt*, 2410 *tractasti,tætrum*; note s *columba,præ*.
- Words set tight, written with the space: 2156 *Ziphæi Saulo*, 2217 *habitatione scelera*, 2222 *tutabitur a*, 2224
  *mihi adsunt*, 2229 *eo pacati*, 2238 *fraudulenti ad*, 2248 and 2284 *MIserere mei*, 2293 *defendat ab*, 2311
  *lebrabo te*, 2312 *te apud*, 2313 *clementia ad*, 2318 *VEre ne*, 2320 *Immo et*, 2323 *ab vtero*, 2331 *in
  ipsorum*, 2376 *agita eos tua vi*, 2384 *se inter*, 2394 *qui Deus*, 2398 *ad rosam*.
- 2399 *docendum;* a semicolon (zoomed 4×; 1750 *docendum :*).

### Paragraph indents and drop capitals

No indented text line on the three leaves. Indented title lines (second and later): 2156–2158, 2180, 2245–2247 (56's
title runs from 671 col. 1's foot to 672's top, its continuation indented), 2282–2283, `+ 672 1 901`, 2347–2349,
2399–2404. Drop capitals: 2159 *DEus*, 2181 *AVsculta*, 2248 *MIserere*, 2284 *MIserere*, 2318 *VEre*, 2350
*DEfende*, 2405 *DEus*.

### Footnotes

- 671 **o)** `adludit ad exscidium Dathanis et Abirami.`: call before **viui** (2215, 55:15 *mors: o viui
  descendant*). Added after col. 1.
- 671 **p)** `Deus mihi pro multis adest.`: call before **tam** (2223, 55:18 *oppugnatoribus: p tam multi*).
- 671 **q)** `mihi.`: call before **qui** (2229, 55:20 *fert, q qui erant cum eo*; the note glosses *eo*).
- 671 **r)** `se ipsum adloquitur.`: call before **Reiice** (2233, 55:22).
- 671 **s)** `de ipso Dauide, qui inter extraneo, tam-/quam columba,præ metu obmutescebat.`: call after
  **Præcinendum** (2243, 56's title). Written as one row, *tamquam* joined. ***extraneo ,***: the *s* did not print (a
  faint trace in the space before the comma, 5×); written *extraneo,* as printed. Please look.
- 672 **t)** `Stabit Deus promissis, idque laudabo. Vide animaduersa in Psalmo 138.` (*Pſalmo*): call before **In**
  (2254, 56:5 *confido. t In Deo promissa*). The stop after *laudabo* zoomed 8×: a round dot with a short tail;
  written as a stop (a capital *V* follows). In col. 0 (row 2287).
- 672 **u)** `memor esto mearum lacrimarum.`: call before **refer** (2266, 56:9 *habes, u refer*). Its stop the same
  shape as t's. Added after col. 0.
- 673 **x)** `pereant ætate immatura, vt si carnes ex olla extrahantur semicrudæ.`: call before **Ac** (2336, 58:9).
  The letter, in call and note, is an italic *x* like an asterisk. Added after col. 0.
- 673 **y)** `ignem, qui fieri solet ex spinis.`: call after **ollæ** (2337, 58:9 *ollæ y spinas*). Added after
  col. 0.

Each note's letter is taken out of the text. No notes in 672 col. 1 or 673 col. 1.

### G./L./H. marks and asterisks

No *G.*, *L.*, *H.* on these leaves. **Asterisks with no note, taken out**: 2163 *\* Nam hostes* (54:4), 2166
*succurrit: \* Dominus* (54:5; faint, at 3×), 2369 *omnes. \* Tibi* (59:11), 2412 *signum, \* ad arcus* (60:5). The
vote's `*` in 2233 (*\* Reiice*), 2243 (*\* de columba*), 2336 (*\* Ac*) were the calls r, s, x.

### Rows lost, added, removed

- **Removed (6)**: 2176–2178 (55's summary, lines 2–4), 2200 (671's footnote line, garbage; the notes added in col.
  1), 2288 (672's running head), 2330 (672's footnote line's second half, now in note t).
- **Added (12)**: notes o, p, q, r, s (`+ 671 1 900–904`), u (`+ 672 0 900`), x, y (`+ 673 0 901–902`); 58's title,
  two lines (`+ 672 1 900–901`); catchword `% in` (`+ 672 1 902`); 59:8's line *strepunt, vt canes, vrbemque cir-*
  (`+ 673 0 900`).
- **Rewritten**: 2244 → `% P p 4 muta`; 2287 → note t; 2417 → `% P p 5 che-`; 2408 split (col. 0's half moved to the
  added row); most lines' letters and every verse number.

### Wording doubts (1738 against 1750)

1750 has the same words line for line, except: 2362 *vindicantes* / 1750 *vindicandas*; 2193 *eolumba* / 1750
*columba*; 2304 *scrobem in quam* / 1750 *scrobem, in quam* (punctuation). Otherwise spelling and stops only.

### Omission check (against the KJV/BSB)

Checked 54–59 and 60:1–6 verse by verse: nothing lost from my reading, and the page lacks nothing the Hebrew has.
*Selah*: 54:3 (1738's 5, *Sela.*), 55:7, 19, 57:3, 6, 59:5, 13 all printed *Sela*; 60:4's *Selah* is not on 673
(the column ends at 60:6 *diuidam Si-*; reader 10 to check on 674).

### Uncertain readings (please look)

1. 2193 *eolumba* (e or c).
2. Note s *extraneo,* (unprinted *s*).
3. Stops after *laudabo* (note t), *lacrimarum* (note u) and 2415 *ratus.* (a dot with a short tail each; written as
   stops; 1750 *ratus.*).
4. 2236 the acute on *béfactari*.
5. 55:10–11 and 60:4–5 placings (numerals between lines).
6. A stray dot before *Tu regionem* (2407), above the line; taken for show-through, not a call.

### Summary

269 rows written: 257 of the vote's 263 rows in my range (6 removed), 12 added. 205 of the kept rows changed from the
vote (verse numbers placed again, the OCR's letters, the notes and catchwords, the split of 2408).

## Reader 10: rows 2418–2682 (Psalm 60:6 end – 68:9), leaves 674–676

I read every row on the whole page images (`1738-page-0674/0675/0676.jpg`), cut into column bands at 1.5× and zoomed
at 3–4× on doubtful letters, stops, numerals and the footnotes. 1750 (`sources/archive/1750/text.txt` lines
~85925–86560) checked for a few words only (*Idumum*, *eluacrum*, *fecundas*, *mirificus*, *Ieremiae*: same as
1738); no word taken from it. None of the 75 doubts falls on leaves 674–676.

### How 1738 sets these psalms

As readers 01–09 found: rule, centred *PSAL. LXI.*, italic summary (2–6 lines, hanging indent), roman title (later
lines indented), drop capital three lines high; prose in two justified columns, no indents within a psalm. *Sela* runs
on inside the prose. Numerals: on the verso 674 and 676, col. 0's at the left edge, col. 1's at the right; on the recto
675, col. 0's in the gutter (clear, but those of Ps 64 set half a line low, between lines), col. 1's at the right.

### Leaves and what is on them

- **674** (p. 602, verso; running head *602 PSALMORVM Pſ. 60. 61. 62. 63.*, not in the vote).
  - Col. 0: 60:6 end – 11 (2418–2434); rule, *PSAL. LXI.* (`\c 61`, 2435); summary three lines (*Inuocatus a Dauide
    Ioua. Discrimen imminens. Perpetuum Dauidis, atque Christi regnum. Vota gratiarum actionis.*; not in the vote);
    title 2436; 61:2–9 (2437–2454); rule, *PSAL. LXII.* (`\c 62`, 2455); summary three lines (*Quanta in Ioua sit
    nobis consolatio. Cohortatio ad colendum Iouam. Dei quum potentia, tum clementia mira.*; not in the vote); title
    2456–2457. Notes z, a, b, c (all four calls in col. 0) after col. 0: 2458 → z, 2505 → a, 2459 → b, c added.
  - Col. 1: 62:2–13 (2460–2493); rule, *PSAL. LXIII.* (`\c 63`, 2494); summary four lines (*In solitudine David,
    exsul, profugus, ad suos regredi cupiens. Iouana sanctitas immensa. Eius excogitatio suauis. Proximum inimicorum
    excidium.*; not in the vote); title 2495–2496; 63:2–4 (2497–2503); catchword *man-* (row 2504, vote `#2 man`) →
    `% man-` (675 opens with *mansuetudo*, whole).
- **675** (p. 603, recto; running head *Pſ. 63. 64. 65. LIBER II. 603*, not in the vote).
  - Col. 0: 63:4 end – 12 (2506–2525); rule, *PSAL. LXIIII.* (`\c 64`, 2526); summary two lines (*Contra virulentos
    precatio. Detractorum ingenia. Non remota eorumdem ruina.*; not in the vote); title 2527; 64:2–11 (2528–2551).
    Note d added `+ 675 0 900`.
  - Col. 1: 64:11 end (2552–2553); rule, *PSAL. LXV.* (`\c 65`, 2554); summary three lines (*Ad Iouam Dauidis
    gratiarum actio. Populi solatium post calamitates. A Deo fecundatur, et attenuatur solum.*): its last line was the
    vote's row 2555 (`#1 secundatur , et attenuaturfolum.`), **removed**; title 2556; 65:2–14 (2557–2589); rule,
    *PSAL. LXVI.* (`\c 66`, 2590); summary four lines (*Ad omnes mortales Dauid vti celebretur Ioua. Formidabilis
    impio Dei virtus. Ad populum adhortatio quo laudetur Deus. Ad gratias agendas hostia.*; not in the vote);
    catchword *Præ-* added `+ 675 1 900`. No notes in col. 1.
- **676** (p. 604, verso; running head *604 PSALMORVM Pſ. 66. 67. 68.*, not in the vote).
  - Col. 0: 66's title (2591; its heading and summary on 675), 66:1–20 (2592–2636); rule, *PSAL. LXVII.* (`\c 67`,
    2637); summary two lines (*Dauid populi nomine ad Iouam. Expetita iouani regni amplitudo.*; not in the vote).
    Notes e (2638 rewritten) and f (added) after col. 0.
  - Col. 1: 67's title (2639–2642), 67:2–8 (2643–2658); rule, *PSAL. LXVIII.* (`\c 68`, 2659); summary six lines
    (*In prepotentes hostes victoriæ Dauidis. … Laudandus Ioua.*; not in the vote); title 2660; 68:2–9 (2661–2681,
    ending *ad illius sinaien-*); notes g (2682 rewritten) and h (added); catchword *sis* added `+ 676 1 902` (677
    opens *sis Dei præsentiam*, row 2683: reader 11's).

**`\c` rows**: 61–68 all right where the page's *PSAL.* stands; nothing added or renumbered.

### Titles and verse numbers (1738's margin; against the KJV)

| Ps | Title (rows) | Verse 1 / 2 | 1738's numbers | Against the KJV |
|---|---|---|---|---|
| 60 (end) | — | — | 7–11 on 674 | **7 *Meus est* = KJV 7; 8 *Moabus* = KJV 8; 9 *Quis me … copiis?* = KJV 9–10; 10 *Fer nobis* = KJV 11; 11 *Per Deum* = KJV 12** |
| 61 | *Præcinendum fidibus Dauidis.* (2436) | 1 = title alone; 2 *EXaudi* | 1–9 | n = KJV n−1 |
| 62 | *Præcinenda Ieduthuni cantio Da- / uidis.* (2456–2457) | 1 = title alone; 2 *SAne* | 1–13 | n = KJV n−1 |
| 63 | *Dauidis cantio, quum esset in sil- / uis Iudææ. 1 Reg. 23, 14.* (2495–2496) | 1 = title alone; 2 *DEus* | 1–12 | n = KJV n−1 (4 printed **3**, see below) |
| 64 | *Præcinenda Dauidis cantio.* (2527) | 1 = title alone; 2 *EXaudi* | 1–11 | n = KJV n−1 |
| 65 | *Præcinenda Dauidis cantio musica.* (2556) | 1 = title alone; 2 *TIbi* | 1–14 | n = KJV n−1 |
| 66 | *Præcinendum carmen musicum.* (2591) | **title and *SOnate Deum totus orbis:* together verse 1** (the 1 beside the title, the 2 beside *Cantate*) | 1–20 | in step with the KJV (1 = KJV 1) |
| 67 | *Præcinenda fidibus cantio musica, / G. carmen Ieremiæ et Hezechie- / lis, … / profecturi, H.* (2639–2642) | 1 = title alone; 2 *DEus* | 1–8 | n = KJV n−1 |
| 68 | *Præcinenda Dauidis cantio musica.* (2660) | 1 = title alone; 2 *EXsurget* | 1–9 on 676 (continues on 677) | n = KJV n−1 so far: 2 = KJV 1 … 8 *Deus, quum tuo populo … incederes: Sela.* = KJV 7; 9 *Terra contremiscebat* = KJV 8. KJV has 35 verses: reader 11 to carry on from 9 |

**60 continues reader 09's numbering**: his last start was 60:6 *Promittit*; 674's margin prints 7, 8, 9, 10, 11, so
1738's 60 has 11 verses (KJV 12): 9 holds KJV 9–10 (*Quis me … quis perducet … quum tu nos … reieceris …*).

**Placed by sense within the line** (numeral beside the line, verse after a stop and a wider space): 60:7, 8, 10, 11;
61:3, 4, 5, 6, 8, 9; 62:3, 4, 5, 10, 11, 12, 13 (and 8, 9); 63:3, 4, 5, 6, 8, 9, 11; 64:3–11; 65:4, 6, 8, 11, 12, 13,
14; 66:4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 16, 17, 18, 19; 67:3, 4, 5, 6, 7, 8; 68:3, 4, 5, 6, 7, 9.

- **60:8** at *Moabus* (the 8 beside *est imperium: a Moabus*; KJV 8 *Moab is my washpot*).
- **61:8** at *Habitet* (the 8 beside *anni perpetuentur sæculis. Habi-*; KJV 7 *He shall abide before God*).
- **63:3–4**: both numerals print **3**, set half a line low: the first between *Te quasi in fano* and *contemplor*, the
  second between *Te, cuius* and the catchword *man-*. The second is a misprint for 4 (675 goes on 5, 6 …); written
  `#4` at *Te, cuius* (KJV 3 *Because thy lovingkindness is better than life*). Please look (674, col. 1 foot).
- **63:7** at *Quandocumque* and **63:8** at *Nam*, **63:10** at *Qui vero*: each numeral beside the following line,
  which opens mid-word or mid-clause; the verse begins at the sense break on the line above.
- **63:11** at *ferrique mucrone* (the 11 beside *que mucrone trucidati*; the line opens mid-word, so the verse begins
  at *ferri-* on the line above; KJV 10 *They shall fall by the sword: they shall be a portion for foxes*). The vote
  had a verse at *eamdem*.
- **64**: all numerals 3–11 stand between lines (half a line low); placed at *Subtrahe* (KJV 2), *Qui suas* (3), *Vt ex
  occulto* (4), *Confirmant* (5), *Comminiscuntur* (6), *Sed eo* (7), *Adeo vt* (8), *Quo viso* (9), *Tum* (10). The
  10 and 11 are partly in the gutter (*o*, *1*).
- **65:9** at *Cuius prodigia* (KJV 8 *They also that dwell in the uttermost parts are afraid at thy tokens*).
- **66:12** at *Homines* (the 12 beside *laterum adfecisti. Homines im-*; *laterum* ends 11, KJV 11 *laidst affliction
  upon our loins*); **66:14** at *quæ labiis* (beside *mea tibi vota persoluturus, quæ*; KJV 14 *Which my lips have
  uttered*); **66:16** at *Adeste* (*Sela.* ends 15).
- **68:9** at *Terra* (*Sela.* at the line's start ends 8).

### Misprints and odd forms kept as printed

- 2423 *ad Idumum iaciam* (60:8; 1750 the same) beside 2427 *ad Idumæum*; kept *Idumum*. *eluacrum* (1750 the same).
- 2681 *ad illius sinaien-* / catchword *sis*: lower-case long s (*ſinaien-*), written *sinaien-*.
- 2449 *adiice*; 2441 *peruehe*; 2501 *in fano* (f with its bar, *fano* = temple); 2583 *fecundas* (f clear at 3×; 1750
  *fecundas*; the vote *secundas*); 2513 *Quan-/documque*; 2601 *quam sit … natura mirificus* (1750 the same).
- 2474 *meum* (battered, looks *metim*), 2485 *leuiores* (*u* broken), 2432 *fortia* (*t* battered): written whole.
- 2561 *vitiorum*: a slanted dot over the first *i* (looks like a grave at 4×); taken as the i's dot, not an accent.
- 2452 *custodia. Ita*: the stop is faint and low (4×); written as a stop.
- Tight commas kept: 2419 *Gaaladus,me-*, 2588 *obductæ,hilari*.
- Words set tight, written with the space: 2418 *Sochotha di-*, 2428 *quum tu nos*, 2436 *fidibus Dauidis*, 2493 *suo
  quemque*, 2501 *Te quasi*, 2508 *manus in tuo*, 2511 *te ore*, 2535 *in homines*, 2547 *linguis hæsitent*, 2549
  *omnes Dei*, 2612 *stros labare*, 2664 *ille disiiciet*, 2666 *ibunt impii*.
- 2596 *tua facta? tibi*: the question mark small, as printed.
- 2652 *ras, Sela.* a comma before *Sela* (4×), as 2481 *fiducia, Sela.*

### Paragraph indents and drop capitals

No indented text line on the three leaves. Indented title lines: 2496, 2457, 2640–2642. Drop capitals: 2437
*EXaudi*, 2460 *SAne*, 2497 *DEus*, 2528 *EXaudi*, 2557 *TIbi*, 2592 *SOnate*, 2643 *DEus*, 2661 *EXsurget*.

### Footnotes

- 674 **z)** `Galaaditæ, Manassenses.`: call (an italic *z*, the vote's `*`) before **Gaaladus** (2419, 60:7).
- 674 **a)** `Moabitas et Idumæos ad infimam redigam seruitutem.`: call before **Moabus** (2422, 60:8). The note runs
  across both columns' feet (*… redigam ser- / uitutem.*); written whole. A mark in the gutter fold between *Idumæos*
  and *ad* is the binding, not type.
- 674 **b)** `vide Ps. 63.` (*Pſ.*): call before **ex** (2439, 61:3 *qui te b ex vltimis*; the call blotted).
- 674 **c)** `hoc est, meæ.`: call before **regis** (2449, 61:7 *ætati c regis*).
- 675 **d)** `quem qui colunt. Quem enim colunt homines, per eumdem iurare solent.`: call before **per** (2522, 63:12
  *lætabitur, d per quem*). Added after col. 0.
- 676 **e)** `Exitus ex Aegypto.`: call before **Mare** (2603, 66:6).
- 676 **f)** `graui.`: call before **laterum** (2616, 66:11 *cruciatu f laterum*).
- 676 **g)** `vide huius Psalmi declarationem.`: call in the margin before the drop capital **EXsurget** (2661, 68:2),
  printed `*g`.
- 676 **h)** `vide Psal. 113. 8.` (*Pſal.*; the reference on the notes' second line, at the left): call before
  **solitarios** (2674, 68:7 *qui h soli-*).

Notes z–c set after 674 col. 0 (all calls there); note d after 675 col. 0; e, f after 676 col. 0; g, h after 676 col.
1. Each letter taken out of the text.

### G./L./H. marks and asterisks

- 67's title: *G. carmen Ieremiæ et Hezechielis, captiui populi, quum essent profecturi, H.* (2640–2642), kept.
- **Asterisks with no note, taken out**: 2465 *\* Quousque* (62:4), 2536 *figant, \* nihil* (64:5), 2661 the `*` beside
  note g's call before *EXsurget* (68:2).

### Rows lost, added, removed

- **Removed (1)**: 2555 (65's summary, last line).
- **Added (6)**: note c (`+ 674 0 903`), note d (`+ 675 0 900`), note f (`+ 676 0 901`), note h (`+ 676 1 901`);
  catchwords `% Præ-` (`+ 675 1 900`) and `% sis` (`+ 676 1 902`).
- **Rewritten / moved**: 2458 → note z, 2505 (the vote's col. 1 half of the notes' first line) → note a, moved to 674
  col. 0's notes; 2459 → note b; 2504 → `% man-`; 2638 → note e; 2682 → note g. Every verse number re-placed (the
  vote's numbers were 1738's minus one or two throughout).

### Wording doubts

None of substance. 1750 matches where checked (*Idumum*, *eluacrum*, *fecundas*, *mirificus*, *Ieremiae*,
*proterente*). The vote's *secundas* (2583) and *perpendenr* (2550) were OCR errors.

### Omission check (against the KJV/BSB)

Each verse checked against the KJV: 60:7–12 (KJV 9–10 as one verse), 61:1–8, 62:1–12, 63:1–11, 64:1–10, 65:1–13,
66:1–20, 67:1–7, 68:1–8 all present; nothing lost by my reading or by the page.

### Uncertain, for Claude to check on the page

- 674 col. 1 foot: the second **3** (63:4, written `#4`); and *man-* taken as a catchword, not text.
- 675 col. 0: 64's numerals half a line low (placings above), and 63:11 at *ferrique* (vote: at *eamdem*).
- 66: title and *SOnate* together verse 1 (no numeral beside *SOnate*).
- 2452 the faint stop after *custodia*; 2561 the mark over *vitiorum*.

### Summary

270 rows written (264 of the vote's 265; 6 added); 209 changed from the vote; 1 removed (2555).

## Reader 11: rows 2683–2967 (Psalm 68:9 end – 72:14), leaves 677–679

I read every row on the whole page images (`1738-page-0677/0678/0679.jpg`), cut into column bands at full size and
zoomed at 2–6× on doubtful letters, stops, numerals, calls and the footnotes. 1750 (`sources/archive/1750/text.txt`
lines ~86400–86810) checked for a few words only; no word taken from it. None of the 75 doubts falls on leaves 677–679.

### How 1738 sets these psalms

As readers 01–10 found: rule, centred *PSAL. LXIX.*, italic summary (3–5 lines, hanging indent), roman title (later
lines indented), drop capital two to three lines high; prose in two justified columns, no indents within a psalm.
*Sela* runs on inside the prose. Numerals: on the recto 677 and 679, col. 0's in the gutter (legible), col. 1's at the
right; on the verso 678, col. 0's at the left edge, col. 1's at the right edge. On 679 col. 0 from 71:14 on, and at
the head of Ps 69 (677 col. 1), the numerals stand half a line low, between lines.

### Leaves and what is on them

- **677** (p. 605, recto; running head *Pſ. 68. 69. LIBER II. 605*, not in the vote).
  - Col. 0: 68:9 end – 68:28 (2683–2732; opens *sis Dei præsentiam*, the end of reader 10's *sinaien-*). Note i after
    col. 0 (2733 rewritten).
  - Col. 1: 68:28 end – 37 (2735–2757); rule, *PSAL. LXIX.* (`\c 69`, 2758); summary five lines (*Lamentans Dauid ab
    hoste vexatus. … Christi regnum.*; not in the vote); title 2759; 69:2–7 (2760–2776); notes k, l (added), m (2734,
    moved from col. 0); catchword *adfi-* (2777 → `% adfi-`).
- **678** (p. 606, verso; running head *606 PSALMORVM Pſ. 69. 70.*): the vote's row 2778 (`*c<S`, line 1) is the
  running head's garbage, **removed**. No footnotes on this page.
  - Col. 0: 69:7 end – 28 (2779–2829).
  - Col. 1: 69:28 end – 37 (2830–2850); rule, *PSAL. LXX.* (`\c 70`, 2851); summary three lines (*Subsidium a Deo
    postulatum in hostes. Fidelium quanta gaudia ex Dauidis absolutione.*; not in the vote); title 2852–2854; 70:2–6
    (2855–2868); rule, *PSAL. LXXI.* (`\c 71`, 2869); summary five lines (*In Absalomum præsidium a Ioua. … Pro meritis
    collatis ad Iouam actio gratiarum.*): its last line was the vote's row 2870 (`#1 gratiarttm.`), **removed**;
    catchword *G.Da-* added `+ 678 1 900` (`% G. Da-`).
- **679** (p. 607, recto; running head *Pſ. 71. 72. LIBER II. 607*, not in the vote).
  - Col. 0: 71's title (2871–2873), 71:1–20 (2874–2921). Note n added after col. 0. Row 2909 (`exponam,`, the vote's
    half of the line 2908) **removed**, the line whole in 2908.
  - Col. 1: 71:20 end – 24 (2922–2936); rule, *PSAL. LXXII.* (`\c 72`, 2937); summary five lines (*Preces, vt adueniat
    regnum. … Eiusdem monumenta. Ad Iouam gratiarum actio.*): its last two lines were the vote's rows 2938–2939,
    **removed**; title 2940; 72:1–14 (2941–2967, ending *eos a* / catchword *frau-*). Note o and catchword `% frau-`
    added. Psalm 72's end (KJV 72:14b–20, the doxology and *Defecerunt orationes Dauidis*-type line) is on 680:
    reader 12's.

**`\c` rows**: 69, 70, 71, 72 all right where the page's *PSAL.* stands; nothing added or renumbered.

### Titles and verse numbers (1738's margin; against the KJV)

| Ps | Title (rows) | Verse 1 / 2 | 1738's numbers | Against the KJV |
|---|---|---|---|---|
| 68 (from 10) | — | — | 10–37 | 10–31 = KJV 9–30 (n−1); **32 *Aduenient ex Aegypto* + 33 *Aethiopia* = KJV 31**; 34–37 = KJV 32–35 (n−2) |
| 69 | *Præcinendum ad rosas Dauidis.* (2759) | 1 = title alone; 2 *COnserua* | 1–37 | n = KJV n−1 |
| 70 | *Præcinendum Dauidis ad admo- / nendum. G. ad Seruet me Do- / minus. H.* (2852–2854) | 1 = title alone; 2 *DEus* | 1–6 | n = KJV n−1 |
| 71 | *G. Dauidis cantio Ionadabitarum, / et eorum, qui primo in captiui- / tatem ducti sunt. H.* (2871–2873) | **title unnumbered (`#0`)**; 1 *TIbi* (the 1 beside the drop capital's first line, 2 beside *vmquam. Pro tua*) | 1–24 | in step (KJV has no title) |
| 72 | *De Solomone. G.Cantio Dauidis.H.* (2940) | **title and *DEus … filio da.* together verse 1** (the 1 beside the title, no numeral beside *DEus*, 2 beside *Popu-*) | 1–14 on 679 | in step so far (KJV 72:1 *Give the king thy judgments*) |

**Placed by sense within the line** (numeral beside the line, verse after a stop and a wider space): 68:10, 11, 12,
13, 14, 15, 16, 17, 19, 21, 22, 23, 24, 25, 27, 28, 29, 30, 31, 32, 35, 36, 37; 69:3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15,
16, 18, 20, 21, 22, 23, 24, 25, 27, 29, 30, 31, 32, 33, 34, 35, 36, 37; 70:3, 4, 5, 6; 71:2, 4, 6, 8, 9, 10, 11, 12,
13, 14, 15, 16, 17, 18, 19, 20, 21, 23, 24; 72:2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 14.

- **68:26** at *præeuntibus* (the 6 beside *Dei, mei regis in fano, præeunti-*; the line opens mid-clause, *Dei, mei
  regis in fano* ends 25 = KJV 24 *my God, my King, in the sanctuary*; 26 = KJV 25 *The singers went before*).
- **68:21** at *Qui Deus* (*Sela.* at the line's start ends 20).
- **69:1–3**: the 1 stands between the title and *COnserua*, the 2 beside *de vita*, the 3 between *de vita
  periclitantem, de-* and *mergor*: taken as title = 1, *COnserua* = 2, *demergor* = 3 (KJV 2 *I sink in deep mire*).
  The 4 likewise between lines, at *Mihi et guttur* (KJV 3).
- **69:18** at *neue* (KJV 17 *And hide not thy face*); **69:34** at *quod exaudiat* (KJV 33); **69:36** at *Siquidem*
  (the 36 beside *Si-*).
- **71:11** at *Deus eum deseruit* (KJV 11 *Saying, God hath forsaken him*). **71:14–20**: numerals between lines (half a
  line low): 14 *Ego vero*, 15 *Ore tuam*, 16 *Obibo*, 17 *Deus, tu me a pueris*, 18 *Ne ad senectam*, 19 *et arduam*,
  20 *Qui, quum mihi*, each checked against the KJV's verse.
- **71:21** at *qui me-am amplificaueris* (KJV 21 *Thou shalt increase my greatness*; the 21 beside *… extraxeris: qui
  me-*).
- **72:14** at *eos a fraude* (the 14 beside *perumque vitam tuebitur, eos a*).

### Misprints and odd forms kept as printed

- 2746 **laudissimi** (*ex Aegypto laudissimi quique*; d clear at 3×). **1750 has *lautissimi***, which fits the sense
  (KJV *princes*); 1738's *laudissimi* looks a misprint: kept, a wording doubt for Claude.
- 2732 *et iudæi proceres* (lower-case i, 3×), 2736 *nephthalenses* (lower case), 2708 *sinaiensis*: as printed.
- 2894 *effetum* (vote *eftetum*). 2783 *traneus*. 2780 *caussa*.
- Tight commas kept: 2919 *arduam,o Deus*, 2927 *factus,recreaueris*, 2948 *perum,fraudatores*. 2956 *alterum,o a*: the
  call o set tight after the comma; written *alterum, a*.
- Words set tight, written with the space: 2940 *G.Cantio*, *Dauidis.H.*; catchword *G.Da-*.
- 2776 *armipotens;* semicolon (2×). 2737 *potentiam:* colon (looks italic).
- Stray marks, not type: a faint vertical stroke before *mei* (2725; 6×: a space showing, no letter); a dot over the m
  of *mons* (2702); a dot in *pro .tam* (2803); a mark after *me* (2804, *me',*); a mark before *senectam* (2915).

### Paragraph indents and drop capitals

No indented text line on the three leaves. Indented title lines: 2853–2854, 2872–2873. Drop capitals: 2760 *COnserua*,
2855 *DEus*, 2874 *TIbi*, 2941 *DEus*.

### Footnotes

- 677 **i)** `in Israelitas manna depluebas.`: call before **pluuia** (2684, 68:10 *Tu i plu-*; the vote's `*`). The *I*
  of *Israelitas* is battered (looks small); written *Israelitas*. After col. 0 (2733 rewritten, line 900).
- 677 **k)** `cursim dabit,` (a comma after *dabit*, 2×): **no call visible** in the text. Its sense fits *curret*
  (2747, 68:33 *Aethiopia Deo manus suas curret*), where nothing is printed. Placed after col. 1.
- 677 **l)** `vid. Deut. 33. ad fin.`: the call printed before **cuius** (2752, 68:36 *potentiam, k cuius*) **looks like
  a k** at 4×, but the note that fits it is l (Deut. 33:26, *in his excellency on the sky* = *cuius excellentia … in
  æthere potentia*). Taken as l's call; the k call probably misprinted or the printer's letters swapped. Please look.
- 677 **m)** `immerito dem pœnas.` (printed *im- / merito*, the second line under col. 0): call before **quod** (2771,
  69:5 *vt, m quod non rapui*). The vote's 2734 rewritten as note m and moved after col. 1.
- 679 **n)** `vires,` (comma, 2×): call before **brachium** (2917, 71:18 *tuum n brachium*). After col. 0.
- 679 **o)** `scilicet Euphrate,` (comma, 2×): call after the comma of **alterum,** before *a flumine* (2956, 72:8). After
  col. 1.

The stops after *dabit*, *vires* and *Euphrate* look like commas at 2× (the notes' type is small): kept as commas;
please check.

### G./L./H. marks and asterisks

- 70's title *G. ad Seruet me Dominus. H.*; 71's whole title *G. Dauidis cantio … ducti sunt. H.*; 72's title *G.
  Cantio Dauidis. H.*: kept.
- **Asterisk with no note, taken out**: 2829 *\* Eorum vitia* (69:28).

### Rows lost, added, removed

- **Removed (5)**: 2778 (678's running head garbage), 2870 (71's summary, last line), 2909 (half line, whole in 2908),
  2938–2939 (72's summary, last two lines).
- **Added (6)**: notes k (`+ 677 1 900`), l (`+ 677 1 901`), n (`+ 679 0 900`), o (`+ 679 1 900`); catchwords `% G. Da-`
  (`+ 678 1 900`) and `% frau-` (`+ 679 1 901`).
- **Rewritten / moved**: 2733 → note i; 2734 → note m, moved after col. 1 (line 902); 2777 → `% adfi-` (line 903).
- 286 rows written; 231 changed from the vote. Every verse number re-placed (the vote's were mostly wrong, from 68:10
  on 677 and all through 69–71).

### Wording doubts

- 2746 *laudissimi* (1738) vs *lautissimi* (1750): see above.
- Otherwise 1750 matches where checked (*niuoso Salmone*, *(Cur insolescitis, montes tumidi?)*, *et arduam, o Deus*,
  *cunctare*). The vote's *fenilis* (2701), *colens* (2697), *spol-* (2693), *lira* (2773), *ateprccibus* (2793) were OCR
  errors.

### Omission check (against the KJV/BSB)

Every verse of 68:9b–35, 69:1–36, 70:1–5, 71:1–24 and 72:1–14a has its Latin on the page; nothing lost in my reading.
68:31's two clauses (*Princes shall come out of Egypt; Ethiopia …*) are 1738's two verses 32–33.

### Uncertain, for Claude to check on the page

1. 677 col. 1: the call before *cuius* (2752) looks like k; note l fits it; note k has no call (fits *curret*).
2. 2746 *laudissimi* (1750 *lautissimi*).
3. Stops after notes k *dabit*, n *vires*, o *Euphrate* (commas?).
4. 69:1–4 numerals between lines (title = 1 taken).

## Reader 12: rows 2968–3236 (Psalm 72:14 end – 78:5), leaves 680–682

I read every row on the whole page images (`1738-page-0680/0681/0682.jpg`), cut into column bands at 1.2× and zoomed
at 3–6× on doubtful letters, stops, calls and the footnotes. 1750 (`sources/archive/1750/text.txt` ~86989) checked for
one word only (*tuorum*); no word taken from it. None of the 75 doubts falls on leaves 680–682.

### How 1738 sets these psalms

As readers 01–11 found: rule, centred *PSAL. LXXIII.*, italic summary (3–7 lines, hanging indent), roman title (second
line indented), drop capital three lines high; prose in two justified columns, no indents within a psalm. *Sela* runs
on inside the prose. Numerals: on the versos 680 and 682, col. 0's at the left edge, col. 1's at the right edge; on the
recto 681, col. 0's in the gutter (legible), col. 1's at the right. No numerals set half a line low on these leaves.

### Leaves and what is on them

- **680** (p. 608, verso; running head *608 PSALMORVM Pſ. 72. 73.*, not in the vote). **Two tiers**:
  - Upper tier, col. 0: 72:14 end – 17 (2968–2978; opens *fraude et iniuria*, the word printed whole after 679's
    catchword *frau-*). Upper tier, col. 1: 72:17 end – 20 (2979–2987), then in smaller type, after an asterisk,
    *Hactenus precationes Dauidis, Isæi / filii.* (2988; its second line, indented, lost by the vote: added
    `+ 680 1 900`).
  - Then a rule and ***PSALMORVM LIBER III.*** across the page (not in the vote; nothing removed). The vote reads the
    upper tier col. 0, upper col. 1, then the lower tier col. 0, col. 1, the page's reading order; kept in that order.
  - Lower tier, col. 0: *PSAL. LXXIII.* (`\c 73`, 2989); summary five lines (*Piorum consolatio dum adfliguntur
    gaudentibus malis. … Spiritualis quæ fornicatio.*; not in the vote); title 2990; 73:1–15 (2991–3020). Note p after
    col. 0 (3054 rewritten).
  - Lower tier, col. 1: 73:15 end – 28 (3021–3051); notes q, r (added); rule, *PSAL. LXXIIII.* (`\c 74`, 3052);
    summary four lines (*Populi lamentatio de templi ruina. … Fœderis diuini commemoratio.*; not in the vote);
    catchword *Asa-* (3053 `#1 Ast-` → `% Asa-`).
- **681** (p. 609, recto; running head *Pſ. 74. 75. 76. LIBER III. 609*, not in the vote).
  - Col. 0: 74's title (3055), 74:1–21 (3056–3104). Notes a, b, c added after col. 0. The vote's garbage at the ends of
    3102–3104 (*VT*, *IX*, *A ^*: bits from the gutter) dropped from those rows.
  - Col. 1: 74:21 end – 23 (3105–3111); rule, *PSAL. LXXV.* (`\c 75`, 3112); summary four lines (*Seruatoris ingenium
    et a patre virtus. … et piorum felicitas.*; not in the vote); title 3113–3114; 75:2–11 (3115–3138); rule, *PSAL.
    LXXVI.* (`\c 76`, 3139); summary three lines (*Clades inimicorum coram vrbe sancta. … laudationes piorum.*; not in
    the vote); title 3140–3141; 76:2–3 (3142–3144). Note d and the signature with catchword *Q q … rium,* added.
- **682** (p. 610, verso; running head *610 PSALMORVM Pſ. 76. 77 78.*, not in the vote).
  - Col. 0: 76:3 end – 13 (3145–3167); rule, *PSAL. LXXVII.* (`\c 77`, 3168); summary three lines (*In ærumnis Vates
    lamentans, insomnis. Iouana in vatem beneficia. Spes consolationis a Deo.*): its last two lines were the vote's
    rows 3169–3170, **removed**; title 3171–3172; 77:2–9 (3173–3190). Notes e, f, g after col. 0 (3191 → e; f, g
    added).
  - Col. 1: 77:9 end – 22 (3193–3221); rule, *PSAL. LXXVIII.* (`\c 78`, 3222); summary seven lines (*Ad populares
    Vates. … Ephraimitis neglectis Iudæorum fauor.*): its last line was the vote's row 3223, **removed**; title 3224;
    78:1–5 (3225–3234, ending *Sanxit enim a-*); notes h (3236 rewritten), i (3192 rewritten, moved); catchword *pud*
    (3235 → `% pud`). Psalm 78 runs on to 683: reader 13's.

**`\c` rows**: 73, 74, 75, 76, 77, 78 all right where the page's *PSAL.* stands; nothing added or renumbered.

### Titles and verse numbers (1738's margin; against the KJV)

| Ps | Title (rows) | Verse 1 / 2 | 1738's numbers | Against the KJV |
|---|---|---|---|---|
| 72 (from 15) | — | — | 15–20 | 15–19 in step; **20 = KJV 19b–20**: the 20 stands beside *vniuersus orbis terrarum : etiam* (a wider space before *etiam*), so 20 = *etiam atque etiam.* (KJV 19 *Amen, and Amen*), and the small-type *Hactenus precationes Dauidis, Isæi filii.* (KJV 20) follows unnumbered |
| 73 | *Asaphi cantio.* (2990) | **title and *ESt … mente puris.* together verse 1** (the 1 beside the title, nothing beside the drop capital's first line; the 2 beside *us, mente puris. Verum ego*, at *Verum ego*) | 1–28 | in step |
| 74 | *Asaphi institutio.* (3055) | **title and *CVr … reieceris?* verse 1** (1 beside the title; 2 at *Memento*) | 1–23 | in step |
| 75 | *Præcinenda, ne corrumpe, Asaphi / musica cantio.* (3113–3114) | 1 = title alone; 2 *AGimus* | 1–11 | n = KJV n−1 |
| 76 | *Præcinenda fidibus Asaphi musica / cantio G. in Assyrios H.* (3140–3141) | 1 = title alone; 2 *NOtus* | 1–13 | n = KJV n−1 |
| 77 | *Præcinenda Ieduthuni Asaphi can- / tio.* (3171–3172) | 1 = title alone; 2 *INuocatus* | 1–22 | 2–8 = KJV 1–7; **9 *Prorsumne finita est eius clementia?* + 10 *Defieruntne … sæcula?* = KJV 8**; 11–22 = KJV 9–20 (n−2) |
| 78 (to 5) | *Asaphi institutio.* (3224) | **title and *AVdite … meæ,* verse 1** (1 beside the title; 2 at *aperiam os*) | 1–5 on 682 | in step so far |

**Placed by sense within the line** (numeral beside the line; verse after a stop and a wider space), each checked
against the KJV's verse: 72:16–20; 73:2, 3, 7, 8, 9, 11–22, 24, 25, 27, 28; 74:3, 4, 5, 7–15, 17, 18, 20, 21, 23;
75:3–8, 10, 11; 76:4, 5, 6, 8–13; 77:3–17, 19, 20, 21; 78:2–5.

- **74:10** at *Quousque* (the vote had its numeral at *usque*, the second half of *quo-/usque*); **74:7** at
  *iniecerunt* (KJV 7 *They have cast fire*); **74:12** at *quum sis iam olim* (KJV 12 *For God is my King of old*).
- **76:10** at *insurgente* (KJV 9 *When God arose to judgment*); **76:13** at *Qui potentibus* (KJV 12).
- **77:7** at *recolebam* (the 7 beside *reputans, recolebam*; KJV 6 *I call to remembrance my song*); **77:14** at *de
  tuo sic ratiocinabar* (the 14 beside *… recogitans, de*; KJV 12 *and talk of thy doings*); **77:22** at *tuos
  tamquam oues* (KJV 20).
- **78:4** at *non celabimus* (KJV 4 *We will not hide them*); **78:5** at *Sanxit* (the 5 beside *a-* / *pud*).

### Misprints and odd forms kept as printed

- 3061 **vindieasti** (*quam vindieasti*): the letter after *vindi* has an e's bar at 5×; kept as printed (sense
  *vindicasti*). Please look.
- 3193–3194 **De- / fieruntne** (*Defieruntne eius promissa*): as printed (for *Defeceruntne*?); kept.
- 3021 **tuorum** (*iniuriam facio tuorum filiorum generi*; the vote *suorum*): t at 3×; 1750 has *tuorum*.
- 3150 *magnanimi … sopiti, nec*: the comma set tight before the call f (*sopiti,f nec*); written with the space.
- Tight commas kept: 3115 *gratias,Deus*, 3116 *agimus,cuius*, 3119 *fuero,equidem*.
- Words set tight, written with the space: 3049 *inte* (*in te*), 3174 *inuocatusDeus* (*inuocatus Deus*), 3103
  *iniustitiæ.Effice* (narrow space), note f *nonpotuerunt*.
- 3069 *Iamque*: capital I (the vote *iamque*). 3208 *Iacobi* with a low, J-like I.
- 3148 *rior es* (*clarior es*, two words). 3209 *Deus,* (comma; the vote lacked it). 3057 *exarsisti,* (comma).
- 3094 *terminos:* written as a colon; the lower dot slightly elongated (semicolon?). Please look.
- Stray marks, not type: a faint comma-like mark between *te* and *ea* (3036, 4×; no footnote fits); a faint dot above
  the comma after *necessitates* (2997); a mark before *eram* (3035); a dot before *esto* (3109); a mark over the c of
  *co-* (3012); a mark before *resistere* (note f).

### Paragraph indents and drop capitals

No indented text line on the three leaves. Indented title lines: 3114, 3141, 3172; the second line of the *Hactenus*
line (`+ 680 1 900` *filii.*) is indented. Drop capitals: 2991 *ESt*, 3056 *CVr*, 3115 *AGimus*, 3142 *NOtus*, 3173
*INuocatus*, 3225 *AVdite*.

### Footnotes

- 680 **p)** `sc, Dei, hoc est, homines pii. Vide Psal. 125. 13.` (*sc,* a comma at 6×; *Psal. 125. 13* as printed,
  though Ps 125 has five verses): call before **illius** (3008, 73:10 *rediguntur p illius homines*). After col. 0
  (3054 rewritten; its q part split off).
- 680 **q)** `quasi Deo curæ non sint,` (the t battered): call before **tuorum** (3021, 73:15). After col. 1.
- 680 **r)** `penitus contemplatus Dei mentem arcanumque consilium,`: the call before **ingressus** (3024, 73:17 *Donec
  q ingressus in Dei sanctuarium*) is **printed q** (6×), a second q; r fits it, and no r call is printed elsewhere.
  Taken as r's call. After col. 1 (added).
- 681 **a)** `Aegyptiorum.`: before **cetorum** (3086, 74:13). **b)** `Pharaonis.`: before **balænæ** (3088, 74:14).
  **c)** `Iordanem.`: before **flumina** (3091, 74:15). All after col. 0 (added).
- 681 **d)** `vide Psal, 28.` (comma after *Psal* at 5×; the 8 blotted): call in the margin before the drop capital
  **AGimus** (3115, 75's verse 2). After col. 1 (added).
- 682 **e)** `occisi.`: after **magnanimi** (3150, 76:6). **f)** `non potuerunt resistere,`: before **nec** (3150).
  **g)** `insomnis.`: before **te** (3181, 77:5 *Et g te meorum custodiam*). After col. 0 (3191 → e; f, g added).
- 682 **h)** `scilicet in traiectu maris rubri,`: before **Viderunt** (3209, 77:18). **i)** `fulmina,`: before **tela**
  (3213, 77:19). After col. 1 (3236 → h, 3192 → i).

The stops ending notes q, r, h and i look like commas (small type, 2–5×); kept as commas; please check.

### G./L./H. marks and asterisks

- 76's title *cantio G. in Assyrios H.*: kept.
- **Asterisk with no note, taken out**: 2988 *\* Hactenus precationes* (72's end line, in small type).

### Rows lost, added, removed

- **Removed (3)**: 3169–3170 (77's summary, last two lines), 3223 (78's summary, last line).
- **Added (10)**: *filii.* (`+ 680 1 900`); notes q, r (`+ 680 1 901–902`), a, b, c (`+ 681 0 900–902`), d
  (`+ 681 1 900`), f, g (`+ 682 0 900–901`); `% Q q rium,` (`+ 681 1 901`).
- **Rewritten / moved**: 3054 → note p (placed after 3020); 3053 → `% Asa-`; 3191 → note e; 3236 → note h and 3192 →
  note i (placed after 3234, before the catchword); 3235 → `% pud`.
- 3049 *Domine* restored (the vote *iute, ioua,*).
- 276 rows written; 214 changed from the vote. Verse numbers re-placed throughout (the vote's were wrong from 72:15 on).

### Wording doubts

- 3061 *vindieasti* (misprint for *vindicasti*?). 3193 *Defieruntne*. 3021 *tuorum* (1750 *tuorum*; the vote's
  *suorum* an OCR error).
- The vote's *celabiranseorum*, *generiloux*, *numera* (3165; printed *munera*), *dementia* (printed *clementia*),
  *Mereor ciam* (*Memor eram*), *ile* (*sic*), *geni* (*geris*), *irascens* (*irasceris*), *boeotum* (*bonorum*) were
  OCR errors.

### Omission check (against the KJV/BSB)

Every verse of 72:14b–20, 73:1–28, 74:1–23, 75:1–10, 76:1–12, 77:1–20 and 78:1–5 has its Latin on the page; nothing
lost in my reading. 77:8's two questions are 1738's 9–10.

### Uncertain, for Claude to check on the page

1. 72:20: the 20 beside *… terrarum : etiam*; taken at *etiam*, with the *Hactenus* line unnumbered after it (KJV 20).
2. 680 col. 1: the call before *ingressus* (3024) printed q; note r taken for it.
3. 3061 *vindieasti*; 3094 *terminos:* (colon or semicolon?); note p *Psal. 125. 13.*; note d *Psal, 28.*
4. Stops ending notes q, r, h, i (commas?); note p's *sc,*.
5. 3036 the faint mark between *te* and *ea* (no note fits).

## Reader 13: rows 3237–3525 (Psalm 78:5 end – 81:17), leaves 683–685

I read every row on the whole page images (`1738-page-0683/0684/0685.jpg`), cut into column bands at about 1.1× and
zoomed at 2.5–5× on doubtful letters, stops, calls, gutter numerals and the footnotes. I checked 1750
(`sources/archive/1750/text.txt` ~87365–87760) for its numerals: it has the same line breaks and numbers for most of
these lines, and it confirms every placement below. I took no word from it. None of the 75 doubts falls on leaves
683–685.

### How 1738 sets these psalms

The same as readers 01–12 found: a rule, a centred *PSAL. LXXIX.*, an italic summary of three or four lines (hanging
indent), a roman title (its second line indented), and a drop capital three lines high (*ODeus*, *OPastor*, *OVate*;
in 81 the third line *Vtimini*, beside the drop capital, is indented for it, which is not a paragraph). The text runs
as prose in two justified columns, with no indents within a psalm. *Sela* runs on inside the prose (81:8).
Where the numerals stand:
- 683, a recto: col. 0's numbers are in the gutter, partly cut from 78:17 down; col. 1's are at the right edge, set
  **a line low**. Each stands beside the line after the one where its verse begins, as reader 04 found on 657 and 658.
- 684, a verso: col. 0's numbers are at the left edge, sometimes a little low; col. 1's are at the right, on the line.
- 685, a recto: col. 0's numbers are in the gutter and legible; col. 1's are at the right, on the line or half a line
  low.

### Leaves and what is on them

- **683** (p. 611, recto; running head *Pſ. 78. LIBER III. 611*). The running head was the vote's row 3237:
  **removed**. Row 3288 *(Sir* was garbage at the top of col. 1: **removed**.
  - Col. 0: 78:5 end to 78:26 (3238–3287). It opens *pud Iacobeos oraculum*, after 682's catchword *pud*. The vote
    kept the margin numerals as text (*6 tulit*, *7 natis*, *g Quo*, *9 res*, *I dimicandi*). I took them out and
    placed the verse starts again.
  - Col. 1: 78:26 end to 78:49 (3289–3338). Note k is printed at the foot of col. 0, but its call is in col. 1
    (3301), so I set it after col. 1 (added). The signature and catchword *Q q 2* … *ra* were lost by the vote
    (added).
- **684** (p. 612, verso; running head *612 PSALMORVM Pſ. 78. 79.*, not in the vote).
  - Col. 0: 78:49 end to 78:70 (3339–3387). Notes l, m, n and o follow it (all four added; the vote had none of
    684's notes).
  - Col. 1: 78:70 end to 73 (3388–3395); a rule, then *PSAL. LXXIX.* (`\c 79`, 3396); the summary, four lines
    (*Vates populo lamentans. … Laudes eruentis Dei.*; not in the vote); the title 3397; 79:1–12 (3398–3431). Note p
    follows (added). **3432 *quam***, set flush right at the column's foot, is the catchword (`% quam`). Leaf 685
    opens *quam tibi*.
- **685** (p. 613, recto; running head *Pſ. 79. 80. 81. LIBER III. 613*, not in the vote).
  - Col. 0: 79:12 end to 13 (3433–3437; *quam* written at the start of 3433, as printed); a rule, then *PSAL.
    LXXX.* (`\c 80`, 3438); the summary, three lines (*Preces ad Iouam pro populi beneficio, et salute. … Luctus pro
    ruina Hierosolymæ.*). Its last line was the vote's row 3439 (*Luflutf-ro rusna Hterofulymt,*): **removed**. Then
    the title 3440–3441 and 80:2–19 (3442–3478). Notes q and r follow: 3524 is rewritten as q and moved here; r is
    added.
  - Col. 1: 80:19 end to 20 (3479–3483); a rule, then *PSAL. LXXXI.* (`\c 81`, 3484); the summary, three lines
    (*Cohortatio ad iouanas laudes … ac ceruicosi.*; not in the vote); the title 3485; 81:2–17 (3486–3522). Notes s,
    t and u follow: s and u are added, and 3525 is rewritten as t. Last comes the signature and catchword *Q q 3* …
    *PSAL.* (3523 → `% Q q 3 PSAL.`; Psalm 82's heading is on 686).

**`\c` rows**: 79, 80 and 81 are each right where the page's *PSAL.* stands. I added or renumbered none.

### Titles and verse numbers (1738's margin, against the KJV)

| Ps | Title (rows) | Verse 1 / 2 | 1738's numbers | Against the KJV |
|---|---|---|---|---|
| 78 (from 5) | (on 682) | (on 682) | 5–73 | 1–5 in step (reader 12); **6 at *Qua præcepit* (= KJV 5b)**, so 5–6 = KJV 5; then 7–73 = KJV 6–72 (n = KJV n−1) |
| 79 | *Asaphi cantio.* (3397) | **title unnumbered (`#0`)**: the 1 stands beside the drop capital's first line, *ODeus, gentes tuum adgressæ*, and nothing stands beside the title | 1–13 | in step |
| 80 | *Præcinendum ad rosas oraculum / cantionis Asaphi G. de Assyriis H.* (3440–3441) | 1 = the title alone; 2 = *OPastor* | 1–20 | n = KJV n−1 |
| 81 | *Præcinendum ad Gittith, Asaphi.* (3485) | 1 = the title alone; 2 = *OVate* | 1–17 | n = KJV n−1 |

Ps 78 against the KJV, checked verse by verse: 7 *quæ sciat posteritas* = KJV 6; 8 *Quo suam* = 7; 9 *neque sint* = 8;
10 *Ephraimitæ* = 9; 11 *Non conseruauere* = 10; 12 *eiusque morum* = 11; 13 *Qui quidem* = 12; 14 *Eos mare* = 13;
15 *Et per nubem* = 14; 16 *Tum disclusis* = 15; 17 *Et prolectis* = 16; 18 *At illi* = 17; 19 *Deumque* = 18;
20 *Et Deo obloquentes* = 19; 21 *Esto* = 20; 22 *Itaque* = 21; 23 *qui Deo diffisi* = 22; 24 *Ergo ille* = 23;
25 *eis mannam* = 24; 26 *Tam nobilem* = 25; 27 *Tum acto* = 26; 28 *pluit* = 27; 29 *Quas in media* = 28;
30 *Igitur* = 29; 31 *nondum* = 30; 32 *quum eos adgressa* = 31; 33 *At quum* = 32; 34 *ille eorum æuum* = 33;
35 *Quod si quando* = 34; 36 *recordantes* = 35; 37 *quamuis* = 36; 38 *non bene* = 37; 39 *ipse tamen* = 38;
40 *memor* = 39; 41 *Quoties* = 40; 42 *et iterato* = 41; 43 *immemores* = 42; 44 *Qui sua* = 43; 45 *Eorumque* = 44;
46 *Immiserat* = 45; 47 *Et bruchis* = 46; 48 *Et grandine* = 47; 49 *Et eorum veterina* = 48; 50 *Vsus* = 49;
51 *Laxauerat* = 50; 52 *Omniaque* = 51; 53 *Et deportatos* = 52; 54 *Atque imperterritos* = 53; 55 *Et in suos* = 54;
56 *Exactisque* = 55; 57 *At illi* = 56; 58 *Retroque* = 57; 59 *Et eum* = 58; 60 *Quo audito* = 59; 61 *Siluntis* =
60; 62 *Suamque* = 61; 63 *Et ferro* = 62; 64 *Eorum et iuuenes* = 63; 65 *Sacerdotes* = 64; 66 *Ac quasi* = 65;
67 *hostium suorum* = 66; 68 *Et repudiato* = 67; 69 *delegit* = 68; 70 *Et suum* = 69; 71 *Delectumque* = 70;
72 *atque ab agendis* = 71; 73 *Quos ille* = 72.

**Placed by sense within the line** (the numeral stands beside the line, and the verse begins after a stop and a
wider space): in Ps 78 every verse from 6 to 73 except 8, 17, 19, 36, 38, 48, 63, 69 (which open their lines); in
79, verses 2–12 and 13 (*Nos vero*; the 13 stands beside *quam tibi … Nos*); in 80, verses 5, 7–19; in 81, verses 4–7,
11, 12, 14–17.

- **683 col. 1** (78:27–49): every numeral stands a line below its verse's start (27 beside *ro, immissoque*, 28
  beside *alatas*, …, 49 beside *eorum veterina*). Each verse is placed on the line above at the sense break, and the
  KJV's verse divisions agree throughout.
- **683 col. 0, gutter** (78:17–26): the numerals are cut to fragments (*7*, *8*, *9*, *o*, *ı*, *ı*, *3*, *4*, *;*
  and a trace). I placed them by the fragments, the sequence, the sense and the KJV; 1750's 17–26 stand on the same
  lines.
- 78:25 at *eis mannam* (wider space after *foribus,*; KJV 24 *had rained down manna*), and 78:24 *Ergo ille*
  (KJV 23).
- 78:67 at *hostium* (*vociferans, o hostium suorum*; KJV 66 *he smote his enemies*).
- 79:13: the 13 stands beside *quam tibi, Ioua, inurunt. Nos*; the vote had it as 11 at *Nos*. 1738 numbers 79
  in step (10 *Ne quærant*, 11 *Veniat*, 12 *Nostrisque*).
- 81:3 at *Vtimini* (the 3 sits beside *tympano*, a line low).

### Misprints and odd forms kept as printed

- 3265 **prolectis** (*Et prolectis ex rupe laticibus*): an l at 3×, not *proiectis* as the vote read it. 1750 has
  *prolectis*.
- 3457 **saluti** (*et saluti erimus*, 80:8): the t is clear at 1.1×. The same refrain reads *salui* at 80:4 and 80:20,
  and 1750 has *falui*. A misprint, kept.
- 3352 *perterritos*: the second t is battered (*perterri:os*). I wrote it as the word.
- 3487 *Iacobeorum*: the r is battered (*Iacobeo: um*).
- Lower-case forms as printed: *iudæam* (3385), *ægyptiam* (3495), *israeliticas* (3356–3357: *is-/raeliticas*).
- *caussa* (3420), *consumsit* (3307), *consumti* (3414), *presteribus* (3339), *chameis* (3348), *Siluntis* (3368).
- Tight commas, kept as printed: 3301 *quosque,et*, 3410 *es,Ioua*, 3458 *transtulisti,quam,*.
- Words set tight, written with the space: 3253 *exeius* (*ex eius*), 3255 *quæeis*, 3272 *poteritDeus*, 3276
  *autcarnis*, 3441 *G.deAssyriis* (written *G. de Assyriis*).
- Stops read at zoom: 3363 *maiores:* (a colon); 3508 *deportaui;* (a semicolon); 3489 *tympano,* (a comma);
  3504 *nefacio:* (a colon, faint); note k ends with a semicolon (*locupletissimos;*).
- Stray marks, not type: before *finitimis* (3408), before *Vosque* (3499), between *blo.* and *Clangite* (3490),
  and a mark after *audita* (3278, taken as its comma).

### Paragraph indents and drop capitals

There is no indented text line on the three leaves. The only indented title line is 3441; the titles of 79 and 81 are single lines. The lines beside the drop capitals are indented for them: 3399–3400, 3443–3444,
3487–3488. The drop capitals are 3398 *ODeus*, 3442 *OPastor* and 3486 *OVate*.

### Footnotes

- 683 **k)** `locupletissimos;`, printed at the foot of col. 0, with its call before **vnctissimos** (3301, 78:32
  *interfecit eorum k vnctissimos*). Set after col. 1 (added).
- 684 **l)** `apud Aegyptios, qui sunt a Chamo prognati per Misraimum.`: call before **chameis** (3348, 78:52).
- 684 **m)** `arcam fœderis.`: call before **Suamque** (3370, 78:62).
- 684 **n)** `innuptæ.`: call before **ingloriæ** (3376, 78:64).
- 684 **o)** `scilicet Israelitarum, vt et Esa. 11. 4. vocantur.`: the letter is printed as a small blob; call before
  **hostium** (3380, 78:67). l–o are set after col. 0 (all added).
- 684 **p)** `penitus.`: call before **in sinum** (3430, 79:12 *vicinis p in sinum*). Set after col. 1 (added). The
  final stop is faint and low: full stop or comma?
- 685 **q)** `certatim illudendos.`: call before **certamen** (3454, 80:7). **r)** `scilicet Euphratem.`: call before
  **ad flumen** (3464, 80:12). Both are set after col. 0 (3524 → q, moved; r added).
- 685 **s)** `verba Dei.`: call before **Subduxi** (3496, 81:7). **t)** `scilicet quum legem in Sina tradidit.`: call
  before **vobis** (3500, 81:8). **u)** `tantum accipe, quod dabo, et te pascam.`: call before **aperi** (3508,
  81:11; the italic u looks like an asterisk at 1×, but at 3× it is the call). All three are set after col. 1. s and
  u are added; 3525 is rewritten as t. Note t runs over the two footnote lines.

### G./L./H. marks and asterisks

- 80's title: *G. de Assyriis H.* (kept).
- **Asterisks with no note, taken out**: 3285 *\* Tam nobilem* (78:26) and 3496 *\*s Subduxi* (81:7; the asterisk
  stands before the call s).

### Rows lost, added, removed

- **Removed (3)**: 3237 (683's running head), 3288 (garbage *(Sir*), 3439 (80's summary, last line).
- **Added (10)**: notes k, l, m, n, o, p, r, s, u; `% Q q 2 ra` (683).
- **Rewritten / moved**: 3432 → `% quam` (catchword); 3523 → `% Q q 3 PSAL.`; 3524 → note q (after col. 0 of 685);
  3525 → note t.
- 3433 *quam* added at the line's start (the vote had *tibi, Ioua*). 3442 *OPastor Israelitarum, ausculta,* (the vote
  *Pastor Israeli ratura*). 3512–3513 re-divided as printed (*licen-* / *tiam*; the vote had *licentiam* / *tiam…*).
- 296 rows written; 239 changed from the vote. I placed every verse number again, since the vote's were wrong
  throughout (it had 3–31 for 78:12–41 and kept the gutter numerals as text).

### Wording doubts

- 3265 *prolectis*: the vote's *proiectis* was the OCR's error; the page and 1750 have *prolectis*.
- 3457 *saluti* for *salui* (80:8): a misprint on the page (1750 *falui*).
- 3322 the page has *negotium facesserunt*, 1750 *negotiis facefferunt*; 1738 kept.
- 3300 *eos adgressa*; 3296 *ab illo, quæ* (1750 has no comma). No other word differs from 1750 beyond spelling or
  the OCR's noise.

### Omission check (against the KJV/BSB)

Every verse of 78:5–72, 79:1–13, 80:1–19 and 81:1–16 has its Latin on the page; my reading lost nothing.
78:5's two halves are 1738's 5–6.

### Uncertain, for Claude to check on the page

1. 683 col. 0's gutter numerals 78:17–26 (fragments only; 1750 agrees), and col. 1's numerals a line low (78:27–49).
2. 3457 *saluti* (80:8): printed so? 3265 *prolectis*.
3. Note p *penitus.*: the stop is faint (full stop or comma?). Note k's semicolon.
4. 3508 *deportaui;* (semicolon?); 3504 *nefacio:* (faint colon).
5. 79: the title taken as unnumbered (`#0`), the 1 beside *ODeus*.

## Reader 14: rows 3526–3781 (Psalm 82:1 – 89:6), leaves 686–688

I read every row on the whole page images (`1738-page-0686/0687/0688.jpg`), cut into column bands at 1× and zoomed
at 2–6× on doubtful letters, stops, calls, numerals and the footnotes. I checked 1750 (`sources/archive/1750/text.txt`
~87770–88200) for its numerals and wording. It has nearly the same line breaks, and it agrees with every verse start
below. I took no word from it. None of the 75 doubts falls on leaves 686–688.

### How 1738 sets these psalms

These psalms are set the way readers 01–13 found: a rule, a centred *PSAL. LXXXII.*, an italic summary of two to five
lines (hanging indent), a roman title (its second and third lines indented), and a drop capital two or three lines
high, set with the rest of its word in capitals: *DEus*, *ODeus*, *OAmabiles*, *FAuisti*, *PRæbe*, *CVius*, *IOua*,
*TVam*. The text runs as prose in two justified columns, with no indents within a psalm. *Sela* runs on inside the
prose.
Where the numerals stand:
- 686, a verso: col. 0's numbers are at the left edge, on the line; col. 1's are at the right edge (the gutter), on
  the line.
- 687, a recto: col. 0's numbers are in the gutter. From 85:10 on, the 1 of 10–14 is cut and only *o, ı, 2, 3, 4*
  show, which fit the sequence. Col. 1's are at the right edge, on the line.
- 688, a verso: col. 0's numbers stand at the left edge, often half a line low (between lines). Col. 1's are in the
  gutter, legible. In 89 they stand between lines.

### Leaves and what is on them

- **686** (p. 614, verso; running head *614 PSALMORVM Pſ. 82. 83. 84.*, the vote's row 3564 **removed**).
  - Col. 0: *PSAL. LXXXII.* (`\c 82`, 3526), a two-line summary (*Adsistens iudicibus Ioua. … Iudicia conficiens
    Ioua.*, not in the vote), title 3527, 82:1–8 (3528–3545); a rule, *PSAL. LXXXIII.* (`\c 81` → **`\c 83`**,
    3546), a three-line summary (*Vates pro populo contra potentissimos hostes. … dent pœnas dignas.*, not in the
    vote), title 3547, 83:2–9 (3548–3563). **The vote joined col. 0's last six lines with col. 1's**: 3561–3563 held a
    col. 0 line plus a col. 1 line, and 3601–3603 (labelled col. 1) also began with a col. 0 line. I split them all.
    The col. 0 lines from 3601–3603 (*atque Amalechitæ …*, *coniunxere, Loto …*, *saræ, vt Iabini …*) are
    `+ 686 0 900–902`, and the col. 1 lines from 3561–3563 (*opibus, apud Deum …*, *audi meas preces …*, *lum nostrum
    adspice …*) are `+ 686 1 903–905`. Notes x, y, z, a and b follow (added).
  - Col. 1: 83:10–18 (3565–3581); a rule, *PSAL. LXXXIIII.* (`\c 81` → **`\c 84`**, 3582), a four-line summary
    (*Vates lamentans … Beatus, qui Deum colit.*, not in the vote), title 3583–3584, 84:2–10 (3585–3603 with the three
    split lines). Note c follows (added). Then the catchword **3604 *flat* → `% stat`**, flush right (687 opens *stat
    enim*).
- **687** (p. 615, recto; running head *Pſ. 84. 85. 86. LIBER III. 615*, the vote's row 3605: **removed**).
  - Col. 0: 84:10–12 (3606–3615); a rule, *PSAL. LXXXV.* (`\c 85`, 3616), a three-line summary (*Populi verbis agit
    Iouæ gratias Vates. … piorum facta.*, not in the vote), title 3617, 85:2–14 (3618–3645); a rule, *PSAL. LXXXVI.*
    (`\c 86`, 3646) and the first two summary lines (*Vates adflictus ad Iouam, iouana potentia. Gentium agnitio
    salutaris. Preces ad*), not in the vote. Note d follows (added).
  - Col. 1: the summary's last two lines (*Iouam pro salute. Querela in aduersarios. Mirifica Iouæ clementia.*; the
    vote's 3647–3648: **removed**), title 3649, 86:1–16 (3650–3693); a rule, *PSAL. LXXXVII.* (`\c 87`, 3694) and its
    summary's first line (*Ad captiuos populares Vates. Horum capti-*), not in the vote. At the foot is the signature
    *Q q 4*, with the catchword *uitas*, italic, from the summary (lost by the vote; added as `% Q q 4 uitas`).
- **688** (p. 616, verso; running head *616 PSALMORVM Pſ. 87. 88. 89.*, not in the vote).
  - Col. 0: the end of 87's summary (*uitas mox terminanda. Ciues adsciscendi captiui cælestis Hierosolymæ.*, the
    vote's 3695–3696: **removed**), title 3697, 87:2–8 (3698–3713); a rule, *PSAL. LXXXVIII.* (`\c 88`, 3714), a
    four-line summary (*Anxius, et ferme desperans Vates. … Non exorari Iouam a se queritur Vates.*, not in the vote),
    title 3715–3717, 88:2–9 (3718–3733). The footnote lines (3734–3739, garbage) are rewritten as notes e–i (3734–3738)
    and k (3739, moved after col. 1).
  - Col. 1: 88:9–19 (3740–3762); a rule, *PSAL. LXXXIX.* (`\c 89`, 3763), a five-line summary (*De fœdere perpetuo cum
    piis constituto laudandus Deus. … Vitæ caducæ conditio.*; the vote's 3764–3766: **removed**), title 3767, 89:2–6
    (3768–3780). Note k follows. Then the catchword **3781 *sidera* → `% fidem`**, flush right (689 opens *fidem in
    sanctorum cœtu*). There is no signature on 688.

**`\c` rows**: 82, 85–89 are right. **3546 `\c 81` → `\c 83`, 3582 `\c 81` → `\c 84`** (the page prints *PSAL.
LXXXIII.* and *PSAL. LXXXIIII.*). I added none.

### Titles and verse numbers (1738's margin, against the KJV)

| Ps | Title (rows) | Verse 1 / 2 | 1738's numbers | Against the KJV |
|---|---|---|---|---|
| 82 | *Asaphi cantio.* (3527) | **title and *DEus adstat … iudicans.* together verse 1**: the 1 stands beside the title, nothing beside *DEus*, and the 2 beside *dicans. Quousque* | 1–8 | in step |
| 83 | *Asaphi cantio musica,* (3547) | 1 = the title alone; 2 = *ODeus* | 1–18 | 2–6 = KJV 1–5; **6 = KJV 5–6** (*Nam conspirant … Hagarenorum*: 1738 has no number at *tabernacula*); 7–18 in step |
| 84 | *Præcinenda ad Gittith cantio Coranidarum.* (3583–3584) | 1 = the title alone; 2 = *OAmabiles* | 1–12 | 2–8 = KJV 1–7; **9 = KJV 8–9** (*Ioua Deus … Sela. Propugnaculum …*: no number at *Propugnaculum*); 10–12 in step |
| 85 | *Præcinenda cantio Coranidarum.* (3617) | 1 = the title alone; 2 = *FAuisti* | 1–14 | n = KJV n−1 |
| 86 | *Dauidis precatio.* (3649) | **title and *PRæbe … pauperi.* together verse 1** (the 1 beside the title; 2 at *Tuere*) | 1–16 | 1–9 in step; **10 = KJV 10–11** (*Nam solus … Erudi me … reuerentiam*: no number at *Erudi*); 11–16 = KJV 12–17 |
| 87 | *Coranidarum musica cantio.* (3697) | 1 = the title alone; 2 = *CVius* | 1–8 | **2 = KJV 1–2**; 3 = 3; **4–5 = KJV 4** (5 at *Adde Palæstinam*); 6–8 = KJV 5–7 |
| 88 | *Coranidarum cantio musica, præcinenda … Hemanis Ezrahitæ.* (3715–3717) | 1 = the title alone; 2 = *IOua* | 1–19 | n = KJV n−1 |
| 89 (to 6) | *Institutio Ethanis Ezrahitæ.* (3767) | 1 = the title alone; 2 = *TVam* | 1–6 | n = KJV n−1 |

**Placed by sense within the line** (the numeral stands beside the line, and the verse begins after a stop and a wider
space): 82: 2–6, 8; 83: 3–7, 8 (*Assyrii*), 9–13, 15–17; 84: 3–6, 7 (*Qui*), 8–10; 84:11–12; 85: 9, 11–13; 86: 2,
4–15; 87: 3, 6, 7, 8; 88: 3, 4, 5, 7, 8, 9; 88: 10–14, 16, 18, 19; 89: 3–6.

- 83:10 at *qui apud Endor* (the 10 beside *um, qui apud Endor*; KJV 10 *Which perished at Endor*).
- 84: the 9 stands beside *parituri. Ioua Deus armipotens,* and the 10 beside *vncti personam respice. Præ-*. Nothing
  stands beside *Iacobidarum. Sela. Propugnacu-*, so 1738's 9 runs on over KJV 9 (1750 numbers it the same way).
- 86:14 at *Tu vero* (the vote had 13 at *Domine*); 86:15 at *respice me* (the 15 beside *xilium propense, respice me,
  et*; KJV 16 *O turn unto me*; the vote had 14 at *et miserere*).
- 87:5 at *Adde* (line start), 87:6 at *De Sione* (the 6 beside *Aethiopia, … ille ibi natus est. De*; KJV 5 *And of
  Zion it shall be said*).
- **688 col. 0, numerals low**: 88:3 stands beside *mitte meas preces*, a line that opens mid-word, so the verse
  begins at *ad-* on the line above (KJV 2 *Let my prayer come before thee*). 88:4 stands between *meæ querimoniæ.
  Nam* and the next line (at *Nam*), 88:5 between *inferos … inter hu-* and *matos* (at *inter humatos*), and 88:7
  and 88:8 half a line low (at *Tu* and *Et*). **88:9's numeral stands beside *iracunde vrgens …*,** where no verse
  can begin. I placed 9 at *Atque ita meos* on the line below (KJV 8 *Thou hast put away mine acquaintance*), and
  1750 prints its 9 beside that line.
- 89:3–6: the numerals stand between lines, beside the line ends; placed at *Etenim*, *Percussi*, *Ego*, *Ergo cæli*.

### Misprints and odd forms kept as printed

- 3587 **Ionæ** (*desiderio atriorum Ionæ*, 84:3): a turned u, clear at 3×. 1750 *Iouae*. Kept.
- 3547 *Asaphi cantio musica,*: the title ends with a comma (3×), not a full stop.
- 3635 *ad dementiam* (85:9, *folly*), as printed, rightly.
- 3642 *exsistet* (*exſiſtet*; 1750 *exiftet*).
- 3680 *liberaris* (the vote had *libereris*; 1750 has *liberaris*).
- Tight commas, kept as printed: 3567 *Zebum,vt*, 3570 *Deus,vtere*, 3563 *Madianitis,vt*, 3718 *salutis,apud*.
- *caussam* (3533), *adpello* (3540), *adplica* (3674), *adsidue* (3759), *emti*/*exemti* (3726, 3728), *heredita-te*
  (3544), *Gebalenses* (3561), *Palæstina* (+686 0 900), *Palæstinam* (3705), *Aegyptum* and *Aethiopia* with *Ae*
  (3703, 3706).
- Lower-case starts after a stop, as printed: 85:7 *nonne*, 85:8 *exhibe*, 88:12–13 *scilicet*, 82:6 *equidem*.
- Note d *confer cum Psalm, 103,*: a comma after *Psalm* and another at the end (3×), as printed. Note i *Vide Iob, 3.*
- Stray marks, not type: before *feruore* (3623, *iræ ;feruore*) and before *angustiis* (3664); a mark after
  *occurrent:* (3639).
- 3750 *obliuionis*: at 1–3× the i looks like a long s, but at 6× it is a dotted i with a smudge.
- 3689 *ancillæ*: the second l and the æ are battered. I wrote the word.

### Paragraph indents and drop capitals

There is no indented text line on the three leaves. Indented title lines: 3584 (*ranidarum.*), 3716–3717. Lines
beside the drop capitals are indented for them: 3529–3530, 3549–3550, 3586–3587, 3619–3620, 3651–3652, 3699–3700,
3719–3720, 3769–3770. The drop capitals are 3528 *DEus*, 3548 *ODeus*, 3585 *OAmabiles*, 3618 *FAuisti* (the *A*
partly under a stain, read at 3×), 3650 *PRæbe*, 3698 *CVius*, 3718 *IOua* and 3768 *TVam*.

### Footnotes

- 686 **x)** `vide Psal. 76.`: its call stands in the margin before the drop capital **DEus** (3528, 82:1). Set after
  col. 0 (added).
- 686 **y)** `gubernatorum.`: call before **diuorum** (3529, 82:1).
- 686 **z)** `vt dignum est principe; hoc est, mortales, non deos immortales.`: call before **vtque** (3542, 82:7).
- 686 **a)** `Castra et porro milites, et populi.`: call before **tabernacula** (3558, 83:6).
- 686 **b)** `Ammonitis et Moabitis.` (*Ammo-/nitis* across the line): call before **Loto** (+686 0 901, 83:8).
  x–b are set after col. 0 (all added).
- 686 **c)** `Adludit ad fontem, quem Moses elicuit ex rupe.`: call after **vallem,** before *eam* (3598, 84:7). Set
  after col. 1 (added).
- 687 **d)** `confer cum Psalm, 103,`: call before the drop capital **FAuisti** (3618, 85:2). Set after col. 0
  (added).
- 688 **e)** `vide Esa. 54.`: call before **amat** (3699, 87:2). **f)** `Dei verba sunt.`: call before **Quum**
  (3703, 87:4). **g)** `ita pauci sunt illarum gentium homines, vt possint facile numerari, si cum Sioniis
  conferantur.`: call before **ille** (3706, 87:5). **h)** `eadem sententia est, si ego Ioua ceterorum populorum
  hominum numerum describam, certos et paucos inueniam. At si tuorum, o Sion, hoc est christianorum, tantus erit fons,
  vt sit præ multitudine canendum.`: call before **De** (3706, 87:6). **i)** `liber a terrestribus dominis atque
  negotiis. Vide Iob, 3.`: call before **inter mortuos** (3725, 88:6). e–i are set after col. 0 (3734–3738
  rewritten).
- 688 **k)** `apud inferos.`: call before **in obliuionis** (3750, 88:13). Set after col. 1 (3739 rewritten and moved,
  labelled `688 1 900`).

### G./L./H. marks and asterisks

- There are no G./L./H. marks on these leaves.
- **Asterisks with no note, taken out**: 3597 *\*Qui, si per flebilem* (84:7) and 3706 *Aethiopia,\* g ille* (87:5;
  the asterisk stands before the call g).

### Rows lost, added, removed

- **Removed (9)**: 3564 (686's running head), 3605 (687's running head), 3647–3648 (86's summary end), 3695–3696
  (87's summary end), 3764–3766 (89's summary).
- **Added (14)**: three col. 0 lines and three col. 1 lines split from joined rows (`+ 686 0 900–902`,
  `+ 686 1 903–905`); notes x, y, z, a, b, c, d; `% Q q 4 uitas`.
- **Rewritten**: 3604 → `% stat`; 3781 → `% fidem`; 3734–3739 → notes e, f, g, h, i, k (k moved after col. 1).
- **Words the vote lost, restored**: 3571 *vtere … vt stipula iactata vento* (the vote had *eis, vtrota, rota.*);
  3575 *ne perturba.* (the vote had *rbine.*); 3659 *tu, Domine,* (the vote lacked the comma).


### Wording doubts (1738 against 1750)

- 83:16 (3576) 1738 *et tuum requiratur nomen*; 1750 *vt tuum requiratur*. The page clearly has *et* (1×, 2×). Kept.
- Otherwise 1738 and 1750 differ only in spelling, stops and line breaks (1750 *appello*, *applica*, *Iouae* for
  *Ionæ*).

### Omission check (against the BSB/KJV)

I read every verse of 82:1–89:6 against the KJV. Each verse's content is on the page and in my reading. The places
where 1738 runs two KJV verses under one number (83:6, 84:9, 86:10, 87:2) still have both verses' words. 87:4–5 split
KJV 4 in two.

### Uncertain, for Claude to check on the page

- 88:9 at *Atque ita* although its numeral stands beside the line above (*iracunde*).
- 86:15 at *respice me* (numeral beside the line; KJV 16 *O turn unto me*).
- 3587 *Ionæ* (turned u, kept).
- 3618 *FAuisti*: the A is partly hidden by a stain.
- 3750 *obliuionis*: the i looks like a long s at low zoom.
- 82's verse 1 = title and *DEus adstat …* together (the 2 beside *dicans. Quousque*).

### Summary

261 rows written (256 in the range, less 9 removed, plus 14 added); 193 changed from the vote. I placed every verse
number again: the vote's numbering was wrong from 82:2 on.

## Reader 15: rows 3782–4045 (Psalm 89:6 – 94:11), leaves 689–691

I read every row on the whole page images (`1738-page-0689/0690/0691.jpg`), cut into column bands at 1.5× and zoomed
at 3–5× on doubtful letters, stops, calls, numerals and the footnotes. I checked 1750 (`sources/archive/1750/text.txt`
~88195–88420) for its numerals and wording. It has nearly the same line breaks and agrees with every verse start
below except where its own breaks differ. I took no word from it. None of the 75 doubts falls on leaves 689–691.

### How 1738 sets these psalms

As readers 01–14 found: a rule, a centred *PSAL. XC.*, an italic summary of two to five lines (hanging indent), a roman
title (its second and third lines indented), and a drop capital three lines high, set with the next letter in
capitals: *DOmine*, *QVi*, *COnuenit*, *IOua*, *DEus*. The text runs as prose in two justified columns, with no
indents within a psalm. *Sela* runs on inside the prose. No summary rows were left in the vote here (all five summaries
were already off).

Where the numerals stand:
- 689, a recto: col. 0's numbers in the gutter (left), on the line, legible; col. 1's at the right edge, on the line.
- 690, a verso: col. 0's at the left edge, on the line; col. 1's in the gutter (right), on the line.
- 691, a recto: col. 0's in the gutter, on the line except 92:3–5 and 92:13–14, which stand between lines (half a line
  low); col. 1's at the right edge, **between lines, half a line low** throughout Ps 93–94.

### Leaves and what is on them

- **689** (p. 617, recto; running head *Pſ. 89. LIBER III. 617*, not in the vote).
  - Col. 0: 89:6 (end)–26 (3782–3828). Notes l–p follow (added, `+ 689 0 900–904`).
  - Col. 1: 89:26–49 (3829–3876). **The vote split the line *quam friuolum creaueris omne* in two** (3874
    *friuolum creaueris omne*, 3875 *quam .*): written whole in 3874, **3875 removed**. Notes q, r (added,
    `+ 689 1 905–906`). At the foot: signature *Q q 5* and catchword *qui* (690 opens *qui non sit*), lost by the
    vote: added as `% Q q 5 qui` (`+ 689 1 907`).
- **690** (p. 618, verso; running head *618 PSALMORVM Pſ. 89. 90. 91.*, the vote's row **3877 *tfi8*: removed**).
  - **Upper tier** (89's end), across both columns: col. 0, 89:49–51 (3878–3883); col. 1, 89:51–53 (3884–3889), ending
    with the doxology *Laudandus Ioua in perpetuum; etiam atque etiam.* (89:53 = KJV 52, Book III's close).
  - Then a double rule and **PSALMORVM LIBER IIII.** in capitals across the page: not text, **not in the vote** (nothing
    to remove). The vote reads the tiers in page order: upper col. 0 (lines 4–9), upper col. 1 (lines 10–15), then
    the lower tier col. 0 (`\c 90` at line 18 on) and col. 1. I kept that order.
  - **Lower tier**, col. 0: *PSAL. XC.* (`\c 90`, 3890), a three-line summary (*Fidelium est præsidium Ioua æternus,
    … et pietate.*, not in the vote), title 3891, 90:1–15 (3892–3925; **3893 *jy*, drop-capital garbage, removed**).
    Note s: the vote's 3926 (garbage) rewritten.
  - Col. 1: 90:15–17 (3927–3934); a rule, *PSAL. XCI.* (`\c 91`, 3935), a four-line summary (*Quanta sperantium in Deo
    felicitas. … et inuocant Iouam*, not in the vote), title 3936, 91:1–10 (3937–3958). Then **3959 *cedet.* →
    `% cedet.`**: set flush right on its own line below *ac-*, it is the catchword (691 opens *cedet. Nam de te*).
- **691** (p. 619, recto; running head *Pſ. 91. 92. 93. 94. LIBER IIII. 619*, not in the vote).
  - Col. 0: 91:10 (end)–16 (3960–3972); a rule, *PSAL. XCII.* (`\c 92`, 3973), a four-line summary (*Ad populum Vates
    quo celebretur Ioua. … Solida piorum lætitia.*, not in the vote), title 3974, 92:1–15 (3975–4003). Note t: the
    vote's 4004 (*t } Dei promissum.*) rewritten.
  - Col. 1: 92:15 (end) (4005–4006); a rule, *PSAL. XCIII.* (`\c 93`, 4007), a two-line summary (*Ex mundi creatione
    Iouæ omnipotentia. Sternens populos Deus rebelles.*, not in the vote), title 4008–4010, 93:1–5 (4011–4023); a rule,
    *PSAL. XCIIII.* (`\c 94`, 4024), a five-line summary (*In improbos ad Iouam Vates. … Cum nefario Ioua non
    consentiens.*, not in the vote), title 4025–4026, 94:1–11 (4027–4045). At the foot, flush right, the catchword
    *minum* (692 opens *minum cogitationes*), not in the vote: added `% minum` (`+ 691 1 900`). No signature.

**`\c` rows**: 90–94 are all right (the page's *PSAL. XC.–XCIIII.*). I added none.

### Titles and verse numbers (1738's margin, against the KJV)

| Ps | Title (rows) | Verse 1 / 2 | 1738's numbers | Against the KJV |
|---|---|---|---|---|
| 89 (6–53) | (reader 14) | | 7–53 | 7–19 = KJV 6–18 (n = KJV n+1); **20 = KJV 19a** (*Tu aliquando … sententiam:*), **21 = KJV 19b** (*auxilium … extuli.*); 22–24 = KJV 20–22; **25 = KJV 23–24** (*Et eius hostes … cornu euehatur.*: no number at *tantaque*); 26–53 = KJV 25–52 |
| 90 | *Mosis diuini viri precatio.* (3891) | **title and *DOmine … sæculis.* together verse 1**: the 1 beside the title, nothing beside *DOmine*, 2 beside *Tu, qui ante* | 1–17 | in step |
| 91 | *G. Laudatorium carmen Dauidis.H.* (3936) | **title unnumbered `#0`**: the 1 stands beside *QVi habitas*, nothing beside the title | 1–16 | in step |
| 92 | *Musica cantio ad diem sabbati.* (3974) | 1 = the title alone; 2 = *COnuenit* | 1–15 | 2–8 = KJV 1–7; **8 = KJV 7–8** (*ideo germinare … excellente, Ioua.*: no number at *te in sempiternum*); 9–15 in step |
| 93 | *G, Ad pridie sabbati … carmen Dauidis, H.* (4008–4010) | **title unnumbered `#0`**; 1 = *IOua regnat* | 1–5 | in step |
| 94 (to 11) | *G. Dauidis cantio ad trinam sabbati. H.* (4025–4026) | **title unnumbered `#0`**; 1 = *DEus vltor* | 1–11 | in step |

**Placed by sense within the line** (numeral beside the line, verse begins after a stop and a wider space): 89: 7–9,
11–23, 24 (*vt eum*, after *confirmabo,*), 25–29, 31–34, 37–38, 39–47, 49, 50, 52, 53; 90: 3, 5–10, 12–15, 16; 91: 2,
3, 4, 5, 6, 8, 10, 11, 12, 13, 15; 92: 3–7, 9–13, 15; 93: 2, 4, 5; 94: 2, 3, 5–11.

- 89:21 at *auxilium* (the 21 beside *licitus es in hanc sententiam: n au-*; the call n stands before *auxilium*). So
  1738 splits KJV 19 in two (1750 the same).
- 89:24 at *vt eum non hostes* (beside *to confirmabo, vt eum non ho-*; KJV 22 *The enemy shall not exact upon him*).
- 89:26 at *Eiusque manum* (beside *nu euehatur. p Eiusque manum*; KJV 25 *I will set his hand also in the sea*).
  Nothing stands beside *tantaque eum fide*, so 1738's 25 runs over KJV 24.
- 89:48 at *Memineris* (line start; KJV 47 *Remember how short my time is*).
- 92:14: the 13 stands between *Libano proficient. Sati* and *Iouæ, in Dei*, the 14 between *Iouæ, in Dei …* and *et
  adhuc*. Both half a line low, so 13 at *Sati*, 14 at *et adhuc* (KJV 14 *They shall still bring forth fruit in old
  age*; 1750 prints its 14 beside *et adhuc*).
- 92:3, 4, 5: numerals between lines, placed at *tuam clementiam*, *decachordo*, *Sic enim* (KJV 2, 3, 4).
- 94: every numeral stands between lines below the line where its verse begins: 1 *DEus*, 2 *Inuehere*, 3 *Quousque*,
  4 *intoleranda* (line start), 5 *Populum*, 6 *Viduas*, 7 *et id videre*, 8 *Intelligite*, 9 *Scilicet aurium*, 10
  *scilicet gentium*. **94:11** stands beside the catchword *minum*, below *re docet homines, Ioua scit, ho-*: placed
  at *Ioua scit* (KJV 11 *The LORD knoweth the thoughts of man*).

### Misprints and odd forms kept as printed

- **4031 *quosque exsultabunt impii*** (94:3): the page clearly prints *quosque* (4×), for *quousque* (the line
  above has *Quousque*; 1750 *quousque*). Kept.
- 3821 *sic meo lacer* / 3822 *to confirmabo*: no hyphen after *lacer* (1.5×, 3×). Kept.
- 4003 *fetificabunt* (92:14; *fœtificabunt*), as printed.
- 3857 *irasceris*: the a is battered (looks like a turned a/ɔ); written *irasceris*.
- 3958 *clades tuam*: a faint broken mark after *clades* (not a comma, not a call; no note goes with it). Not written.
- 3968 *et ab eo*: a faint mark under the o (stray, not a comma). Not written.
- 3809 *iactantes iustitia*: a raised space (a lead) shows between the words, not type. Written with a space.
- Tight spacing, the space written: 3936 *Dauidis.H.* (written *Dauidis. H.*), 3938 *degis in omnipoten-*, 3811
  *cornu nostrum*, 3796 *mundum tu*.
- Tight commas kept as printed: 3827 *gnitate,vt*, 3857 *Rescidisti,quod*, 3858 *eras,eius*, 3910 *nostra,irato
  te,cedit*, 3913 *aut,(vt*, 3980 *blo,citharæque*, 3984 *tua,Ioua,quam*, 3991 *hostes,Ioua*, 3994 *extolles,velut
  vnicornis,meum*.
- 4008 **G,** (93's title): the mark after the italic G is a comma at 5× (written *G,*); 94's (4025) is a dot (*G.*),
  though small. 93's title also ends *Dauidis, H.* with a comma.
- 4005–4006 *in-* / *iquitatis* (*iniquitatis* divided *in-iquitatis*), as printed.
- *adsunt*, *adsidue*, *adfici-ant*, *adfligis*, *adspicies*, *adfulge*, *adfligunt*, *Aegyptum*, *Aetatis*,
  *Aetatem* with *Ae*; *ouant* (89:13, not *ouent*); *mutabo.* (89:35; a full stop at 1.5×).
- 89:34 *fallam.* then *Non meum* (35) on the next line, flush left: not an indent.

### Paragraph indents and drop capitals

No indented text line on the three leaves. Indented title lines: 4009–4010, 4026; the one-line titles of 90 (3891) and 92
(3974) are indented, 91's (3936) flush left. Lines beside the drop capitals are indented for them: 3892, 3894,
3895 (*DOmine*); 3937–3939 (*QVi*); 3975–3977 (*COnuenit*); 4011–4013 (*IOua*); 4027–4029 (*DEus*).


### Footnotes

- 689 **l)** `austrum.`: call before **dextramque** (3798, 89:13).
- 689 **m)** `occidens et oriens.`: call before **Tabor** (3799, 89:13).
- 689 **n)** `quæ hic Dauidi promittuntur, ad Christum successorem Dauidis sunt referenda.`: call before **auxilium**
  (3816, 89:21).
- 689 **o)** `potestas.`: call before **cornu** (3827, 89:25).
- 689 **p)** `ei imperium a mari ad Euphratem dabo.`: call before **Eiusque** (3828, 89:26). l–p are set after col. 0
  (all added). The stop after *dabo* is small (comma or full stop; written as a full stop, like *luna.*).
- 689 **q)** `scilicet sol et luna.`: call before **testis** (3854, 89:38).
- 689 **r)** `effecisti, vt præ malis consenuerit canusque sit factus.`: call before **Eius iuuentutis** (3869,
  89:46). q, r set after col. 1 (added).
- 690 **s)** `recordaris atque punis. vt Psal, 109.` (a comma after *Psal*): its call is a small mark set low after
  *abdita nostra* (3908, before *in tui vultus lumine, collocas*, 90:8); the vote's 3926, rewritten, after col. 0's
  lower tier. The call looks like a low *;* at 4×; matched by sequence (r on 689, t on 691) and sense (*collocas*).
- 691 **t)** `Dei promissum.`: call before **Quoniam** (3966, 91:14). The vote's 4004, rewritten, after col. 0.

### G./L./H. marks and asterisks

- *G. … H.* in the titles of 91 (3936), 93 (4008–4010: *G,* … *H.*) and 94 (4025–4026), kept.
- **Asterisk with no note, taken out**: 3917 *\*Quod si quis iræ tuæ vim* (90:11).
- A dark spot in the gutter before *Deum* (3941) is not an asterisk.

### Rows lost, added, removed

- **Removed (3)**: 3875 (half of 3874's line), 3877 (690's running head), 3893 (90's drop-capital garbage).
- **Added (9)**: notes l, m, n, o, p, q, r; `% Q q 5 qui` on 689; `% minum` on 691.
- **Rewritten**: 3926 → note s; 4004 → note t; 3959 → `% cedet.` (catchword); 3874 whole line restored.
- **Words the vote lost, restored**: 3963 *ad lapides offen-* (the vote *ad osten-*); 3894 *lum es perpetuis*;
  3897 *Deus*; 3972 whole line *amque ei salutem præstabo.*; 4027 *Deus vltor*; 3949 *luem* (vote *litem*).

### Wording doubts (1738 against 1750)

- 94:3 (4031) 1738 *quosque exsultabunt*; 1750 *quousque*. The page has *quosque* (misprint, kept).
- 92:4 (3982) 1738 *vt ad manum facta tuarum*; 1750 *ad manuum fata* (1750's OCR). The page has *manum*.
- 89:27 (3831) *ad-/pellabit*; 1750 *appellabit* (spelling).
- Otherwise 1738 and 1750 differ only in spelling, stops and line breaks.

### Omission check (against the BSB/KJV)

I read every verse of 89:6–94:11 against the KJV. Each verse's content is on the page and in my reading. Where 1738 runs
two KJV verses under one number (89:25, 92:8) both verses' words are there; 89:20–21 split KJV 19 in two.

### Uncertain, for Claude to check on the page

- 90:8's call s (3908): a small low mark after *abdita nostra*, taken as the call.
- 93's title *G,* (comma) vs 94's *G.*.
- 94:11 at *Ioua scit* (its numeral beside the catchword *minum*).
- 92:13–14 numerals half a line low (13 at *Sati*, 14 at *et adhuc*).
- 89:21 at *auxilium* (1738 splits KJV 19).
- Note p's stop after *dabo*.

### Summary

270 rows written (264 in the range, less 3 removed, plus 9 added); 221 changed from the vote. I placed every verse
number again: the vote's numbering was wrong from 89:7 on.

## Reader 16: rows 4046–4311 (Psalm 94:11 – 102:24), leaves 692–694

I read every row on the whole page images (`1738-page-0692/0693/0694.jpg`), cut into column bands at 1.4× and zoomed
at 3–5× on doubtful letters, stops, calls and the footnotes. I checked 1750 (`sources/archive/1750/text.txt`
~88595–88980) for wording. It has nearly the same line breaks; its OCR carries few numerals here, so it confirms
little of the numbering. I took no word from it. None of the 75 doubts falls on leaves 692–694.

### How 1738 sets these psalms

As readers 01–15 found: a rule, a centred *PSAL. XCV.*, an italic summary of two to four lines (hanging indent), a
roman title, and a drop capital three lines high set with the next letter in capitals: *ADeste*, *CAntate*, *IOua*,
*PErsonate*, *CLementiam*. Prose in two justified columns, no indents within a psalm.

Where the numerals stand:
- 692, a verso: col. 0's at the left edge, on the line; col. 1's in the gutter (right), on the line.
- 693, a recto: col. 0's in the gutter (left), on the line; col. 1's at the right edge, on the line.
- 694, a verso: col. 0's at the left edge, set a little below each line (about a third of a line; the page is warped
  at the foot of col. 0); col. 1's in the gutter, on the line.

### Leaves and what is on them

- **692** (p. 620, verso; running head *620 PSALMORVM Pſ. 94. 95. 96.*, not in the vote).
  - Col. 0: 94:11 (end)–23 (4046–4074); a rule, *PSAL. XCV.* (`\c 95`, 4075), a four-line summary (*Ad Iouam
    venerandum Vatis cohortatio. … Patrum prauitas, ac rebellio.*, not in the vote), title 4076, 95:1–6 (4077–4088).
    Note u: the vote's 4089 (garbage) rewritten, after col. 0.
  - Col. 1: 95:6–11 (4090–4104); a rule, *PSAL. XCVI.* (`\c 96`, 4105), a three-line summary (*Ad creata cuncta
    Vates. Laudes Iouæ tractandæ. Eiusdem actus, et opera commemoranda.*, not in the vote), title 4106–4108,
    96:1–11 (4109–4134). At the foot, flush right, **4135 *tone* → `% tonet`**: the catchword (693 opens *tonet
    mare*), below *tellus: in-*. No signature.
- **693** (p. 621, recto; running head *Pſ. 97. 98. 99. LIBER IIII. 621*: the vote's **4136 (col. 0) and 4178
  (col. 1), garbage of the head, removed**).
  - Col. 0: 96:11–13 (4137–4143); a rule, *PSAL. XCVII.* (`\c 97`, 4144), a three-line summary (*Christi
    restauratoris regnum. … Probitas laudata.*, not in the vote), title 4145–4146, 97:1–12 (4147–4171); a rule,
    *PSAL. XCVIII.* (`\c 98`, 4172), a three-line summary (*Vates ad creata cuncta. … Dauid seruatoris imago.*, not
    in the vote), title 4173, 98:1–2 (4174–4177). Note x after col. 0 (added, `+ 693 0 900`).
  - Col. 1: 98:2–8 (4179–4195); a rule, *PSAL. XCIX.* (`\c 99`, 4196), a four-line summary (*In Israele Iouæ
    regnum, omnipotentia. … Piorum preces non irritæ.*, not in the vote), title 4197, 99:1–9 (4198–4222). Notes y, z
    (added, `+ 693 1 900–901`). At the foot, flush right, the catchword *PSAL.* (694 opens with *PSAL. C.*), lost
    by the vote: added `% PSAL.` (`+ 693 1 902`). No signature.
- **694** (p. 622, verso; running head, if any, not in the vote).
  - Col. 0: **PSAL. C. at the head of the column**, not in the vote (the vote took it for the running head): added
    **`\c 100` as `+ 694 0 1`**. Its two-line summary (*Iouana sanctitas. Gentium contemplatio in Deo. Laudatio in
    templo, et adoratio.*) the vote kept as **4223–4224: removed**. Title 4225–4226, 100:1–5 (4227–4238); a rule,
    *PSAL. CI.* (`\c 101`, 4239), a three-line summary (*In regendo populo Vatis consilium. … Improbitas abigenda.*,
    not in the vote), title 4240, 101:1–8 (4241–4258; **two lines the vote lost added**, see below); a rule, *PSAL.
    CII.* (`\c 102`, 4259) at the column's foot, and the first two lines of its summary (*Ad Iouam Vates, eiusdem
    angustiæ. Contumeliosi hostes in Vatem. Exoptata vr-*, not in the vote). The page's one footnote, *a) Confer
    cum Psal. 86.*, prints under col. 0 (the vote's 4260), but its call stands in col. 1: moved after col. 1.
  - Col. 1: the summary's last two lines (*bis ac fani instauratio. Pro populo Vates adflictissimo. Spes in Deo
    constans.*), the vote's **4261–4262: removed**; title 4263–4264, 102:1–24 (4265–4310); note a (4260, rewritten,
    `694 1 900`); at the foot, flush right, the catchword *meas*: the vote's **4311 *VBgM* → `% meas`**. No
    signature.

**`\c` rows**: 95–99, 101, 102 right (the page's *PSAL. XCV.–XCIX.*, *CI.*, *CII.*); **`\c 100` added** at 694
col. 0's head.

### Titles and verse numbers (1738's margin, against the KJV)

| Ps | Title (rows) | Verse 1 / 2 | 1738's numbers | Against the KJV |
|---|---|---|---|---|
| 94 (11–23) | (reader 15) | | 12–23 | in step (12 beside *Beatus*) |
| 95 | *G. Laudatorium carmen Dauidis. H.* (4076) | **title unnumbered `#0`**: 1 beside *ADeste*, nothing beside the title | 1–12 | 1–7 in step; **8 = KJV 7b** (*Cuius vocem si hodie audieritis,*); 9–12 = KJV 8–11 |
| 96 | *G. Laudatorium carmen dauidicum, quum templum ædificatum esset post captiuitatem. H.* (4106–4108) | **title `#0`**; 1 beside *CAntate* | 1–13 | in step |
| 97 | *G. Dauidis cantio, quum in eius potestatem venisset terra, H.* (4145–4146) | **title `#0`**; 1 beside *IOua regnat* | 1–12 | in step |
| 98 | *Cantio. G. Dauidis. H.* (4173) | **title `#0`**; 1 beside *CAntate* | 1–8 | 1–7 in step; **8 = KJV 8–9** (no 9 in the margin: nothing beside *Iouæ: qui venit iudicatum terras*, checked at 1.4× and on the whole page) |
| 99 | *G. Cantio Dauidis. H.* (4197) | **title `#0`**; 1 beside *IOua regnat* | 1–9 | in step |
| 100 | *Cantio agendis gratiis. G. Dauidis, H.* (4225–4226) | **title alone 1** (1 beside the title); 2 beside *PErsonate* | 1–5 | **2 = KJV 1–2**; 3–5 in step |
| 101 | *Dauidis cantio.* (4240) | **title and *CLementiam … cantans.* together verse 1**: the 1 beside the title, nothing beside *CLementiam*, 2 beside *Ioua,cantans. Innocentiæ* | 1–8 | in step |
| 102 (to 24) | *Inopis precatio, quum angitur, et apud Iouam fundit orationem.* (4263–4264) | **title alone 1**; 2 beside *IOua, audi* | 1–24 | 1738 n = KJV n−1 (2–24 = KJV 1–23) |

**Placed by sense within the line** (numeral beside the line, verse begins after a stop and a wider space): 94: 13
(*vt securum*), 15 (*quin*, after the call u), 16, 17 (*nisi Ioua*), 18, 20, 22, 23; 95: 2–6, 7, 8, 9 (*nolite*), 11, 12
(*iratus*); 96: 2, 3, 5, 7, 8, 10, 11, 13; 97: 2, 3, 4–7, 9, 10, 11; 98: 2, 3 (*memor*), 4, 5, 6; 99: 2, 3, 4, 5, 6, 7
(*eosque*), 8, 9; 100: 3, 4, 5; 101: 2, 3, 4, 5, 7, 8; 102: 3, 4, 5, 6, 7, 9, 10 (*adeo vt*), 11 (*ob tuam*), 12, 13,
14 (*tu age*), 17 (*quod instaurauerit*), 18 (*et sollicitorum*), 19, 20, 21 (*audiendo*), 22 (*vt Iouæ nomen*), 23
(*quum populi*), 24.

- 96:6 at *quem penes* (line start; the 6 beside *quem penes est maiestas, et aucto-*; KJV 6 *Honour and majesty*).
- 97:3 at *Eum præcedit* (the 3 beside *iustitia et æquitate aptum. Eum*; *iustitia … aptum* is KJV 2b).
- 101:1–2: the numerals of 694 col. 0 stand about a third of a line low; the 1 has the same offset from the title as
  the 2 from *Ioua,cantans*, so the 1 belongs to the title and verse 2 begins at *Innocentiæ* (KJV 2 *I will behave
  myself wisely in a perfect way*). Check on the page.

### Misprints and odd forms kept as printed

- 94:19 *solicitudini-bus* (one l), 96:1 title *dauidicum* (lower-case d), 97:7 *simulacricolas*, 98:3 *israeliticam*
  (lower-case i), 102:7 *siluestrem* as *sil-/uestrem*, 102:12 *Aetas*, 99:4 *Iacobeos*.
- 100:4 (4235) **eum celebrantes**: the page has *eum* (clear at 1.4×); 1750 *cum*. Kept.
- 95:2 (4079) *Interpellemus eum*: the page and 1750 *eum*; the vote had *cum*.
- Tight spacing, the space written: 4076 *carmenDauidis.H.* (written *carmen Dauidis. H.*), 4061 *mihiIoua*, 4141
  *quivenit*, note z *inChananæam*.
- Tight commas and colons kept as printed: 4142 *iuste,et*, 4145 *cantio,quum*, 4147 *tellus,læten-*, 4149
  *caligine,solium*, 4182 *suetudinis,atque*, 4199 *insidet,commouea-*, 4217 *noster,qui*, 4235 *celebrantes,eius*,
  4242 *Ioua,cantans*, 4265 *IOua,audi*, 4268 *angustiis:præbe*, 4269 *aurem,inuocanti*, 4280 *mei,et*, 4294
  *tuum,Ioua*, 4309 *dem,regnaque*.
- 97's title ends *terra, H.* and 100's *Dauidis, H.* with commas, as printed.
- Stray marks, not written: 4057 a dot between *nisi* and *Ioua*; **4092 a raised mark like a high semicolon after
  *nis* (*gubernatio-/nis; populus*)**: no stop makes sense there and no note goes with it, so not written (check);
  4225 a bracket-like lead before *agendis*; 4244 a faint lead before *me* and a mark over the s of *venies*; note u's
  *et;initium* (a stray mark after *et*). 4137 *tonet*: the t battered.

### Paragraph indents and drop capitals

No indented text line on the three leaves. Indented title lines: 4107–4108, 4146, 4226, 4264; the one-line titles of
98 (4173), 99 (4197) and 101 (4240) are centred; 95's (4076) and the first lines of 96, 97, 100, 102 flush left. Lines
beside the drop capitals are indented for them: 4077–4079 (*ADeste*); 4109–4111 (*CAntate*); 4147–4149 (*IOua*);
4174–4176 (*CAntate*); 4198–4200 (*IOua*); 4227–4229 (*PErsonate*); 4241–4243 (*CLementiam*); 4265–4267 (*IOua*).

### Footnotes

- 692 **u)** `quin Messias æquum iudicium faciat. Vide finem Psal. 96. et initium Esaiæ 42.`: call before **quin**
  (4053, 94:15). *Esaiæ* has a battered E. After col. 0 (the vote's 4089, rewritten).
- 693 **x)** `ciuitates.`: call before **puellæ** (4162, 97:8 *Iudææ puellæ*). After col. 0 (added).
- 693 **y)** `tu qui regia es potentia.`: call before **Regia** (4204, 99:4). After col. 1 (added).
- 693 **z)** `quod eis aditum in Chananæam negauit. Vide Num. 20, 12. et Deut. 32. ad finem. et Ps. 106, 32.`: call
  before **eorum** (4219, 99:8 *tamen eorum factum vltus es*). After col. 1 (added). The *et* before *Deut.* is
  battered (like *es*); *Pſ.* written *Ps.*
- 694 **a)** `Confer cum Psal. 86.`: the letters start again at a on this page. Its call is a small *a* set before the
  drop capital of **IOua, audi** (4265, 102:1; zoomed at 4×); no call in col. 0. The note prints under col. 0, so
  moved after col. 1 (the vote's 4260, rewritten as `694 1 900`).

### G./L./H. marks and asterisks

- *G. … H.* in the titles of 95, 96, 97, 98 (*Cantio. G. Dauidis. H.*), 99 and 100 (*G. Daui-/dis, H.*), kept. 101's
  and 102's titles have none.
- No asterisks on the three leaves (the vote's *\*ouet* (4137) is the battered t of *tonet*; *tamen\*eorum* (4219) is
  the call z).

### Rows lost, added, removed

- **Removed (6)**: 4136, 4178 (693's running head); 4223–4224 (100's summary); 4261–4262 (102's summary end).
- **Added (7)**: `\c 100` (`+ 694 0 1`); note x; notes y, z; `% PSAL.` on 693; 101:2–3's lines *geram in mea
  familia. Non mihi* and *nequitiam proponam: maleficen-* (`+ 694 0 900–901`), lost by the vote, whose 4244 (*Sam
  pro -I'm: #2 -M»*) I rewrote as the line before them, *do ad me venies, sincera me mente*.
- **Rewritten**: 4089 → note u; 4260 → note a (moved after col. 1); 4135 → `% tonet`; 4311 → `% meas`; the vote's
  `#` numbers all placed again (wrong from 94:12 on: the vote numbered 94's verses 2–10).
- **Words the vote lost, restored**: 4061 *adminiculatur*; 4084 *altitu-*; 4245 *tiam sic exosus* (garbage); 4248
  *occulte alteri* (garbage).

### Wording doubts (1738 against 1750)

- 100:3 (4232) 1738 *facti simus, eius populus eiusque pascui oues*; 1750 *facti simus, eiusque pascui oues* (1750's
  OCR lacks *eius populus*; the Hebrew has *his people*). 1738 as printed.
- 100:4 (4235) 1738 *eum celebrantes*; 1750 *cum celebrantes*.
- Otherwise 1738 and 1750 differ only in spelling, stops and line breaks (1750 *sollicitudini-*, 1738 *solicitudini-*).

### Omission check (against the BSB/KJV)

I read every verse of 94:11–102:23 (KJV) against the KJV. Each verse's content is on the page and in my reading. Where
1738 runs two KJV verses under one number (98:8 = KJV 8–9; 100:2 = KJV 1–2) both verses' words are there; 95:8 splits
KJV 7.

### Uncertain, for Claude to check on the page

- 101's 1 (beside the title or *CLementiam*?) and 2 at *Innocentiæ* (694 col. 0's numerals sit low).
- 98: no 9 in the margin (8 = KJV 8–9).
- 4092 the raised mark after *nis* (not written).
- Note a's call before 102:1's drop capital, and the note moved after col. 1.
- 4244 and the two added lines (`+ 694 0 900–901`): the vote had only garbage for these three lines.

### Summary

267 rows written (266 in the range, less 6 removed, plus 7 added); 213 changed from the vote. I placed every verse
number again.

## Reader 17: rows 4312–4591 (Psalm 102:25 – 106:11), leaves 695–697

I read every row on the whole page images (`1738-page-0695/0696/0697.jpg`), with zooms of the titles, the margin
numerals beside the drop capitals, the stops in doubt and the footnote lines. I checked 1750 (`sources/archive/1750/text.txt`
~89180–89530) for wording: it has the same line breaks and the same margin numerals throughout 104–106, which confirms
my numbering; I took no word from it. None of the 75 doubts falls on leaves 695–697.

### How 1738 sets these psalms

As before: a rule, a centred *PSAL. CIII.*, an italic summary of four to eight lines (hanging indent), a roman title
where there is one, a drop capital three lines high with the next letter in capitals (*COllauda*, *COllauda*,
*CElebrate*, *CElebrate*). Prose in two justified columns, no indents within a psalm.

Where the numerals stand:
- 695 (recto): col. 0's in the gutter (left), on the line; col. 1's at the right edge, **about a line low in Ps 104**
  (each of 104:2–9 stands beside the line after the one where its verse begins; the sense and 1750 agree).
- 696 (verso): col. 0's at the left edge, on the line; col. 1's in the gutter (right), on the line or a little low.
- 697 (recto): col. 0's in the gutter (left), on the line, partly cut (*7*, *8* for 37, 38); col. 1's at the right
  edge, on the line or between lines.

### Leaves and what is on them

- **695** (p. 623, recto; running head *Pſ. 103. 104. LIBER IIII. 623*, not in the vote).
  - Col. 0: 102:24 end–28 (4312–4325); a rule, *PSAL. CIII.* (`\c 103`, 4326), a four-line summary (*Ardens Vates
    in Iouæ laudationes. … ad Iouam laudandum.*, not in the vote), title 4327, 103:1–15 (4328–4357). **Seven of the
    vote's col. 0 rows carried col. 1 halves**: 4338 (*et maiestate. d Qui lumine, quasi*), 4339 (*veste, indutus,
    cælos, tamquam ve-*), 4350 (*ad tui tonitrui sonum, in locum*): cut back to col. 0's line, the col. 1 lines
    placed where they stand (see below). Note b (added, `+ 695 0 900`).
  - Col. 1: 103:15 end–22 (4358–4376); a rule, *PSAL. CIIII.* (`\c 104`, 4377), a four-line summary (*Ad
    celebrandum Iouam sese cohortans Vates. … et in improbos preces.*, not in the vote), title 4378–4379, 104:1–9
    (4380–4400). 4382 and 4383 (the vote's *auctoritateveftitu».* / *gnuses.*) rewritten as lines 3–4 of 104
    (*gnus es, auctoritate vestitus,* / *et maiestate. #2 Qui lumine, quasi*); **added**: *veste, indutus, cælos,
    tamquam ve-* (`+ 695 1 900`) and *ad tui tonitrui sonum, in locum* (`+ 695 1 901`), the vote's col. 0 tails.
    Notes c, d, e (added, `+ 695 1 902–904`). Catchword *mnia* (4401 *mula* → `% mnia`). No signature.
- **696** (p. 624, verso; running head *624 PSALMORVM Pſ. 104. 105.*: the vote's **4453 (*Pf. 104. IOJ.*) removed**).
  - Col. 0: 104:9 end–31 (4402–4450). Notes f (4451, rewritten from the footnote garbage) and g (added `+ 696 0 901`).
  - Col. 1: 104:31–33 (4454–4460); a rule, *PSAL. CV.* (`\c 105`, 4461), a six-line summary (*Laudandus, quærendus
    Ioua. … Ex Aegypto populus in sanctas terras.*, not in the vote), **no title**, 105:1–16 (4462–4495). Notes h
    (added, `+ 696 1 900`) and i (4452 rewritten, moved after col. 1 where its call stands). Catchword *præ-* (4496
    *prar* → `% præ-`). No signature.
- **697** (p. 625, recto; running head *Pſ. 105. 106. LIBER IIII. 625*: the vote's **4497 (*Pf. 10 J. 106.*)
  removed**).
  - Col. 0: 105:17–38 (4498–4547). **4524 (*mutatut illorum*, a fragment of the next line) removed**; 4525 rewritten
    *ctantibus, #28 mutauit illorum a-*. Notes a (4548) and b (4591, the vote's last row, moved here from col. 1).
  - Col. 1: 105:38 end–44 (4549–4563); a rule, *PSAL. CVI.* (`\c 106`, 4564), an eight-line summary (*Populi nomine
    Vates ad gentes, vt laudent Iouam. … Iouana continens benignitas in rebellem populum.*, not in the vote), title
    *Halleluia.* (4565), 106:1–11 (4566–4589). Catchword *hostes* (4590 → `% hostes`); signature **R r** centred
    under the footnote line (added `+ 697 1 900`, `% R r`).

**Psalm 106 does not end on 697**: the page stops at 106:11 (*quum interim eorum / hostes*); its doxology (KJV 106:48)
and *PSALMORVM LIBER V.* are on 698 (reader 18). **`\c` rows**: 103–106 right (the page's *PSAL. CIII.–CVI.*).

### Titles and verse numbers (1738's margin, against the KJV)

| Ps | Title (rows) | Verse 1 | 1738's numbers | Against the KJV |
|---|---|---|---|---|
| 102 (25–28) | (reader 16) | | 25–28 | 25 = KJV 24 (at *sic adloquor*, line start, the numeral beside it; KJV 24 *I said*), 26 = 25 (*olim*), 27 = 26 (*Et illi*), 28 = 27–28 (*At tuorum … (qui annorum es infinitorum) perdurabunt*: KJV 27b sits in the parenthesis) |
| 103 | *Dauidis G. cantio. H.* (4327) | **title unnumbered `#0`**: nothing beside the title; 1 beside *COllauda* | 1–22 | in step. **The 2 is printed beside the drop capital's second line** (*et totum meum pectus*), but verse 2 by sense (KJV 2 *Bless the LORD … and forget not all his benefits*) begins at the second *Collauda* (4330), where I put it; from 3 on the numerals are on the line. Check |
| 104 | *G. Dauidis cantio super mundi statu. H.* (4378–4379) | **title `#0`**; 1 beside *Ioua mi Deus* (a line low, as all of col. 1's here), verse 1 at *COllauda* | 1–33 | 1–6 in step; **7 = KJV 7–8** (*te increpante … præcipitauerunt*); 8 = KJV 9 (*Eis tu*); **9 = KJV 10–11** (*Emittis … onagri sitim exstinguant*); 10–33 = KJV 12–35 |
| 105 | **none** | 1 beside *CElebrate* | 1–44 | 1–19 in step; **20 = KJV 20–21** (*rex … curauit: et domus suæ dominum … constituit*); 21–44 = KJV 22–45 (21 at *vt et proceres*) |
| 106 (to 11) | *Halleluia.* (4565, centred) | **title unnumbered `#0`**: 1 beside *CElebrate* | 1–11 | in step (the *Halleluia* title = KJV 1's *Praise ye the LORD*) |

**Placed by sense within the line** (the numeral beside the line, the verse after a stop): 102: 26, 27; 103: 3, 4, 5,
6, 7, 9, 10, 11, 13, 14, 15, 16, 17, 18, 20, 21, 22; 104: 10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23, 25, 27, 28,
29, 30 (*cuius*), 31, 32 (*cui*); 105: 3, 5, 6, 7 (*is Ioua*), 10 (*idque*), 11 (*promittens*), 12, 14 (*non permisit*),
15, 16, 18 (*cuius*), 19 (*vsque ad*), 20 (*rex*), 21 (*vt et*), 22, 23, 24, 25, 26 (*qui*), 28 (*mutauit*), 29, 30,
31, 33, 34 (*qui*), 35, 36, 37 (*gaudentibus*), 38, 39, 40, 41; 106: 3, 4, 5 (*vt electorum*), 6, 7, 8, 10 (*et ab*), 11
(*quum interim*).

- 104:2–9 placed on the line above their numerals (col. 1 a line low): 2 *Qui lumine* (numeral beside *veste,
  indutus*), 3 *Tuas aulas* (beside *contabulas*), 4 *Facis* (beside *tibi ex*), 5 *Terram* (beside *in suis
  basibus*), 6 *Quam quum* (between *commoueatur* and *profundo*), 7 *te increpante* (beside *ad tui tonitrui*), 8
  *Eis tu* (beside *terminum*), 9 *Emittis* (beside *quæ montes*). 1750 numbers the same places.
- 102:25 at the line's start *sic adloquor* (not at *mi Deus*, where the vote had it): KJV 24 begins *I said*.

### Misprints and odd forms kept as printed

- 105:15 *caussa*, 104:17 *caussa*; 104:15 *pinis* (1750 *pinnis*); 105:11 *chananæam* (lower case), 105:23, 27
  *chamea*; 105:39 *noctu*; 106:4 *adfice*.
- 103's title puts *G.* inside: *Dauidis G. cantio. H.*, as printed.
- Tight commas kept: 4372 *exercitus,eius*, 4394 *destinatum,(adscendentibus*, 4397 *statuisti,quem*, 4440 *te
  dante,colligunt,te*, 4517 *circumueniendos,conuertit*, 4572 *mei,Ioua*.
- Note i *De-/us* across the note's two lines: written *Deus* in its one row.
- 4358 a stray mark between *vt* and *flos* (not written).

### Paragraph indents and drop capitals

No indented text line. Title lines: 103's (4327) and 106's (4565) centred; 104's first line flush left, its second
(4379 *tu. H.*) indented. Lines beside the drop capitals indented: 4328–4330, 4380–4382, 4462–4464, 4566–4568 (106's
C spans two lines; the third, *Quis Iouæ*, is indented further as in the others).

### Footnotes

- 695 **b)** `animam suam vocat se ipsum.`: call before **anima** (4328, 103:1). After col. 0 (added).
- 695 **c)** `non habet,`: call before **nescit** (4360, 103:16). After col. 1 (added). The stop after *habet* looks
  like a comma (zoomed); kept.
- 695 **d)** `Dei opera cælestia,`: call before **Qui lumine** (4383, 104:2). After col. 1 (added). Comma as printed.
- 695 **e)** `terrestria.`: call before **Terram** (4388, 104:5). After col. 1 (added).
- 696 **f)** `nubibus.`: call before **fornicibus** (4406, 104:11 = KJV 13). After col. 0 (4451 rewritten).
- 696 **g)** `marina.`: call before **Tum vastum** (4432, 104:23 = KJV 25). After col. 0 (added).
- 696 **h)** `Laudate Iouam.`: call before **Halleluia** (4460, 104:33's end). After col. 1 (added; the vote had an
  asterisk for the call).
- 696 **i)** `nam Abrahamum vocat vatem Deus, Genes. 20, 7. et Iacobus moriens vaticinatur.`: call before
  **vatibus** (4493, 105:15). The note prints across the page's foot; moved after col. 1 (4452 rewritten).
- 697 **a)** `facienda præscriberet.`: call before **erudiret** (4510, 105:21 = KJV 22). After col. 0 (4548).
- 697 **b)** `Chamus pater fuit Misraimi, a quo Aegyptii.`: call before **chamea** (4512, 105:22 = KJV 23). After
  col. 0 (4591 rewritten and moved from col. 1's foot).

### G./L./H. marks and asterisks

- *G. … H.* in the titles of 103 (*Dauidis G. cantio. H.*) and 104 (*G. Dauidis cantio … statu. H.*), kept. 106's
  title *Halleluia.* has none; 105 has no title.
- No asterisks (the vote's *\*Halleluia* (4460) is call h).

### Rows lost, added, removed

- **Removed (3)**: 4453 (696's running head), 4497 (697's running head), 4524 (a fragment of 4525's line).
- **Added (9)**: note b; 104's lines *veste, indutus, cælos, tamquam ve-* and *ad tui tonitrui sonum, in locum*
  (`+ 695 1 900–901`; the vote had joined them to col. 0's 4339 and 4350); notes c, d, e, g, h; signature `% R r`.
- **Rewritten/moved**: 4338, 4339, 4350 cut back to their col. 0 lines; 4382–4383 rewritten as 104's lines 3–4; 4401
  → `% mnia`; 4451 → note f; 4452 → note i (after col. 1); 4496 → `% præ-`; 4548 → note a; 4591 → note b (after col.
  0); 4590 → `% hostes`. The vote's `#` numbers placed again throughout (it numbered 103 as 1–8 and 104 as 1–33 at
  wrong places, 105 from 1 at the wrong lines, and put *#24* on 105's closing *Halleluia*).
- **Words the vote lost or garbled, restored**: 4358 *flos*; 4472–4473 *miracu-/la* and *tias. O Abrahami stirps eius
  cul-* (garbage *tias. ab eo*); 4556 *sancte* (vote *fauste*); 4525 *ctantibus, mutauit illorum a-*.

### Wording doubts (1738 against 1750)

None beyond spelling and stops: 1750 has the same words line for line (1750 *pinnis* for 104:15 *pinis*; 1750
*sancle* = *sancte* at 105:41, confirming the page against the vote's *fauste*).

### Omission check (against the KJV)

Every verse of KJV 102:24–28, 103:1–22, 104:1–35, 105:1–45 and 106:1–11 has its content on the page and in my reading.
Where 1738 runs two KJV verses under one number (102:28 = KJV 27–28, 104:7 = 7–8, 104:9 = 10–11, 105:20 = 20–21) both
verses' words are there; 104:8's KJV wording (*They go up by the mountains …*) is Castellio's parenthesis
*(adscendentibus montibus, descendentibusque vallibus,)* in 1738's 7.

### Uncertain, for Claude to check on the page

- 103:1–2: the 1 beside *COllauda* and the 2 beside *et totum meum pectus* (the drop capital's lines); I took the
  title as `#0` and put 2 at the second *Collauda* by sense.
- 103's title unnumbered (`#0`) though the Hebrew counts *of David* in verse 1; likewise 106's *Halleluia.*
- 104:2–9 placed a line above their numerals (695 col. 1 a line low).
- 105:20–21: 21 beside *gubernatorem constituit: vt et*, taken at *vt et proceres* (20 = KJV 20–21).
- Footnotes c and d end in commas (*non habet,* / *Dei opera cælestia,*); 105:39 *Pe-* (the hyphen faint).

### Summary

286 rows written (280 in the range, less 3 removed, plus 9 added); 224 changed from the vote. Every verse number placed
again.

## Reader 18: rows 4592–4858 (Psalm 106:11 – 110 title), leaves 698–700

I read every row on the whole page images (`1738-page-0698/0699/0700.jpg`), cut into column bands at 1.75–1.8× and
zoomed at 3–5× on doubtful stops, the footnotes and the margin numerals. I checked 1750 (`sources/archive/1750/text.txt`
~89540–89900) for wording: it has nearly the same line breaks and margin numerals for 106–109, which confirms my
numbering; I took no word from it. None of the 75 doubts falls on leaves 698–700.

### How 1738 sets these psalms

As before: a rule, a centred *PSAL. CVII.*, an italic summary (hanging indent), a roman title where there is one,
a drop capital (two to three lines) set with the next letter in capitals (*CElebrate*, *COmposito*; 109's *O* is a
whole word: written *O Deus*). Prose in two justified columns, no indents within a psalm.

Where the numerals stand:
- 698 (p. 626, verso): col. 0's at the left edge, on the line or between lines (13, 14, 18); col. 1's in the gutter
  (right), on the line.
- 699 (p. 627, recto): col. 0's in the gutter (left), on the line, partly cut (*:o*, *:1*, *:2* …); col. 1's at the
  right edge, on the line in 107, **about half a line low in 108** (1 between the title and *COmposito*, 2 between
  *COmposito* and *ad canendum*, 3–6 between lines; 1750 puts each on the line above, which is where I placed them).
- 700 (p. 628, verso): col. 0's at the left edge, on the line in 108, half a line low in 109 (3, 4, 7, 9 between
  lines); col. 1's in the gutter (right), half a line low throughout (each numeral between the verse's line and the
  next).

### Leaves and what is on them

- **698** (p. 626, verso; running head *626 PSALMORVM Pſ. 106. 107.*: the vote's **4633 (*ri. leo. if.7*) removed**).
  - **The vote joined the two columns' lines** on this leaf: 4592–4600 and 4613 each carried col. 0's line and col. 1's
    line side by side; 4634 and 4635 (filed under col. 1) carried col. 0's lines 2 and 11 with col. 1's 2 and 11; and
    the vote's col. 1 rows 4636–4646 are col. 1's lines 12–22. I cut each row back to col. 0's line and added col.
    1's lines 1–11 and 23 as `+ 698 1 900–911`, where they stand. **4601** (*mili lull». i»liui …*, between col. 0's
    lines 11 and 12) is garbage: removed.
  - Upper tier, col. 0: 106:11 end–31 (42 lines: 4592, 4634, 4593–4600, 4635, 4602–4632).
  - Upper tier, col. 1: 106:31 end–45 (41 lines: `+` 900–910, 4636–4646, `+` 911, 4647–4664), ending with the
    doxology *Collaudetur Ioua Deus Israelitarum … dicatque populus omnis: amen. Halleluia.* (106:45 = KJV 48, Book
    IV's close, text).
  - Then a heavy rule and **PSALMORVM LIBER V.** in capitals across the page: not text, **not in the vote** (nothing
    to remove). The vote reads the tiers in page order: upper col. 0, upper col. 1, then the lower tier (`\c 107` filed
    as col. 0 line 80; the summary's end, the title and 107:1–2 as col. 1). I kept that order.
  - Lower tier, col. 0: *PSAL. CVII.* (`\c 107`, 4665) and a five-line summary (*Ex ærumnis ereptos laudare Iouam
    cupiens Vates. … Caritas est a delictis.*, not in the vote); col. 1: the summary's last two lines (*Ditiones
    mutans Ioua. Inflammati ad Iouam iusti.*, **4666–4667 removed**), the title *G. Halleluia. H.* (4668, centred),
    107:1–2 (4669–4670). Catchword *cant* (added `+ 698 1 912`). No signature, no footnotes.
- **699** (p. 627, recto; running head *Pſ. 107. 108. LIBER V. 627*: the vote's **4671 (*i. iyy. ivjji*) removed**).
  - Col. 0: 107:2 end–26 (4672–4720, 49 lines). Note c (added `+ 699 0 900`).
  - Col. 1: 107:26 end–42 (4721–4754); a rule, *PSAL. CVIII.* (`\c 108`, 4755), a two-line summary (*Semetipsum
    excitans Vates ad Iouæ laudationes. Orat Vates ne reiiciatur.*, not in the vote), title *Musica cantio Dauidis.*
    (4756), 108:2–6 (4757–4765). Catchword *re* (added `+ 699 1 900`); signature **R r 2** (4766 *Rr \* r* → `% R r
    2`); notes d, e (added `+ 699 1 901–902`).
- **700** (p. 628, verso; running head *628 PSALMORVM Pſ. 108. 109.*: the vote's **4816 (*Pf. log. 109.*) removed**).
  - Col. 0: 108:6 end–14 (4767–4789); a rule, *PSAL. CIX.* (`\c 109`, 4790), a three-line summary (*In calumniatores
    ad Iouam supplex Vates, confugiens ad Iouam in ærumnis. Celebratio beneficiorum Dei promissa.*, not in the vote),
    title 4791, 109:1–13 (4792–4815). **4781 (*Qtmm*) and 4784 (*Fer*)**, fragments of the lines 4782 and 4785,
    removed and their words restored there; **4795 (*niic ne i*)**, drop-capital garbage, removed. 4798 completed
    (*gnor immerito. Pro amore meo*: the vote had only *gnorimmcrito.*; *Pro amore meo* had strayed into 4848). Notes
    f, g, h (added `+ 700 0 900–902`).
  - Col. 1: 109:13 end–31 (4817–4856); 4779, 4780, 4799 and 4800 (col. 0 rows) carried col. 1's lines 13, 14, 34, 35:
    cut back, and those lines added as `+ 700 1 900–903`; **4845 (*Succurre mihi,*)**, a fragment of 4846's line,
    removed and joined there. A rule, *PSAL. CX.* (`\c 110`, 4857), a three-line summary (*Regnum Christi rediuiui in
    cælis. … Hostium ruina impendens.*, not in the vote), title *Dauidis cantio.* (4858), with the margin's 1.
    Catchword *Ait* (added `+ 700 1 904`). No signature.

**`\c` rows**: 107, 108, 109, 110 right (the page's *PSAL. CVII.–CX.*).

### Titles and verse numbers (1738's margin, against the KJV)

| Ps | Title (rows) | Verse 1 | 1738's numbers | Against the KJV |
|---|---|---|---|---|
| 106 (12–45) | (reader 17) | | 12–45 | 12–33 in step; **34 = KJV 34–35** (*Non deleuere … earum et facta didicerunt*); **35 = KJV 36–37** (*et statuas coluerunt … sacrificarunt cacodæmonibus*: the numeral beside *dicerunt, et statuas*); 36 = KJV 38 (*atque ita insontem*); **37 = KJV 39–40** (*Adeo suis factis … abhorruerit hereditatem*); 38–45 = KJV 41–48 (45 the doxology). 1750 has the same numerals |
| 107 | *G. Halleluia. H.* (4668, centred) | **title unnumbered `#0`**; 1 beside *CElebrate* | 1–42 | 1–4 in step; **5 = KJV 5–6** (*famelici … liberat ex periculis*); 6–42 = KJV 7–43 (6 *rectaque via*) |
| 108 | *Musica cantio Dauidis.* (4756) | **title `#1`** (Hebrew numbering), *COmposito* `#2` | 1–14 | 1738 n = KJV n−1 throughout; **10 is set at *Iudas meum est imperium*** (the numeral beside *capitis firmamentum. Iudas me-*), so 9 = KJV 8a, 10 = KJV 8b–9 |
| 109 | *Præcinenda cantio Dauidis.* (4791) | **title `#1`, and *O Deus … ne dissimula* in verse 1** (2 beside *la. Nam impium*), as in Ps 14/21/23 | 1–31 | in step with the KJV |
| 110 | *Dauidis cantio.* (4858) | **title `#1`**: the margin's 1 beside it; verse 1 runs on into *Ait Ioua Domino meo* on 701 (reader 19: no second 1 there, as in 109) | 1 | in step (the KJV's title is not numbered; its verse 1 is *The LORD said*) |

**Placed by sense within the line** (numeral beside the line, verse after a stop): 106: 13–21, 24–31, 33, 35 (*et
statuas*), 36, 37, 39–45; 107: 2, 3, 5–23, 25, 26 (*Vacillant*), 27, 29–33, 35–40, 42; 108: 3 (*Age*), 4–13 (10 at
*Iudas*); 109: 2, 4–16, 19, 20, 22–27, 29–31 (10 at *er-*, the line's end).

- At line starts: 106: 12, 22, 23, 32, 34, 38; 107: 4, 24, 28 (*tempestatem*: the line above ends *periculis,*), 34,
  41; 108: 2, 14; 109: 3 (*verbis*), 17 (*Et postquam*), 18 (*Vestiatur*), 21 (*Tu vero*), 28 (*Detestentur*).
- 107:36 at *agros conserant* (the numeral beside *pidum, agros conserant, vineas*; KJV 37 *sow the fields*; the vote
  had it at *vineas*).

### Misprints and odd forms kept as printed

- 106:20 *herbiuori bouis*; 106:22 *chamea* (lower case); 106:45 *Israelitarum* (no accent seen at 3×; 1750's OCR
  *Ifraélitarum*); 106:45 *omnis* (the vote *omnia*; the page clearly *omnis*, 1750 the same).
- 107:18 *adpellunt* (1750 *appellunt*); 107:26 *absumta*; 108:9 *Idumum* (1750 the same; cf. *Idumæum* two lines on);
  108:8 *læter*; 109:6 *satan* (lower case).
- Tight commas kept: 4593 *credentes,eius*, 4606 *Horebo,conflatum-*, 4808 *liberi,in-*; note e *ex Psal,57.et 60.*
  (*exPsal* set tight: space written).
- Words set tight, space written: 4593 *Itaque illi*, 4771 *Deus in*, 4852 *Agam Iouæ* (*AgamIouæ*), note c *vici et*.
- 4799 *comprecatione v-*: the line-end hyphen printed like a stop; written as a hyphen.
- 4830 a faint vertical mark before *iugi-* (spacing material): not written.

### Paragraph indents and drop capitals

No indented text line. Titles centred: 107's (4668), 108's (4756), 109's (4791), 110's (4858). Lines beside the drop
capitals indented: 4669–4670 (107's C, two lines), 4757–4759 (108's C, three lines), 4792–4794 (109's O, three lines).

### Footnotes

- 699 **c)** `Hebræa vox communis est vrbis, oppidi, vici et pagi,`: call before **oppidum** (4682, 107:6). After col.
  0 (added). The stop after *pagi* looks like a comma with specks (zoomed 5×): written as a comma; check.
- 699 **d)** `sterilem.`: call before **salsam** (4735, 107:33). After col. 1 (added).
- 699 **e)** `Psalmus hic confectus est ex Psal,57.et 60.`: call beside 108's drop capital **COmposito** (4757; it
  hangs on the psalm). After col. 1 (added).
- 700 **f)** `quem laudo.`: call before **laus** (4792, 109:1). After col. 0 (added).
- 700 **g)** `Deum pro illis comprecatus.`: call before **comprecatione** (4799, 109:4). After col. 0 (added).
- 700 **h)** `eius liberorum.`: call before **illorum** (4815, 109:13). After col. 0 (added).

### G./L./H. marks and asterisks

- *G. … H.* in 107's title (*G. Halleluia. H.*), kept. 108–110's titles have none.
- **Asterisk without note**: 107:22 before **Qui nauibus** (4712): taken out.

### Rows lost, added, removed

- **Removed (10)**: 4601 (garbage), 4633 (698's running head), 4666–4667 (107's summary end), 4671 (699's running
  head), 4781 (*Qtmm*) and 4784 (*Fer*) (fragments, rejoined to 4782, 4785), 4795 (drop-capital garbage), 4816 (700's
  running head), 4845 (*Succurre mihi,*, rejoined to 4846).
- **Added (25)**: 698 col. 1's lines 1–11 and 23 (`+ 698 1 900–911`, split from the vote's col. 0 rows); catchword
  `% cant`; note c; catchword `% re`; notes d, e; notes f, g, h; 700 col. 1's lines 13–14 and 34–35 (`+ 700 1
  900–903`); catchword `% Ait`.
- **Rewritten**: every row of 698 cut back to its own column; 4634, 4635 moved into col. 0; 4766 → `% R r 2`; 4798
  and 4848 completed / cut back. The vote's `#` numbers placed again throughout.
- **Words the vote lost or garbled, restored** (some): 4707 *interitu* (vote *interim*), 4732 *fluuios*, 4748
  *Pauperes*, 4740 *agros*, 4663 *omnis*, 4610 *conseruatoris*.

### Wording doubts (1738 against 1750)

None beyond spelling and stops: 1750 has the same words line for line (1750 *appellunt* 107:18; *Idumum* the same).

### Omission check (against the KJV)

Every verse of KJV 106:11–48, 107:1–43, 108:1–13 and 109:1–31 has its content on the page and in my reading. Where
1738 runs two KJV verses under one number (106:34 = KJV 34–35, 106:35 = 36–37, 106:37 = 39–40, 107:5 = 5–6) both
verses' words are there.

### Uncertain, for Claude to check on the page

- 106:35 at *et statuas coluerunt* (the numeral beside *dicerunt, et statuas*), so 34 = KJV 34–35.
- 108's numerals half a line low: I took 1 = title, 2 = *COmposito*, 3 = *Age, mea gloria*, as 1750 does.
- 108:10 at *Iudas* (not at *Moabus*, where the KJV/Hebrew verse begins).
- 109 and 110: title numbered 1 with the opening words in verse 1 (no second 1); reader 19 should not number *Ait*.
- Note c's last stop (*pagi,*); 106:45 *Israelitarum* (accent?).

### Summary

282 rows written (267 in the range, less 10 removed, plus 25 added); 219 changed from the vote. Every verse number
placed again.

## Reader 19: rows 4859–5118 (Psalm 110:1 *Ait* – 118:29), leaves 701–703

I read every row on the whole page images (`1738-page-0701/0702/0703.jpg`), cut into column bands at 2× and zoomed
at 4–6× on doubtful letters and stops (*quicnmque*, *ortu*, *tuta.*, *Hallelnia*, *Iacobea*, *eum*, *audiunt;*,
*gratias:*, the footnotes' last stops). I checked 1750 (`sources/archive/1750/text.txt` ~89895–90360) for numerals
and wording: it has nearly the same line breaks and the same numerals for 110–118; I took no word from it. None of the
75 doubts falls on leaves 701–703.

### How 1738 sets these psalms

As before: a rule, a centred *PSAL. CXI.*, an italic summary (hanging indent), a centred roman title (*Halleluia.* or
*G. Halleluia. H.*; 115 has none), a drop capital of two to three lines with the next letter in capitals (*AIt*,
*CElebrabo*, *BEatus*, *LAudate*, *QVum*, *NE*, *AMo*, *LAudate*, *CElebrate*). Prose in two justified columns, no
indents within a psalm. Each psalm of 111–117 ends with *Halleluia.* run into the last verse or on a line of its own
(113's printed *Hallelnia.*, 116's on its own line); 118 ends *qui æterna clementia est.* with no Halleluia.

Where the numerals stand:
- 701 (p. 629, recto): col. 0's in the gutter (left), on the line; col. 1's at the right edge, on the line in 112,
  **half a line low in 113** (1 between the title and *LAudate*, 2 between *Commen-* and *detur*, 3 below *Ab ortu*'s
  line, 4 beside the catchword *ria*).
- 702 (p. 630, verso): col. 0's at the left edge, on the line in 113–114, **half a line low in 115** (2, 3, 4, 5 each
  between a verse's line and the next); col. 1's in the gutter (right), on the line.
- 703 (p. 631, recto): col. 0's in the gutter (left), on the line; col. 1's at the right edge, on the line, except
  **27, 28, 29, set high between lines** (27 between *Deus Io-* and *ua nobis illucet*, 28 between *Tibi* and *Deus,
  extollo*, 29 between *Celebrate Iouam,* and *qui bonus*): each placed on the line above, by the KJV's verse and
  1750's numerals (27 at *Deus Ioua*, 28 at *Tibi*, 29 at *Celebrate*).

### Leaves and what is on them

- **701** (p. 629; running head *Pſ. 110. 111. 112. 113. LIBER V. 629*: the vote's **4859 (*Pujo, 1rr.1r2.n3.*)
  removed**).
  - Col. 0: 110:1 (*AIt Ioua*, running on from the title on 700) – 8 (4860–4879); a rule, *PSAL. CXI.* (`\c 111`,
    4880), a three-line summary (*Sese inflammans Vates ad Iouam laudandum. Dei gesta memoranda. Quæ vera hominum
    sapientia.*: its last line **4881 (*num sapientia.*) removed**), title *Halleluia.* (4882), 111:1–10 (4883–4902).
    Notes i, k, l, m, n after it (4903, 4946, 4947 rewritten and moved here; m, n added `+ 701 0 900–901`).
  - Col. 1: 111:10 end (4905–4907); a rule, *PSAL. CXII.* (`\c 112`, 4908), a three-line summary (*Quanta piorum
    beatitudo. Eorumdem ingenium, et mores. Impiorum liuor in probos.*, not in the vote), title *Halleluia.* (4909;
    **4910 *Bi*, drop-capital garbage, removed**), 112:1–10 (4911–4935); a rule, *PSAL. CXIII.* (`\c 113`, 4936), a
    three-line summary (*Inflammans Vates populos ad Iouam canendum. Diuina in rebus omnibus prouidentia, præsertim
    erga inopes ac steriles.*: its last line **4937 removed**), title *Halleluia.* (4938), 113:1–4 (4939–4944).
    Signature **R r 3** and catchword *ria* (4945 → `% R r 3 ria`). Note o after it (4904, the vote's note fragment,
    rewritten and moved here).
- **702** (p. 630; running head *630 PSALMORVM Pſ. 113. 114. 115. 116.*: not in the vote).
  - Col. 0: 113:4 end–9 (4948–4957, *Hallelnia.* its own line); a rule, *PSAL. CXIIII.* (`\c 114`, 4958), a two-line
    summary (*Euasio populi ex Aegypto. Iouæ miracula pro populo.*, not in the vote), title *G. Halleluia. H.*
    (4959), 114:1–8 (4960–4976); a rule, *PSAL. CXV.* (`\c 115`, 4977), a three-line summary (*Gloria non hominum sed
    Iouæ. Idolorum et Iouæ discrimen. Spes omnis in Deo collocanda. Felicitatio piis promissa.*, not in the vote),
    **no title**, 115:1–5 (4978–4988). Note p (4989 rewritten), note q (added `+ 702 0 900`).
  - Col. 1: 115:5 end–17 (4990–5015); a rule, *PSAL. CXVI.* (`\c 116`, 5016), a five-line summary (*Gratus erga Iouam
    bene merentem. Ad semetipsum Vates, quo redeat in vrbem, ad arcam. Gratiarum actio cum laude, et precibus ad
    Iouam. Adflictorum a Deo fauor. Vota laudationum ad Iouam præstanda.*, not in the vote), title *G. Halleluia. H.*
    (5017), 116:1–7 (5018–5031). Catchword *post-* (5032 *pes* → `% post-`); no signature. Note r (5033 rewritten).
  - The vote's col. 1 rows 5026–5031 were scrambled (*Ioua, libera hanc. #4 Ex* / *Exorabilis … neste*): rebuilt
    line by line from the page, *animam* restored.
- **703** (p. 631; running head *Pſ. 116. 117. 118. LIBER V. 631*: not in the vote).
  - Col. 0: 116:7 end–19 (5034–5057); a rule, *PSAL. CXVII.* (`\c 117`, 5058), a two-line summary (*Ad gentes omnes
    Vates, vti Iouam collaudent.*, not in the vote), title *G. Halleluia. H.* (5059), 117:1–2 (5060–5064); a rule,
    *PSAL. CXVIII.* (5065, the vote's `\c 133` → **`\c 118`**), a five-line summary (*Ab hostibus euasus Vates omnes
    hortatur, vt Iouam laudent. Quanta a Ioua securitas. In tabernaculum Vates ad Iouam laudandum. Ad sacerdotes
    Vates vti sacra faciant pro Iesu aduentante.*, not in the vote), title *G. Halleluia. H.* (5066), 118:1–3
    (5067–5071). Notes s, t, u, x (added `+ 703 0 900–903`).
  - Col. 1: 118:4–29 (5072–5118): **Psalm 118 ends on this leaf**, so reader 20 begins with 119. Signature **R r 4**
    and catchword *PSAL.* (added `+ 703 1 900`, `% R r 4 PSAL.`); note y (added `+ 703 1 901`).

**`\c` rows**: 111–117 right; **`\c 133` (5065) → `\c 118`** (the page's *PSAL. CXVIII.*).

### Titles and verse numbers (1738's margin, against the KJV)

| Ps | Title (row) | Verse 1 | 1738's numbers | Against the KJV |
|---|---|---|---|---|
| 110 | *Dauidis cantio.* (4858, reader 18, `#1`) | *AIt Ioua* runs on in verse 1 (no numeral beside it; 2 beside *lum pedum tuorum. Sceptrum*) | 1–8 | 1–2 in step; **3 = KJV 3a** (*Tuæ copiæ … facies*), **4 = KJV 3b** (*ex vtero auroræ … iuuentutis*: 4 beside *state facies, ex vtero*); 5–6 = KJV 4–5; **7 = KJV 6a** (*Vlciscetur … corporum*: 7 beside *irascetur … obtruncabit. Vl-*), **8 = KJV 6b–7** (*caput obtruncabit …*). 1750 has the same numerals |
| 111 | *Halleluia.* (4882) | **title `#1`, and *CElebrabo … cœtu.* in verse 1** (no numeral beside *CElebrabo*; 2 beside *tu. Magna*) | 1–10 | in step |
| 112 | *Halleluia.* (4909) | **title `#1`, *BEatus … delectatur.* in verse 1** (2 beside *delectatur. Potens*) | 1–10 | in step |
| 113 | *Halleluia.* (4938) | **title `#1`** (the 1 half a line low, between the title and *LAudate*, as all this column's numerals in 113), *LAudate … nomen.* in verse 1 | 1–9 | in step (6 at *humilia videt*) |
| 114 | *G. Halleluia. H.* (4959) | **title unnumbered `#0`**; 1 beside *QVum* | 1–8 | in step |
| 115 | none | 1 beside *NE nobis* | 1–17 | **2 = KJV 2–3** (*Ne quærant … quidquid ei libet, faciens*: 3 half a line low under *faciens. Illorum*, so at *Illorum*); 3–17 = KJV 4–18 (1738 n = KJV n+1) |
| 116 | *G. Halleluia. H.* (5017) | **title `#0`**; 1 beside *AMo* | 1–19 | in step |
| 117 | *G. Halleluia. H.* (5059) | **title `#0`**; 1 beside *LAudate* | 1–2 | in step |
| 118 | *G. Halleluia. H.* (5066) | **title `#0`**; 1 beside *CElebrate* | 1–29 | in step |

1750's OCR keeps 115's numerals only in fragments (15, 16 near the same lines); its 116–118 numerals agree with mine.

**Placed by sense within the line** (numeral beside the line, verse after a stop): 110: 2, 4 (*ex vtero*), 7 (*Vl-*,
line end), 8 (*caput*); 111: 2, 6 (*Fa-*), 7, 8, 9; 112: 2, 3, 4 (*Pro-*), 5–8, 10 (*Id*); 113: 2 (*Commen-*), 3, 5,
6 (*humilia videt*), 7, 8, 9; 114: 3, 4 (*Mon-*), 5, 6 (*Quid vobis*), 7, 8; 115: 2, 3, 4, 5, 6 (*Manus*), 7, 8 (*Vos*,
line end), 9, 10, 12 (*fortunabit Iouæ*), 13, 14, 16, 17; 116: 3, 5 (*Exo-*), 6, 8 (*qui et animam*), 9, 10, 11, 12,
13, 14 (*Io-*), 15, 16, 18 (*Iouæ mea vota*), 19 (*in atriis*); 117: 2 (*cuius*); 118: 2 (*Di-*), 3, 5, 6, 7, 8, 9, 10,
11 (*Ob-*), 13 (*Tu*), 15, 16 (*Iouæ dextra excellens*), 17, 18 (*Casti-*), 19, 20, 22, 23, 24, 25, 26, 27 (*Deus Io-*),
29 (*Celebrate*).
- At line starts: 110: 3, 5, 6; 111: 3, 4, 5, 10; 112: 9 (*Dispergit*); 113: 4; 114: 1, 2; 115: 1, 11 (*Ioua nostri*),
  15 (*Qui cælum*); 116: 1, 2 (*quoniamque*), 4 (*Iouæ nomen inuocaui*), 7 (*Redi*), 17; 118: 1, 4, 12, 14, 21, 28
  (*Tibi*).

### Misprints and odd forms kept as printed

- 111:10 **quicnmque** (4905; 5× zoom: the third letter after *qui* is closed at the top like *n*, a turned *u*; 1750's
  OCR *quicumque*): kept; **check**.
- 113:9 **Hallelnia.** (4957; clear at 5×, turned *u*; 1750 *Halleluia*): kept.
- 111:2 *studenda* (1750's OCR *stupenda*; the page clearly *ſtudenda*); 111:10 *præstant* (the vote *præstent*).
- 114:1 *Iacobea* (capital I, zoomed 4×); 114:7–8 *Iacobeorum*; 114:2 *Iudæi Israelitæ Deo*.
- 116:2 *ideo eum* (the vote *cum*; at 5× the letter has a crossbar like the *e* of *ideo*; 1750 *eum*); **check**.
- 118:10 *gentes*: the t broken (the vote's crop shows *gen'es*): written *gentes*.
- Tight commas kept: 702 *fugit,et* (4965), *tellus,ad* (4973), *loquuntur:oculos* (colon), *habent,neque* (4987),
  *faciunt,quicumque* (4994), *Iouæ,quorum* (4998, 5000), *vos,vestrosque* (5007); 703 *Iouæ,in* (5056),
  *portas,vt* (5100); 701 *pauperibus,durat* (4929).
- Words set tight, space written: 701 *mittet ex Sione Ioua* (4864), *Tuæ copiæ* (4866), *proborum concilio*
  (4884), *BEatus homo*, *animo est*; 702 *quicumque fidunt eis* (4994); 703 *postquam tibi*, *animam meam*.
- 113:3 **a stray mark after *ortu*** (4942: a raised comma-like sort above and a speck below, at 6×), not a stop of
  the sense (*Ab ortu solis ad occasum*): not written; **check**.
- 111:9 *tuta.* (a full stop at 2×; the 5× crop missed it); 115:5 *audiunt;* (a semicolon at 5×; 1750 *audiunt:*);
  118:28 *gratias: te* (a tilted colon at 5×).

### Paragraph indents and drop capitals

No indented text line. Titles centred: 4882, 4909, 4938, 4959, 5017, 5059, 5066. Lines beside drop capitals (indented
by the capital): 4860–4862 (110's A, three lines), 4883–4885 (111's C), 4911–4913 (112's B), 4939–4941 (113's L),
4960–4962 (114's Q), 4978–4980 (115's N), 5018–5020 (116's A), 5060–5061 (117's L, two lines), 5067–5069 (118's C).

### Footnotes

The notes run on across the page's foot (several to a line); each is its own row, after the column of its call.
- 701 **i)** `tot habebis discipulos, per quos hostes vincas, quam densus est ros matutinus. Vide Mich. 5,7.`: call
  before **ex vtero** (4868, 110:4), after an asterisk (taken out). After col. 0 (4903).
- 701 **k)** `vide Hebr. 5,6. et 6,20.`: call before **ad rationem** (4872, 110:5). After col. 0 (4946).
- 701 **l)** `ex redundante cæsorum sanguine bibi possit.`: call before **ex torrente** (4877, 110:8). After col. 0
  (4947).
- 701 **m)** `victor regnet.`: call (a blotted italic m) before **caput attollat** (4879, 110:8). After col. 0 (added).
- 701 **n)** `vide Iob. 28,28.`: call before **Sapientiæ** (4902, 111:10), after an asterisk (taken out). After col. 0
  (added).
- 701 **o)** `Huius Psalmi versus et dimidii versus in Hebræo incipiunt ordine litterarum.`: call beside 112's drop
  capital **BEatus** (4911; it hangs on the psalm). After col. 1 (4904, moved).
- 702 **p)** `in eis sanctitatem, potestatemque suam ostendit,`: call before **Deo** (4963, 114:2). After col. 0
  (4989). *potestatemque*: the t's worn like r; the last stop looks like a comma at 3× (check).
- 702 **q)** `contremiscendum est.`: call before **contremisce** (4973, 114:7). After col. 0 (added; printed at the
  foot of col. 1's side of the page).
- 702 **r)** `eo vbi siletur, hoc est ad interitum.`: call before **ad silentium** (5012, 115:17). After col. 1 (5033).
- 703 **s)** `a nullo homine sperandam salutem esse, sed tantum a Deo.`: call before **omnem** (5041, 116:11).
- 703 **t)** `Iouæ libabo vinum, qui me conseruauerit.`: call before **Poculum** (5044, 116:13).
- 703 **u)** `tanti suos faciat, vt eos perire non sinat.`: call before **suorum** (5048, 116:15).
- 703 **x)** `me liberasti.`: call before **mea rupisti** (5051, 116:16). s–x after col. 0 (added).
- 703 **y)** `expulsus Dauid, tamen rex euasit, quod idem accidit et Christo,`: call before **Lapis** (5104, 118:22).
  After col. 1 (added). The last stop has a tail at 5× (a comma): kept; check.

### G./L./H. marks and asterisks

- *G. … H.* in the titles of 114, 116, 117, 118 (*G. Halleluia. H.*), kept. 111–113's titles have none.
- **Asterisks**: 110:4 *\*i ex vtero* and 111:10 *\*n Sapientiæ* (each beside a note's call: asterisk taken out, call
  kept as the note); 113:5 *\* qui alta incolens* (no note): taken out.

### Rows lost, added, removed

- **Removed (4)**: 4859 (701's running head), 4881 (111's summary end), 4910 (drop-capital garbage), 4937 (113's
  summary end).
- **Added (9)**: notes m, n (701); q (702); s, t, u, x (703); `% R r 4 PSAL.`, note y (703).
- **Rewritten**: 4903, 4904, 4946, 4947 (footnote garbage) → notes i, o, k, l (4904 moved after 701 col. 1; 4946,
  4947 moved into col. 0); 4945 → `% R r 3 ria`; 4989, 5033 → notes p, r; 5032 → `% post-`; 5065 `\c 133` →
  `\c 118`; 5026–5031 rebuilt. Every `#` placed again.
- **Words the vote lost or garbled, restored** (some): 116:4 *animam* (5027), 116:8 *animam* (5035), 115:14
  *vestrosque* (5007), 116:10 *viuorum*, 115:17 *degressi*, 113:5–6 (*cælesti*, *incolens*).

### Wording doubts (1738 against 1750)

None beyond spelling, stops and misprints: 111:2 *studenda* (1750's OCR *stupenda*: likely 1750's OCR or 1750
itself; 1738 clear); 111:10 *quicnmque*, 113:9 *Hallelnia* (1750 *quicumque*, *Halleluia*); 116:2 *eum* (see above).

### Omission check (against the KJV)

Every verse of KJV 110:1–7, 111:1–10, 112:1–10, 113:1–9, 114:1–8, 115:1–18, 116:1–19, 117:1–2 and 118:1–29 has its
content on the page and in my reading. Where 1738 numbers differently (110:3–4 = KJV 3, 110:7–8 = KJV 6–7, 115:2 =
KJV 2–3), both verses' words are there.

### Uncertain, for Claude to check on the page

- 111:10 *quicnmque* (turned u?) and 116:2 *eum* (or *cum*?).
- 113:3 the stray mark after *ortu* (not written).
- 113's numerals half a line low: title `#1` (as in 111 and 112) rather than *LAudate*; 113:6 at *humilia videt*.
- 115's numerals half a line low: 2 = KJV 2–3, 3 at *Illorum* (1738 n = KJV n+1 from 3).
- 118:27–29 numerals set high between lines (27 *Deus Io-*, 28 *Tibi*, 29 *Celebrate*).
- 110:4 at *ex vtero* and 110:7 at *Vl-* (KJV 3b, 6a), as 1750.
- The last stops of notes p (*ostendit,*) and y (*Christo,*); 111:9 *tuta.*

### Summary

265 rows written (260 in the range, less 4 removed, plus 9 added); 212 changed from the vote. Every verse number
placed again. Psalm 118 ends on 703; reader 20 begins with `\c 119`.

## Reader 20: rows 5119–5402 (Psalm 119:1–139a), leaves 704–706

I read every row on the whole page images (`1738-page-0704/0705/0706.jpg`), cut into column bands at 2× and zoomed
at 3–5× on doubtful letters, stops and the footnotes (the call z, *Adfice*, *sedeant ,*, *frustra,habueris*,
*tem.*, *cælis.*, notes a, d, e). None of the 75 doubts falls on leaves 704–706. I did not use 1750 for words.

### How 1738 sets Psalm 119

As before: a rule, a centred *PSAL. CXIX.*, a four-line italic summary (hanging indent), the centred roman title
*G. Halleluia. H.* (no margin number beside it: **`#0`**), then the stanzas. **Each stanza is headed by the Hebrew
letter's name, spelt out in small italic, centred, on a line of its own, with a full stop**: *Aleph.*, *Beth.*,
*Gimel.*, *Daleth.* (its stop a raised dot), *He.*, *Vau.*, *Zain.*, *Heth.*, *Teth.*, *Iod.*, *Caph.*, *Lamed.*
(the a battered, raised: *L^amed.*), *Mem.*, *Nun.*, *Samech.*, *Ain.*, *Pe.*, *Zade.*; no Hebrew characters. Each
is written as a `% Name.` row in place, before its stanza. Only the first stanza has a drop capital (*BEati*, two
lines, the call z set before it); every other stanza opens flush left with an ordinary capital. Prose in two justified
columns; no indented line in the psalm.

**Numbering: continuous, 1–139 in my range, in step with the KJV throughout** (every stanza k starts at 8k−7: Aleph
1, Beth 9, Gimel 17, Daleth 25, He 33, Vau 41, Zain 49, Heth 57, Teth 65, Iod 73, Caph 81, Lamed 89, Mem 97, Nun 105,
Samech 113, Ain 121, Pe 129, Zade 137). I checked each verse's opening against the KJV's; none is merged, split or
moved. **I stop inside 139** (*Conficior indignatione, quod hostes mei tuorum dictorum sint imme-*, catchword
*mores.*): reader 21 begins with *mores.* (139's end) on 707.

Where the numerals stand:
- 704 (p. 632, verso): col. 0's at the left edge, mostly **half a line low** (3, 4, 5, 19, 20 between lines; each
  placed at the stop on the line above by sense and the KJV); col. 1's in the gutter (right), on the line.
- 705 (p. 633, recto): col. 0's in the gutter (left), **cut to their last digit or two** (*7*, *8*, *9*, *o*, *1*,
  *2*…; read as 47–70 by sequence, every one confirmed by sense against the KJV); col. 1's at the right edge, on the
  line, except 89–92 (Lamed), set half a line low between lines.
- 706 (p. 634, verso): col. 0's at the left edge, on the line (their first digit partly lost: *1o2*, *1o3*); col. 1's
  in the gutter (right), on the line.

### Leaves and what is on them

- **704** (p. 632; running head *632 PSALMORVM Ps. 119.*: not in the vote).
  - Col. 0: *PSAL. CXIX.* (`\c 119`, 5119, right); the summary *Vatis ardor ad legem Dei capessendam. Ex legis
    obseruantia felicitas. Lux mortalibus Dei verbum. In inuidos Vates et Dei derisores.* (**5120–5123 removed**);
    title *G. Halleluia. H.* (5124, `#0`); *Aleph.* (5125, garbage *H,* rewritten); 1–23 (to *tua decre-*). Note z
    (added).
  - Col. 1: 23 end (*ta meditor:*) – 46 (*… apud reges ora-*); catchword *culis* (added); no signature (verso).
    Note a (added).
  - **The vote joined col. 1's last seven lines onto col. 0's rows** 5162–5166, 5207, 5208 (*verum verbum …* to
    *culis*): split back, col. 0's half kept in those rows (5207, 5208 moved to col. 0, between 5164/5165/5166 in page
    order), col. 1's as `+ 704 1 903–909`. Missing headings *Daleth.* and *He.* added (`+ 704 1 901, 902`).
- **705** (p. 633; running head *Ps. 119. LIBER V. 633*: the vote's **5209 (*Pf.119.*), 5210 (*LIBfcK V.*)
  removed**).
  - Col. 0: 46 end (*culis loqui pudebit.*) – 70 (*… tua lege ob-*). Note b (added).
  - Col. 1: 70 end (*lectem.*) – 92 (*Nisi tua*); signature *R r 5* and catchword *mihi* (5306 *mihi* → `% R r 5
    mihi`; **5307 *Rrs* removed**, merged into it). *Caph.* added (`+ 705 1 901`). Notes c, d, e (added).
- **706** (p. 634; running head *634 PSALMORVM Ps. 119.*: not in the vote).
  - Col. 0: 92 end (*mihi lex esset …*) – 115 (*… Dei mei præcepta.*). *Nun.*, *Samech.* added (`+ 706 0 900, 901`).
    Note f (5355, the vote's *) infinitum est.* rewritten).
  - Col. 1: 116 – 139 (*… sint imme-*); catchword *mores.* (added; no signature, verso). *Ain.*, *Pe.* added.

**`\c` rows**: 119 right. No other psalm in the range.

### Verse numbers

Every `#` placed again from the margin (the vote numbered 1–66 across the psalm with almost every number wrong).
At line starts: 9, 10, 16, 17, 20, 21, 25, 33, 35, 41, 43, 54, 57, 61, 64, 65, 81, 86, 89, 102, 105, 112, 113, 116,
118, 119, 121, 129, 137; and 1 (*BEati*). All others within the line after the stop (e.g. 2 *Beati*, 3 *Qui sane*,
24 *tamen oracula*, 56 *Hoc*, 102 at the line start *de tuis* after *paream:*). Half-line-low numerals (704 col. 0,
705 Lamed) placed on the line whose stop and sense give the verse. No misprinted numeral seen.

### Misprints and odd forms kept as printed

- Note d **arco et contatabesco.**: *arco* (5× zoom: the second letter after *a* is r, the third looks like c, bold
  and blotted; sense *areo*); *conta-/tabesco* across the note's line break, *ta* doubled: written as one word
  *contatabesco*; **check**.
- Note e's Greek: **ἃ φημὶ** (a single blotted letter with breathing and accent above, then *φημὶ*; the sense wants
  *οὔ φημι*, 'nego'): my reading of the first letter is uncertain; **check**.
- 704 *Ioua,ne me frustra,habueris.* (5182): a comma-like mark between *frustra* and *habueris* (3× zoom), kept;
  **check** (possibly a stray quad).
- 704 *sedeant,* (5208): a small mark stands after *sedeant* with a space, out at the column's edge (4×): written as
  a comma (*sedeant, principes*); **check**.
- 704 *Adfice* (17; f with its bar at 4×); *Neue* (43, the u battered); *in tua instituta* (the t broken).
- 705 *quæ-/so* (76): the *s* of *so* is a long s set high, a raised sort: written *so*.
- 705 *bus,tuaque mandata exsequentibus* (5244): no stop at the line's end (63 runs into 64's *Benignitate*).
- 706 *Iuraui; (id* (106): the semicolon before the parenthesis, as printed.
- Tight commas kept: 704 *tum,qui*, *principes,tamen*, *tua,meæ*, *Ioua,ne*, *Ioua,tua*, *oracula,non*; 705
  *præceptis,quæ*, *bus,tuaque*, *misericordia,vt viuam* (also *vt viuam* set tight: space written), note e
  *legem,vt*; 706 *me,quam*, *est,quum*, *iniuriis,et*.
- Words set tight, space written: 704 *quum agentes*, *pro consiliariis*; 705 *sum est*; 706 *meo palato*.
- 704 *Ioua,* (13): a speck under the comma (4×), not written.

### Paragraph indents and drop capitals

No indented text line. Title centred (5124); the eighteen stanza headings centred. Drop capital: 119's *B* (*BEati*,
5126–5127, two lines).

### Footnotes

- 704 **z)** `Scriptum est in Hebræo carmen hoc ordine litterarum, quæ singulæ singulorum octonariorum versus
  incipiunt.`: call (superscript z) before the drop capital **BEati** (5126): it hangs on the psalm. After col. 0.
  *octonariorum* printed with the ct ligature, the *a* blotted.
- 704 **a)** `scilicet ex angustiis,`: call before **explicueris** (5184, 32). After col. 1. The last stop has a tail
  at 3× (a comma), kept; check.
- 705 **b)** `in hac vita, in qua peregrinus sum, æuique breuis.`: call before **in peregrinationis** (5227, 54).
  After col. 0.
- 705 **c)** `recte.`: call before **vere a te premi** (5270, 75). After col. 1.
- 705 **d)** `arco et contatabesco.`: call before **Sum enim** (5286, 83; the vote's asterisk). After col. 1.
- 705 **e)** `contra tuam legem,vt Græci dicunt, ἃ φημὶ nego.`: call before **non sane ex tua lege** (5292, 85).
  After col. 1.
- 706 **f)** `infinitum est.`: call (italic f) before **perquam late patet** (5317, 96). After col. 0.

### G./L./H. marks and asterisks

*G. … H.* in the title (*G. Halleluia. H.*), kept. No asterisk without a note.

### Rows lost, added, removed

- **Removed (7)**: 5120–5123 (summary), 5209–5210 (705's running head), 5307 (*Rrs*, merged into 5306).
- **Added (21)**: notes z, a, b, c, d, e; headings *Daleth.*, *He.*, *Caph.*, *Nun.*, *Samech.*, *Ain.*, *Pe.*;
  704 col. 1's seven last lines (`+ 704 1 903–908` text, 909 `% culis`); `% mores.` on 706.
- **Rewritten**: 5124 (title), 5125, 5140, 5155, 5201, 5215, 5231, 5247, 5263, 5299, 5318, 5397 → stanza headings;
  5355 → note f; 5306 → `% R r 5 mihi`; 5162–5166, 5207–5208 split (above).

### Wording doubts

None in the text beyond the vote's garbling: every line read on the page. The vote's *periretu* (5309) is *perirem*;
*Tims Anu* (5312) *Tuus sum*; *crudi* *erudi*. Notes d and e as above.

### Omission check (against the KJV)

Every verse of KJV 119:1–138 and the first half of 139 has its content on the page and in my reading, each under its
own number; no line lost.

### Uncertain, for Claude to check on the page

- Note e's Greek first word (ἃ?) and note d's *arco* / *contatabesco*.
- 704 *frustra,habueris* (5182) and the mark after *sedeant* (5208).
- 704 col. 0's half-line-low numerals (3, 4, 5, 19, 20) and 705 col. 0's cut gutter numerals (47–70, by sequence).
- The stops ending note a (*angustiis,*) and 705 *seruiunt.* (5305; a small mark).

### Summary

298 rows written (284 in the range, less 7 removed, plus 21 added); 236 changed from the vote. Every verse number
placed again. Psalm 119:1–139 (to *imme-*); reader 21 begins with *mores.* on 707.

## Reader 21: rows 5403–5649 (Psalm 119:139b–129:8a), leaves 707–709

I read every row on the whole page images (`1738-page-0707/0708/0709.jpg`), cut into eight column bands per column
at 2× and zoomed at 4–8× on doubtful letters, stops, margin numerals, footnote letters and calls (*mores,*, *Vosem*,
*remoti,*, *formido,*, the calls g/h/i and notes a)/b)/?) on 707, *qnum*, the numerals of 124 and 129, the stops of
notes i and t). None of the 75 doubts falls on leaves 707–709. I used 1750 (`text.txt` lines 90765–91200, same line
breaks almost throughout) only to compare wording; it prints no margin numerals for these psalms and no footnotes.

### How 1738 sets these psalms

As reader 20 found for 119, and as earlier readers for the rest: a rule; a centred *PSAL. CXX.*; a two- or three-line
italic summary with a hanging indent; then the title, roman, **centred** on its own line (*Carmen gradarium.*, *Carmen
gradarium, Dauidis.*, *… Solomonis.*); then verse 1 with a **three-line drop capital** followed by a capital (*QVum*,
*ATtollo*, *DElector*, *AD te*, *NIsi*, *QVi*, *QVum*, *NIsi*, *BEatus*, *SAepe*). Prose in two justified columns;
no indented text line anywhere in the range; capitals only at sentence starts. 119's last stanza headings are the
letters' names in small centred italic with a stop: *Coph.* (the p broken, read *Coph.*), *Res.*, *Sin.*, *Thau.*,
each a `%` row before its stanza; no Hebrew characters; no drop capital after them.

**Every title here is a Song of Ascents**: *Carmen gradarium.* (120, 121, 124, 125, 126, 128, 129), *Carmen
gradarium, Dauidis.* (122, 123), *Carmen gradarium, Solomonis.* (127).

### Leaves and what is on them

- **707** (p. 635; running head *Ps. 119.120 LIBER V. 635*: the vote's **5403 (*t. rip. 129*) removed**).
  - Col. 0: 119:139 end (*mores,*) – 163 (*… amans*); headings *Coph.* (5413), *Res.* (5428), *Sin.* (5446).
  - Col. 1: 119:163 end (*tuam legem.*) – 176; *Thau.* (**added**, `+ 707 1 900`; the vote lost it); rule,
    *PSAL. CXX.* (`\c 120`, 5480), summary *Exoratus a Vate Ioua. Contra vitilitigatores idem. A detractore quanta
    calamitas impendeat.* (not in the vote); title (5481); 120:1–7. Catchword *PSAL.* (**added**, `+ 707 1 901`;
    the vote had it glued to 5494 as *\*™tt- PSAL.*, now *clinant.*). No signature. Notes g, h, i after col. 1.
- **708** (p. 636; running head *636 PSALMORVM Ps. 121.122.123.124.125.*: not in the vote).
  - Col. 0: *PSAL. CXXI.* (`\c 121`, 5495), summary (not in the vote), 121 whole; *PSAL. CXXII.* (`\c 122`), summary
    (not in the vote), 122 whole; notes k, l, m (**added**, `+ 708 0 900–902`, placed before the next `\c`); *PSAL.
    CXXIII.* and its two-line summary at the column's foot (`\c 123`, 5532; its title and text head col. 1).
  - Col. 1: 123 title and 1–4; *PSAL. CXXIIII.* (`\c 124`), summary; 124 whole; *PSAL. CXXV.* (`\c 125`), summary
    *Qui Iouam in auxilium obsecrant, ii per ipsum in tuto nauigant procul ab impietate. Pro iustis oratio.*: the
    vote kept its last line as text (**5564 *Pro iuflu oratio.* removed**); 125:1–3 (to *admo-*); catchword *ueant*
    (5574 → `% ueant`). Note n (**added**, `+ 708 1 900`).
- **709** (p. 637; running head *Ps. 126.127.128.129. LIBER V. 637*, cut at the image's top: not in the vote).
  - Col. 0: 125:3 end – 5; *PSAL. CXXVI.* (`\c 126`), summary (not in the vote), 126 whole; *PSAL. CXXVII.*
    (`\c 127`), summary *Nulla mortalis vita Ioua non defendente. Sunt a Ioua filii parentes sustentandi gratia.*:
    **5597, 5598 removed** (its last two lines); title (5599); 127:1–5 (to *Felices,*). Notes o–t after col. 0.
  - Col. 1: 127:5 end (*qui talibus …*) – *curia.*; *PSAL. CXXVIII.* (`\c 128`), summary (not in the vote), 128
    whole; *PSAL. CXXIX.* (`\c 129`), summary (not in the vote), 129:0–8 (to *ne-*); catchword *que* (5645 →
    `% que`). Note u after col. 1. Psalm 129:8 continues on 710 (*que dicunt viatores …*, reader 22).
- **The vote joined 127's first two lines (col. 0) with 129's first two (col. 1)** in 5633–5634 (*NIsi ioua domum s
  instruat, fru- £1 Aepe oppugnatus sum a pueri-*): split, col. 0's halves kept in 5633, 5634 (moved to 709 col. 0,
  lines 35–36, before 5600 in page order), col. 1's as `+ 709 1 900, 901` (*SAepe … pueri-*, *tia, (dicat Israelita.)
  Sæpe*). The vote's footnote rows were scattered (5452–5453 on 707 col. 0; 5610 and 5646–5649 on 709 col. 1):
  rewritten as one note per row, in their columns (below).

**`\c` rows**: 120–129 all right, each where the page's *PSAL.* stands.

### Verse numbers (every `#` placed again; the vote's were 67–102 for 119:140–176 and wrong in most psalms)

| Psalm | Title | Where each verse starts | Against the KJV |
|---|---|---|---|
| 119 | — | 140 *Probatissima* … 176 *Erro*; at line starts 143, 145, 152, 153, 154, 155, 161, 162, 163, 165, 169, 174, 175 | in step, 140–176 |
| 120 | 1 (with *QVum … exaudit me.*) | 2 *Io-/ua,libera*, 3 *Quid*, 4 *sagittæ*, 5 *Hei mihi*, 6 *Ego*, 7 *qui, me pacis* | in step |
| 121 | 1 (with *ATtollo … auxilium.*) | 2 *Au-/xilium*, 3 *Non sinet*, 4 *Scito*, 5 *Ioua tuus*, 6 *Te neque*, 7 *Ioua te ab*, 8 *Ioua te et* | in step |
| 122 | 1 (with *DElector … domum.*) | 2 *Adstant*, 3 *Hie-/rosolyma exstructa*, 4 *Quo*, 5 *Illic*, 6 *Orate*, 7 *Sit pax*, 8 *Propter fratres*, 9 *Propter do-/mum* | in step |
| 123 | 1 (with *AD te … cælicola.*) | 2 *Et quidem*, 3 *Miserere*, 4 *quorum* | in step |
| 124 | **1 alone** | **2 *NIsi*** (margin 2 beside the drop-capital line), 3 *iam pridem nos viuos*, 4 *iam pridem nos aquæ*, 5 *iam pridem nos impoten-*, 6 *Agimus*, 7 *Vita*, 8 *Nobis* | 2 = KJV 1–2; 3–8 in step |
| 125 | 1 (with *QVi … immobilis.*) | 2 *Et montes*, 3 *Non enim*, 4 *Benefac*, 5 *Qui ve-/ro* | in step |
| 126 | 1 (with *QVum … somniare.*) | 2 *Tunc et ora*, 3 *tunc dictitabatur*, 4 *Ioua nobis*, 5 *Reuoca*, 6 *Qui serunt*, 7 *Qui flendo* | 1 = KJV 1; 2 = 2a; 3 = 2b; 4–7 = 3–6 (1738 has 7) |
| 127 | 1 (with *NIsi … custos.*) | 2 *Fru-/stra et summo*, 3 *Liberorum*, 4 *Quales*, 5 *Felices* | in step |
| 128 | 1 (with *BEatus … normam.*) | 2 *Labore*, 3 *Vxor*, 4 *Sic quidem*, 5 *Sic te*, 6 *Vi-/deas* | in step |
| 129 | **`#0`** | **1 *SAepe*** (margin 1 beside the drop-capital's first line, not the title), 2 *Sæpe oppugnatus*, 3 *Dorsum*, 4 *Ioua iustus*, 5 *Turpiter*, 6 *suntque*, 7 *qua neque*, 8 *ne-/que* | in step (8 continues on 710) |

Where the numerals stand: 707 col. 0's at the left (gutter) edge, on the line, some first digits faint or cut (*14o*, *I52*, *16z*:
read by sequence); col. 1's at the right edge, on the line. 708 col. 0's at the left edge, mostly on the line
or a little low (122's 2–9 a third of a line low); 708 col. 1's (123–125) and 709 col. 1's (128–129) **half a line
low**, each placed on the line above it, where the stop and the sense give the verse; one exception: **129:4** stands
below the line *meum arauerunt …, longos* (no break there), placed by sense at *Ioua iustus* on the next line (KJV 4).
709 col. 0's at the left edge, on the line. No misprinted numeral.

The two titles that differ from their neighbours (**124 numbered 1 alone; 129 unnumbered**) follow the numeral's
position under that column's half-line-low rule; **please check on the page** (708 col. 1, the *2* right of *NIsi …
(dicant*; 709 col. 1, the *1* right of *SAepe … pueri-*). Read the other way, 124:2 would start at *nisi Ioua nobis
ad-/fuisset* (KJV 2) and 129's title would be 1 with *SAepe … Israelita.*; either way the words are the same.

### Misprints and odd forms kept as printed

- **119:149 *Vosem*** (5420; 5× zoom: a closed, s-shaped third letter; 1750 *Vocem*): kept as printed; **check**
  (possibly a battered c).
- **119:139 *mores,*** (5404; a comma with a short tail at 6×; reader 20's catchword on 706 is *mores.*): kept.
- **119:161 *formido,*** (5448; a comma at 5×; 1750 *formido.*), then *Lætor* with a capital: kept.
- 119:151 *remoti,* then *Ades* (comma at 4×; 1750 *remoti.*): kept.
- **124:2 *qnum*** (5549; a turned u; 1750 *quum*): kept.
- 126:5 *amnium ritu meridianorum* (as 1750; the sense *streams of the south*), 127:3 *hereditas*, 128:5 *sionius*,
  126:1 *sionios*: as printed.
- Battered letters written as the word: 119:144 *oraculorum* (a stain over *ulo*), 122:9 *bono* (the n broken),
  125:1 *immobilis* (the first m blotted), 126:4 *lætabamur* (the m broken), 119:157 *conser-* (hyphen faint).
- Stray quads / marks not written: before *oblitus* (5430), after *me* (5436, *me' pro*), before *qui* (5492),
  *vt.seruo-* (5535), before *impoten-* (5554), *manu]* (5608), before *ab-* (5638), *qua 'neque* (5643), after
  *implet* (5644), before *eis* in note q.
- Tight commas kept: *uerto,a*, *Considera,me*, *tutelam,Ioua,tuaque*, *inuoco,exaudit*, *ua,libera*,
  *adfuisset,(dicant*, *maleficis,saluis*, note t *est,Liberi*.
- Words set tight, space written: *ego et*, *hoc scio*, *data amare*, *Viuat hæc*, *vt te*, *animam a*, *sis labiis*, *bit custos*, *ter adest*, *reuocaret Ioua*, *a Ioua*, note h *vrit vt*.
- 129:1 *( dicat* (a space after the parenthesis): written *(dicat*.

### Paragraph indents and drop capitals

No indented text line. Titles centred (5481, 5496, 5513, 5533, 5546, 5565, 5581, 5599, 5616, 5632); the stanza
headings *Coph.*, *Res.*, *Sin.*, *Thau.* centred. Drop capitals (three lines each): 120 *Q* (5482), 121 *A* (5497),
122 *D* (5514), 123 *A* (5534), 124 *N* (5547), 125 *Q* (5566), 126 *Q* (5582), 127 *N* (5633), 128 *B* (5617),
129 *S* (`+ 709 1 900`).

### Footnotes

- 707 (all three called in col. 1, Psalm 120; the notes run across the page's foot; placed after col. 1):
  - **g) `proderit.`** (5452): call *g* (italic, clear at 6×) after **tibi** (120:3, *tibi g dabit*). **The note's
    letter prints as a bowl only, like *a)*** (8×; a faint trace below it): written g) by the call and the sequence
    (f on 706, k on 708); **check**.
  - **h) `quæ et pungit vt sagitta, et vrit vt carbo.`** (`+`): call before **sagittæ** (120:4). Call and note letter
    both look like b or h (small, blotted); h by sequence. *sagitta* blotted at its end (*sagitta,* read at 4×).
  - **i) `inhumanis, quales sunt Cedare Ismaelis filio prognati,`** (5453): call *i* before **cedarianis** (120:5).
    The note's letter is a blot; i by the call. It ends in a comma (5×), kept; **check**.
- 708 col. 0: **k) `se ipsum adloquitur.`** call before **Non sinet** (121:3); **l) `concors, et ideo duratura.`**
  call before **sibi simul** (122:3); **m) `vt Israelitis oraculo præceptum est.`** call after **Iouæ,** (122:4, before
  *ex edito*). All three added.
- 708 col. 1: **n) `non dominabuntur impii in bonos. vide Ps. 73, 10.`** (added; *Pſ.* written *Ps.*): call before
  **Non enim** (125:3).
- 709 col. 0: **o) `puniet vt maleficos.`** (5610; the letter a blot, o by sequence): call before **ducet** (125:5).
  **p) `Israelitas, qui nunc sunt Sionii.`** (added): call after **Ioua** (126:1, *Ioua p sionios*). **q) `vt olim ex
  Aegypto, quum quidem in meridiana et siticulosa regione fontem eis elicuisti.`** (5646; *eli-/cuisti* across the
  note's line break, joined; *Aegypto* with A e): call after **captiuos,** (126:4). **r) `vide 1 Cor. 15, 43.`**
  (5647): call before **Qui serunt** (126:5). **s) `scilicet liberis.`** (added): call after **domum** (127:1).
  **t) `frustra laborat, qui Deo carus non est,Liberi quidem, quorum caussa laboratur, proueniunt piis, quasi virgula
  diuina, sine ipsorum sollicitudine.`** (5648; *est,Liberi* tight, capital L, as printed; *piis* with a broken
  first i): call before **Frustra et summo** (127:2).
- 709 col. 1: **u) `defendentur a suis natis in litibus.`** (5649; the vote lost *in litibus.*, its last line): call
  before **non illi** (127:5).

### G./L./H. marks and asterisks

None in the range. No asterisk.

### Rows lost, added, removed

- **Removed (4)**: 5403 (707's running head), 5564 (125's summary end), 5597–5598 (127's summary end).
- **Added (11)**: *Thau.*, `% PSAL.` (707); note h; notes k, l, m, n; notes p, s; 129's first two lines (split from
  5633–5634).
- **Rewritten**: 5413, 5428, 5446 → stanza headings; 5452, 5453, 5610, 5646–5649 → notes g, i, o, q, r, t, u;
  5494 → *clinant.* (catchword split off); 5574 → `% ueant`; 5645 → `% que`; 5633–5634 split (above); 5554 restored
  *impoten-* (the vote had *rente : iam pridem nos*).

### Wording doubts

Only those above (*Vosem*, *qnum*, *mores,*, *formido,*, *remoti,*). Otherwise 1738 and 1750 agree in wording
throughout (1750's garbling aside).

### Omission check (against the KJV)

Every verse of KJV 119:139b–176, 120–128 and 129:1–8a has its content on the page and in my reading; no line lost.
The page lacks nothing the Hebrew has.

### Uncertain, for Claude to check on the page

- 124's numbering (margin 2 beside *NIsi … (dicant*, title alone 1) and 129's (margin 1 beside *SAepe*, title `#0`).
- 119:149 *Vosem* (5420).
- 707's notes: the letters *a)* (read g), *b)*/*h)*, the blot (read i); the comma ending note i.
- 129:4 numeral below *longos* (placed at *Ioua iustus*).

### Summary

254 rows written (247 in the range, less 4 removed, plus 11 added); 202 changed from the vote. Every verse number
placed again. Psalm 119:139b (*mores,*) to 129:8a (*ne-*, catchword *que*); reader 22 begins on 710 with *que dicunt
viatores*.

## Reader 22: rows 5650–5905 (Psalm 129:8b–139:4a), leaves 710–712

I read every row on the whole page images (`1738-page-0710/0711/0712.jpg`), cut into six or seven column bands per
column at 2× and zoomed at 3–5× on doubtful letters, stops, margin numerals and drop capitals (*Ex*, the margin of
131's and 132's titles, *Su-*, *terris*, *æternum;*, *Iouam;*, *diffidit*, *Ieremiam*, *eam,*). None of the 75
doubts falls on leaves 710–712. I used 1750 (`text.txt` lines 91171–91700, nearly the same line breaks) only to
compare wording; its OCR keeps margin numerals for 132, 135, 136 and 138, which agree with 1738's.

### How 1738 sets these psalms

As before: a rule; a centred *PSAL. CXXX.*; a one- to five-line italic summary with a hanging indent; the title,
roman, centred (a two-line title has its second line indented: 138, 139); verse 1 with a **three-line drop capital**.
After the drop capital the next letter is a capital (*MEmento*, *IOua*, *LAudate*, *CElebrate*, *AD*, *TE*) except
in **130 *Ex*** (lower-case x, 4×: written *Ex*); where the drop capital is the interjection *O* (133 *O Quam*, 134
*O Collaudate*) I wrote it as its own word. Prose in two justified columns; no indented text line; capitals only at
sentence starts. Psalm 136's refrain *quia æterna benignitate est* runs on in the prose, every verse.

**Titles**: *Carmen gradarium.* (130, 132, 134), *Carmen gradarium, Dauidis.* (131, 133), *Halleluia.* (135),
*G. Halleluia. H.* (136), *G. Dauidicum per Ieremiam. H.* (137; the vote *Ieremjam*, the page *Ieremiam* at 5×),
*Dauidis G. cantio Aggæi et Zachar-/iæ. H.* (138), *Præcinenda cantio Dauidis. G. Za-/chariæ, quum essent dispersi.
H.* (139). The Songs of Ascents end with 134.

### Leaves and what is on them

- **710** (p. 638; the running head cut off the image's top; not in the vote).
  - Col. 0: 129:8 end (*que dicunt viatores …*); rule, *PSAL. CXXX.* (`\c 130`), summary *Ex angustiis vrgentibus ad
    Iouam confugiens Vates. …* (**5654–5655 removed**); title (5656); 130 whole; *PSAL. CXXXI.* (the vote's
    **`\c 120` → `\c 131`**, 5675), summary (not in the vote); 131 whole; *PSAL. CXXXII.* (`\c 132`), summary (not
    in the vote), title (5687) at the column's foot.
  - Col. 1: 132 whole; *PSAL. CXXXIII.* (`\c 133`), summary *Fratrum caritas Iouæ gratissima.* (not in the vote);
    133:0–3a (to *hermo-*); catchword *nius,* (5734 → `% nius,`). Notes x, y, z (**added**, `+ 710 1 900–902`).
- **711** (p. 639; running head *Ps. 134.135.136. LIBER V. 639*: not in the vote).
  - Col. 0: 133:3 end (*nius, qui defluit …*: the vote's *mus, defluit*); *PSAL. CXXXIIII.* (`\c 134`), summary (not
    in the vote); 134 whole; *PSAL. CXXXV.* (`\c 135`), summary (not in the vote); 135:1–13 (to *Ioua,*). No
    catchword.
  - Col. 1: 135:13 end – 21; *PSAL. CXXXVI.* (`\c 136`), summary (not in the vote); 136:0–14 (to *quia*); catchword
    *æter-* (**added**, `+ 711 1 900`). No footnotes on 711.
- **712** (p. 640; running head *640 PSALMORVM Ps. 136.137.138.*: not in the vote).
  - Col. 0: 136:14 end – 26; *PSAL. CXXXVII.* (`\c 137`), summary (not in the vote); 137:0–9 (to *O puella
    Babylon*).
  - Col. 1: 137:9 end – 10; *PSAL. CXXXVIII.* (`\c 138`), summary (not in the vote); 138 whole; *PSAL. CXXXIX.*
    (`\c 139`), summary *In falsos accusatores …* (its last two lines kept by the vote, **5895–5896 removed**);
    139:1–4a (to *sententiam*); catchword *tu* (**added**). No footnotes on 712. Psalm 139:4 continues on 713
    (*tu Ioua pernoscas*, reader 23).
- **The vote joined 712's two columns on its last three rows**: 5864 (*9 futiditu» eam, © puella Babylon tam quideru
  mea lingua sententiam*), 5904 (*Idumaeorura, qui die Hierofoly- omnesque meas ratione» perucfti-*), 5905 (*mae
  dicebant: euertite, euertite geras habes: #2 adeo, vtneproia*). Split: col. 0's halves kept in those rows, moved to
  712 col. 0 in page order (5904, 5905, 5864 at lines 95–97, after 5863); col. 1's halves as `+ 712 1 900–902`
  (*omnesque … peruesti-*, *gatas habes: adeo, vt ne prola-*, *tam quidem mea lingua sententiam*).
- 130's last lines were scrambled into six rows (5669–5674): rebuilt as *que præsidii. Et is Israelitam* (5669),
  *vindicaturus est ab omnibus eius* (5671), *vitiis.* (5674); **5670, 5672, 5673 removed** (their words in 5669, 5671).

**`\c` rows**: 130, 132–139 right, each where the page's *PSAL.* stands; **5675 `\c 120` → `\c 131`**.

### Verse numbers (every `#` placed again; the vote's were wrong in 130, 132, 135, 136, 137, 138, 139)

| Psalm | Title | Where each verse starts | Against the KJV |
|---|---|---|---|
| 129 | — | 8 continues (*que dicunt*) | — |
| 130 | **`#0`** (no numeral beside it) | 1 *Ex* (margin 1 beside the drop-capital line), **2 *Domine, audi*** (margin 2 on the second line, at its start), 3 *Si vitia*, 4 *Sed est*, 5 *Iouam spero*, 6 *Animo*, 7 *Suspiciat*, 8 *Et is* | in step (1738 splits KJV 1–2 at *Ioua / Domine* as the KJV does) |
| 131 | 1 | **2 *neque ma-/iora*** (margin 2 beside the drop capital's second line, whose only break is after *tollo:*), 3 *Quin*, 4 *Su-/spice* | 1 = KJV 1a, 2 = 1b, 3–4 = 2–3 |
| 132 | **`#0`** (no numeral beside it, at 710 col. 0's foot) | **1 *MEmento*** (no numeral printed; by sequence), 2 *Qui Iouæ*, 3 *Ne-/que*, 4 *neque meis*, 5 *quin Iouæ*, 6 *Ecce*, 7 *Intremus*, 8 *Surge*, 9 *Tui sacerdotes*, 10 *Propter*, 11 *Iurauit*, **12 *ex ventris*** , 13 *Quod si*, 14 *Delegit*, 15 *Hæc est*, 16 *Cuius*, 17 *et sacerdotes*, 18 *Ibi*, 19 *Eius hostes* | 1–11 in step, 12 = KJV 11b, 13–19 = 12–18 (1738 has 19) |
| 133 | 1 (with *O Quam … simul.*) | 2 *Vt bonum*, 3 *Vt ros* | in step |
| 134 | 1 (with *O Collaudate … domo.*) | 2 *At-/tollite*, **3 *Faueat*** (the 3 stands a line low, beside *sionius*) | in step |
| 135 | 1 (with *LAudate … cultores,*) | **2 *qui degi-/tis*** (margin 2 beside the drop capital's second line), 3 *Laudate Iouam*, 4 *Nam*, 5 *Scio*, 6 *Quidquid*, 7 *Nebulas*, 8 *Qui occidit*, 9 *missis*, 10 *Qui multas* (gutter: *o*), 11 *Sehonem*, 12 *et eorum*, 13 *Io-/ua*, 14 *Patro-/cinatur*, 15 *genti-/um*, 16 *Os*, 17 *aures*, 18 *Tales*, 19 *Vos, domus Israelis*, 20 *vos,* (*domus Leuis*), 21 *commendetur* | in step |
| 136 | **`#0`** (*G. Halleluia. H.*, no numeral) | 1 *CElebrate*, 2 *Celebrate deorum*, 3 *Celebra-/te dominorum*, 4 *Qui solus*, 5 *Qui cælos*, 6 *Qui terram*, 7 *Qui ingentia*, 8 *So-/lem*, 9 *Lunam*, 10 *Qui Aegyptum*, 11 *Et ex*, 12 *Forti*, 13 *Qui mare*, 14 *Et per*, 15 *Impulit-/que*, 16 *Qui suos*, 17 *Qui magnos*, 18 *Qui nobiles*, 19 *Sehonem*, 20 *Et Ogum*, 21 *eorumque*, 22 *possidendam suis*, 23 *Qui in humilitate*, 24 *Nosque*, 25 *Qui victum*, 26 *Celebrate cælestem* | in step |
| 137 | **`#0`** | 1 *AD* (margin 1 beside the drop-capital line), 2 *sus-/pensis*, 3 *Illic*, **4 *canite nobis***, 5 *Quo pacto*, 6 *Quando*, 7 *Adhæret*, 8 *Reminiscere*, 9 *O puella*, 10 *felix, qui correptos* | 1–3 in step, 4 = KJV 3b, 5–10 = 4–9 (1738 has 10) |
| 138 | 1 (with *TE … cantabo.*) | 2 *Ad tu-/um*, 3 *Qui me*, 4 *Te Ioua*, 5 *canentque*, 6 *Qui Ioua*, 7 *Si in mediis*, 8 *Tu Ioua* | in step |
| 139 | 1 (with *IOua … habes.*) | 2 *Tu me*, 3 *me gradientem*, 4 *adeo* | in step (to 4a; continues on 713) |

Where the numerals stand: 710 col. 0 and 711 col. 0, 712 col. 0 at the left edge, on the line (711 col. 0's *10* cut
to *o* by the gutter, its *12*, *13* to their last digits); 710 col. 1, 711 col. 1, 712 col. 1 at the right edge, on
the line (712 col. 1's for 138 a third of a line low, read on the line above them, where the stops fall). Exceptions:
**134:3** beside the line below *Faueat tibi* (placed by sense, KJV 3); within drop-capital blocks the numeral 2
stands beside the block's second line (131, 135; 130's too, where the verse begins the line). No misprinted numeral.

**Please check on the page**: 131's verse 2 (*neque maiora*, or at *IOua* if the 2 beside the drop capital's middle
means the whole block); 132's title unnumbered and *MEmento* 1 with no printed numeral; 130's title unnumbered (no 1
beside it; the 1 stands beside *Ex profundo*).

### Misprints and odd forms kept as printed

- **Note x *sntentiam*** (for *sententiam*; 2×, clear): kept.
- **132:10 *ne auer-/sare*** (5706–5707; 1750 *aduer-/sare*): kept as printed (a wording difference, below).
- 132:3 *Iaco-/beorum* (1750 *Iaco-/baeorum*), 135:4 *iacobeus* (1750 *iacobaeus*), 132:5 *Iacobidarum*: as printed.
- 135:7 *excit* (as 1750), 136:13 *diffidit* (ffi ligature, crossbar seen at 5×), 135:9 *missis*: as printed.
- Battered letters written as the word: 132:10 *Propter* (the e a black blot), 136:10 *Aegyptum* (the t displaced
  high), 135:12 *possidendam* (the d blotted), 135:7 *terris* (the final s round and heavy, like an a: read s at 5×,
  as in *vltimis* beside it), 136:8 *lem* (m broken, like *lein*), 136:19 *benignitate* (t broken), 133:2 *et*.
- 135:14 *sui* at the line's end with the i raised (pushed up at the margin): written *sui*.
- Hyphens printed as low dots at line ends (*Su-*, *At-*, *Io-*, *sua-*, *ex-*, *Ae-*): written as hyphens.
- Stray marks not written: a hyphen-like mark before *stodiis* (130:6, left margin), a dot between *Et* and *is*
  (130:8), a dot after *concedam,* in the margin (132:4), *id.in* (132:6), a mark before *euehens* (138:3).
- Tight commas kept: *subibo,ne-*, *requies,quam*, *suaue,quamque*, *Pharaonem,omnesque*, *Deum,quia*,
  *Israelitas,quia*, *riculis,tu*.
- Words set tight, space written: *neque animum* (131:1), *deorum Deum* (136:2), *traiecit Israelitas* (136:14),
  *cit Ioua*, *et vndis* (135:6–7), *nec est* (135:17), *Vt bonum* (133:2).
- *G.* before *Halleluia*, *Za-*, set tight (*G.Halleluia*, *G.Za-*): written *G. Halleluia. H.*, *G. Za-* as the
  earlier readers wrote it.

### Paragraph indents and drop capitals

No indented text line. Titles centred (5656, 5676, 5687, 5727, 5739, 5748, 5794, 5847, 5870, 5897); the second
lines of 138's and 139's titles (5871, 5898) indented. Drop capitals (three lines each): 130 *E* (5657), 131 *I*
(5677), 132 *M* (5688), 133 *O* (5728), 134 *O* (5740), 135 *L* (5749), 136 *C* (5795), 137 *A* (5848), 138 *T*
(5872), 139 *I* (5899).

### Footnotes

All three on 710, called in col. 1, set across the page's foot; placed after col. 1 (after its catchword):

- **x) `huius loci sntentiam non intelligo.`**: call *x* before **Ecce** (132:6, *Ecce autem, id Ephratæ audiuimus*).
- **y) `posteritatem concilians.`**: call *y* before **lucernam** (132:18, *Daui-/dis, y lucernam vncto meo*).
- **z) `pontificis, vt Latine Cæsares adpellantur a primo Cæsare.`**: call *z* before **Aharonis** (133:2, *barbam
  inquam z Aharonis*). Its second line (*vt Latine … Cæsare.*) runs under col. 0 at the foot; joined.

Calls and letters clear; the sequence follows reader 21's u (709).

### G./L./H. marks and asterisks

- *G. … H.* in the titles of 136, 137, 138 (*Dauidis G. cantio Aggæi et Zachariæ. H.*) and 139 (*… Dauidis. G.
  Zachariæ, quum essent dispersi. H.*): kept.
- **Asterisks without a note, taken out**: 137:6 before **Quando** (*ra? \*Quando te sumus obliti*), 138:2 before
  **qui** (*atque fidem, \* qui promissa tua facias maiora*). No note on 712 or 713's foot for either here.

### Rows lost, added, removed

- **Removed (7)**: 5654–5655 (130's summary), 5670, 5672, 5673 (fragments of 130:8's two lines, rejoined into 5669
  and 5671), 5895–5896 (139's summary end).
- **Added (8)**: notes x, y, z (`+ 710 1 900–902`); catchword `% æter-` (`+ 711 1 900`); 139's three col. 1 lines
  split off 5904, 5905, 5864 (`+ 712 1 900–902`); catchword `% tu` (`+ 712 1 903`).
- **Rewritten**: 5734 → `% nius,` (catchword); 5735 → *nius, qui defluit …*; 5904, 5905, 5864 split and moved to
  712 col. 0 lines 95–97; 5675 `\c 120` → `\c 131`.

### Wording doubts (1738 against 1750)

- 132:10 **1738 *ne auer-/sare*, 1750 *ne aduer-/sare*** (5706): kept as printed; *auersari* is a word, so maybe no
  misprint, but the editions differ.
- 130:1 1750's OCR *E profundo* (the x lost by its OCR, or 1750 prints *E*): 1738 has *Ex* clearly.
- 132:3 *Iacobeorum* / 1750 *Iacobaeorum*; 135:4 *iacobeus* / 1750 *iacobaeus* (spelling only).
- Stops: 135:13 *æternum;* (1750 *:*; 5×: a dot over a short tail, written *;*); 135:20 *Iouam;* (1750 *:*; 5×: *;*);
  137:9 **funditus eam,** (5864; heavily inked, the mark after *m* dips below the line like a comma; 1750 *eam.*, and
  *O puella* follows with a capital): written *eam,*, **check**; 136:4 *miracula,* (1750 *miracula:*); 132:4
  *concedam,* (comma clear; the vote lacked it).

### Omission check (against the KJV)

Every verse of KJV 129:8b, 130–138 and 139:1–4a has its content on the page and in my reading (136's 26 refrains all
present; 132:11b and 137:3b are numbered separately by 1738, nothing lost). The page lacks nothing the Hebrew has.

### Uncertain, for Claude to check on the page

- 131:2 at *neque maiora* (710 col. 0, the 2 beside the *I*'s middle line) and 132's numbering (title unnumbered at
  710 col. 0's foot, *MEmento* with no numeral).
- 137:9 *eam,* or *eam.* (712 col. 0, last line).
- 135:13 *æternum;* and 135:20 *Iouam;* (semicolon or colon).
- 134:3 at *Faueat tibi* (numeral a line low).

### Summary

257 rows written (256 in the range, less 7 removed, plus 8 added); 213 changed from the vote. Every verse number
placed again. Psalm 129:8b (*que dicunt viatores*) to 139:4a (*… mea lingua sententiam*, catchword *tu*); reader 23
begins on 713 with *tu Ioua pernoscas*.

## Reader 23: rows 5906–6120 (Psalm 139:4b–145:18), leaves 713–715

I read every row on the whole page images (`1738-page-0713/0714/0715.jpg`), cut into eight bands per column at 2×,
and zoomed at 3–4× on the gutter numerals of 713 col. 0, the footnotes of 713, and doubtful stops (*fallacem.*,
*sæculorum;*, *inuocantibus,*, *factis.*, *impii, dum*, *oculos, in*, *in 1, Psal.*). None of the 75 doubts falls on
leaves 713–715. 1750's OCR (`text.txt` lines 91700–92120, nearly the same line breaks) was used to confirm 139's
numerals 18–24 only; no word was taken from it.

**The vote lost much here**: ten lines at 713 col. 0's foot (139:19–24), eight at 713 col. 1's foot (140:11–14),
the heading *PSAL. CXLI.*, the whole of Psalm 141 (714 col. 0's upper half, 29 lines), two lines of 143's title,
all five notes of 713, and the catchwords. All were rebuilt from the page as `+` rows.

### How 1738 sets these psalms

As before: a rule; a centred *PSAL. CXL.*; an italic summary (two to five lines, hanging indent); the title in roman
(centred; a three-line title, 143, has its second and third lines indented); verse 1 with a three-line drop capital,
the next letter a capital (*DEfende*, *IOua*, *VOce*, *GRatias*, *EXtollam*). Prose in two justified columns, no
indented text line, capitals only at sentence starts. *Sela* in the running text (140:4, 6, 9; 143:6).

### Leaves and what is on them

- **713** (p. 641; running head *Ps. 139. 140. LIBER V.*: the vote's garbage row **5906 removed**).
  - Col. 0: 139:4b–24a (*tu Ioua, pernoscas* … *Et vide,*). Rows 5907–5942 are lines 1–36; **lines 37–46 lost by
    the vote, added** `+ 713 0 900–909` (*am. O si euertas* … *meos sensus noscitans. Et vide,*). Notes a–d (calls
    in this column) **added** `+ 713 0 910–913`.
  - Col. 1: 139:24 end (*an sim … durabilem.*); rule, *PSAL. CXL.* (`\c 140`, 5945), summary *Ad Iouam Dauid vti ab
    improbis ne lædatur. …* (4 lines, not in the vote); title (5946); 140 whole. **Its last eight lines (140:11b–14)
    lost by the vote, added** `+ 713 1 900–907`. Note e `+ 713 1 908`. Then rule, **PSAL. CXLI. at the column's
    foot: `\c 141` added** `+ 713 1 909`, with the first summary line *Profugi Vatis precatio ad Iouam, ne sint va-*
    (not text, not written) and the catchword *na* (the summary's continuation) beside the signature *S s*:
    `% S s na` `+ 713 1 910`.
- **714** (p. 642; running head *642 PSALMORVM Pf. 141. 142. 143.*: not in the vote).
  - Col. 0: 141's summary end *na vexati vota, quo sit ab hostibus tutus. …* (3 lines, not text); title *Cantio
    Dauidis.*; **Psalm 141 whole, 29 lines, none in the vote: added** `+ 714 0 900–928`. Then *PSAL. CXLII.*
    (`\c 142`, 5973), summary (3 lines, not in the vote), title (5974–5975), 142:1–5 (to *vitam curet.*). Row **5987**
    (the vote's *) ne mecum iure agite.*) is note f, whose call is in col. 1: rewritten and moved there.
  - Col. 1: 142:6–8; *PSAL. CXLIII.* (`\c 143`, 5998), summary (3 lines, not in the vote), title of three lines: **the
    first two lost by the vote, added** `+ 714 1 900–901` (the vote's `#1` moved from 5999 *lius. H.* to the first);
    143:1–12a (to *animam. Et*). Catchword *pro* **added** `+ 714 1 902`; note f after it (5987, line 903).
- **715** (p. 643; running head *Pf. 144. 145. LIBER V. 643*: the vote's garbage row **6031 removed**).
  - Col. 0: 143:12 end (*pro tua benignitate …*); *PSAL. CXLIIII.* (`\c 144`, 6035), summary (5 lines, not in the
    vote), title *Dauidis.* (6036); 144:1–14a (to *Beatus populus, cum*).
  - Col. 1: 144:14 end (*quo sic agitur …*); *PSAL. CXLV.* (`\c 145`, 6078), summary (5 lines, not in the vote),
    title *Dauidis laudatio.* (6079); 145:1–18 (to *fidenter inuo-*). Signature and catchword *S s 2* … *cant.*: row
    6120 → `% S s 2 cant.` Psalm 145 runs on to 716 (*cant. Voluntatem …*, 145:19, reader 24).

**`\c` rows**: 140, 142, 143, 144, 145 right where the page's *PSAL.* stands; **`\c 141` added** at 713 col. 1's foot.

### Verse numbers (every `#` placed again)

| Psalm | Title | Where each verse starts | Against the KJV |
|---|---|---|---|
| 139 (from 4b) | — | 4 continues (*tu Ioua*), 5 *Tu me*, 6 *Cuius*, 7 *Quonam*, 8 *siue cælum*, 9 *Sumam*, 10 *etiam il-/lic*, 11 *Quod si*, 12 *Ipsæ*, 13 *Tu meos*, 14 *Ago*, 15 *Non te*, 16 *Mei rudimenta*, 17 *Vah!*, **18 *vt, quum*** (margin beside *summa est, vt,*), 19 *O si*, 20 *qui de te*, 21 *Nem-/pe*, 22 *Et quidem*, 23 *Explora*, 24 *Et vide* | in step |
| 140 | 1 (*Præcinenda cantio Dauidis.*) | 2 *DEfende*, 3 *Qui animis*, 4 *Acuunt*, 5 *Tutare*, 6 *Abscondunt*, 7 *Equidem*, 8 *Ioua Domine*, 9 *Noli*, 10 *Eo-/rum*, 11 *Opprimantur*, 12 *Homo*, 13 *Scio*, 14 *Certe* | 1738 n = KJV n−1 (1738 has 14) |
| 141 | 1 with *IOua, te inuoco … inuoco.* (margin 1 beside the title, 2 at *Habeantur*) | 2 *Habeantur*, 3 *Impone*, 4 *Ne inclina*, 5 *Verberent*, **6 *vt eorum*** (margin beside *incommodis precabor,*), 7 *Vt sulcari*, 8 *Atqui*, 9 *Tutare*, 10 *Decidant* | in step |
| 142 | 1 (*Institutio Dauidis precantis, quum in spelunca precaretur.*) | 2 *VOce*, **3 *Apud*** (margin beside the drop capital's second line), **4 *animo meo*** (KJV 3 *When my spirit was overwhelmed*), 5 *Ad dextram*, 6 *Ad te clamo*, 7 *Attende*, 8 *Educ* (numeral a third of a line high, beside *potentiores.*) | 1738 n = KJV n−1 |
| 143 | 1 with *IOua, audi … iustitia.* (margin 1 beside the title's first line, 2 at *Ne-/ue*) | 2 *Neue*, 3 *Hostis*, 4 *Itaque*, 5 *Recolo*, 6 *Ad te manus*, 7 *Propera*, 8 *Nuntia*, 9 *Libera*, 10 *Doce*, 11 *Propter*, 12 *Et pro* | in step |
| 144 | 1 with *GRatias … docet:* (margin 1 beside *Dauidis.*, 2 at *In me*) | 2 *In me*, 3 *Ioua, quid*, **4 *Homo*** (margin beside *vt eum cures?*), 5 *Ioua, inclina*, 6 *Stringe*, 7 *Por-/rige* (to *fallacem.*: includes KJV 8 *qui et os falsiloquum*), 8 *Deus, te nouo*, 9 *qui des regibus*, 10 *Eripe*, 11 *Nam nostri*, 12 *Penaria*, 13 *Boues*, 14 *Beatus* | 1–6 in step, 7 = KJV 7–8, 8–14 = KJV 9–15 (1738 has 14) |
| 145 (to 18) | 1 with *EXtollam … sæcula.* (margin 1 beside the title, 2 at *Te*) | 2 *Te quotidie*, 3 *Adeo*, 4 *Sæculum*, 5 *Tuæ gloriosæ*, 6 *Tuo-/rumque*, 7 *Tuæ singularis*, 8 *Ex-/orabilis*, 9 *Bonus*, 10 *Celebrant*, **11 *tui regni*** (the second *tui* of *ra: tui te pii collaudant: tui*), 12 *ad decla-/randas*, 13 *Regnum*, 14 *Ioua omnes*, 15 *Omni-/um*, 16 *Apertaque*, 17 *Iustus*, 18 *Præsens* | in step (continues on 716) |

Where the numerals stand: 713 col. 0, 714 col. 0, 715 col. 0 at the left edge; 713 col. 0's **19–24 lost in the
gutter** (fragments beside *summa*, *am.*, *rii*, *trariis*; none beside *uersarii*, *habens*, *meos*): placed by
sense and the KJV, confirmed by 1750's numerals (21 beside *uersarii … Nem-*, 22 *trariis*, 23 *habens*, 24 *meos*).
713 col. 1, 714 col. 1, 715 col. 1 at the right edge, often between lines (714 col. 1's 4, 5, 7, 8; 715 col. 1's 3,
4, 5, 14, 15). **714 col. 1's 10, 11, 12 cut by the page edge to *1*** (sequence). 713 col. 0's 10 printed with a
battered 0 (*1ʘ*). No misprinted numeral.

### Misprints and odd forms kept as printed

- 714 col. 1 *Ad te clamo Ioua,* (142:6): no comma after *clamo* (1750 *clamo, Ioua*): kept.
- Tight commas kept: *fierem,ingeniose* (139:15), *minibus,ab* (140:2), *bonibus,in* (140:11), *te,Ioua* (141:8),
  *fensor,meus* (144:2), *sustinet,et* (145:14).
- Words set tight, space written: *spiritum? aut* (139:7, *spiritum?aut*), *bra moliuntur* (140:10), *In me
  beneficus*, *dine incisæ*, *fetibus augentur* (144), *Ioua Domine* (140:8, the vote's *IouaDomine*; a narrow space
  is printed).
- Stray marks not written: a dot after *querimoniam,* (142:7), an apostrophe-like mark after *GRatias* (144:1), an
  ink stroke between *vt* and *est* in note e.
- Battered: *terris* (140:12, the first r broken), *Beatus* (144:15, the a blotted), *abactus* (144:14).
- Spelling as printed: *pessundat* (143:3; vote *pessundet*), *adpello*, *sæculorum*, *caussam*, *exsequi*,
  *coniectos*, *Absalomus*.

### Paragraph indents and drop capitals

No indented text line. Titles centred (5946, `+ 714 0 900`, 5974, `+ 714 1 900`, 6036, 6079); the second line of
142's title (5975) and the second and third of 143's (`+ 714 1 901`, 5999) indented. Drop capitals (three lines): 140
*D* (5947), 141 *I* (`+ 714 0 901`), 142 *V* (5976), 143 *I* (6000), 144 *G* (6037), 145 *E* (6080).

### Footnotes

713 (all added; across the foot, a–d called in col. 0, e in col. 1):

- **a) `adfectus.`**: call *a* before **renes** (139:13, *Tu meos enim a re-/nes*).
- **b) `in vtero ignoratus, vt ea quæ sub terra sunt.`**: call *b* before **in ima terra** (139:15).
- **c) `me in vtero inchoatum.`**: call *c* before **Mei rudimenta** (139:16).
- **d) `ad tuam naturam contemplandam attentus, eam nondum pernoscere queam.`**: call *d* before **adhuc** (139:18).
- **e) `rectam. Nam recta et proba durant, quum praua pereant vt est in 1, Psal.`**: call *e* before **durabilem**
  (139:24, col. 1). No stop after *pereant*; *1,* looks like a comma at 4× (the whole-page view suggests *1.*):
  **check**.

714: **f) `ne mecum iure agito.`**: call *f* before **Neue** (143:2, *iustitia. f Ne-/ue in ius*, col. 1); the vote
had it as 5987 at col. 0's foot (*agite*); moved after col. 1. 715: no notes.

### G./L./H. marks and asterisks

- *G. … H.* in 143's title (*Cantio Dauidis, G. quum eum persequeretur Absalomus eius filius. H.*): kept.
- No asterisks on 713–715 (the vote's *\** in 5922 was the gutter numeral 12, in 5942 note d's call: taken out).

### Rows lost, added, removed

- **Removed (2)**: 5906 (713's running head), 6031 (715's running head).
- **Added (57)**: 139:19–24's ten lines (`+ 713 0 900–909`); notes a–e; 140:11b–14's eight lines (`+ 713 1
  900–907`); `\c 141`; `% S s na`; Psalm 141's 29 lines (`+ 714 0 900–928`); 143's title lines 1–2; `% pro`.
- **Rewritten**: 5987 → note f (moved after 714 col. 1); 6120 → `% S s 2 cant.`; 5946–5949 (140:1–3; *minibus,ab*
  restored), 5963 split *Ioua Domine*; every `#` placed again.

### Wording doubts (1738 against 1750)

None in wording: 1750's OCR has the same words throughout (its *te nefarie* 139:20 lacks *de*, an OCR loss; 1738
*qui de te nefarie*). Stops checked at 4×: 144:10 *fallacem.* (full stop), 145:13 *sæculorum;* (semicolon), 145:18
*inuocantibus,* (comma), 145:17 *factis.* (a faint low dot; taken as a full stop), 141:10 *impii, dum* (spaced).

### Omission check (against the KJV)

Every verse of KJV 139:4b–24, 140, 141, 142, 143, 144 and 145:1–18 has its content on the page and in my reading
(144:8's *whose mouth speaketh vanity* is in 1738's verse 7 *qui et os falsiloquum*). The page lacks nothing the
Hebrew has.

### Uncertain, for Claude to check on the page

- 139:18 at *vt, quum* (or at *quum*); 139:19–24 placed by sense (gutter), confirmed by 1750's numerals.
- Note e's end *in 1, Psal.* (comma or full stop after 1).
- 141:6 at *vt eorum*, 142:4 at *animo meo*, 144:4 at *Homo* (numerals beside the line before the clause).
- The added rows (57) and 714's 10–12 numerals cut by the page edge.

### Summary

270 rows written (215 in the range, less 2 removed, plus 57 added); 161 changed from the vote. Psalm 139:4b (*tu Ioua
pernoscas*) to 145:18 (*… fidenter inuo-*, catchword *cant.*); reader 24 begins on 716 with *cant. Voluntatem*.

## Reader 24: rows 6121–6288 (Psalm 145:18 end – 150, and the Greek psalm after it), leaves 716–717

I read every row on the whole page images (`1738-page-0716.jpg`, `-0717.jpg`), cut into nine bands per column at 2×,
and zoomed at 3–5× on the footnotes of both leaves, the notice before the Greek psalm, *lau-* (717:5), *suo populo*
(149:4) and the catchwords. None of the 75 doubts falls on 716–717. 1750's OCR (`text.txt` lines 92300–92520, nearly
the same line breaks) was read only as a check; no word was taken from it. There is no `1738-page-0718.jpg` in
`sources/archive/crops/`, so I could not look at 718's top; 717's catchword *SO-* (for *SOLOMONIS*) shows that
Proverbs begins on 718. **Nothing after the Psalms is in my rows.**

The vote lost no text line on these leaves (each column counted against the page line by line). It lost footnotes
h, k, l, m and 717's signature and catchword; it kept 148:2's catchword *uersus* as text, and put the second line of
716's notes (6160) into col. 0.

### How 1738 sets these psalms

As before: a rule; a centred *PSAL. CXLVI.*; an italic summary in small type (2–4 lines, hanging indent); the title
in roman, centred (*Halleluia, G. Aggæi et Zachariæ. H.*; *G. Halleluia. H.*; *Halleluia.*); verse 1 with a
three-line drop capital, the next letter a capital (*LAuda*, *COllaudate*, *LAudate*, *CAnite*, *LAudate*). Prose in
two justified columns, no indented text line, capitals only at sentence starts. None of the summaries is in the vote
(all already off).

### Leaves and what is on them

- **716** (p. 644; running head *644 PSALMORVM Pf. 146. 147. 148.*: not in the vote).
  - Col. 0: 145:18 end *cant.* and 19–21 (6121–6128); rule, *PSAL. CXLVI.* (`\c 146`, 6129), summary *In Iouæ laudes
    ardens Vates. …* (3 lines, not text); title (6130); 146 whole (6131–6152); rule, *PSAL. CXLVII.* (`\c 147`, 6153),
    summary *Ad Iouam canendum Vates alacer. …* (4 lines, not text); title (6154); 147:1–2a (6155–6159, to
    *congregaturus*). Note g after it (**6204** rewritten and moved here, line 900).
  - Col. 1: 147:2 end *Israelitas.* to 20 (6161–6197); rule, *PSAL. CXLVIII.* (`\c 148`, 6198), summary *Res omnes
    inuitans Vates ad Iouæ laudes. …* (4 lines, not text); title (6199); 148:1–2 to *hunc vni-* (6200–6202); catchword
    *uersus* (6203 → `% uersus`). Notes h (added, 900), i (**6160** rewritten and moved here, 901), k (added, 902).
- **717** (p. 645; running head *Pf. 148. 149. 150. LIBER V. 645*: not in the vote).
  - Col. 0: 148:2 end *uersus eius exercitus laudate.* to 14 (6205–6230); rule, *PSAL. CXLIX.* (`\c 149`, 6231),
    summary *Israelem Vates obsecrans, …* (3 lines, not text); title (6232); 149:1–8a (6233–6246, to *ad eorum*).
    Note l added (900).
  - Col. 1: 149:8 end–9 (6247–6251); rule, *PSAL. CL.* (`\c 150`, 6252), summary *Ad Iouæ laudes canendas omnes
    inflammans omni musico instrumento Vates.* (2 lines, not text); title *Halleluia.* (6253); 150 whole (6254–6265);
    **the notice** (6266–6270); **the Greek psalm** (6271–6288); note m added (900); signature and catchword
    `% S s 3 SO-` added (901). No *FINIS*.

**`\c` rows**: 146, 147, 148, 149, 150 right where the page's *PSAL.* stands.

### The end of the book (717 col. 1)

After 150's last *Halleluia.* (6265), with a little space and no rule or heading:

1. **The notice** (rows 6266–6270, five lines), set **exactly like a summary**: italic, small type, first line flush,
   the rest with a hanging indent: *Hactenus ex hebræo. Quod sequitur carmen, apud Græcos exstat, extra centum
   quinquaginta carminum numerum,et Dauidi adscribitur, quum singulari certamine cum Golia pugnasset.* Kept as text
   (no `#`), as the brief says; since it is set like the summaries we remove, Claude may want to decide whether it
   stays as text.
2. **The Greek psalm (LXX Psalm 151)** (rows 6271–6288, eighteen lines), roman, normal size, with a three-line drop
   capital *Q* (*QVum fratrum meorum infi-*), no heading, no title. The words the brief quotes (*psalterium
   concinnaui*) are in it (6276): it is the psalm's text, not a notice. **1738's right margin numbers it 1–7**: 1
   beside *QVum*; 2 beside *patris oues, feci meis manibus* (at *feci*); 3 beside *psalterium concinnaui. Quod quis*
   (at *Quod*); 4 beside *ipse Dominus exaudit. Ipse me* (at *Ipse me*); 5 beside *xit oleo. Quumque* (at *Quumque*);
   6 beside *men probauit eos Dominus. Ego* (at *Ego*); 7 beside *deastros exsecraretur, ego ipsius* (at *ego
   ipsius*). These agree with LXX 151:1–7. **Following the brief, I wrote no `#`** (the vote's `#5`, `#6` taken out);
   the numerals are recorded here for whoever decides how to carry it (1750 numbers it the same).
3. Then the signature *Ss 3* and the catchword *SO-* (*SOLOMONIS*, Proverbs) at the column's foot: `% S s 3 SO-`.

### Verse numbers (every `#` placed again)

| Psalm | Title | Where each verse starts | Against the KJV |
|---|---|---|---|
| 145 (from 18 end) | — | 19 *Voluntatem* (margin *19* beside *cant.*; the vote's `#6` before *cant.*), 20 *Tue-/tur*, 21 *Iouæ laudes* | in step (145 complete, 21 verses) |
| 146 | `#0` *Halleluia, G. Aggæi et Zachariæ. H.* (no numeral beside it) | 1 *LAuda*, 2 *Laudabo*, 3 *Nolite*, 4 *qui quum*, 5 *Felix*, 6 *Qui cæli*, 7 *Qui Ioua*, 8 *Ioua cæcos*, 9 *Ioua peregrinos*, 10 *Regnet* | in step (10) |
| 147 | `#0` *G. Halleluia. H.* (no numeral) | 1 *COllaudate*, 2 *Exstruit*, 3 *Is est*, 4 *Computat*, 5 *Magnus*, 6 *Subleuat*, 7 *Iterate*, 8 *Qui cælum*, 9 *Suum*, 10 *Cui non*, 11 *Placent*, 12 *Commenda*, 13 *Qui tuarum*, 14 *Qui tuis*, 15 *Qui simul*, 16 *Qui dat niuem*, 17 *Iacit*, 18 *Itemque*, 19 *Is sua*, 20 *Id quod* | in step (20) |
| 148 | `#1` *Halleluia G. Aggæi et Zachariæ. H.* (margin 1 beside the title; none beside *LAudate*) | 2 *Hunc omnes*, 3 *Hunc sol*, 4 *Hunc cælorum*, 5 *Hæc Iouæ*, 6 *quæque*, 7 *Laudate Iouam terrestria*, 8 *Ignis*, 9 *Montes*, 10 *Feræ*, 11 *Reges*, 12 *Adolescentes*, 13 *collaudent*, 14 *euehit* | in step (14; title + *LAudate … locis* = KJV 1) |
| 149 | `#1` *Halleluia.* (margin 1 beside the title; none beside *CAnite*) | 2 *Lætentur*, **3 *eius nomen*** (margin beside *exsultent Sionii … rege: eius*), 4 *Fauet*, 5 *Exsultabunt*, 6 *Dei prædicationem*, 7 *ad sumendum*, 8 *ad eorum*, 9 *Ad exercendum* | in step (9) |
| 150 | `#0` *Halleluia.* (no numeral beside it; 1 beside *LAudate*) | 1 *LAudate*, 2 *Hunc ex*, 3 *Hunc tubæ*, 4 *Hunc tympanis*, 5 *Hunc vocalibus*, 6 *Omnia* | in step (6) |
| (151, LXX) | none | margin 1–7 as above; **no `#` written** (brief) | not in the KJV |

Where the numerals stand: 716 col. 0 and 717 col. 0 at the left edge; 716 col. 1 and 717 col. 1 at the right edge,
717 col. 1's often half a line low (150:3–6, 151:2–7). No misprinted numeral; none lost.

### Misprints and odd forms kept as printed

- 147:18 *fluit aqua* with **no stop** at the verse's end (line end; 1750 *aqua.*): kept, no stop added.
- Tight commas kept: *Iouam,donec* (146:2), *enim,Deum* (147:1), *conciliat,te* (147:14), *cæli,hunc* (148:4),
  *nuntio,a* (151:4), *numerum,et* (the notice).
- Words set tight, space written: *vt ger-* (147:8), *Qui cæli* (146:6), *lorum cæli* (148:4), *Hunc ex eius*,
  *secundum eius* (150:2), *qui eum* (147:11), *mandatum dat* (147:15).
- 149:4 *Ioua suo populo*: a tiny speck at the baseline after *suo* (much smaller than the comma after *populo*):
  not taken as a comma, not written (1750 *suo populo*).
- Line-end hyphens printed as short dots (*lau-* 148:3, *col-* 148:9, *Exsulta-* 149:5): written as hyphens.
- Forms as printed: *tamquam*, *adpellans*, *Iacobeis*, *Sionii*, *deastros*, *exsecraretur*, *vnctorio*, *ipse /
  ipse Dominus* (151:3; the repeat is the Greek's), *hebræo* (lower-case h), *cete*.
- The notice: *centum* with a broken c; *sequitur* with a battered u (looks like *sequitar*).

### Paragraph indents and drop capitals

No indented text line. Titles centred (6130, 6154, 6199, 6232, 6253). The notice (6266–6270) has a hanging indent
(lines 2–5 indented). Drop capitals (three lines): 146 *L* (6131), 147 *C* (6155), 148 *L* (6200), 149 *C* (6233),
150 *L* (6254); the Greek psalm's *Q* (6271).

### Footnotes

716 (across the foot; g called in col. 0, h, i, k in col. 1):

- **g) `ne se quidem, nedum alios seruare potest.`**: call *g* before **cui salus** (146:3). Rewritten from 6204,
  placed after col. 0. The stop after *potest* is low: a full stop.
- **h) `fiunt eius iussu.`**: call before **currunt** (147:15, *confestim h currunt*). The letter is printed like *b*
  in both the call and the note; written *h* by the sequence g, h, i, k. *iussu*'s last letter battered. Added.
- **i) `grandinem, quæ est aqua glaciata.`**: call *i* before **glaciem** (147:17). Its two halves were in 6204 and
  6160; written in 6160, placed after col. 1. *glaciata*'s *ta* battered.
- **k) `liquescunt.`**: call *k* before **fluit** (147:18). Added.

717 (one line across the foot):

- **l) `pluuiæ.`**: call *l* before **cælestes** (148:4, *hunc aquæ laudate l cæ-/lestes*; the vote's `'`). Added
  after col. 0.
- **m) `scilicet Samuele.`**: call *m* before **nuntio** (151:4, *suo misso m nuntio*). Added after col. 1.

### G./L./H. marks and asterisks

- *G. … H.* in the titles of 146 (*Halleluia, G. Aggæi et Zachariæ. H.*), 147 (*G. Halleluia. H.*), 148
  (*Halleluia G. Aggæi et Zachariæ. H.*, no comma after *Halleluia*, unlike 146): kept.
- No asterisks on 716–717 (the vote's `*` in 6201 was the margin numeral 2).

### Rows lost, added, removed

- **Removed**: none.
- **Added (5)**: notes h, k (716 col. 1, 900, 902), l (717 col. 0, 900), m (717 col. 1, 900); `% S s 3 SO-` (717
  col. 1, 901).
- **Rewritten/moved**: 6204 → note g (after 716 col. 0); 6160 → note i (after 716 col. 1); 6203 → `% uersus`
  (catchword); every `#` placed again; the vote's `#5`, `#6` in the Greek psalm taken out.

### Wording doubts (1738 against 1750)

None in wording: 1750 has the same words throughout. Stops differing: 147:18 *aqua* (1738 none, 1750 full stop);
148:4 1750 *cæli;hunc* (1738 comma); 149:4 1738 no comma after *suo*.

### Omission check (against the KJV/BSB)

Every verse of KJV 145:19–21, 146, 147, 148, 149 and 150 has its content on the page and in my reading, each psalm's
closing *Halleluia.* included. The page lacks nothing the Hebrew has. The Greek psalm agrees with LXX 151:1–7 clause
by clause.

### Uncertain, for Claude to check on the page

- **The end of the book**: the brief's "notice" is two things: the italic notice (6266–6270, set like a summary) and
  LXX Psalm 151 (6271–6288), which 1738 numbers 1–7 in the margin. I kept both as text with no `#`; how to carry 151
  (its own `\c 151`, or unnumbered text after 150) is a decision.
- 149:3 at *eius nomen* (the numeral beside *exsultent Sionii … eius*; KJV 3 *Let them praise his name*).
- Note h's letter (printed like *b*).
- 147:18 *fluit aqua* with no stop.
- Leaf 718 has no crop in `sources/archive/crops/`; Proverbs' start there could not be seen (the catchword *SO-*
  shows it).

### Summary

173 rows written (168 in the range, none removed, 5 added); 130 changed from the vote. Psalm 145:18 end (*cant.
Voluntatem …*) to 150:6, then the notice and the Greek psalm (*… Israelitarum ignominiam aboleui.*), `% S s 3 SO-`.
