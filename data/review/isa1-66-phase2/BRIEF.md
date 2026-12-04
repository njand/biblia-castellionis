# Isaiah 1–66, phase 2: the verse readers' brief (2026-12-04)

Phase 2 of decision 85 (PLAN.md §4) for Isaiah, done as the Song's, Ecclesiastes', Proverbs' and Job's were. Repo
(Windows; Git Bash or PowerShell): `C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Model everything on
the settled books**: read first `CLAUDE.md`, `brief.md`, `data/review/eccl1-12-phase2/BRIEF.md` with its readers'
reports `r1.md`, `r2.md` and the proofreader's `p1.md`, `data/review/song1-8-phase2/r1.md`, and
`data/review/prov1-31-phase2/r1.md` (the conventions for verse, stanzas, quotation, capitals, forms). Look at
`data/decisions/Prov.layout.tsv`, `Eccl.layout.tsv` and `Eccl.forms.tsv` for the row format and the kind of calls made.

Inputs:
- `text/draft/ISA.usfm`: the draft (KJV numbering, modern spelling). `text/draft/ISA.preview.usfm`: propose's preview,
  with macrons. `data/review/isa1-66-chNN.md`: propose's flags, one item per verse.
- `text/orig/ISA.usfm`: 1738's printed text, approved (never edit it), with `data/orig/Isa.pages.tsv` (the leaf for
  each verse). The read lines are `data/witnesses/read-1738/Isa1-66.tsv`; 1738's footnotes are its `%` rows.
- `data/review/isa1-66-transcription.md`: the versification calls, the footnotes, the headings, the misprints and the
  wording against 1750.
- `data/review/isa1-66-draft-fixes.md`: 1738's slips taken out of the draft, if it exists yet. Write the draft's words
  as they stand; Claude's merge carries any later fix into your rows.
- Parallels in `sources/parallel/<key>/Isa.tsv`: kjv; bsb with its layout column; wlc; lxx; vulgate.
- 1573's text (MDZ bsb10141277; Isaiah follows the Song, from about canvas 446; hOCR is cached in `sources/mdz-1573/`):
  run `python -c "from pipeline import mdz; print(mdz.page_text(mdz.page_words(N)))"`. It is noisy, but useful for
  Castellio's stops and capitals.
- `python -m pipeline latin macron WORD` for macrons. Use Gaffiot's answers; never copy its text.

**Rules**: cite only evidence you actually saw. Never edit `text/`, `text/orig/`, `text/draft/`, the shared
`data/decisions/*.tsv` or any other reader's file. Write ONLY your own files in `data/review/isa1-66-phase2/`, named
with your id: `rN-layout.tsv`, `rN-forms.tsv` and `rN.md`.
- The TSVs use exactly the columns of `Eccl.layout.tsv` (`id marks text note`) and `Eccl.forms.tsv`
  (`id form note`), with a header row as theirs. Each note ends `(reader rN, 2026-12-04)`.
- Claude merges them.
- **Write your rows as you go, a chapter at a time**, so nothing is lost if you are stopped. If you are stopped, the
  next session resumes from your last chapter.
- Finish with `rN.md`: a short report in the Ecclesiastes readers' style (quoted speech, paragraphs, poetry,
  headings, capitals, forms, doubts, things for the notes reader), with the count of rows.
- Be economical: read your chapters with a script that prints each verse beside the KJV, the BSB (with its layout) and
  the preview, a chapter at a time.
- Do not run `propose`: it overwrites shared files.
- Use the scratchpad `C:/Users/NATHAN~1/AppData/Local/Temp/claude/c92004cc0b41e5d1/24ad82fc-d619-453c-ad84-f7e00210f2bd/scratchpad/rN/`.

**Every verse of your chapters**, beside the KJV, the BSB (layout), the Hebrew and the printed text:

- **Layout row text** must be the draft's words exactly (no macrons; the draft's spelling). Change only marks, capitals
  and punctuation, and insert `\\q1`/`\\q2` line breaks.
  - Write one row for every verse, even when nothing changes from the draft (`marks` `=` keeps the draft's own; see
    Eccl).
  - Words that look like printer's slips or the draft's own u/v, i/j errors: list them in your report with the
    printed form, and don't change the words.
- **Prose and verse**: follow the BSB's layout.
  - The BSB sets most of Isaiah as verse (`q1`/`q2`, `b` at its stanza breaks). It sets prose (`m`, `p`) in the
    narrative chapters (6–8 in part, 20, 36–39) and the headings. Its section headings (`s1`) are the BSB's, not
    Castellio's: leave them out.
  - Where the BSB sets prose, the row is prose: `marks` `p` where a paragraph begins (the BSB's paragraphs, adjusted to
    the Latin's sentences), else empty.
  - Where the BSB sets verse, set Castellio's Latin as verse on the BSB's lines, as Proverbs and Ecclesiastes did.
    `q1` marks each line pair's first line and `q2` the lines after it.
  - Break a line only where his own clause ends (at his comma, colon, semicolon or question mark, or before
    *et*/*sed*/*at*/*nam* opening a member). Never break inside a phrase. Where his sentence has fewer members than the
    BSB's lines, give fewer lines.
  - `b` where the BSB has a stanza break. `m` for prose that resumes after verse without a new paragraph.
