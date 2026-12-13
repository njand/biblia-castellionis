# Sirach, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/wis1-19-readers/BRIEF.md`,
`data/review/jdt1-16-readers/BRIEF.md` and the briefs they point to first: their rules apply unchanged.** Model of notes:
`data/review/wis1-19-readers/reader-0N.md`. **Read only; edit no repo file except your own output files; do not run
`pipeline lines`.** Save `.partial` files after every column.

## What differs for Sirach (*ECCLESIASTICVS, SIVE SAPIENTIA IOSVAE SIRACHI FILII.*), leaves 772–818

- OSIS `Sir`. Voted file `data/witnesses/read-1738/Sir1-51.voted.tsv` (row numbers are file lines; header = line 1; columns
  `leaf column line text`). Rows per leaf: 773 2–78, 774 79–170, 775 171–266, 776 267–362, 777 363–454, 778 455–552,
  779 553–648, 780 649–738, 781 739–828, 782 829–908, 783 909–1003, 784 1004–1097, 785 1098–1180, 786 1181–1275,
  787 1276–1372, 788 1373–1455, 789 1456–1550, 790 1551–1636, 791 1637–1727, 792 1728–1819, 793 1820–1911, 794 1912–2008,
  795 2009–2101, 796 2102–2196, 797 2197–2293, 798 2294–2387, 799 2388–2486, 800 2487–2563, 801 2564–2647, 802 2648–2740,
  803 2741–2830, 804 2831–2926, 805 2927–3017, 806 3018–3114, 807 3115–3213, 808 3214–3306, 809 3307–3393, 810 3394–3485,
  811 3486–3583, 812 3584–3679, 813 3680–3775, 814 3776–3872, **815 3873–3896 (the OCR has only column 0, lines 4–27: read
  the rest of 815 on the page and add it as `+` rows; chapter 48 begins there)**, 816 3897–3982, 817 3983–4078, 818 4079–4141.
- Chapter rows found by the vote: `\c 1` 2 … `\c 17` 1270; **row 1366 voted `\c 16`: surely *CAPVT XVIII.*** (787's head
  reads *Cap. 17. 18.*); `\c 19` 1450 … `\c 46` 3732; **row 3807 voted `\c 46` again: surely `\c 47`**; **no `\c 48`**
  (on 815); `\c 49` 3897, `\c 50` 3951, `\c 51` 4050. Check every chapter row against the page.
- **Witnesses: only 1738's OCR and 1750** (`sources/archive/1750/text.txt`). No Wikisource, no 1726, so the vote reports 0
  doubts and 2,226 words came from neither: **every line needs a careful reading on the page**; nothing has been checked by a
  second witness. Parallels: `sources/parallel/<vulgate|lxx|web>/Sir.tsv`, for catching missing lines, never for a word.
- **Leaf 772 (reader 01): the translator's preface is text.** Below Wisdom's end 772 prints *ECCLESIASTICVS, SIVE SAPIENTIA
  IOSVAE SIRACHI FILII.*, *INTERPRETIS GRAECI PRAEFATIO.* and the grandson's prologue, which carries verse numbers in the margin
  (the vote saw a `#19`). It is not in the Sirach voted file: its OCR rows are in `data/witnesses/read-1738/Wis1-19.voted.tsv`
  rows ~1543–1571 (Wisdom's reader removed them), and `data/witnesses/read-1738/Wis1-19.tsv` does not have them. Transcribe
  the whole prologue as `+` rows before row 2, in page order, under a `\c 0` row, with its `#N` numbers exactly as the margin
  sets them (the title lines as `%` rows). 772 also prints an italic notice, *Quae sunt inclusa bis duabus notis (.) non in
  omnibus exstant … exemplaribus …* (column 1, about lines 41–42): transcribe it exactly as a `%` row and quote it whole in
  your notes (it explains Castellio's parentheses, as in Tobit). Wisdom's last two footnotes at 772's foot are not Sirach's.
- **Leaf 818 (reader 16):** say what follows 51's last verse (anything after Sirach, a colophon, a blank); Isaiah's *VATES.*
  begins on 819 and is not read.
- Running heads (*ECCLESIASTICVS. Cap. N.*), catchwords, signatures and page numbers as `%` rows or out, as before; 1738
  prints chapter summaries under each *CAPVT* (italic): not text (decision 67): leave them out.
- **Castellio's *G.*/*L.*/*H.* marks** (the vote shows *L.* … *G.* at 815) and his parentheses: keep every one exactly where
  the page prints it, and list the marks by verse in your notes.
- One `\c N` row per chapter where 1738 prints *CAPVT N.*, in order, and `#N` verse numbers where 1738's margin puts them.
  Report 1738's numbering exactly as printed (whether it follows the Vulgate's, the Greek's or neither: compare the chapter
  lengths with `sources/parallel/vulgate/Sir.tsv` and `lxx/Sir.tsv`); do not renumber. Where the gutter or the image's edge
  hides the margin, place the number from 1750's margin, at a sentence start, and list each such place.
- Footnotes (lettered) as `%` rows, their calls taken out of the text; asterisks with no footnote taken out and listed.
- Long ſ against f: ſ has no crossbar to the right; f has one (check every f and every ſ, especially in *sons*, *fontes*,
  *sapiens*, *fecit*/*secit*, *fides*/*sides*).
- Sheets `sources/archive/crops/sheets/lines/Sir1-51.voted-NNN.jpg` (14 rows each; row r is on sheet (r-2)//14 or near it:
  check the row numbers printed on the sheet). Whole pages `sources/archive/crops/1738-page-0LLL.jpg`; crop lines yourself
  with ffmpeg where a sheet is unclear or a row is missing.

## Output (in `data/review/sir1-51-readers/`)

`reader-NN.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-NN.md` notes (what you
changed by kind, chapter rows, the numbering, marks, footnotes, doubts left). Delete your `.partial` files once the final ones
are written. Final message: a few lines.

| reader | rows | leaves |
|---|---|---|
| 01 | (772's prologue) + 2–170 | 772 (Sirach's part), 773–774 |
| 02 | 171–454 | 775–777 |
| 03 | 455–738 | 778–780 |
| 04 | 739–1003 | 781–783 |
| 05 | 1004–1275 | 784–786 |
| 06 | 1276–1550 | 787–789 |
| 07 | 1551–1819 | 790–792 |
| 08 | 1820–2101 | 793–795 |
| 09 | 2102–2387 | 796–798 |
| 10 | 2388–2647 | 799–801 |
| 11 | 2648–2926 | 802–804 |
| 12 | 2927–3213 | 805–807 |
| 13 | 3214–3485 | 808–810 |
| 14 | 3486–3775 | 811–813 |
| 15 | 3776–3982 | 814–816 (815 read on the page) |
| 16 | 3983–4141 | 817–818 |
