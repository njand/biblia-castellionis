# Lamentations: brief for the notes reader (phase 2)

*2026-12-07.* One reader, chapters 1–5. **Follow `data/review/jer1-52-phase2/notes-brief.md` (read it whole, and its model `data/review/isa1-66-phase2/notes.md` and `data/review/jer1-52-phase2/notes.md`)**; paths become `lam1-5`, `Lam`, `LAM`; the repo is
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; scratch files outside the repo; set
`PYTHONIOENCODING=utf-8`). Write only `data/review/lam1-5-phase2/notes.md` (Decision lines blank), and facts about the
editions into a Lamentations paragraph of `docs/editions.md` (I already added "Lamentations in 1738"; append beside it).
The bar and process: `data/review/ot-notes-process.md`, decision 88; expect **a handful of notes at most** (the book is
short; the Psalms' and the Song's reader found two).

Inputs: `data/review/lam-notes-candidates.md` (one BSB version note, 1:14 *nun*: the Hebrew *nisqad* "bound"/ the Greek
and other manuscripts "kept watch"; no numerals), the preview `text/draft/LAM.preview.usfm` (Apply lines against it:
`python -m pipeline review check data/review/lam1-5-phase2/notes.md --to text/draft/LAM.preview.usfm`), the printed text
`text/orig/LAM.usfm`, `data/review/lam1-5-transcription.md`, `data/review/lam1-5-draft-fixes.md`, the verse reader's
report `r1.md` here, 1738's 14 footnotes (`%` rows of `data/witnesses/read-1738/Lam1-5.tsv`; the words they hang on are
in `data/review/lam1-5-readers/reader-01.md`, `reader-02.md`), parallels (WLC, BSB with notes in `sources/parallel/bsb/files/`, KJV,
Vulgate, Brenton via `parallel.aligned('lxx','Lam')`), 1554 (MDZ bsb10196330) and 1573 (bsb10141277; Lamentations from
canvas 553, hOCR in `sources/mdz-1573/`).

**Things to decide, each with evidence:**
1. **The preamble (verse 0)**, marked *G. L.* … *H.*: replace Castellio's marks with a note, as the Psalms' 39 notes replace
   *G. … H.* (read how `text/PSA.usfm` and `data/review/ps1-151-edition.md` word them; the verse 0 text stays). Propose the
   note and its Apply line against the preview.
2. **1738's footnotes** (m–z, a, b), **1554's and 1573's annotations** on Lamentations: which are Castellio's, which meet the
   bar (e.g. *z) Vide Esai 3.*; *x)* on Sodom; *o)* *eis resistendi vim adimens*). The edition does not print 1738's
   footnotes as such (decision 67).
3. **5:22's tail**: 1738's repeat of 5:21 (see `lam1-5-transcription.md` § 4); a note saying so, or nothing, or a different
   place for it: recommend.
4. **3:21–24** (Brenton lacks 3:22–24 and 3:29), **1:14** *nisqad*, **3:22** *hasdê YHWH* (the verse Castellio gives as *Jovæ
   clementiam … non esse consumta*), **4:21 *Hus*** (Uz, a name: decision 88's bar), **4:7 *Nazaraei***, **3:30 *saturetur
   ignominiis***, **3:33 and 3:38**: weigh against the bar only.
5. The order of letters ע/פ in chapters 2–4: a note? (probably not: the Hebrew letters are not in the edited text).

Final message: the notes proposed, with one line each.
