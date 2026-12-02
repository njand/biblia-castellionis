# Proverbs 1–31, phase 2: the verse readers' brief (2026-12-02)

Phase 2 of decision 85 (PLAN.md §4) for Proverbs, done as Job's was. Repo (Linux):
`/home/njanders/Documents/code/biblia-castellionis`. **Model everything on Job**: read first `CLAUDE.md`, `brief.md`,
`data/review/job1-42-phase2/BRIEF.md`, its `r1.md` and `r3.md` (verse readers' reports: the conventions for poetry,
stanzas and speeches), and look at `data/decisions/Job.layout.tsv` and `Job.forms.tsv` for the row format and the kind
of calls made (Job 3:3–42:6 is Castellio's prose set as verse on the BSB's lines, as Proverbs will be). Other verse
models: David's song `2Sam.22.*`, Moses' songs `Deut.32.*`.

Inputs:
- `text/draft/PRO.usfm` (the draft, KJV numbering, modern spelling, 1738's slips and Castellio's *G.*/*L.*/*H.* marks
  taken out: `data/review/prov1-31-draft-fixes.md`), `text/draft/PRO.preview.usfm` (propose's preview, macrons),
  `data/review/prov1-31-chNN.md` (propose's flags, one item per verse);
- `text/orig/PRO.usfm` (1738's printed text, approved: never edit it; `data/review/prov-orig-fixes.md` lists two
  readings to be corrected in it) with `data/orig/Prov.pages.tsv` (leaf per verse);
- `data/review/prov1-31-transcription.md` (the versification calls, the table of Castellio's sixteen Greek additions,
  footnotes, misprints);
- parallels in `sources/parallel/<key>/Prov.tsv` (kjv, bsb with its layout column, wlc, lxx, vulgate);
- `python -m pipeline latin macron WORD` for macrons (Gaffiot: use its answers, never copy its text).

**Rules**: cite only evidence you actually saw; never edit `text/`, `text/orig/`, `text/draft/`, the shared
`data/decisions/*.tsv` or any other reader's file. Readers work on other chapters, some at the same time: write ONLY
your own files in `data/review/prov1-31-phase2/` named with your id (`rN-layout.tsv`, `rN-forms.tsv`, `rN.md`), in
exactly the columns of `Job.layout.tsv` (`id marks text note`) and `Job.forms.tsv` (`id form note`), notes ending
`(reader rN, 2026-12-02)`, with a header row as theirs. Claude merges them. **Write your rows as you go, a chapter at a
time**, so nothing is lost if you are stopped; if you are stopped, the next session resumes from your last chapter.
Finish with `rN.md`: a short report in Job's readers' style (quoted speech, paragraphs, poetry, capitals, forms, doubts)
and the count of rows. Be economical: read your chapters with a script that prints each verse beside the KJV, the BSB
(with its layout) and the preview, a chapter at a time, rather than one tool call per verse. Do not run `propose` (it
overwrites shared files). Use your own scratch folder under `/tmp/claude-1000/` for scripts and crops.

**Every verse of your chapters**, beside the KJV, the BSB (layout), the Hebrew and the printed text:

- **Layout row text** must be the draft's words exactly (no macrons; the draft's spelling), with only marks, capitals
  and punctuation changed and `\\q1`/`\\q2` line breaks inserted. Words that look like printer's slips or the draft's own
  u/v, i/j errors: list them in your report with the printed form; don't change the words. 9:18's *ut alienam aquam*
  (draft fixes §5, 1573 *in*) waits on Nathan: write the draft's words; Claude's merge replaces them if accepted.
- **Poetry**: the BSB sets nearly all of Proverbs as `q1`/`q2`. Set Castellio's Latin as verse on the BSB's lines,
  `q1` for each line pair's first line and `q2` for the lines after it, as Job. Castellio translates the proverbs as
  prose sentences, so: break a line only where his own clause ends (at his comma, colon, semicolon or question mark, or
  before *et*/*sed*/*at*/*nam* opening a member), never inside a phrase; where his sentence has fewer members than the
  BSB's lines, give fewer lines; where one of his clauses runs across two BSB lines, keep it whole. Most proverbs of
  10–29 are two members joined by *:* or *at*/*sed*: two lines. The row's `marks` is the verse's first line (`q1`,
  `q2`, or `b q1` where the BSB's layout has `b`, a stanza break: keep the BSB's stanza breaks, which in 10–29 set
  each proverb apart). **Castellio's Greek additions** (the table in `prov1-31-transcription.md`; his marks are gone from
  the draft, his words stay) are part of the verse they sit in: set them as verse too, on his own clauses, after the
  KJV verse's lines (the BSB has no lines for them).
- **Headings and prose**: 1:1 (*Solomōnis … sententiæ*), 10:1's title if the Latin has one, 24:23a *Hæc quoque sunt
  sapientum.*, 25:1, 30:1 (*Dicta Aguris …*), 31:1 (*Dicta Lamuelis …*) are headings: set them as the BSB does (its `m`
  or prose), unquoted. 1738's paragraphs (`text/orig/PRO.usfm`: each chapter's start and the four headings 24:23, 25:2,
  30:1, 31:2) and the BSB's section breaks (`s1`, with `b`) guide the stanza and paragraph breaks.
- **Quotation marks**: Proverbs is mostly unquoted. Quote, as the BSB does and where the Latin allows: the sinners'
  enticement 1:11–14, Wisdom's speeches 1:22–33, 8:4–36, 9:4–6, Folly's 9:16–17, the adulteress 7:14–20, the father's
  quoted words 4:4–9 and the like, the sluggard's 6:10, 24:33, the speaker's own words in 23:35, 30:2–33 if the BSB
  quotes them; each speech one quotation, “…”, ‘…’ inside for words quoted within it; across a chapter break as the BSB
  does. *inquit* outside the marks (Job 1:7 *“Unde venis?” inquit*). The father's discourse in 1–9 is the book's own
  voice: unquoted, as the BSB.
- **Capitals and punctuation**: as Job's readers (a capital after a full stop, question or exclamation; Castellio's
  stops kept unless the quotation or the verse division needs another). Each proverb of 10–29 ends with a full stop
  (or ? !) where 1738 has a comma or colon at a verse's end only because the KJV verse ends inside his sentence, keep
  his stop.
- **Forms**: every flagged form in `prov1-31-chNN.md` decided in context (one `forms` row per decision that differs
  from the preview, with its reason). Names (*Solomōn*, *Dāvīd*, *Hezechiās*, *Agūr*, *Jacæ*, *Ithiēl*, *Uchāl*,
  *Lamuēl*) only where your chapters have them: mark them as the settled books do (search `text/*.usfm`), on the Hebrew
  for the rest, and say so in your report. Spelling gaps (a word the approved rules would respell elsewhere, e.g.
  *intelligere* beside the rules' *intelleg-*, *ad-* prefixes): list them for Claude, don't change the words.

**Ranges** (KJV chapters; two readers may run at once):

| id | chapters |
|---|---|
| r1 | 1–4 |
| r2 | 5–8 |
| r3 | 9–12 |
| r4 | 13–16 |
| r5 | 17–20 |
| r6 | 21–24 |
| r7 | 25–28 |
| r8 | 29–31 |

Final message: rows written, the judgment calls you want Claude to see (in a few lines).
