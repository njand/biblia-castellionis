# Psalms, phase 1: reading the readers' doubtful places on the page (brief for each checker)

Repo (Windows): `C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read only; write only your report**
(`data/review/ps1-150-readers/check-N.md`). Read first: `BRIEF.md` here (the rule: the text exactly as 1738 prints
it; s for ſ, & → et, q; → que, ligatures written out; misprints kept), and the merge script `merge.py` here (its
`FIXES` and `ADDED` take Claude's corrections; you propose rows for them).

## What you have

- The read lines, merged: `data/witnesses/read-1738/Ps1-150.tsv` (`leaf column line text`); the readers' own rows,
  with the vote's row numbers, in `reader-NN.tsv` here, and their notes in `reader-NN.md` (each lists its doubts).
- Page images `sources/archive/crops/1738-page-0LLL.jpg` (LLL = leaf, 647–717; two columns, margins outside,
  footnotes at the foot). Zoom with ffmpeg into your scratch folder (not the repo):
  `ffmpeg -y -loglevel error -i PAGE.jpg -vf "crop=W:H:X:Y,scale=iw*3:-1" OUT.png`, then Read the PNG. Find the line
  first with a wide band (whole column width, 300–400 px high, 1.5×), then zoom on the word at 3–5×.
- 1750's OCR `sources/archive/1750/text.txt` (noisy) for wording only; never the base.

## The task

For each place in your list (from the readers' notes; the row numbers are the vote's, as in `reader-NN.tsv`): find
the line on the page, zoom, and say **what 1738 prints** (the letters, the stop, the note's letter and text), quoting
it, and whether the read line is right. Where it is wrong, give the fix as a `FIXES` row for `merge.py`:
`row: ("reader's text exactly as in reader-NN.tsv", "text as corrected"),` with a comment line saying what you saw
and at what zoom; for an added (`+`) row, an `ADDED` row keyed `("leaf", "column", "line")`. Where the print is
damaged or ambiguous, say so and keep the reading. A misprint stays as printed (say so). Do not judge verse starts:
the KJV's starts now decide (skip items that only ask where a verse begins or which numeral stands where), unless
the numeral question hides a word or stop question.

Report (`check-N.md`): one entry per place (row, leaf/column/line, reader's text, what the page shows, zoom, verdict:
right / fix / damaged-kept / misprint-kept), then all the `FIXES`/`ADDED` rows together in a code block, ready to
paste. **Write as you go** (save the report after every ten places). Final message: the count of places, fixes, and
anything you could not settle.
