# Ezekiel 1–48, phase 2: the verse readers' brief (2026-12-08)

Phase 2 of decision 85 (PLAN.md §4) for Ezekiel, done as Jeremiah's was (settled 2026-12-07). Repo (Windows): `C:\Users\nathanjamesanderson\Documents\biblia-castellionis`.
**Model everything on the settled books**: read first `CLAUDE.md`, `brief.md`, **`data/review/jer1-52-phase2/BRIEF.md` (this brief is
adapted from it; read its "Conventions after r1" above all) with its readers' reports `r1.md`, `r2.md`, `r7.md`**,
`data/review/isa1-66-phase2/BRIEF.md` and `data/review/jer1-52-edition.md`. Look at `data/decisions/Jer.layout.tsv` and
`Jer.forms.tsv` (and Isa's) for the row format and the kind of calls made, and at `text/JER.usfm`, `text/ISA.usfm`, `text/2KI.usfm`.

Inputs (as Jeremiah's, with Ezek for Jer):
- `data/review/ezek1-48-phase2/EZK.versified.usfm`: the draft **in the KJV's numbering** (the 203 approved rows of
  `data/versification/Ezek.draft.edits.tsv` applied; spelling as printed, no macrons). **Layout rows are ids `Ezek.C.V` in this numbering,
  their text its words exactly.** `text/draft/EZK.preview.usfm` (macrons) and `ezek1-48-chNN.md` are still in 1738's numbering until the merge:
  match a verse's words, not its number, when reading them for macrons and flags.
- `data/review/ezek1-48-chNN.md`: propose's flags, one item per verse (1738's numbering; no quotation marks yet).
- `text/orig/EZK.usfm`: 1738's printed text, approved (never edit), with `data/orig/Ezek.pages.tsv`; the read lines
  `data/witnesses/read-1738/Ezek1-48.tsv`; `data/review/ezek1-48-transcription.md`: footnotes, asterisks, doubts.
- Parallels in `sources/parallel/<key>/Ezek.tsv`: kjv; bsb with its layout column; wlc; lxx (`parallel.aligned('lxx','Ezek')`); vulgate.
  1573's Ezekiel: use `pipeline/mdz.py` only if you need Castellio's stops.
- `python -m pipeline latin macron WORD` for macrons. Use Gaffiot's answers; never copy its text.

