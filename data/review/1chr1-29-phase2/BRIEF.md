# 1 Chronicles 1–29, phase 2: the readers' brief (2026-11-25)

Phase 2 of decision 85 (PLAN.md §4) for 1 Chronicles, done exactly as 2 Kings was. **Model everything on 2 Kings**:
read first `CLAUDE.md`, `brief.md`, `data/review/2kgs1-25-edition.md` (with Nathan's Decision at its head),
`data/review/2kgs1-25-phase2/r1.md` (a verse reader's report) and `names.md`, and look at `data/decisions/2Kgs.layout.tsv`
and `data/decisions/2Kgs.forms.tsv` for the row format and the kind of calls made. The settled `text/2KI.usfm`,
`text/1KI.usfm`, `text/2SA.usfm`, `text/1SA.usfm` and the Pentateuch show how they came out: **use their forms for the
names and words 1 Chronicles shares with them**. Most of chapters 1–9 repeat names from Genesis, Exodus, Numbers,
Joshua, Ruth and Samuel–Kings. Chapters 10–21 run parallel to 1 Sam 31 and 2 Sam 5–24 (and 2 Sam 23's heroes
are in 1 Chr 11).

Inputs:
- `text/draft/1CH.usfm` (the draft, KJV numbering; 1738's slips taken out, `data/review/1chr1-29-draft-fixes.md`),
  `text/draft/1CH.preview.usfm` (propose's preview), `data/review/1chr1-29-chNN.md` (propose's flags, one item per
  verse);
- `text/orig/1CH.usfm` (1738's printed text, approved: never edit it) with `data/orig/1Chr.pages.tsv` (the leaf of
  each verse);
- `data/review/1chr1-29-transcription.md` (the 7 footnotes, the asterisks, the wording doubts, the versification);
- parallels in `sources/parallel/<key>/1Chr.tsv` (kjv, bsb with its layout column, wlc, lxx, vulgate …);
- `python -m pipeline latin macron WORD` for macrons. Gaffiot: use its answers, never copy its text.

**Rules**: cite only evidence you actually saw. Never edit `text/`, `text/orig/`, `text/draft/`, the shared
`data/decisions/*.tsv` or any other reader's file. Other readers work on other chapters, one after another, so write
ONLY to your own files in `data/review/1chr1-29-phase2/`, named with your id (e.g. `r3-layout.tsv`, `r3-forms.tsv`,
`r3.md`). Use exactly the columns of `2Kgs.layout.tsv` (`id marks text note`) and `2Kgs.forms.tsv` (`id form note`),
and end each note with `(reader rN, 2026-11-25)`. Claude merges them. Write your rows as you go, so nothing is lost if
you are stopped. Finish with `rN.md`: a short report in 2 Kings' readers' style (quoted speech, paragraphs, poetry,
capitals, forms, doubts) and the count of rows.

**Verse readers**: read every verse of your chapters beside the KJV, the BSB (layout), the Hebrew and the printed
text. Decide:
- quotation marks (“…” and ‘…’ inside);
- paragraphs (1738's indents and the BSB's, by 2 Kings' measure);
- poetry (only where the BSB's layout column sets it, q1/q2 on the BSB's lines);
- capitals and punctuation;
- the macrons of every flagged form, in context.

Check that your layout rows' `text` matches the draft's words exactly. Do not run `python -m pipeline propose`
yourself: it overwrites shared files, and Claude runs it after merging. Words that look like printer's slips go in your
report with the printed form; don't change the words.

1 Chronicles specifics:
- **Genealogies (chapters 1–9)**: few layout calls; the work is the names. Bring each name to the settled form where
  the person or place is already settled elsewhere (search `text/*.usfm`), and list the new ones and the doubtful
  ones for the names reader. Don't invent macrons for names no source marks: follow how the settled books treat
  names on the Hebrew alone (2 Kings' names reader, call 4).
- **The moved chapter break**: the new ch. 13 begins mid-sentence at *consilium iniit David* (KJV 13:1; 1738's ch. 13
  opens at KJV 12:39). Decide the layout there, with 2 Kings 12:1, 16:1 and 1 Kgs 3:1 as the model.
- **Psalm 16:8–36** (David's psalm, = Ps 105:1–15, 96, 106:1, 47–48): poetry on the BSB's lines. Settled Psalms do not
  exist yet, so decide it here.
- **Lowercase adjectives of names** as 1738 prints them (*israeliticum*, *manassensis*, *leviticus*, *palaestinis* …):
  capitalize them as the settled books do. 18:5 *Damascenis* and 19:16 *Adarezeriani* are already done in the draft.
- **Slips already taken out** (draft fixes §1–2): 2:40 *Sellumum*, 7:6 *Jadiael*, 11:12 *Achoita*, 15:26 and 22:17
  *adjuvarent-*, 16:18 *Chananaeam*, 19:15 *venit.*, 20:8 *Davide*. **Left for you and the names reader**: 8:33 and
  9:39 *Cim* (for *Cis*), 9:43 *Banaam*, 3:18 *Jercemias*. Say what you think.
- **What the page lacks**: 11:40 *Gareb* and 18:4 *millia* (in the Hebrew, missing in 1738 and 1750). Leave the words
  as they are and report what you think; notes are another reader's.

Readers, one at a time: r1 1–2, r2 3–5, r3 6, r4 7–9, r5 10–12, r6 13–16, r7 17–20, r8 21–23, r9 24–26,
r10 27–29. After them, a names reader takes the whole book (`names.md`, `names-forms.tsv`), with `names.md` laid out as
2 Kings' was.
