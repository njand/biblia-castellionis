# Jeremiah 1–52, phase 2: the verse readers' brief (2026-12-05)

Phase 2 of decision 85 (PLAN.md §4) for Jeremiah, done as Isaiah's was (settled 2026-12-04). Repo (Linux):
`/home/njanders/Documents/code/biblia-castellionis`. **Model everything on the settled books**: read first `CLAUDE.md`,
`brief.md`, **`data/review/isa1-66-phase2/BRIEF.md` (its "Conventions after r1" above all) with its readers' reports
`r1.md`, `r2.md`, `r7.md`** and `data/review/isa1-66-edition.md` (how Isaiah was settled). Look at
`data/decisions/Isa.layout.tsv` and `Isa.forms.tsv` for the row format and the kind of calls made, and at
`text/ISA.usfm` and `text/2KI.usfm` / `text/2CH.usfm` for the result (2 Kings 24–25 is Jeremiah 52; 2 Chronicles 36
tells the same reigns).

Inputs:
- `text/draft/JER.usfm`: the draft (KJV numbering, modern spelling). `text/draft/JER.preview.usfm`: propose's preview,
  with macrons. `data/review/jer1-52-chNN.md`: propose's flags, one item per verse.
- `text/orig/JER.usfm`: 1738's printed text, approved (never edit it), with `data/orig/Jer.pages.tsv` (the leaf for
  each verse). The read lines are `data/witnesses/read-1738/Jer1-52.tsv`; 1738's footnotes are its `%` rows.
- `data/review/jer1-52-transcription.md`: the versification calls (39:1-2 and 41:13-14 are ranges), the footnotes, the
  headings, the misprints and the wording against 1750.
- `data/review/jer1-52-draft-fixes.md`: 1738's slips taken out of the draft, when it exists. Write the draft's words as
  they stand; Claude's merge carries any later fix into your rows.
- Parallels in `sources/parallel/<key>/Jer.tsv`: kjv; bsb with its layout column; wlc; lxx (Brenton, in the
  Septuagint's own order: use `python -c "from pipeline import parallel; m,_=parallel.aligned('lxx','Jer'); print(m['Jer.46.2'])"`
  for the Greek at a KJV id); vulgate.
- 1573's text (MDZ bsb10141277; **Jeremiah is on canvases 519–553**, hOCR cached in `sources/mdz-1573/`): run
  `python -c "from pipeline import mdz; print(mdz.page_text(mdz.page_words(N)))"`. It is noisy, but useful for
  Castellio's stops, capitals and words (it prints verse numbers in the text).
- `python -m pipeline latin macron WORD` for macrons. Use Gaffiot's answers; never copy its text.

**Rules**: cite only evidence you actually saw. Never edit `text/`, `text/orig/`, `text/draft/`, the shared
`data/decisions/*.tsv` or any other reader's file. Write ONLY your own files in `data/review/jer1-52-phase2/`, named
with your id: `rN-layout.tsv`, `rN-forms.tsv` and `rN.md`.
- The TSVs use exactly the columns of `Isa.layout.tsv` (`id marks text note`) and `Isa.forms.tsv` (`id form note`),
  with a header row as theirs. Each note ends `(reader rN, 2026-12-05)`.
- Claude merges them.
- **Write your rows as you go, a chapter at a time**, so nothing is lost if you are stopped.
- Finish with `rN.md`: a short report in Isaiah's readers' style (quoted speech, paragraphs, poetry, headings,
  capitals, forms, doubts, things for the notes reader), with the count of rows.
- Be economical: read your chapters with a script that prints each verse beside the KJV, the BSB (with its layout) and
  the preview, a chapter at a time.
- Do not run `propose`: it overwrites shared files.
- Use the scratchpad `/tmp/claude-1000/-home-njanders-Documents-code-biblia-castellionis/c087a7e3-8fba-42ea-91cb-9335ed08a69b/scratchpad/rN/`.

**Every verse of your chapters**, beside the KJV, the BSB (layout), the Hebrew and the printed text:

