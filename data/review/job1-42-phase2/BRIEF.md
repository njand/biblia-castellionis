# Job 1–42, phase 2: the verse readers' brief (2026-11-29)

Phase 2 of decision 85 (PLAN.md §4) for Job, done as Nehemiah, Ezra and 2 Samuel were. Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Model everything on them**: read first `CLAUDE.md`,
`brief.md`, `data/review/neh1-13-phase2/BRIEF.md` and `r3.md` (a verse reader's report), and look at
`data/decisions/Neh.layout.tsv` and `Neh.forms.tsv` for the row format and the kind of calls made. **Job is poetry**:
the models for verse are David's song `2Sam.22.*` and Hannah's `1Sam.2.*` in `data/decisions/2Sam.layout.tsv` /
`1Sam.layout.tsv`, the psalm `1Chr.16.8–36` and Moses' songs `Deut.32.*`, `Deut.33.*`: read those rows first.

Inputs:
- `text/draft/JOB.usfm` (the draft, KJV numbering, modern spelling, 1738's slips taken out:
  `data/review/job1-42-draft-fixes.md`), `text/draft/JOB.preview.usfm` (propose's preview, macrons),
  `data/review/job1-42-chNN.md` (propose's flags, one item per verse);
- `text/orig/JOB.usfm` (1738's printed text, approved: never edit it) with `data/orig/Job.pages.tsv` (leaf per verse);
- `data/review/job1-42-transcription.md` (the versification calls, footnotes, misprints);
- parallels in `sources/parallel/<key>/Job.tsv` (kjv, bsb with its layout column, wlc, lxx, vulgate);
- `python -m pipeline latin macron WORD` for macrons (Gaffiot: use its answers, never copy its text).

**Rules**: cite only evidence you actually saw; never edit `text/`, `text/orig/`, `text/draft/`, the shared
`data/decisions/*.tsv` or any other reader's file. Readers work one after another on other chapters: write ONLY your own
files in `data/review/job1-42-phase2/` named with your id (`rN-layout.tsv`, `rN-forms.tsv`, `rN.md`), in exactly the
columns of `Neh.layout.tsv` (`id marks text note`) and `Neh.forms.tsv` (`id form note`), notes ending `(reader rN,
2026-11-29)`. Claude merges them. **Write your rows as you go, a chapter at a time**, so nothing is lost if you are
stopped; if you are stopped, the next session resumes from your last chapter. Finish with `rN.md`: a short report in
Nehemiah's readers' style (quoted speech, paragraphs, poetry, capitals, forms, doubts) and the count of rows. Be
economical: read your chapters with a script that prints each verse beside the KJV, the BSB (with its layout) and the
preview, a chapter at a time, rather than one tool call per verse. Do not run `propose` (it overwrites shared files).

**Every verse of your chapters**, beside the KJV, the BSB (layout), the Hebrew and the printed text:

- **Layout row text** must be the draft's words exactly (no macrons; the draft's spelling), with only marks, capitals
  and punctuation changed and `\\q1`/`\\q2` line breaks inserted. Words that look like printer's slips or the draft's own
  u/v, i/j errors: list them in your report with the printed form; don't change the words. The nine words of the draft
  fixes §5 (6:20 *venirent*, 8:2 *vehementis*, 20:10, 21:14 *vobis*, 26:11 *labefiant*, 27:16 *tantum*, 36:12 *annis*,
  36:17 *Sed si*, 42:14 *Jemiam*) wait on Nathan: write the draft's words; Claude's merge replaces them if accepted.
- **Poetry**: wherever the BSB's layout column sets a verse as `q1`/`q2` (nearly all of 3:3–42:6), set Castellio's Latin
  as verse on the BSB's lines, `q1` for each line pair's first line and `q2` for the lines after it, as 2 Samuel 22.
  Castellio translates Job as prose sentences, so: break a line only where his own clause ends (at his comma, colon,
  semicolon or question mark, or before *et*/*sed*/*nam* opening a member), never inside a phrase; where his sentence
  has fewer members than the BSB's lines, give fewer lines; where one of his clauses runs across two BSB lines, keep it
  whole. The row's `marks` is the verse's first line (`q1`, `q2`, or `b q1` where the BSB's layout has `b`, a stanza
  break: keep the BSB's stanza breaks). Prose: 1:1–3:2, 32:1–5, 42:7–17 and the speech headings below, with the BSB's
  paragraphs and 1738's one indent (42:7); `m` for prose straight after poetry (1 Corinthians' rows).
- **Speech headings** (*Tum Eliphas Themanites respondit:* 4:1 and the like) are prose verses, unquoted, as the BSB
  (its `m`; `p` where the heading opens a chapter after `\c`). Castellio sometimes puts the speaker's name in verse 1 and
  *inquit* inside the speech in verse 2 (12:1–2, 16:1–2, 23:1–2, 26:1–2, 40:1–2, 40:3–4; 3:1–2 is one range): quote the
  speech round *inquit*: *“Vōs nīmīrum sōlī virī estis,” inquit, “et …”* (Neh 9:7's *“Tū Jōva Deus es,” inquit Esdrās,
  “quī …”*).
- **Quotation marks**: each speech is one quotation, opened at its first verse and closed at its last, as the BSB (“…”;
  ‘…’ inside for words quoted within a speech: 3:3 *‘A boy is conceived’*, God's or others' words quoted by Job; the
  BSB's nesting where the Latin allows). Where a speech runs on into the next chapter without a heading, keep it open
  across the chapter break as the BSB does (and reopen it where the BSB reopens after a heading such as 27:1, 29:1).
  God's speeches from the whirlwind (38:1–41:34, with 40:1–2 and 40:6–7) likewise. The prologue's dialogue (1–2) quoted
  where the BSB quotes, with *inquit* inside the marks as above; reported speech unmarked.
- **Capitals and punctuation**: as Nehemiah's readers (a capital after a full stop, question or exclamation; Castellio's
  stops kept unless the quotation or the verse division needs another).
- **Forms**: every flagged form in `job1-42-chNN.md` decided in context (one `forms` row per decision that differs
  from the preview, with its reason; the names are the names reader's afterwards, so skip names unless they are plain
  Latin words).

**Ranges** (KJV chapters):

| id | chapters |
|---|---|
| r1 | 1–4 |
| r2 | 5–8 |
| r3 | 9–12 |
| r4 | 13–16 |
| r5 | 17–21 |
| r6 | 22–26 |
| r7 | 27–31 |
| r8 | 32–35 |
| r9 | 36–39 |
| r10 | 40–42 |

Final message: rows written, the judgment calls you want Claude to see (in a few lines).
