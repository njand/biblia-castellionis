# Ezra 1–10, phase 2: the readers' brief (2026-11-27)

Phase 2 of decision 85 (PLAN.md §4) for Ezra, done exactly as 2 Kings and 2 Chronicles were. **Model everything on
them**: read first `CLAUDE.md`, `brief.md`, `data/review/2kgs1-25-edition.md` (with Nathan's Decision at its head),
`data/review/2chr1-36-phase2/r1.md` (a verse reader's report) and `names.md`, and look at
`data/decisions/2Chr.layout.tsv` and `data/decisions/2Chr.forms.tsv` for the row format and the kind of calls made
(2 Chronicles is not yet settled: its calls await Nathan, but they follow the settled books).
Ezra 1:1–3 repeats 2 Chronicles 36:22–23 (its preview `text/draft/2CH.preview.usfm`); its names (the returning
families, the priests, the kings of Persia) recur in Nehemiah (not yet done) and the settled books: use the settled forms
(`data/gold/`). 1 Chronicles is being done on the other workstation and is not settled: do not wait for it.

Inputs for Ezra:
- `text/draft/EZR.usfm` (the draft, KJV numbering; 1738's slips and Castellio's marks already taken out,
  `data/review/ezra1-10-draft-fixes.md`), `text/draft/EZR.preview.usfm` (propose's preview),
  `data/review/ezra1-10-chNN.md` (propose's flags, one item per verse);
- `text/orig/draft/EZR.usfm` (1738's printed text, in review for approval: never edit it) with
  `data/orig/Ezra.pages.tsv` (leaf per verse);
- `data/review/ezra1-10-transcription.md` (its § For phase 2: 2 footnotes, 2 asterisks, Castellio's marks, misprints,
  wording against 1750);
- parallels in `sources/parallel/<key>/Ezra.tsv` (kjv, bsb with its layout column, wlc, lxx, vulgate …);
- `python -m pipeline latin macron WORD` for macrons (Gaffiot: use its answers, never copy its text).

**Rules**: cite only evidence you actually saw; never edit `text/`, `text/orig/`, `text/draft/`, the shared
`data/decisions/*.tsv` or any other reader's file. Other readers work on other chapters (one after another):
write ONLY to your own files in `data/review/ezra1-10-phase2/` named with your id (e.g. `r3-layout.tsv`,
`r3-forms.tsv`, `r3.md`), in exactly the columns of `2Chr.layout.tsv` (`id marks text note`) and `2Chr.forms.tsv`
(`id form note`), notes ending `(reader rN, 2026-11-27)`. Claude merges them. Write your rows as you go so nothing is
lost if you are stopped. Finish with `rN.md`: a short report in 2 Kings' readers' style (quoted speech, paragraphs,
poetry, capitals, forms, doubts) and the count of rows. Be economical: read your chapters with a script that prints
each verse beside the KJV, the BSB (with layout) and the preview, a chapter at a time, rather than one tool call per
verse.

**Verse readers**: every verse of your chapters, beside the KJV, the BSB (layout), the Hebrew and the printed text:
quotation marks (“…” and ‘…’ inside; reported speech unmarked; *X: words, inquit* with a comma), paragraphs (1738's
indents and the BSB's, 2 Kings' measure: split near 250 words), poetry (only where the BSB's layout column sets it, q1/q2
on the BSB's lines), capitals and punctuation, and every flagged form's macrons decided in context. Check that your
layout rows' `text` matches the draft's words exactly (`python -m pipeline propose Ezra A-B` only after Claude
merges; do not run it yourself — it overwrites shared files). Words that look like printer's slips (or the draft's
own u/v, i/j errors): list them in your report with the printed form, don't change the words.

Ezra specifics:
- **Lists** (2:1–70, 8:1–20, 10:18–44): set each as the BSB does where it sets the list as prose; names capitalized as
  names; every flagged name form left to the names reader unless you are sure (write the rows you are sure of; list the
  rest in your report).
- **Letters and decrees** (1:2–4, 4:11–22, 5:7–17, 6:3–12, 7:12–26): quoted, with the nesting of the BSB where it quotes
  inside them; 7:27–28 and ch. 9's prayer are Ezra's own first person (the BSB sets 9:6–15 as Ezra's quoted prayer).
- **Slips taken out** (draft fixes §1): 6:13 *prætor*, 8:34 *ad numerum*; Castellio's *G. … H.* dropped at 8:5 and 8:10
  (§2). 1738's 8:1–2 are the KJV's 7:27–28 (the chapter break moved): decide the layout there.
- **Lower-case names and adjectives** as 1738 prints them (*hierosolymitanum*, *iudæarum*, *israeliticarum*, *mare
  iopicum*): capitalize as 2 Kings did.
