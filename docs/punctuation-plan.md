# Modernizing the punctuation and capitals: the plan

Drafted 2026-12-09 from Nathan's spot check ("plan to modernize punctuation and capitalization throughout, especially
question marks. But don't implement anything just yet; just plan."). Nothing here is decided or applied. The settled
books change only through accepted review files, so this plan ends in proposals for Nathan, rule class by rule class.

## What the text has now

Counted 2026-12-09 over `text/*.usfm` (the settled books, Genesis–Malachi and the New Testament, front matter left
out), footnotes and header lines removed, words as `\w+` (scratch script; rerun before relying on the figures):

| Mark | Count | Note |
|---|---|---|
| words | 492,432 | |
| colon `:` | 12,906 | about 11 to every semicolon: Castellio's colon stands for nearly every pause stronger than a comma |
| semicolon `;` | 1,148 | |
| comma `,` | 80,846 | before almost every clause |
| `!` | 39 | almost none; exclamations end in `.` or `?` or nothing |
| `?` then a lowercase word | 787 | mixed with the next line, in the same books: John 8:43 *agnōscitis? quia…* |
| `?` then a capital | 1,641 | |
| `(` | 560 | after the speech-tag sweep (`data/review/speech-tags.md`); the rest are asides, references, Castellio's own |

The counts include quotation-mark positions only through the `?` rows (a `?` before ’ or ” counts with the word after
the mark).

## The plan

1. **Choose the model.** One modern reference style for Latin prose, written into `brief.md` as rules. The leaning is
   toward the lighter punctuation of current critical editions (OCT-style): a comma where the syntax needs a pause, a
   semicolon or full stop between independent clauses, a colon before speech, explanation or a list.
2. **Sort the colons by kind**, since they are most of the work:
   - before direct speech: keep;
   - before an explanation or a list: keep;
   - between independent clauses: a semicolon or a full stop;
   - message formulas (*sīc dīcit Jōva:*): keep the colon, and decide where the quotation marks go. Some prophetic
     messages close the quotes before the message itself (Ezek 37:4, 37:9, 37:12, *“Vāticināre…”* with the message to
     the bones unquoted); settle these with the formulas.
3. **Capitals after `?` and `!`:** a capital where a new sentence starts; lowercase only where the words after belong
   to the same sentence (a run of questions, a question inside a longer sentence).
4. **Commas:** remove only those that hurt the reading. The least urgent class; last.
5. **Pilot on one short book** (Jonah or Ruth): a classifier proposes each verse's marks through the `marks` column of
   `data/decisions/<osis>.layout.tsv` (the column `propose` already reads), then a sample of about 200 calls is checked by
   hand to measure its accuracy before any wider run.
6. **Approval by rule class, not item by item.** There are about 15,000 cases. Nathan approves each class's rule;
   the accepted rule's cases go in as Apply lines (`python -m pipeline review apply`), and the cases the rule can't
   decide go to him as a list.
7. **Going forward:** build the approved rules into `propose`, so the Apocrypha and later books come out modernized
   from their first draft.

The printed text (`text/orig/`) is never touched: it keeps 1738's and 1573's marks exactly.

## Found on the way, for the same passes

- **Speech tags in parentheses** left after the sweep, in books settled after it: Micah 4:6 *(inquit Jōva,)*, Nahum
  2:13 *(inquit armipotēns Jōva,)*. The sweep's rule (`speech-tags.md`) turns a tag inside God's own words into commas.
  The four asides the sweep kept (Ezek 16:23, Ezek 43:19, Jer 9:22, Mark 5:41) stay as they are.
- **Ps 68:22** *“Dominum,” inquit, “ex Bāsānā retraham”*: 1738 prints *Dominum*, but the Hebrew reads "The Lord said";
  a reading to check on its own, not punctuation.
- **Spelling seen in passing:** Ezek 9:2 *ænēam* against *aēne-* everywhere else (35 times; 2 Chr 1:5 *aēnea*).
- **Ablatives:** the 53 *-a*/*-ā* fixes (`data/review/ablative-a-fixes.md`) came from a search that only finds pairs
  the dictionary knows. A standing check in `macron-check`, flagging any *-a* beside a word that can only be ablative or
  after an ablative-only preposition (and *-ā* where the word is nominative), would catch the rest and future slips.
