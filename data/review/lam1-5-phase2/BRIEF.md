# Lamentations 1–5, phase 2: the verse reader's brief (2026-12-07)

**This is Jeremiah's brief with the changes below: read `data/review/jer1-52-phase2/BRIEF.md` first and follow it** (its
paths become `lam1-5`, `Lam`, `LAM`; the repo is `C:\Users\nathanjamesanderson\Documents\biblia-castellionis`, Windows;
scratch files outside the repo; set `PYTHONIOENCODING=utf-8` for Python prints). Model also on settled poetry:
`text/PSA.usfm`, `text/SNG.usfm`, `text/JOB.usfm`, `data/decisions/Ps.layout.tsv`, `Song.layout.tsv`, `Job.layout.tsv`.
You are the only verse reader: all 132 verses, chapters 1–5. Never edit `text/`, `text/orig/`, `text/draft/` or the
shared `data/decisions/*.tsv`; write only `data/review/lam1-5-phase2/r1-layout.tsv`, `r1-forms.tsv`, `r1.md` (columns
as `Isa.layout.tsv` (`id marks text note`) and `Isa.forms.tsv` (`id form note`); notes end `(reader r1, 2026-12-07)`).
Write a chapter at a time. Do not run `propose`.

## Inputs here

- `text/draft/LAM.usfm` (the draft, KJV numbering, modern spelling; **the Hebrew letters are out of it**, see
  `data/review/lam1-5-draft-fixes.md`), `text/draft/LAM.preview.usfm` (propose's preview), `data/review/lam1-5-chNN.md`
  (flags, one item per verse), `text/orig/LAM.usfm` (1738, approved: the printed words, with the letters),
  `data/review/lam1-5-transcription.md`, `data/review/lam1-5-readers/reader-0N.md` (misprints, forms, footnotes).
- Parallels `sources/parallel/<key>/Lam.tsv`: kjv, bsb (layout column: the BSB sets Lamentations as verse, `q1/q2`,
  with `b` at stanza breaks and a few `p`), wlc, vulgate, lxx (Brenton; see `data/versification/lxx.map.tsv`'s Lam row
  for his 3:21). 1573's text: Lamentations from canvas 553 (hOCR in `sources/mdz-1573/`; `python -c "from pipeline
  import mdz; print(mdz.page_text(mdz.page_words(N)))"`; run `mdz` fetch only if a canvas is missing).

## What is different from Jeremiah

- **Verse on the BSB's lines** throughout (the book is poetry): break only at Castellio's own clause ends. Paragraph
  `p` only at the chapter's start and where the BSB has a paragraph that the Latin's sentences allow; `b` at stanza
  breaks (each chapter is an acrostic of letter-stanzas; chapter 3's are three-verse stanzas).
- **Verse 0** (chapter 1): *POSTQVAM … his verbis: H.*, Castellio's preamble marked *G. L.* … *H.* (the Septuagint and
  Vulgate have it, the Hebrew not). Set it as the chapter's `\d` (as a psalm's title: see how `Ps.N.0` rows are written
  in `Ps.layout.tsv`); keep its words; **keep the marks `G. L.` and `H.` in the row** (phase 2's notes pass replaces them
  with a note, as in the Psalms); name this in your report.
- **Speaker changes** are unframed (Zion speaks at 1:9c, 1:11c–16, 1:18–22, 2:20–22; the poet at 1:1–11, 2:1–19;
  the man at 3:1–39; the congregation at 3:40–47 and chapter 5). Follow the Psalms and the Song: voices in lyric
  poetry are **not** quoted for changing speaker, nor are prayers. Quote only plainly framed direct speech (2:12 the
  children's *ubi frumentum sit et vinum*, 2:15–16 passers-by and enemies, 3:18, 3:24 *(inquit animus meus)*, 3:57 *ne
  metue*, 4:15 *Facessite polluti*, 4:15b, 4:17–20 as the Latin has them), with ‘…’ inside. Report your calls.
- **Names**: *Jova*, *Sion*, *Hierosolyma*, *Judaea*, *Jacobidae*, *Edom*/*Idumaea*, *Uz* (4:21 *Hus*), *Nazaraei* (4:7),
  *Aegyptii*, *Assyrii*, *Esaias* (5:… footnote *z*): mark as settled in `text/*.usfm` (2 Kings, Isaiah, Jeremiah).
- Castellio writes *Dominus* for Adonai and *Jova* for YHWH: keep each as the draft has it.
- 1738's footnotes (14: m–z, a, b; `%` rows of `data/witnesses/read-1738/Lam1-5.tsv`, their words in the readers'
  notes) are for the notes reader; list in your report any that bear on layout or forms.

Final message: rows written and the judgment calls you want Claude to see, in a few lines.
