# Joel 1–3, phase 2: the edition and its notes

*2026-12-09. Decision 85's phase 2 (PLAN.md §4), after phase 1's approval 2026-12-09 (`joel1-3-transcription.md`). Gate 2: the book settled with its notes → `text/JOL.usfm`. Modelled on Hosea
(`hos1-14-edition.md`). The work: `joel1-3-phase2/` (`BRIEF.md`, the verse reader's `r1.md`, `notes.md`, the proofreader's `p1.md`, `merge.py`, `JOL.versified.usfm` the draft as settled), `joel-orig-fixes.md`,
`joel-draft-fixes.md`. **Settled for now 2026-12-09 by Claude** under Nathan's standing order of that day: every call below is Claude's, recorded for Nathan's later reading. Nothing is committed.*

## State

- **The edition** (`text/JOL.usfm`, 73 verses; `data/decisions/Joel.layout.tsv` 73 rows, `Joel.forms.tsv` 18): verse on the BSB's lines, 3:4–8 prose. Title `\mt1 Jōēl` (the settled *Jōēlem*, *Jōēlis*). Gold rebuilt,
  ledger `settled`, the draft and preview removed. Tests pass (233).
- **Versification** (`data/versification/Joel.draft.edits.tsv`, 10 rows): clause shifts at 2:5/6, 2:7/8, 2:15/16, 2:18/19, 2:31/32 (2:32 begins at *Si-quidem*, seen on the page). The Vulgate's map checked; the
  Septuagint's (`lxx.map.tsv`): its 3:1–5 = KJV 2:28–32, its 4:1–21 = KJV 3:1–21.
- **Quotation conventions** as Hosea: the oracle unquoted, *inquit Jōva* the book's voice; 2:17 and 2:19–20 quoted after a verb of saying (2:20 closing *exhālet”:*, the colon outside as in Hosea and Isaiah); 3:9–13 and
  3:10's indirect *dīcat sē fortem* unquoted. 2 “, balanced.

## Calls made (for Nathan's later reading)

1. **Printed text** (`joel-orig-fixes.md`): 3:5 *insertis* → *infertis* (a phase 1 misreading of long ſ, seen on the page).
2. **The edited text's words** (`joel-draft-fixes.md`): 1:13 *Dei mel* → *Dei mei*, 3:13 *Immitte* → *Immittite* (1554, 1573), 3:5 *infertis*, 1:20 and 3:18 *alvei* (u/v). 2:13 *multæ clementiæ* kept: 1738 prints it
   (leaf 1031, checked by p1), where 1573 has *multæque*: a difference between the editions, not a misprint.
3. **Note** (`joel1-3-phase2/notes.md`, applied): **2:23** *doctōrem* (a teacher, with the Vulgate) where the moderns read the early rain: the Hebrew's double sense stated.
4. **Proofreader's corrections**: 2:20 the colon outside the mark; 1:7 *pervāstat*; 3:16 *ex Hierosolymā*. Left bare, no source: *Phatuelis*, *subrumes*, *centipedæ*.
5. **For Nathan, outside Joel** (p1, not changed): settled verses with the same unmarked ablative, Ezek 13:16 and 26:2 *dē Hierosolyma*, Luke 5:17 *ā Hierosolyma*; by the 1–2 Kings and 2 Chronicles rows they read
   *Hierosolymā*. To propose in a fix file.
