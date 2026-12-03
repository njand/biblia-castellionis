# Song of Songs 1–8, phase 2: the verse readers' brief (2026-12-03)

Phase 2 of decision 85 (PLAN.md §4) for the Song of Songs, done as Ecclesiastes', Proverbs' and Job's were. Repo
(Windows; Git Bash or PowerShell): `C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Model everything on
Proverbs, Job and Ecclesiastes**: read first `CLAUDE.md`, `brief.md`, `data/review/eccl1-12-phase2/BRIEF.md` and its
readers' reports `r1.md`, `r2.md` and the proofreader's `p1.md`, and `data/review/prov1-31-phase2/r1.md` (the
conventions for verse, stanzas, quotation, capitals, forms); look at `data/decisions/Prov.layout.tsv`,
`Eccl.layout.tsv` and `Eccl.forms.tsv` for the row format and the kind of calls made.

Inputs:
- `text/draft/SNG.usfm` (the draft, KJV numbering, modern spelling), `text/draft/SNG.preview.usfm` (propose's preview,
  macrons), `data/review/song1-8-chNN.md` (propose's flags, one item per verse);
- `text/orig/SNG.usfm` (1738's printed text, approved: never edit it) with `data/orig/Song.pages.tsv` (leaf per verse);
- `data/review/song1-8-transcription.md` (the versification calls, footnotes, doubts);
- parallels in `sources/parallel/<key>/Song.tsv` (kjv, bsb with its layout column, wlc, lxx, vulgate);
- 1573's text of the Song (MDZ bsb10141277; find its canvases after Ecclesiastes' 440–445: `sources/mdz-1573/` caches
  hOCR; `python -c "from pipeline import mdz; print(mdz.page_text(mdz.page_words(446)))"`), noisy but useful for
  Castellio's stops and capitals;
- `python -m pipeline latin macron WORD` for macrons (Gaffiot: use its answers, never copy its text).

**Rules**: cite only evidence you actually saw; never edit `text/`, `text/orig/`, `text/draft/`, the shared
`data/decisions/*.tsv` or any other reader's file. Another reader works on the other chapters at the same time: write
ONLY your own files in `data/review/song1-8-phase2/` named with your id (`rN-layout.tsv`, `rN-forms.tsv`, `rN.md`), in
exactly the columns of `Eccl.layout.tsv` (`id marks text note`) and `Eccl.forms.tsv` (`id form note`), notes ending
`(reader rN, 2026-12-03)`, with a header row as theirs. Claude merges them. **Write your rows as you go, a chapter at a
time**, so nothing is lost if you are stopped. Finish with `rN.md`: a short report in the Ecclesiastes readers' style
(quoted speech, paragraphs, poetry, capitals, forms, doubts, things for the notes reader) and the count of rows. Be
economical: read your chapters with a script that prints each verse beside the KJV, the BSB (with its layout) and the
preview, a chapter at a time. Do not run `propose` (it overwrites shared files). Use the session scratchpad
(`C:/Users/NATHAN~1/AppData/Local/Temp/claude/1d97e08c3197217e/8719f7ee-8aa6-4f66-b8ce-84b9ca43cf13/scratchpad/`) for
your scripts.

**Every verse of your chapters**, beside the KJV, the BSB (layout), the Hebrew and the printed text:

- **Layout row text** must be the draft's words exactly (no macrons; the draft's spelling), with only marks, capitals
  and punctuation changed and `\\q1`/`\\q2` line breaks inserted. Words that look like printer's slips or the draft's own
  u/v, i/j errors: list them in your report with the printed form; don't change the words.
- **Verse**: the BSB sets the whole Song as verse (`q1`/`q2`, `b` at its stanza breaks; its section headings `s1`/`s2`,
  such as *The Bride*, *The Bridegroom*, are the BSB's, not Castellio's: leave them out). Set Castellio's Latin as verse
  on the BSB's lines, `q1` for each line pair's first line, `q2` for the lines after it, as Proverbs and Ecclesiastes:
  break a line only where his own clause ends (at his comma, colon, semicolon or question mark, or before *et*/*sed*/
  *nam* opening a member), never inside a phrase; where his sentence has fewer members than the BSB's lines, give fewer
  lines. `b` where the BSB has a stanza break. 1:1 (*Canticum musicum, quod Solomonis est.*) is the book's heading: as
  the BSB sets it, unquoted (Ecclesiastes 1:1 for the form).
- **Quotation marks** (decisions 4, 25, 65): “…” for direct speech, ‘…’ inside it; reported speech unmarked. The Song is
  dialogue without speech verbs: the speakers change (the bride, the bridegroom, the girls of Jerusalem) with no *inquit*,
  and the BSB marks them with headings, not quotation marks. **Do not quote a speaker's turn for being a turn**; quote
  only where the Latin has a speech verb with direct words inside a speaker's turn: 2:10 *(inquit adloquens me meus
  amicus)* (his words *surge, amica mea … et ades*, through 2:13 as the sense runs), 5:2 *vox auditur pulsantis amici mei*
  with *Aperi mihi …* (the knocking voice's words), 5:9 and 6:1's girls' questions only if the Latin frames them, 8:1's
  wish, 3:3's question to the watchmen (*Nacta custodes … : quem meus amat animus vidistisne?*, no verb: decide by the
  settled books, Prov 23:35 and Eccl 4:8's call in `eccl1-12-edition.md` point 4). *inquit* outside the marks (Job 1:7).
- **Capitals and punctuation**: as Ecclesiastes' readers (a capital after a full stop, question or exclamation;
  Castellio's stops kept unless the quotation or the verse division needs another; 1573's stops as evidence where 1738's
  look wrong). Where the versification split one of his sentences across two KJV verses (`song1-8-transcription.md`
  point 2: 2:12, 5:5, 5:16, 7:9, 7:13 split; 1:18 → 2:1 and 5:17 → 6:1 moved), keep his punctuation: a verse may begin
  in lower case.
- **Forms**: every flagged form in `song1-8-chNN.md` decided in context (one `forms` row per decision that differs from
  the preview, with its reason): *suāvio*/*suāviō*, *suā*, ablatives in *-ā*, *venusta*/*venustā*, *vēla*, and so on.
  Names and places (*Solomōn*, *Hierosolyma*, *Libanus*, *Galaad*, *Tirsa*, *Hesebon*, *Bathrabbim*, *Engaddi*, *Saron*,
  *Carmelus*, *Damascus*, *Aminadab*, *Sulamītha*, *Baalhamon*, *Amana*, *Senir*, *Hermon*, *Cedar*, *Bather*) and
  adjectives from them (*hierosolymitanæ*, *solomonia*, *cedariana*, *saronius*, *engaddiensibus*, *hesebonia*,
  *libaniis*, *davidicæ*): mark them as the settled books do (search `text/*.usfm`), and list any the lexicon has no
  answer for. Spelling gaps (a word the approved rules would respell elsewhere, e.g. *ad-*/*in-* prefixes under decision
  89): list them for Claude, don't change the words.

**Ranges** (KJV chapters; both readers run at once):

| id | chapters |
|---|---|
| r1 | 1–4 |
| r2 | 5–8 |

Final message: rows written, the judgment calls you want Claude to see (in a few lines).
