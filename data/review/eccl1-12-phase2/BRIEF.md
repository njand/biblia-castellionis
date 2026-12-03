# Ecclesiastes 1–12, phase 2: the verse readers' brief (2026-12-03)

Phase 2 of decision 85 (PLAN.md §4) for Ecclesiastes, done as Proverbs' and Job's were. Repo (Linux):
`/home/njanders/Documents/code/biblia-castellionis`. **Model everything on Proverbs and Job**: read first `CLAUDE.md`,
`brief.md`, `data/review/prov1-31-phase2/BRIEF.md` and its readers' reports `r1.md` and `r6.md` (the conventions for
verse, stanzas, quotation, capitals, forms), and look at `data/decisions/Prov.layout.tsv`, `Job.layout.tsv` and
`Prov.forms.tsv` for the row format and the kind of calls made. Prose with a few verse passages, as Ecclesiastes is:
look at `data/decisions/Job.layout.tsv`'s chapters 1–2 and 42 (prose) beside its verse.

Inputs:
- `text/draft/ECC.usfm` (the draft, KJV numbering, modern spelling, two of 1738's slips fixed:
  `data/review/eccl1-12-draft-fixes.md`), `text/draft/ECC.preview.usfm` (propose's preview, macrons),
  `data/review/eccl1-12-chNN.md` (propose's flags, one item per verse);
- `text/orig/ECC.usfm` (1738's printed text, approved: never edit it) with `data/orig/Eccl.pages.tsv` (leaf per verse);
- `data/review/eccl1-12-transcription.md` (the versification calls, footnotes, misprints, wording against 1750);
- parallels in `sources/parallel/<key>/Eccl.tsv` (kjv, bsb with its layout column, wlc, lxx, vulgate);
- 1573's text of Ecclesiastes: hOCR in `sources/mdz-1573/0440.hocr` … `0445.hocr` (`python -c "from pipeline import mdz;
  print(mdz.page_text(mdz.page_words(442)))"`), noisy but useful for Castellio's stops and capitals;
- `python -m pipeline latin macron WORD` for macrons (Gaffiot: use its answers, never copy its text).

**Rules**: cite only evidence you actually saw; never edit `text/`, `text/orig/`, `text/draft/`, the shared
`data/decisions/*.tsv` or any other reader's file. Another reader works on the other chapters at the same time: write
ONLY your own files in `data/review/eccl1-12-phase2/` named with your id (`rN-layout.tsv`, `rN-forms.tsv`, `rN.md`), in
exactly the columns of `Prov.layout.tsv` (`id marks text note`) and `Prov.forms.tsv` (`id form note`), notes ending
`(reader rN, 2026-12-03)`, with a header row as theirs. Claude merges them. **Write your rows as you go, a chapter at a
time**, so nothing is lost if you are stopped; if you are stopped, the next session resumes from your last chapter.
Finish with `rN.md`: a short report in Proverbs' readers' style (quoted speech, paragraphs, poetry, capitals, forms,
doubts, things for the notes reader) and the count of rows. Be economical: read your chapters with a script that
prints each verse beside the KJV, the BSB (with its layout) and the preview, a chapter at a time, rather than one tool
call per verse. Do not run `propose` (it overwrites shared files). Use your own scratch folder under `/tmp/claude-1000/`.

**Every verse of your chapters**, beside the KJV, the BSB (layout), the Hebrew and the printed text:

- **Layout row text** must be the draft's words exactly (no macrons; the draft's spelling), with only marks, capitals
  and punctuation changed and `\\q1`/`\\q2` line breaks inserted. Words that look like printer's slips or the draft's own
  u/v, i/j errors: list them in your report with the printed form; don't change the words. 5:12's *sive parvum sive
  multum* (draft fixes §5, 1573 and 1750 *parum*) waits on Nathan: write the draft's words; Claude's merge replaces
  them if accepted.
- **Prose and verse**: follow the BSB's layout. Where the BSB sets prose (`p`, `m`), the row is prose: `marks` `p`
  where a paragraph begins (the BSB's paragraphs, adjusted to the Latin's sentences; 1738's own paragraphs are only each
  chapter's start and 1:2), else empty. Where the BSB sets verse (`q1`/`q2`: 1:2–11, 3:1–8, much of 7, 9:7–8 and
  others, 10–12), set Castellio's Latin as verse on the BSB's lines, `q1` for each line pair's first line, `q2` for the
  lines after it, as Proverbs: break a line only where his own clause ends (at his comma, colon, semicolon or question
  mark, or before *et*/*sed*/*at*/*nam* opening a member), never inside a phrase; where his sentence has fewer members
  than the BSB's lines, give fewer lines. `b` where the BSB has a stanza break; `m` for prose that resumes after verse
  without a new paragraph. 1:1 (*Dicta concionatoris …*) is the book's heading: as the BSB (its `m`), unquoted.
- **Quotation marks** (decisions 4, 25, 65): “…” for direct speech, ‘…’ inside it; reported speech unmarked. Quote the
  Teacher's own sayings only where the Latin has a speech verb with direct words (1:2 and 12:8 *inquit concionator*:
  *Vana vanitas … omnia sunt vanitas* is his saying, quoted as the BSB does if it does; 2:1–2 *age circumfluam
  voluptatibus …*, 2:15, 5:6's *neve dixeris …*, 7:10's question, 7:23 *conans* …, 9:16 *Itaque dico ego, …*: decide
  each by the Latin, as the BSB and the settled books do). *inquit* outside the marks (Job 1:7 *“Unde venis?” inquit*).
  The book's own voice, the Teacher's first person, is unquoted.
- **Capitals and punctuation**: as Proverbs' readers (a capital after a full stop, question or exclamation; Castellio's
  stops kept unless the quotation or the verse division needs another; 1573's stops as evidence where 1738's look
  wrong). Where the versification split one of his sentences across two KJV verses (`eccl1-12-transcription.md` point
  2), keep his punctuation: a verse may begin in lower case.
- **Forms**: every flagged form in `eccl1-12-chNN.md` decided in context (one `forms` row per decision that differs
  from the preview, with its reason): *occĭdit* (the sun sets) against *occīdit* (kills) at 1:5, *venit*/*vēnit*,
  *fugit*/*fūgit*, ablatives in *-ā*, *homō*, and so on. Names (*Dāvīd*, *Hierosolyma*, *Israelītæ*) only where your
  chapters have them: mark them as the settled books do (search `text/*.usfm`). Spelling gaps (a word the approved
  rules would respell elsewhere, e.g. *intelligere* beside the rules' *intelleg-*, *ad-*/*in-* prefixes under decision
  89): list them for Claude, don't change the words.

**Ranges** (KJV chapters; both readers may run at once):

| id | chapters |
|---|---|
| r1 | 1–6 |
| r2 | 7–12 |

Final message: rows written, the judgment calls you want Claude to see (in a few lines).
