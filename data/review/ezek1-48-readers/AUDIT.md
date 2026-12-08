# Ezekiel: second reading (audit) of the merged lines

Repo `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; ffmpeg at `C:\Program Files\ffmpeg\bin\ffmpeg`;
scratch files outside the repo). Read `data/review/ezek1-48-readers/BRIEF.md` and the Jeremiah brief it points to for the rule
(each line exactly as 1738 prints it: spelling, u/v, i/j, æ/œ, capitals, punctuation, misprints, word division; s for ſ;
& → et; q; → que; ligatures written out; stops: a comma has a heavy curved tail below the line, a round point on the
line is a full stop; f has its crossbar both sides, ſ a left nub only; verse starts `#N` where the margin and sense put
them; footnotes and catchwords as `%` rows).

The first readers' work is merged in `data/witnesses/read-1738/Ezek1-48.tsv` (columns leaf, column, line, text; `%` rows are
footnotes/catchwords; `\c N` chapters). You are a **second, independent reader** of your leaves: for each line of your
leaves, look at the page image `sources/archive/crops/1738-page-0LLL.jpg` (zoom into bands of about 8 lines of a column at
about 1.3–2x, and doubtful letters/stops at 4–8x, into your own scratch folder with ffmpeg `-vf "crop=W:H:X:Y,scale=iw*2:-1"`;
then Read the PNG) and compare the page with the merged line. Do not just trust the merged text: read the page and then
compare. Look especially for: a wrong letter (e/c, u/n, rn/m, f/ſ, i/l, ii/ü), a lost or doubled word, a wrong or missing
stop or colon/semicolon, a wrong word division or hyphen at the line end, a missing or wrong `#N` verse number where the
margin numeral is visible, a footnote call left in the text or a footnote letter/text wrong, a missing paragraph indent
(list every indent you see), a catchword or signature wrong. Pre-existing doubts the first readers flagged are already
being checked by others; report only what you find yourself (no need to repeat unreadable gutter or cut-edge places: just
list them as 'not checkable').

**Read only: edit no repo file except your output** `data/review/ezek1-48-readers/audit-NN.md`: a table with one row per
discrepancy: leaf/col/line, the merged text, what the page shows (quote the word as printed), the full corrected line, and
confidence (high/medium/low); then a count of lines compared, discrepancies found, and the indents seen (leaf/col/line).
Save partial progress to the same file as you go. Final message: a few lines (lines compared, discrepancies, how many high
confidence).
