# Nehemiah 1–13, phase 2: the readers' brief (2026-11-27)

Phase 2 of decision 85 (PLAN.md §4) for Nehemiah, done exactly as 2 Kings, 2 Chronicles and Ezra were. **Model everything on
them**: read first `CLAUDE.md`, `brief.md`, `data/review/2kgs1-25-edition.md` (with Nathan's Decision at its head),
`data/review/ezra1-10-phase2/r1.md`, `r2.md`, `r3.md` (verse readers' reports) and `names.md`, and look at
`data/decisions/Ezra.layout.tsv` and `data/decisions/Ezra.forms.tsv` for the row format and the kind of calls made
(Ezra and 2 Chronicles are not yet settled: their calls await Nathan, but they follow the settled books).
Nehemiah 7:6–73 repeats Ezra 2 (Ezra's preview `text/draft/EZR.preview.usfm`, its names decided in
`data/review/ezra1-10-phase2/names-forms.tsv`): match Ezra's layout and forms where the Latin is the same; the other
names recur in Ezra and the settled books: use their forms (`data/gold/`). 1 Chronicles is being done on the other workstation and is not settled: do not wait for it.

Inputs for Nehemiah:
- `text/draft/NEH.usfm` (the draft, KJV numbering; 1738's slips and Castellio's marks already taken out,
  `data/review/neh1-13-draft-fixes.md`), `text/draft/NEH.preview.usfm` (propose's preview),
  `data/review/neh1-13-chNN.md` (propose's flags, one item per verse);
- `text/orig/draft/NEH.usfm` (1738's printed text, in review for approval: never edit it) with
  `data/orig/Neh.pages.tsv` (leaf per verse);
- `data/review/neh1-13-transcription.md` (its § For phase 2: 9 footnotes, 1 asterisk, Castellio's mark, misprints,
  numbers and omissions);
- parallels in `sources/parallel/<key>/Neh.tsv` (kjv, bsb with its layout column, wlc, lxx, vulgate …);
- `python -m pipeline latin macron WORD` for macrons (Gaffiot: use its answers, never copy its text).

**Rules**: cite only evidence you actually saw; never edit `text/`, `text/orig/`, `text/draft/`, the shared
`data/decisions/*.tsv` or any other reader's file. Other readers work on other chapters (one after another):
write ONLY to your own files in `data/review/neh1-13-phase2/` named with your id (e.g. `r3-layout.tsv`,
`r3-forms.tsv`, `r3.md`), in exactly the columns of `Ezra.layout.tsv` (`id marks text note`) and `Ezra.forms.tsv`
(`id form note`), notes ending `(reader rN, 2026-11-27)`. Claude merges them. Write your rows as you go so nothing is
lost if you are stopped. Finish with `rN.md`: a short report in 2 Kings' readers' style (quoted speech, paragraphs,
poetry, capitals, forms, doubts) and the count of rows. Be economical: read your chapters with a script that prints
each verse beside the KJV, the BSB (with layout) and the preview, a chapter at a time, rather than one tool call per
verse.

**Verse readers**: every verse of your chapters, beside the KJV, the BSB (layout), the Hebrew and the printed text:
quotation marks (“…” and ‘…’ inside; reported speech unmarked; *X: words, inquit* with a comma), paragraphs (1738's
indents and the BSB's, 2 Kings' measure: split near 250 words), poetry (only where the BSB's layout column sets it, q1/q2
on the BSB's lines), capitals and punctuation, and every flagged form's macrons decided in context. Check that your
layout rows' `text` matches the draft's words exactly (`python -m pipeline propose Neh A-B` only after Claude
merges; do not run it yourself — it overwrites shared files). Words that look like printer's slips (or the draft's
own u/v, i/j errors): list them in your report with the printed form, don't change the words.

Nehemiah specifics:
- **First person**: Nehemiah's memoir (1–7, 12:31–13:31) is first-person narrative, not quoted; his prayers (1:5–11,
  4:4–5, 5:19, 6:9, 6:14, 13:14, 13:22, 13:29, 13:31) and others' speech quoted as the BSB does where the Latin allows.
- **Lists** (3:1–32, 7:6–73 as Ezra 2, 10:1–27, 11:3–36, 12:1–26): prose paragraphs split near 250 words (Ezra's r1);
  name rows only where the settled books or Ezra fix them; the rest to the names reader (the ablative *-ā* on
  first-declension names is decided: Ezra's names reader marked every one).
- **The Levites' prayer** (9:5b–38): quoted; the BSB sets 9:5b–6 as verse: follow its layout column.
- **Slips taken out** (draft fixes §1–3): 2:12 *hominum*, 4:15 *hostibus*, 11:22 *fuit*, 12:34 *Semeja, Jeremia*; four
  accents; Castellio's *L. … H.* at 9:7 dropped; 5:16 *adjuvi*, 2:8 *adjuto*. 1738's chapters 2 and 8 began inside the
  KJV's 1:11 and 7:73 (the versification): decide the layout there.
- **Lower-case names and adjectives** as 1738 prints them: capitalize as Ezra did.