- **Headings**: Castellio's oracle headings set as their own lines are prose (`m`), unquoted, as Proverbs 25:1 and
  30:1 and the BSB's `m` (e.g. "This is the burden against Babylon…").
  - The headings: 1:1 *Oraculum Esaiae …*; 2:1; 13:1; 15:1, 17:1, 19:1, 21:1, 21:11, 21:13, 22:1, 23:1 (*In …
    oraculum.*); 14:28 *Quo anno mortuus est rex Achazus*; 26:1 *Eo tempore canetur carmen hoc in Judaea.*; 30:6;
    38:9 *Scriptum Ezechiae …*.
  - Where the verse goes on after the heading (15:1, 17:1 …, where 1738 puts a drop capital after the heading line),
    set the heading as prose and the rest as verse inside the row, as Proverbs 30:1
    (`Dicta Aguris … oraculum. \\q1 Ait vir …`).
- **Quotation marks** (decisions 4, 25, 65): “…” for direct speech, ‘…’ inside it; reported speech is unmarked.
  - The prophet's oracles are the book's own voice: **do not quote whole oracles** for being God's words (*sic ait
    Jova* frames them, unquoted, as the settled prophetic passages and the BSB do).
  - Quote speech framed inside the oracle where the BSB does or the Latin plainly does: the people's words (*dicitis*,
    *dicent*, *dicens*), 6:3 the seraphim's cry, 6:8–10, 7:3–16's dialogue, the narrative chapters 36–39 (Rabsaces'
    speeches with the speech inside them, Hezekiah's prayer, Isaiah's answers), 14:13–14's *dixisti*, and so on.
  - Weigh each case by the Latin, the BSB and the settled books (Jeremiah is not done yet: see 2 Kings 18–20 in
    `text/2KI.usfm`, which repeats 36–39, and match it). *inquit* stays outside the marks (Job 1:7).
- **Capitals and punctuation**: as Ecclesiastes' readers. A capital follows a full stop, question or exclamation.
  Keep Castellio's stops unless the quotation or the verse division needs another; use 1573's stops as evidence where
  1738's look wrong.
  - Where the versification split one of his sentences across two KJV verses (`isa1-66-transcription.md`,
    § The versification), keep his punctuation: a verse may begin in lower case.
  - 6:3's *CUJUS GLORIA PLENUS EST* (capitals in 1738): give your call.
- **Forms**: decide every flagged form in `isa1-66-chNN.md` in context. Write one `forms` row for each decision that
  differs from the preview, with its reason: ablatives in *-ā*, *venit*/*vēnit*, *populus*/*pōpulus*, *occīdo*/
  *occĭdo*, *lēvis*/*levis*, *mālum*, and so on.
  - Names and places (*Ēsajas*, *Ezechias*, *Achazus*, *Rabsaces*, *Sennacheribus*, *Cyrus*, *Babylon*, *Moab*,
    *Damascus*, *Tyrus*, *Sidon*, *Aegyptus*, *Assyrii*, *Edom*, *Sīon*, *Hierosolyma* …) and the adjectives made from
    them (*israelitica*, *jacobea*, *babylonii* …): mark them as the settled books do (search `text/*.usfm`). List any
    the lexicon has no answer for.
  - Spelling gaps (a word the approved rules would respell elsewhere, e.g. *ad-*/*in-* prefixes under decision 89):
    list them for Claude, and don't change the words.

**Ranges** (KJV chapters; readers run one at a time):

| id | chapters | verses |
|---|---|---|
| r1 | 1–5 | 115 |
| r2 | 6–10 | 115 |
| r3 | 11–17 | 113 |
| r4 | 18–24 | 121 |
| r5 | 25–30 | 132 |
| r6 | 31–36 | 102 |
| r7 | 37–41 | 128 |
| r8 | 42–45 | 106 |
| r9 | 46–51 | 110 |
| r10 | 52–58 | 104 |
| r11 | 59–66 | 146 |

The first reader (r1) also settles the conventions for the later ones. Report them clearly in `r1.md`: how headings,
oracles and speech are set, and how verse lines are chosen. Later readers read `r1.md` (and the reports before
theirs) first and follow them.

Final message: rows written, and the judgment calls you want Claude to see (in a few lines).

## Conventions after r1 (Claude, 2026-12-04)

Follow `r1.md`'s conventions, with one narrowing. r1 leaves every word of God unquoted. That holds for the oracles:
God's first person inside the prophet's message, and *sic inquit Jova*, *inquit Jova* and the like. In a **narrative
scene**, where the book tells what was said to someone, quote the words as the settled narrative books quote God's
speech, the same as any speaker's: 6:8 (*Quem mittam …*), 6:9–13, 7:3–9 and 7:10–16 (Ahaz's dialogue), 8:1–4, 20:2–4,
and the narrative of 36–39 (also 38:1, 38:5–8, matching 2 Kings 20 in `text/2KI.usfm`). Inside such a speech, an
oracle the prophet relays is quoted with it, with ‘…’ for speech inside it.

r1's 1:4 *deserverunt* is not a slip: the draft's spelling is right (*dēservērunt*).

Later points (Claude, 2026-12-04, from r2–r4):
- A heading followed by verse in the same row is `m` and then `\q1`, with **no** `\b`, as Prov 30:1.
- Words spoken to the prophet (*dīcit mihi*), and God's words after a verb of saying (*hīs verbīs:*), are quoted.
  Oracles opening with a formula (*Sīc dīcit Dominus*) are not.
- The preview's *cœ-* in *co-e-* compounds (*cœuntibus*) is fixed in the code: no forms row is needed for it.
