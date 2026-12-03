# Psalms 1–151, phase 2: the verse readers' brief (2026-12-02)

Phase 2 of decision 85 (PLAN.md §4) for the Psalms, done as Job was. Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Model everything on Job**: read first `CLAUDE.md`,
`brief.md`, `data/review/job1-42-phase2/BRIEF.md` (its rules hold here unless this brief says otherwise), its `r1.md`
and `r7.md` (verse readers' reports), and look at `data/decisions/Job.layout.tsv` and `Job.forms.tsv` for the row
format and the kind of calls made. Other verse already settled: David's song `2Sam.22.*`, the psalm `1Chr.16.8–36`
(Psalms 105, 96 and 106 in Castellio's Chronicles wording: compare, but the Psalms' own Latin rules), Moses' songs
`Deut.32.*`, `Deut.33.*`.

Inputs:
- `text/draft/PSA.usfm` (the draft, KJV numbering, modern spelling; each psalm's title is its **verse 0**, Psalm 151
  is `\c 151`, its verse 0 Castellio's notice), `text/draft/PSA.preview.usfm` (propose's preview, macrons),
  `data/review/ps1-151-chNN.md` (`ch01`…`ch151`) (propose's flags, one item per verse);
- `text/orig/PSA.usfm` (1738's printed text, approved: never edit it; titles as `\d`) with `data/orig/Ps.pages.tsv`
  (leaf per verse) and the page images `sources/archive/crops/1738-page-0LLL.jpg` (leaves 647–717);
- `data/review/ps1-150-transcription.md` (the versification calls, footnotes, misprints, Selahs) and
  `data/review/ps1-151-draft-fixes.md` once written (1738's slips taken out of the draft);
- parallels in `sources/parallel/<key>/Ps.tsv` (kjv, bsb with its layout column, wlc, lxx, vulgate);
- `python -m pipeline latin macron WORD` for macrons (Gaffiot: use its answers, never copy its text).

**Rules**: cite only evidence you actually saw; never edit `text/`, `text/orig/`, `text/draft/`, the shared
`data/decisions/*.tsv` or any other reader's file. Readers work one after another: write ONLY your own files in
`data/review/ps1-151-phase2/` named with your id (`rN-layout.tsv`, `rN-forms.tsv`, `rN.md`), in exactly the columns
of `Job.layout.tsv` (`id marks text note`) and `Job.forms.tsv` (`id form note`), notes ending `(reader rN,
2026-12-DD)`. Claude merges them. **Write your rows as you go, a psalm at a time**, so nothing is lost if you are
stopped; if you are stopped, the next session resumes from your last psalm. Finish with `rN.md`: a short report in
Job's readers' style and the count of rows. Read your psalms with a script that prints each verse beside the KJV, the
BSB (with its layout), the Hebrew and the preview, a psalm at a time. Do not run `propose` (it overwrites shared
files).

**Every verse of your psalms** (Job's brief, *Layout row text*, *Capitals and punctuation*, *Forms*, holds), and:

- **Titles (verse 0)**: prose, one line, no `\q`; a layout row only where its capitals or stops change (`marks` `-`).
  Castellio's *G. … H.* marks (a reading from the Greek: 1:0 *G. Davidis vatis et regis carmen.H.*) stay as the draft
  has them, with a space before *H.* if the draft lacks it; list each one in your report. *Halleluja* as a title
  stays the title. The titles become `\d` when the book is settled (Claude).
- **Poetry**: every psalm is verse. Set Castellio's Latin on the BSB's lines (`q1` for each line pair's first line,
  `q2` after it), breaking only where his own clause ends (comma, colon, semicolon, question mark, or before
  *et*/*sed*/*nam* opening a member), never inside a phrase; fewer lines where he has fewer members; keep the BSB's
  stanza breaks (`b q1`). The first verse after the title opens the psalm: `marks` `q1` (Claude adds the `\p`/`\q`
  at the chapter start).
- **Sela** ends the line it follows, as 1738 prints it, after Castellio's stop (*… cogitantes, in vestris cubilibus,
  et silete. Sela.*). Where the KJV has Selah and 1738 none (3:4, 60:4, 61:4, 66:4, 83:8, 88:10, 89:48), add
  nothing.
- **Quotation marks**: where the BSB quotes (the nations' or the wicked's words, God's oracle, the psalmist's own
  words quoted), quote Castellio's Latin the same way (“…”, ‘…’ inside), opening and closing where his words for
  them begin and end; *inquit* inside the marks as Job's brief shows. Never across psalms.
- **Psalm 119**: 1738 prints the stanza headings (*Aleph.* … *Thau.*) as small headings; they are not in the draft.
  Don't add them; say in your report whether the BSB's stanza breaks fall where they did.
- **Psalm 151** (reader r22): the Septuagint's psalm in Castellio's prose, seven verses; set it as verse on its
  clauses (no BSB layout: use Brenton's Greek, `sources/parallel/lxx/Ps.tsv`, for the members).

**Ranges** (KJV psalms; about 110 verses each, titles counted):

| id | psalms | verses |
|---|---|---|
| r1 | 1–9 | 110 |
| r2 | 10–18 | 135 |
| r3 | 19–25 | 112 |
| r4 | 26–33 | 123 |
| r5 | 34–37 | 106 |
| r6 | 38–44 | 113 |
| r7 | 45–51 | 120 |
| r8 | 52–59 | 105 |
| r9 | 60–68 | 137 |
| r10 | 69–73 | 118 |
| r11 | 74–78 | 142 |
| r12 | 79–85 | 106 |
| r13 | 86–90 | 116 |
| r14 | 91–98 | 112 |
| r15 | 99–104 | 111 |
| r16 | 105–107 | 138 |
| r17 | 108–115 | 113 |
| r18 | 116–118, 119:1–56 | 106 |
| r19 | 119:57–176 | 120 |
| r20 | 120–132 | 108 |
| r21 | 133–140 | 115 |
| r22 | 141–151 | 142 |

Final message: rows written, the judgment calls you want Claude to see (in a few lines).
