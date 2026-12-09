# Malachi, phase 1: reading 1738's lines on the page (brief for the reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/amos1-9-readers/BRIEF.md` and
`data/review/hos1-14-readers/BRIEF.md` first, then the Ezekiel and Jeremiah briefs they point to: their rules apply unchanged.** Model of
notes: `data/review/hos1-14-readers/reader-01.md`; this run's latest readers' notes (`data/review/hag1-2-readers/reader-01.md`) show how cut
margins and run-together columns were handled. **Read only; edit no repo file except your own output files; do not run `pipeline lines`.**
Save `.partial` files after every column.

## What differs for Malachi (*MALACHIAS*), leaves 1065–1068

- Voted file `data/witnesses/read-1738/Mal1-4.voted.tsv` (243 lines; header = line 1; row numbers are file lines). Rows per leaf:
  1065 2–46, 1066 47–144, 1067 145–235, 1068 236–243.
- Wikisource has Malachi (`data/witnesses/wikisource/Mal.tsv`); `Mal1-4.doubts.tsv` lists 26 places the other witnesses agree against the vote:
  settle each on the page. 1750 OCR: `sources/archive/1750/text.txt`. KJV/BSB/Vulgate: `sources/parallel/<kjv|bsb|vulgate>/Mal.tsv`.
- Leaf 1065: Zechariah ends on it; *MALACHIAS.* begins: leave Zechariah out; the head, *CAPVT I.* and its summary removed (as every brief says).
- **Chapters**: the KJV has four (4:1–6); the Hebrew and the Vulgate have three (3:19–24 = KJV 4:1–6). Put a `\c N` row wherever 1738 prints
  *CAPVT N.* and say in your notes how many chapters 1738 has and where KJV 4:1 falls. (`merge.py` here expects 1–4; Claude will adjust it if
  1738 has three.)
- Leaf 1067–1068: Malachi ends (KJV 4:6); after it 1738 prints the end of the prophets and then the Apocrypha (*LIBER IIII. ESDRAE*, from 1068 or
  1069): leave everything after Malachi out, but **say in your notes exactly what 1738 prints between Malachi's end and the next book** (a colophon,
  *FINIS PROPHETARVM*, a notice about the Apocrypha), quoted as printed, with its leaf, column and lines: it belongs to the edition's history.
- The OCR may run the two columns together: split them, one row per printed line (`+` for a line the vote lacks); check each row's column and line.
- One `#N` verse number where 1738's margin puts it. Footnotes (lettered), catchwords and signatures at the foot as Hosea's (`%` rows); asterisks
  with no footnote taken out and listed.
- Sheets `sources/archive/crops/sheets/lines/Mal1-4.voted-NNN.jpg` (14 rows each, 001–017); whole pages `sources/archive/crops/1738-page-0LLL.jpg`.
- Check that no line is missing: compare your rows' text with the BSB/KJV verse by verse.

## Output (in `data/review/mal1-4-readers/`)

`reader-01.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-01.md` notes, as Hosea's.
Delete your `.partial` files once the final ones are written. Final message: a few lines.