**Rules**: cite only evidence you actually saw. Never edit `text/`, `text/orig/`, `text/draft/`, the shared
`data/decisions/*.tsv` or any other reader's file. Write ONLY your own files in `data/review/ezek1-48-phase2/`, named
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
- Use the scratchpad `C:\Users\NATHAN~1\AppData\Local\Temp\claude\s\056318836741\scratchpad\rN\`.

**Every verse of your chapters**, beside the KJV, the BSB (layout), the Hebrew and the printed text:

- **Layout row text** must be the draft's words exactly (no macrons; the draft's spelling). Change only marks, capitals
  and punctuation, and insert `\\q1`/`\\q2` line breaks.
  - Write one row for every verse, even when nothing changes from the draft (`marks` `=` keeps the draft's own).
  - Words that look like printer's slips or the draft's own u/v, i/j errors: list them in your report with the
    printed form, and don't change the words.
- **Prose and verse**: follow the BSB's layout, as Isaiah's readers did.
  - The BSB sets Ezekiel's oracles as verse (`q1`/`q2`, `b` at its stanza breaks) and its narrative as prose (most of
    7, 11, 13, 16, 18–19, 21, 24–29, 32–45, 52, and the frames elsewhere). Its section headings (`s1`) are the BSB's,
    not Castellio's: leave them out.
  - Where the BSB sets prose, the row is prose: `marks` `p` where a paragraph begins (the BSB's paragraphs, adjusted to
    the Latin's sentences), else empty.
  - Where the BSB sets verse, set Castellio's Latin as verse on the BSB's lines. Break a line only where his own clause
    ends (at his comma, colon, semicolon or question mark, or before *et*/*sed*/*at*/*nam* opening a member). Never
    break inside a phrase. Where his sentence has fewer members than the BSB's lines, give fewer lines.
  - `b` where the BSB has a stanza break. `m` for prose that resumes after verse without a new paragraph.
- **Headings**: the headings Castellio sets apart (`ezek1-48-transcription.md`; read the printed text for each chapter's opening: the
  chapters' dating formulas and *Fuit verbum Iovae ad me* openings, and any title line inside a chapter) are prose (`m`),
  unquoted, as Isaiah's oracle headings. Where the verse goes on after a heading in the same row, set
  the heading as prose and the rest as verse inside the row, with no `\\b` (Isaiah's convention, as Prov 30:1).
- **Quotation marks** (decisions 4, 25, 65): “…” for direct speech, ‘…’ inside it; reported speech is unmarked.
  Follow Isaiah's conventions exactly (its BRIEF's "Conventions after r1"): the prophet's oracles are the book's own
  voice and are not quoted for being God's words (*sic dicit Jova* frames them unquoted); in a **narrative scene**
  quote what is said as the settled narrative books do (the elders' questions to the prophet, the vision dialogues in 8–11 and 40–48, the people's sayings); words spoken to the
  prophet (*Jova mihi dixit …*) and God's words after a verb of saying (*his verbis:*) are quoted; the people's words
  inside an oracle (*dicitis*, *dicent*) are quoted where the BSB or the Latin plainly does. *inquit* stays outside
  the marks. Chapters 19, 26–28 and 32 laments: set as verse where the BSB does. Chapter 40–48's measurements: prose.
- **Capitals and punctuation**: as Isaiah's readers. A capital follows a full stop, question or exclamation. Keep
  Castellio's stops unless the quotation or the verse division needs another; use 1573's stops as evidence where
  1738's look wrong. Where the versification split one of his sentences across two KJV verses, keep his punctuation:
  a verse may begin in lower case.
- **Forms**: decide every flagged form in `ezek1-48-chNN.md` in context. Write one `forms` row for each decision that
  differs from the preview, with its reason: ablatives in *-ā*, *venit*/*vēnit*, *populus*/*pōpulus*, *occīdo*/
  *occĭdo*, *lēvis*/*levis*, *mālum*, and so on.
  - Names and places (*Ezechiel*, *Jechonias*, *Nabuchodonosor*, *Chobar*, *Tyrus*, *Sidon*, *Aegyptus*, *Pharao*, *Gog*, *Magog*, *Meschech*,
    *Thubal*, *Edom*, *Ammonitae*, *Moab*, *Sion*, *Hierosolyma*, *Aholah*, *Aholibah*, *Sadoc* …) and the adjectives made from them (*anathotensis*, *babylonius* …):
    mark them as the settled books do (search `text/*.usfm`, above all 2 Kings, 2 Chronicles and Isaiah). List any the
    lexicon has no answer for.
  - Spelling gaps (a word the approved rules would respell elsewhere): list them for Claude, and don't change the
    words.

**Ranges** (KJV chapters; **one reader at a time**, each reads the earlier reports first):

| id | chapters | verses |
|---|---|---|
| r1 | 1–7 | 140 |
| r2 | 8–14 | 150 |
| r3 | 15–19 | 141 |
| r4 | 20–23 | 161 |
| r5 | 24–29 | 148 |
| r6 | 30–34 | 140 |
| r7 | 35–39 | 133 |
| r8 | 40–44 | 153 |
| r9 | 45–48 | 107 |

Ezekiel specifics: the BSB sets the oracles as verse and the visions and narrative as prose (1, 8–11, 37, 40–48 mostly
prose). Words said to the prophet (*fīlī hominis …*) are quoted as Jeremiah's words to the prophet (see `jer1-52-phase2/r1.md`); *Sīc dīcit Dominus Jōva*
oracles are unquoted. Castellio's Greek additions (*G.…H.* marks, 38:6, 40:43–44) are for the notes reader: keep the words and
list them. The asterisks and footnotes of the transcription (§5) are for Claude. r1 settles how Ezekiel's frames (*Fuit
verbum Iovae ad me*, *fīlī hominis*) are set and quoted and reports it clearly in `r1.md`.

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

## Conventions after r1 (Claude, 2026-12-08)

Follow `r1.md`'s conventions, accepted as they stand: no headings inside chapters unless 1738 sets one; each chapter opens `p` at its
drop capital; the frames (*habitus est Jōvæ sermō ad Ezechiēlem*, *Item mē Jōva hīs verbīs adlocūtus est:*, *Jōva sīc adloquitur mē:*)
are prose and unquoted; Castellio's vocative is *homō* (capital at a quotation's start), not *fīlī hominis*; words said to the prophet are
quoted, plain *inquit* closes and reopens, a bracketed *(inquit,)* stays inside; a charge is quoted and closed before its colon, the
oracle it introduces unquoted (6:2, 7:2, 5:1–4/5:5–17); a bare formula inside a continuing speech is nested in ‘…’ (2:4, 3:11, 3:27); a
quotation reopens with “ at a paragraph inside a speech (4:9). Date every note `2026-12-08` (r1 copied Jeremiah's date; Claude
corrects it at the merge). Layout row ids are in the KJV numbering of `EZK.versified.usfm`.

## Conventions after r2 (Claude, 2026-12-08)

Accepted as `r2.md` has them: the BSB's paragraph breaks inside speeches are not taken (a quotation stays open across verses, no `p`);
the people's sayings nested in ‘…’ inside a quotation, in “…” inside an unquoted oracle (13:6–7); 14:13–20 one quotation with *inquit
Dominus Jova* closing and reopening (Claude's call, recorded for Nathan); an unframed charge quoted (13:17, as 4:1, 5:1). Names follow
decision 88's forms (*Jezoniās*, *Pheltiās*), the cherub stem long (*cherūbō*, *Cherūbum*). Reader notes keep draft slips as words
(list them). Verse where the BSB sets verse (chapters 15–19 may include laments: 19 and parts of 17 and 18).

## Conventions after r3 (Claude, 2026-12-08)

Accepted as `r3.md` has them: a book-length speech after a frame (chapter 18) is one quotation, *inquit Dominus Jova* closing and
reopening it, a proverb nested in ‘…’ and set as verse (Claude's call, as 14:13–20, for Nathan); laments (19:2–14) unquoted verse, the
closing *Hæc nænia* prose after `\b \m`; the BSB's paragraph breaks taken only in unquoted oracles, on a sentence start; adjectives of
names capital; a clause cut by the versification continues on a `q2` line of the next verse (7:6–7, 19:8–9). Note the draft's slips
as words, spelling gaps and lexicon gaps in the report, as r3 did.

## Conventions after r4 (Claude, 2026-12-08)

Accepted as `r4.md` has them: a speech running on to its closing formula keeps the formula inside the quotation (21:24, 22:19, 23:22,
23:46); where the Lord turns from the elders back to the prophet a new quotation opens (20:4, 20:30); the sword song (21:9–17) and the
cup song (23:32–34) are unquoted verse, *homo* inside them unquoted; the parable of the two sisters (23:2–21) one quotation reopened at
23:22; a prophet's answer nested in ‘…’ (21:7); Castellio's *G. L. eis H.* kept in the words (20:15) for the notes reader. Layout rows
keep the draft's own words (*dexteram*, *eamdem*), not the preview's.

## Conventions after r5 (Claude, 2026-12-08)

Accepted as `r5.md` has them: laments quoted when the people or princes speak them (26:17–18, 27:32–36), unquoted when the oracle's own
voice (28:12–19); catalogues in prose with `m` (27:12–24); the prophet's answer one quotation with the nested message (24:20–24);
a city's saying nested in ‘…’ inside the charge (26:2); `p` at 1738's own indent (28:20). Where a stop is in doubt (24:22 *facio.
Non*), keep the draft's stop and list it.

## Conventions after r6 (Claude, 2026-12-08)

Accepted as `r6.md` has them: the cedar allegory (31:3–9) and the dirges (32:2–16, 32:19–32) unquoted verse (the BSB's nesting not taken);
chapter 34 prose, the oracle unquoted after the charge; a new quotation where the Lord turns back to the prophet (33:7–9, 33:27, 33:30–33);
a speech running on to *Ergo sic dicit* closes before that colon (30:21–22, 33:24–25); `b q1` only where the BSB's stanza break meets his
sentence start; a formula carried across a versification cut set as an `m` prose line (30:6).

## Conventions after r7 (Claude, 2026-12-08)

Accepted as `r7.md` has them: a charge inside an oracle quoted and closed before the colon (36:3, 38:14, 39:17), the message after it
unquoted; the dry bones dialogue quoted with the BSB's paragraphs, the sticks' inscriptions nested in ‘…’ (37:16); reported speech in an
infinitive or subjunctive clause unquoted; a missing stop supplied only where a capital follows (37:8, listed); a `\p` falling mid-sentence
not taken (39:21). Chapters 40–48 are mostly measurements and prose: BSB prose, no verse unless it sets verse; the G.…H. marks at 40:43–44
(Castellio's Greek additions, found in the OCR; readers found none at 38:6, which Claude will recheck on the page) stay in the words.

## Conventions after r8 (Claude, 2026-12-08)

Accepted as `r8.md` has them: the temple vision chapters prose, one `p` at each drop capital; a long speech by the guide one quotation
(43:7–17); the BSB's breaks inside a quotation not taken; a missing stop supplied only where a capital follows (40:45, 43:16, listed);
a comma before a quotation's colon changed only where the quotation needs it (43:18, listed). The G.…H. marks at 40:43, 40:44 and 43:7 stay
in the words, for the notes reader. Chapters 45–48: measurements and allotments, prose; 47 the river; keep the same conventions.
