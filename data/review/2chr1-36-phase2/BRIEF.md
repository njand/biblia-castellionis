# 2 Chronicles 1–36, phase 2: the readers' brief (2026-11-26)

Phase 2 of decision 85 (PLAN.md §4) for 2 Chronicles, done exactly as 2 Kings was. **Model everything on 2 Kings**:
read first `CLAUDE.md`, `brief.md`, `data/review/2kgs1-25-edition.md` (with Nathan's Decision at its head),
`data/review/2kgs1-25-phase2/r1.md` (a verse reader's report) and `names.md`, and look at
`data/decisions/2Kgs.layout.tsv` and `data/decisions/2Kgs.forms.tsv` for the row format and the kind of calls made.
The settled `text/1KI.usfm` and `text/2KI.usfm` tell much of the same history in Castellio's own words (2 Chronicles
1–9 runs beside 1 Kings 3–11, 10–36 beside 1 Kings 12 – 2 Kings 25): use their forms for the names and words 2
Chronicles shares with them (and with `text/1SA.usfm`, `2SA.usfm`). 1 Chronicles is being done on the other
workstation and is not settled: do not wait for it.

Inputs for 2 Chronicles:
- `text/draft/2CH.usfm` (the draft, KJV numbering; 1738's slips and Castellio's marks already taken out,
  `data/review/2chr1-36-draft-fixes.md`), `text/draft/2CH.preview.usfm` (propose's preview),
  `data/review/2chr1-36-chNN.md` (propose's flags, one item per verse);
- `text/orig/draft/2CH.usfm` (1738's printed text, in review for approval: never edit it) with
  `data/orig/2Chr.pages.tsv` (leaf per verse);
- `data/review/2chr1-36-transcription.md` (its § For phase 2: 10 footnotes, the asterisks, Castellio's marks, the
  numbers against the Hebrew, misprints, wording against 1750);
- parallels in `sources/parallel/<key>/2Chr.tsv` (kjv, bsb with its layout column, wlc, lxx, vulgate …);
- `python -m pipeline latin macron WORD` for macrons (Gaffiot: use its answers, never copy its text).

**Rules**: cite only evidence you actually saw; never edit `text/`, `text/orig/`, `text/draft/`, the shared
`data/decisions/*.tsv` or any other reader's file. Other readers work on other chapters (one after another):
write ONLY to your own files in `data/review/2chr1-36-phase2/` named with your id (e.g. `r3-layout.tsv`,
`r3-forms.tsv`, `r3.md`), in exactly the columns of `2Kgs.layout.tsv` (`id marks text note`) and `2Kgs.forms.tsv`
(`id form note`), notes ending `(reader rN, 2026-11-26)`. Claude merges them. Write your rows as you go so nothing is
lost if you are stopped. Finish with `rN.md`: a short report in 2 Kings' readers' style (quoted speech, paragraphs,
poetry, capitals, forms, doubts) and the count of rows. Be economical: read your chapters with a script that prints
each verse beside the KJV, the BSB (with layout) and the preview, a chapter at a time, rather than one tool call per
verse.

**Verse readers**: every verse of your chapters, beside the KJV, the BSB (layout), the Hebrew and the printed text:
quotation marks (“…” and ‘…’ inside; reported speech unmarked; *X: words, inquit* with a comma), paragraphs (1738's
indents and the BSB's, 2 Kings' measure: split near 250 words), poetry (only where the BSB's layout column sets it, q1/q2
on the BSB's lines), capitals and punctuation, and every flagged form's macrons decided in context. Check that your
layout rows' `text` matches the draft's words exactly (`python -m pipeline propose 2Chr A-B` only after Claude
merges; do not run it yourself — it overwrites shared files). Words that look like printer's slips (or the draft's
own u/v, i/j errors): list them in your report with the printed form, don't change the words.

2 Chronicles specifics:
- **Eight chapter breaks moved by the versification**: 10:1, 13:1, 23:1, 25:1, 27:1, 28:1, 29:1 begin where 1738's
  chapter began a verse later (several mid-sentence, `\nb` in the draft; 25:1 has `\p` though the sentence runs on),
  and 19:1 is 1738's 18:37. Decide the layout there (2 Kings' 12:1, 16:1, 21:1, 22:1 are the model).
- **The Prayer of Manasses** (33:13): 1738 prints it inside the chapter and the versification has put the whole of it
  in KJV 33:13 (lead-in, prayer, *Itaque pacatus est …*). Reader r10 proposes how to set it apart in the edited text
  (e.g. its own paragraph(s), or poetry lines) with Castellio's verse starts from `data/review/2chr1-36-readers/align-4.md`;
  its place in the Bible is Nathan's question.
- **Lower-case names and adjectives** as 1738 prints them (*bersabensi*, *iudaicæ*): capitalize as 2 Kings did.
- **Slips taken out** (draft fixes §1): 2:7 *elaborandi*, 4:4 *superincumbebat*, 4:11 *Solomoni*, 6:23 *suis*, 7:20
  *eis*, 12:13 *Hierosolymis*, 13:7 *juvenis*, 21:19 *biennii*, 35:14 *ad noctem*. **Left**: the numbers against the
  Hebrew (13:3, 13:17, 15:11, 27:8, 36:11): they are Castellio's or 1738's, for the notes pass; say what you see.