- **Layout row text** must be the draft's words exactly (no macrons; the draft's spelling). Change only marks, capitals
  and punctuation, and insert `\\q1`/`\\q2` line breaks.
  - Write one row for every verse, even when nothing changes from the draft (`marks` `=` keeps the draft's own).
  - Words that look like printer's slips or the draft's own u/v, i/j errors: list them in your report with the
    printed form, and don't change the words.
- **Prose and verse**: follow the BSB's layout, as Isaiah's readers did.
  - The BSB sets Jeremiah's oracles as verse (`q1`/`q2`, `b` at its stanza breaks) and its narrative as prose (most of
    7, 11, 13, 16, 18–19, 21, 24–29, 32–45, 52, and the frames elsewhere). Its section headings (`s1`) are the BSB's,
    not Castellio's: leave them out.
  - Where the BSB sets prose, the row is prose: `marks` `p` where a paragraph begins (the BSB's paragraphs, adjusted to
    the Latin's sentences), else empty.
  - Where the BSB sets verse, set Castellio's Latin as verse on the BSB's lines. Break a line only where his own clause
    ends (at his comma, colon, semicolon or question mark, or before *et*/*sed*/*at*/*nam* opening a member). Never
    break inside a phrase. Where his sentence has fewer members than the BSB's lines, give fewer lines.
  - `b` where the BSB has a stanza break. `m` for prose that resumes after verse without a new paragraph.
- **Headings**: the headings Castellio sets apart (`jer1-52-transcription.md`, § For phase 2: 1:1, 7:1, 11:1, 14:1,
  18:1, 30:1, 46:1, 46:13, 47:1, 48:1 *De Moabitis.*, 49:1 *De Ammonitis.*, 49:7 *De Idumaeis.*, 49:23 *De Damasco.*,
  49:28, 49:34, 50:1; and the like formulas *Sermo ad Jeremiam habitus a Jova …* opening a chapter) are prose (`m`),
  unquoted, as Isaiah's oracle headings. Where the verse goes on after the heading in the same row (48:1, 49:1), set
  the heading as prose and the rest as verse inside the row, with no `\\b` (Isaiah's convention, as Prov 30:1).
- **Quotation marks** (decisions 4, 25, 65): “…” for direct speech, ‘…’ inside it; reported speech is unmarked.
  Follow Isaiah's conventions exactly (its BRIEF's "Conventions after r1"): the prophet's oracles are the book's own
  voice and are not quoted for being God's words (*sic dicit Jova* frames them unquoted); in a **narrative scene**
  quote what is said as the settled narrative books do (Jeremiah's dialogues with the kings, the priests and
  prophets, Hananiah in 28, Baruch in 36, the princes in 37–38, Johanan in 40–43, the women in 44); words spoken to the
  prophet (*Jova mihi dixit …*) and God's words after a verb of saying (*his verbis:*) are quoted; the people's words
  inside an oracle (*dicitis*, *dicent*) are quoted where the BSB or the Latin plainly does. *inquit* stays outside
  the marks. Chapter 52 must match 2 Kings 24:18–25:30 in `text/2KI.usfm` (paragraphs, quotation, layout) where the
  Latin is the same.
- **Capitals and punctuation**: as Isaiah's readers. A capital follows a full stop, question or exclamation. Keep
  Castellio's stops unless the quotation or the verse division needs another; use 1573's stops as evidence where
  1738's look wrong. Where the versification split one of his sentences across two KJV verses, keep his punctuation:
  a verse may begin in lower case.
- **Forms**: decide every flagged form in `jer1-52-chNN.md` in context. Write one `forms` row for each decision that
  differs from the preview, with its reason: ablatives in *-ā*, *venit*/*vēnit*, *populus*/*pōpulus*, *occīdo*/
  *occĭdo*, *lēvis*/*levis*, *mālum*, and so on.
  - Names and places (*Jeremias*, *Baruchus*, *Sedecias*, *Joacimus*, *Jechonias*, *Josias*, *Nabuchodonosor*,
    *Godolias*, *Ismael*, *Johannes*, *Hananias*, *Pashur*, *Anathoth*, *Babylon*, *Aegyptus*, *Moab*, *Ammonitae*,
    *Edom*, *Damascus*, *Sion*, *Hierosolyma* …) and the adjectives made from them (*anathotensis*, *babylonius* …):
    mark them as the settled books do (search `text/*.usfm`, above all 2 Kings, 2 Chronicles and Isaiah). List any the
    lexicon has no answer for.
  - Spelling gaps (a word the approved rules would respell elsewhere): list them for Claude, and don't change the
    words.

**Ranges** (KJV chapters; readers run one or two at a time):

| id | chapters | verses |
|---|---|---|
| r1 | 1–4 | 112 |
| r2 | 5–9 | 143 |
| r3 | 10–16 | 156 |
| r4 | 17–23 | 167 |
| r5 | 24–29 | 143 |
| r6 | 30–35 | 175 |
| r7 | 36–44 | 199 (narrative, mostly prose) |
| r8 | 45–50 | 172 |
| r9 | 51–52 | 98 |

(Ranges widened after r1 to save each reader's start-up reading: the weekly quota is shared with another
workstation.)

The first reader (r1) settles how Jeremiah's own frames (*Jova mecum verba fecit in hunc modum:* and the like) are
set and quoted, following Isaiah's conventions; report it clearly in `r1.md`. Later readers read `r1.md` (and the
reports before theirs) first and follow them.

Final message: rows written, and the judgment calls you want Claude to see (in a few lines).

## Conventions after r1 (Claude, 2026-12-05)

Follow `r1.md`'s conventions, accepted as they stand:
- The frames (*Jova mecum verba fecit in hunc modum:* and the like) are prose and unquoted: `p` at a section's start,
  `m` for the headings 1738 sets apart.
- Words said to the prophet are quoted (the call, the visions, the charges), and his replies; plain *inquit* closes and
  reopens the quotation, a bracketed *(inquit,)* stays inside the marks (Job 1:8).
- A charge (*Ī … in haec verba.*) is quoted and closed at its end, and the oracle it introduces (*Sīc dīcit Jōva: …*)
  stands unquoted (2:2, 3:12). In the narrative scenes (chapters 19–21, 26–29, 32–45 and the like) speech is nested
  as Isaiah 7:3–9 and 36–39 do it.
- God's words inside the oracles are unquoted; other people's direct speech inside them is quoted (2:25 *inquis*,
  3:22–25, 4:5, 4:11–12, 4:31). Reported speech is not.
- The preview may lag the draft (it is rebuilt at the merge): write the draft's words; where the preview still has a
  word the draft fixes changed, no forms row is needed for it.
