# Biblia Sacra ex Sebastiani Castellionis Interpretatione

A reader's edition of Sebastian Castellio's Latin Bible: Gaffiot 2016 orthography, full macrons, modern
paragraphs, poetry and quotation marks, KJV versification. `PLAN.md` describes the automated pipeline being
built; `brief.md` holds the editorial rules; `HUMAN.md` lists what waits on Nathan.

**A new book goes through three phases** (decision 85, 2026-11-19; PLAN.md §4), each ending in one summary for Nathan:
1. **Transcribe**: 1738's lines voted from its OCR, 1750, 1726 (where `TXT/1` has the book) and
   Wikisource, then every line read on the page once
   (`data/witnesses/read-1738/`), with paragraphs, footnotes and Castellio's marks; `draft --from-ocr`, `versify
   --draft`, `orig --read-lines`. Gate: the printed text approved (`<osis><CH>-transcription.md`) → `text/orig/`.
2. **Edit and annotate**: first the Vulgate's and Septuagint's numbering checked for the book
   (`data/versification/<key>.map.tsv`; `notes` warns while unchecked), then `propose` (spelling, macrons, layout,
   names) and the notes search side by side, then a
   proofread. Gate: the book settled with its notes (`<osis><CH>-edition.md`) → `text/`.
3. **Build and check**.

This holds for the Old Testament books still to do (Wikisource or not) and the Apocrypha. Joshua, begun before it,
already went through phase 1 this way (every line read, decision 68's route); its notes pass is still to do.

## Rules

- **USFM is the master copy** (`text/<USFM code>.usfm`, one file per book; decided 2026-11-05). Every published
  format (website, EPUB, PDF via generated LaTeX, TXT) is generated from it; nothing generated is edited by hand.
- **Finished chapters are never rewritten by code.** A settled chapter (in `text/*.usfm`) may be checked and changes proposed, never written to, except to apply
  proposals Nathan has accepted, exactly as their `Apply` lines say (each checked to match once). Otherwise Nathan
  edits the USFM by hand.
- **Propose, don't silently change.** Every judgment (a reading, a spelling, a macron, a quotation boundary)
  goes into a reviewable file with its evidence. Only rules Nathan has approved are applied without review.
- **Cite only evidence actually seen** (a witness's reading, a tool's output, a page image). If a tool returns
  nothing, say so.
- **Gaffiot 2016 is CC BY-NC-ND.** Use its answers (via `python -m pipeline latin macron`) to decide; never copy
  its text into this repo.
- **Wikisource text is CC BY-SA 4.0.** Keep `data/witnesses/wikisource/MANIFEST.tsv` (page and revision) current;
  the edition must credit Wikisource, for the books it supplied (decision 54: Genesis 1–35 and the Gospels began
  as Nathan's 2019 transcription, which Wikisource's pages of 2021 follow; the page list is linked, not printed).
- **Read each page once, and take everything from it** (decisions 57, 85). The read lines are the printed text:
  the words exactly as the base edition prints them (spelling, u/v, i/j, ligatures, the punctuation beside them),
  the paragraph indents, the footnotes and Castellio's marks, all in the same pass. Whenever any later step reads a
  page image, quote the word as printed, and correct the read lines (or, once approved, propose against
  `text/orig/`) in the same pass. Never leave the printed spelling, a paragraph or a footnote to be recovered later.
  The printed text follows the page exactly (decision 58): never normalize it, not even
  Castellio's inconsistencies or his printer's misprints; s for ſ.
- **"Approved for now"** (Nathan, 2026-11-08): he settles chapters on Claude's own careful review and will read the
  whole text in depth later. Check every flag and verse yourself, with evidence (page images for wording), record
  every call in the review files, `data/decisions/` or `HUMAN.md`, and settle when he approves. Don't wait for his
  line-by-line reading, and keep everything reviewable for his later pass.
- **Record edition history** (2026-11-06): whenever a Castellio edition is examined (date, printer, editor, stated
  purpose, readings, what Castellio changed and what later editors changed), add it to `docs/editions.md` in the
  same turn, with its evidence, marking what is unverified. The README and front matter are written from it.
- **The fur-fulminis databases are read-only**, reached only through `python -m pipeline latin …`.
- **Run the humanizer skill only on outward-facing English prose**: what gets published or read outside the
  project (README, `RELEASE.md`, front matter, commit messages, original writing to be published). Never on
  internal documentation (`docs/editions.md`, `PLAN.md`, `HUMAN.md`, `data/review/`, code comments), the Latin
  text, the USFM, or quoted sources.
- Commit only when Nathan asks.

## Layout

| Path | What |
|---|---|
| `text/<USFM code>.usfm` | **The master copy**, one file per book (created by the M1 migration); markers in PLAN.md §3 |
| `text/FRT.usfm` | The Latin front matter (Ad lēctōrem, life, translation, method, signs, reading list), in USFM's introduction markers with `\z…` edition conditions; built into every format by `pipeline/frontmatter.py`. Reviewed in `docs/front-matter.md` |
| `data/witnesses/read-1738/` | 1738 read on the page line by line (phase 1; `README.md` there): `<osis><CH>.voted.tsv` the voted OCR, `<osis><CH>.tsv` the lines as read, `.corrections.tsv` what the reading changed, `.doubts.tsv` the places the other witnesses agree against the vote. The source of both the printed text and the draft |
| `text/draft/<USFM code>.usfm` | Drafted, unchecked chapters (Wikisource via `pipeline draft`, or 1738's lines read on the page for books Wikisource lacks (Exodus 31–40, Leviticus 12–27, Numbers, Deuteronomy); a draft in review has its `.preview.usfm` beside it); not settled. Once approved, a draft's chapters move into `text/<USFM code>.usfm` and the draft file goes (Matthew 14–28 settled 2026-11-07, Mark 6–16, Luke 14–24, John 5–21 and Genesis 28–50 2026-11-08, Romans 1–16, Acts 1–28 and Exodus 1–20 2026-11-09, 1 Corinthians 1–16 and 2 Corinthians 1–13 2026-11-10, Galatians, Ephesians, Philippians, Colossians, 1–2 Thessalonians, 1–2 Timothy, Titus and Philemon 2026-11-11, Hebrews, James, 1 Peter–Jude and Revelation 2026-11-12, Exodus 21–30 2026-11-14, Exodus 31–40 2026-11-15, Leviticus 1–27 2026-11-16, Numbers 1–36 2026-11-16, Deuteronomy 1–34 2026-11-18: the whole Pentateuch; Joshua 1–24 2026-11-19; Judges 1–21 2026-11-19, every verse read on 1738's pages since Wikisource's Judges is a loose transcript; Ruth 1–4 2026-11-19, the first book through decision 85's three phases; 1 Samuel 1–31 2026-11-20; 2 Samuel 1–24 2026-11-21, with nine notes; 1 Kings 1–22 2026-11-22, with three notes; 2 Kings 1–25 2026-11-23, with one note; 1 Chronicles 1–29 2026-11-28, with 24 notes under decision 88; 2 Chronicles 1–36, Ezra 1–10 and Nehemiah 1–13 2026-11-28, with 20, 6 and 7 notes; Job 1–42 2026-11-30, with 11 notes, set as verse on the BSB's lines; Esther 1–10 2026-11-30, with ten notes, the Greek additions inside their verses; Proverbs 1–31 2026-12-02, with 17 notes, set as verse on the BSB's lines, Castellio's sixteen Greek additions inside their verses); Psalms 1–151 2026-12-03, with 60 notes, verse on the BSB's lines, the titles as `\d` (verse 0; 39 notes replace Castellio's *G. … H.* marks), *Liber I.*–*V.* as `\ms`, the book *Psalmī*; Ecclesiastes 1–12 2026-12-03, with two notes, prose and verse on the BSB's lines; Song of Songs 1–8 2026-12-03, with two notes, verse on the BSB's lines, Castellio's 1554 speaker labels as `\sp` lines; Isaiah 1–66 2026-12-04, with seven notes, verse and prose on the BSB's lines, the prophet *Ēsāiās* and the other names in 2 Kings' forms, titled `\mt2 Vātēs` / `\mt1 Ēsāiās`); Jeremiah 1–52 2026-12-07, with five notes, verse and prose on the BSB's lines, titled `\mt1 Jēremīās`; Lamentations 1–5 2026-12-07, with two notes, verse on the BSB's lines, the preamble as `\d` (verse 0), titled `\mt2 Jēremīæ` / `\mt1 Lāmentātiōnēs`); Ezekiel 1–48 2026-12-08, with ten notes (the four *G.…H.* marks, 22:25, four of his own readings, 41:3), mostly prose and verse on the BSB's lines, titled `\mt1 Ezechiēl`); Daniel 1–12 2026-12-09, with eight notes (marks and his own readings), prose with verse on the BSB's lines for the Greek insertion's prayer and song (inside 3:23) and the visions' hymns, titled `\mt1 Daniēl`; Susanna and Bel (13–14), read and set, stay in `text/draft/DAN.usfm` for the Apocrypha section; Hosea 1–14 2026-12-09, with three notes (13:14, 14:2, 12:4), verse on the BSB's lines with chapters 1 and 3 prose, titled `\mt1 Ōsēās`; Joel 1–3, Amos 1–9, Obadiah and Jonah 1–4 2026-12-09 by Claude under Nathan's standing order, with one, one, no and one note, titled `\mt1 Jōēl`, `Āmōsus`, `Abdiās`, `Jōnās` (`<book>-edition.md`); Zephaniah 1–3 and Haggai 1–2 2026-12-09 the same way, with no and two notes, titled `\mt1 Sophoniās`, `Haggæus`; Micah 1–7 2026-12-09 the same way after a proofreader, with no notes, titled `\mt1 Michæās`; Nahum 1–3 and Habakkuk 1–3 the same way, titled `\mt1 Nahūmus`, `Habacūcus`; Zechariah 1–14 (three verse readers and a proofreader; chapter 13 versified) and Malachi 1–4 2026-12-09 with two notes (6:14, 8:6) and one (2:16), titled `\mt1 Zacharīās`, `Malachīās`: the Old Testament's canonical books all settled) |
| `data/review/*.md` | Proposals with exact **Apply** lines and **Decision** lines; applied by `python -m pipeline review apply` |
| `text/orig/<USFM code>.usfm` | **Castellio's text as printed, approved** (decisions 57, 58, 61): the settled words as the base edition prints them (1573 for the NT: spelling, u/v and i/j, capitals, punctuation, misprints and word division as printed, s for ſ; one paragraph per verse). All 27 NT books approved 2026-11-13, and again 2026-11-15 with Castellio's accents and every word read on the page (`data/review/nt-orig-accents.md`). **Genesis** and **Exodus** (1738) approved 2026-11-15, after every word the OCR missed and every mark beside one were read on the page (`data/review/ot-orig-gen-exod1-20.md`; Exodus 31–40 from the lines read in stage 2, `exod31-40-orig.md`). **Leviticus** (1738) approved 2026-11-16, read on the page the same way (`data/review/lev-orig.md`; 12–27 from the lines read in stage 2). **Numbers** (1738) approved for now 2026-11-17, every word from the lines read on the page in stage 2 (`data/review/num-orig.md`; its paragraphs not yet checked on the page). **Deuteronomy** (1738) approved for now 2026-11-18 the same way (`data/review/deut-orig.md`). **Joshua** (1738) approved for now 2026-11-19 the same way (`data/review/josh-orig.md`). **Judges** (1738) approved for now 2026-11-19, every word the OCR missed and every paragraph read on the page (`data/review/judg-orig.md`). **Ruth** (1738) approved for now 2026-11-19, the first book through decision 85's phase 1: every line read on the page by two readers, with its paragraphs, footnotes and marks (`data/review/ruth1-4-transcription.md`). **1 Samuel** (1738) approved for now 2026-11-20 the same way, read by eighteen readers (`data/review/1sam1-31-transcription.md`). **2 Samuel** (1738) approved for now 2026-11-21 the same way, read by fourteen readers (`data/review/2sam1-24-transcription.md`; 14:10 *deferto* corrected and its title *Samuelis / Liber Posterior* set on settling, `2sam-orig-deferto.md`). **1 Kings** (1738) approved for now 2026-11-22 the same way, read by fifteen readers, its paragraphs checked on the page (`data/review/1kgs1-22-transcription.md`; its title *Regum / Liber Prior* set on settling). **2 Kings** (1738) approved for now 2026-11-23 the same way, read by eleven readers, its paragraphs checked on the page (`data/review/2kgs1-25-transcription.md`; its title *Regum / Liber Posterior* set on approval). **1 Chronicles** (1738) approved for now 2026-11-25 the same way, read by ten readers, its paragraphs checked on the page (`data/review/1chr1-29-transcription.md`; its title *Paralipomenon / Liber Prior* set on approval; 21:16 *in Hierosolymam* corrected on settling, `1chr-orig-inhierosolymam.md`). **2 Chronicles**, **Ezra** and **Nehemiah** (1738) approved for now 2026-11-28 the same way (`2chr1-36-`, `ezra1-10-`, `neh1-13-transcription.md`). **Esther** (1738) approved for now 2026-11-30 the same way, read by four readers, the Greek additions inside the KJV verses they follow (`data/review/esth1-10-transcription.md`; its title set to 1738's *ESTERA.*, `esth-orig-title.md`; 8:12 *desertos* corrected on settling, `esth-orig-desertos.md`). **Job** (1738) approved for now 2026-11-29 the same way, read by ten readers, its one indent (42:7) checked on the page (`data/review/job1-42-transcription.md`). **Psalms** (1738) approved for now 2026-12-02 the same way, read by 24 readers, its titles as `\d`, *PSALMORVM LIBER II.*–*V.* as `\ms`, and Psalm 151 as `\c 151` with Castellio's notice as its `\d` (`data/review/ps1-150-transcription.md`). **Proverbs** (1738) approved for now 2026-12-02 the same way, read by eight readers, Castellio's sixteen Greek additions inside the KJV verses they follow, its paragraphs the four headings' (`data/review/prov1-31-transcription.md`; its title *SOLOMONIS PROVERBIA* as the page prints it; 2:7 *reseruat*, 10:1's heading *Solomonis sententiæ.* and 22:12 *oculis* corrected on settling, `prov-orig-fixes.md`). **Ecclesiastes** (1738) approved for now 2026-12-03 the same way, read by three readers, its one paragraph inside a chapter (1:2, after 1:1's heading line) checked on the page (`data/review/eccl1-12-transcription.md`; its title *ECCLESIASTES, / HOC EST, / CONCIONATOR.* as the page prints it; 10:8 *angui.* as printed). **Song of Songs** (1738) approved for now 2026-12-03 the same way, read by three readers in parallel and checked on the full leaves, its paragraphs each chapter's start and 1738's chapter openings at 2:2 and 6:2 (`data/review/song1-8-transcription.md`; its title *CANTICVM CANTICORVM.* as the page prints it; chapter 4's verse starts placed by sense, the gutter hiding its margin; 1:13 *sertum* and 8:7 *sit* corrected on settling, `song-orig-fixes.md`). **Isaiah** (1738) approved for now 2026-12-04 the same way, read by twenty readers (leaves 830–831 archive.org's re-photographed pages), versified in four blocks (256 edits), its paragraphs checked on the page (`data/review/isa1-66-transcription.md`; its title `\mt2 VATES.` / `\mt1 ESAIAS.` as the page prints it; 51:17 *Expergi cere* as printed; two footnotes, 828 *l)* and 858 *d)*, to read in another copy; 10:14 *stridente*, 27:8 *deserendo*, 33:14 *sontes* and 42:22 *adserente*, long ſ read as f, corrected on settling, `isa-orig-fixes.md`). **Jeremiah** (1738) approved for now 2026-12-05 the same way, read by twenty readers, versified in four blocks (173 edits; 39:1-2 and 41:13-14 numbered as ranges, Castellio's sentence not dividing at the KJV's boundary), its paragraphs checked on the page (`data/review/jer1-52-transcription.md`; its title `\mt1 IEREMIAS.` as the page prints it; 31:27–28 *conseram*, *con-/serendis* and 50:31 *superbe* corrected on the page against the readers). **Lamentations** (1738) approved for now 2026-12-07 the same way, read by two readers, the Hebrew acrostic letters kept as printed (in the edited text they are `\qa` lines), the preamble `\d` (`data/review/lam1-5-transcription.md`; its title `\mt2 IEREMIAE` / `\mt1 LAMENTATIONES.` as the page prints it). **Ezekiel** (1738) approved for now 2026-12-08 the same way, read by nineteen readers, versified in four blocks (203 edits), its paragraphs checked on the page (`data/review/ezek1-48-transcription.md`; its title `\mt1 EZECHIEL.` as the page prints it; twelve misreadings corrected after phase 2 found them, `ezek-orig-fixes.md`). **Daniel** (1738) approved for now 2026-12-08 the same way, read by nine readers on leaves 999–1021, chapters 1–14 (Susanna and Bel included), its title `\mt1 DANIEL.` as the page prints it (`data/review/dan1-14-transcription.md`; four long ſ misreadings corrected after phase 2, `dan-orig-fixes.md`; Castellio's *CHALD.* above chapter 4 is in the read lines, not in `text/orig/`). **Hosea** (1738) approved for now 2026-12-09 the same way, read by five readers on leaves 1021–1029, its title `\mt1 OSEA.` as the page prints it (`data/review/hos1-14-transcription.md`; 19 asterisks with no footnote taken out; 4:1's stray `\p` and 6:2 *sauciauit* corrected in phase 2, `hos-orig-fixes.md`). **Joel** (1738) approved for now 2026-12-09 by Claude under Nathan's standing order of that day, read by three readers on leaves 1030–1032, its title `\mt1 IOEL.` (`data/review/joel1-3-transcription.md`). **Amos** (1738) approved for now 2026-12-09 the same way, read by four readers on leaves 1033–1039 (Wikisource has no Amos), its title `\mt1 AMOSVS.` (`data/review/amos1-9-transcription.md`). **Obadiah** and **Jonah** (1738) approved for now 2026-12-09 the same way, on leaves 1039–1041, titled `\mt1 ABDIAS.` and `\mt1 IONAS.` (`obad1-`, `jonah1-4-transcription.md`; Obadiah 1:11 *sortem*, long ſ, corrected, `obad-orig-fixes.md`). **Micah**, **Nahum**, **Habakkuk**, **Zephaniah** and **Haggai** (1738) approved for now 2026-12-09 the same way, on leaves 1042–1056 (Micah by three readers, the others by one each; Wikisource has no Micah), titled `\mt1 MICHAEAS.`, `NAHVMVS.`, `HABACVCVS.`, `SOPHONIAS.`, `HAGGAEVS.` (`mic1-7-`, `nah1-3-`, `hab1-3-`, `zeph1-3-`, `hag1-2-transcription.md`; misprints kept, corrected in the edited drafts by `<book>-draft-fixes.md`). **Zechariah** and **Malachi** (1738) approved for now 2026-12-09 the same way, on leaves 1056–1068 (Zechariah by five readers, its chapter 13 versified from 1738's eleven verses; Malachi by one), titled `\mt1 ZACHARIAS.` and `MALACHIAS.` (`zech1-14-`, `mal1-4-transcription.md`; Zechariah 1:5's stray `\p` taken out, `zech-orig-fixes.md`). The `\mt` titles are as the pages print them (2026-11-28, `data/review/orig-titles.md`); earlier mentions here of a title set on approval are superseded. Never rewritten by code, like `text/`; the site's *Edited text | As printed, 1573* choice reads it, and `data/orig/<osis>.pages.tsv` gives each verse's 1573 page for its link to the page image (`pipeline orig BOOK CH --pages`) |
| `text/orig/draft/<USFM code>.usfm` | Printed-text drafts in review (stage 2b), built by `pipeline orig` (`pipeline/orig.py`) with `data/review/<osis><chapters>-orig.md`: none in review (the whole Pentateuch, Joshua, Judges, Ruth, 1–2 Samuel, 1–2 Kings, 1–2 Chronicles, Ezra, Nehemiah, Esther, Job, the Psalms, Proverbs, Ecclesiastes, the Song of Songs, Isaiah, Jeremiah, Lamentations, Ezekiel, Daniel, Hosea, Joel, Amos, Obadiah, Jonah, Micah, Nahum, Habakkuk, Zephaniah, Haggai, Zechariah and Malachi approved; `orig --read-lines` builds chapters drafted from read lines). On approval a draft moves to `text/orig/`. `data/decisions/<osis>.orig.tsv` holds the words read on the page images (`id settled printed reason`; printed `+` joins a word to the one before) |
| `data/decisions/<osis>.layout.tsv`, `.forms.tsv` | Calls made by reading a verse, for `pipeline propose`: its quotation marks, `\qt`, poetry, paragraphs, capitals and punctuation over the draft's own words (`marks` `=` keeps the draft's, `-` none), and macrons decided in context, each with its reason |
| `data/rules/orthography.tsv` | Spelling rules (`old new scope status note`); only `approved` rows are applied. `REVIEW.md` beside it is the latest proposal for Nathan; `distinct.tsv` lists look-alike words decided to be different |
| `data/witnesses/ocr-<year>/<osis>.tsv` | OCR witnesses aligned to verse ids (`python -m pipeline align`): 1573 (MDZ hOCR, `pipeline/mdz.py`), 1681, 1715, 1726 (= `TXT/1`), 1738, 1747, 1750, 1758; flags `partial`/`missing`, `L…G: words` (Castellio's L. … G. marks), `canvas N` (1573) |
| `data/calibration/witnesses.md` | Each witness scored against the gold (found, agreement exact / f-s-blind / reading); `witnesses.tsv` holds the counts |
| `data/calibration/harness.md` | Stages 3–4 from Wikisource scored against the gold (`python -m pipeline harness`; leave-one-out) |
| `docs/editions.md` | The editions of Castellio's Bible (lifetime vs posthumous, purposes, what he changed vs later editors), for the README and front matter; keep it current as editions are examined |
| `data/calibration/nt1556.tsv` | Wikisource NT against the 1556 OCR (`scripts/collate_1556.py`; 1556 pages cached in `sources/erara-1556/`): differences confirmed by another printing |
| `data/calibration/nt1573.tsv` | 1573 against 1556, both OCRs aligned to Wikisource (`scripts/collate_1573.py`; 1573 hOCR pages cached in `sources/mdz-1573/<canvas>.hocr`, NT = canvases 747–960): every difference, with the printings that share each side; `nt1573-books.tsv` has the counts per book |
| `data/calibration/scans.md` | The editions compared (1551, 1554, 1556, 1573, 1745, 1758, 1760) and where their scans are; the evidence for the 1573 NT base |
| `data/calibration/wikisource.tsv` | Every difference between Wikisource and the gold, sorted by kind (`python -m pipeline rules`) |
| `data/gold/<osis>.tsv` | The settled chapters per verse (`id text marks layout`), rebuilt from `text/` by `python -m pipeline gold`; the harness's answer key |
| `build/` | Generated outputs (website, EPUBs, PDF, TXT/TSV); git-ignored; the site offers the others it was built with (`build/site/downloads/`, listed on its home page); published via GitHub releases and Pages (`.github/workflows/`: `pages.yml` on every push to main, `release.yml` on a tag `v*`, notes in `RELEASE.md`) |
| `pipeline/templates/preamble.tex`, `title.tex` | The print PDF's preamble and title page (the former `LaTeX/main.tex`); `pipeline/pdf.py` adds the body from the USFM. The legacy LaTeX book files, `HTML/`, `EPUB/`, `TXT/4` and `scripts/latex_converter.py` were removed 2026-11-11 (decision 13; in git history) |
| `pipeline/fonts/` | The website's fonts (Gentium Book and Ezra SIL, subset and renamed under the OFL; `README.md` there) |
| `TXT/1 - OCR`, `TXT/2 - Post-Corrected`, `TXT/3 - Edited` | Earlier manual stages of the 1726–27 edition (Google Books OCR; corrected; edited): now witnesses, read by `align` and `collate` |
| `pipeline/` | The pipeline package: `python -m pipeline --help` |
| `data/witnesses/<source>/<osis>.tsv` | Parsed witnesses, one row per verse: `id  text  flags` (committed) |
| `data/witnesses/archive.tsv` | The archive.org editions and their OCR files |
| `data/versification/kjv.tsv` | KJV verses per chapter: the target numbering |
| `data/status.tsv` | The chapter ledger (stage, earlier repo work, witness coverage) |
| `sources/` | Raw downloads, cached; git-ignored; rebuilt by `python -m pipeline fetch all` |

## Conventions

- Verse ids are OSIS: `Matt.14.3`. Verse 0 is a chapter's summary (argumentum) or a psalm title.
  Books are listed in `pipeline/books.py` (OSIS code, USFM code, repo slug, Wikisource page, WordPress slug).
- Chapter stages: pending → fetched → aligned → corrected → normalized → macronized → structured →
  in-review → approved → settled. Move a chapter with `python -m pipeline ledger set Matt.14 --stage aligned`.
- Python 3.12, standard library only. Tests: `python -m unittest discover -s pipeline/tests -t .`
- UTF-8 throughout, with precomposed macron vowels (ā, not a + ◌̄). In USFM, quotation marks are the characters
  themselves (“…”, ‘…’), not LaTeX's ``…''.

## Commands

```
python -m pipeline fetch all                 # Wikisource, WordPress, parallel Bibles, archive.org OCR
python -m pipeline fetch archive --hocr      # also the hOCR word boxes (14–40 MB per volume)
python -m pipeline status [BOOK…] [--chapters]
python -m pipeline latin macron vēnit        # W/M/G macron lookup (fur-fulminis)
python -m pipeline latin macron-check --text FILE
python -m pipeline gold [BOOK…]              # text/*.usfm → data/gold/<osis>.tsv
python -m pipeline rules [BOOK…]             # learn spelling rules (keeps approved/rejected statuses)
python -m pipeline align [WITNESS…]          # OCR witnesses → verse ids, scored against the gold
python -m pipeline harness [BOOK…]           # normalize + macronize from Wikisource, scored (lexicon cached in sources/cache)
python -m pipeline versify Gen [--apply]     # KJV renumbering from data/versification/Gen.edits.tsv (apply: all approved)
python -m pipeline versify Matt --draft [--to COPY]   # the same for text/draft/ (Matt.draft.edits.tsv)
python -m pipeline review check|apply FILE… [--write] [--items N…] [--all] [--to COPY]   # Apply lines of data/review/*.md
python -m pipeline draft Mark 6-16            # (NT route) stage 1: Wikisource → text/draft/MRK.usfm (never overwrites)
python -m pipeline lines --heads [--leaves 280-300]   # phase 1: each 1738 leaf's running head and chapters, to find a book's leaves
python -m pipeline lines Judg 1-21 --leaves 292-318 [--sheets]   # phase 1: 1738's lines voted (OCR, 1750, Wikisource, 1726) → data/witnesses/read-1738/<osis><CH>.voted.tsv, .doubts.tsv; --sheets: the reading sheets
python -m pipeline draft Judg 1-21 --from-ocr # phase 1: the read lines (data/witnesses/read-1738/) → text/draft/JDG.usfm
python -m pipeline collate Matt 14-28 [--base draft|settled|wikisource|FILE]   # (NT route) stage 2 → data/calibration/<osis><CH>-collation.tsv
python -m pipeline propose Mark 6-16 [--rates] # phase 2 (stages 3–5) on an unmarked draft: one review item per verse → data/review/mark6-16-chNN.md + text/draft/MRK.preview.usfm
python -m pipeline orig Matt 1-28               # (NT route) stage 2b: Castellio's text as printed (base edition's OCR) → text/orig/draft/MAT.usfm
python -m pipeline orig Judg 1-21 --read-lines  # phase 1: the printed text from the read lines → text/orig/draft/JDG.usfm
python -m pipeline notes Mark                 # NT: candidates for light notes (SBLGNT apparatus, the TR alone, pronouns) → data/review/<book>-notes-candidates.md
python -m pipeline notes Gen                  # OT (pipeline/otnotes.py; ot-notes-process.md): the BSB's notes naming a version, numerals against the Hebrew, short verses, Castellio's G.…H. marks
python -m pipeline build Matt Mark Luke John --version v1.0   # phase 3: text/ → build/ (site, EPUBs, PDF LaTeX, TXT/TSV/JSON)
python -m pipeline build Matt --only site --printed-drafts   # the site with the printed-text drafts (text/orig/draft/), for a preview
python -m pipeline build Matt … --only print [--gutter 0.75in]   # the PDF for binding (wider inside margin, plain links) → build/print/; never on the site or released
```

## Sources at a glance

- **Base editions** (decisions 15 and 24): NT = the 1573 Basel edition (Perna, *ex postrema recognitione*; MDZ
  bsb10141277), the 1556 text revised further; 1556 (e-rara 10281656), Castellio's last lifetime edition, is the
  reference, its differing readings recorded as variants. OT = 1738 Leipzig. 1573 numbers the verses and its OCR
  is good: search `api.digitale-sammlungen.de/iiif/services/search/v1/bsb10141277?q=<word>`, hOCR
  `api.digitale-sammlungen.de/ocr/bsb10141277/<n>`, images
  `api.digitale-sammlungen.de/iiif/image/v2/bsb10141277_<00801>/<x,y,w,h>/800,/0/default.jpg` (Git Bash `curl`
  fails TLS to MDZ here; use PowerShell `Invoke-WebRequest` or the web-fetch tool).
- **Wikisource** (working text): NT complete; much of the OT. Cites 1760 for the NT, but its Gospels follow the
  1573/1758 line, its Acts–Revelation the early line (`data/calibration/scans.md`); OT from 1738; some books
  from other printings (Song of Songs keeps u for v; Obadiah has stress accents).
- **WordPress (2019)**: Gospels and Genesis 1–35, macronized: Nathan's earlier macron decisions.
- **archive.org OCR**: 1681, 1715, 1747, 1758 NT; 1738 OT; 1750 Bible.
- **Parallel**: KJV (versification), BSB (paragraphs, poetry `\q1/\q2`, quotation marks; see the `layout` column),
  WEB, Clementine Vulgate, WLC (Hebrew), Textus Receptus (`tr`), Brenton's Greek Septuagint (`lxx`), SBLGNT, OSHB —
  parsed into `sources/parallel/<key>/<osis>.tsv`. The site offers the public-domain ones beside the Latin
  (`site.REFERENCES`), moved to the KJV's numbering by `data/versification/<key>.map.tsv` (`parallel.aligned`;
  a text with a map is shown only for the books its map lists as checked).
