# Nehemiah 1–13, phase 1: the transcription

*2026-11-27. Decision 85's phase 1 (PLAN.md §4), begun after Ezra reached the end of phase 2, on Nathan's "Keep working
until the weekly quota has been exhausted" (1 Chronicles is being done on the other workstation). Gate: the printed
text `text/orig/draft/NEH.usfm` approved → `text/orig/NEH.usfm`. The readers' own notes, with Claude's settlements at
their head: `neh1-13-transcription-readers.md`; their rows, the readers' and aligner's briefs and reports, `STATUS.md`
and the merge script: `neh1-13-readers/`.*

**Decision:** approved for now (Nathan, 2026-11-28: "None, go ahead", after Claude's walk-through of the questions and its revision after the pull of the other workstation's 2026-11-28 work); `text/orig/draft/NEH.usfm` moved to `text/orig/NEH.usfm`, its title set to *Esdrae / Liber Secundus*. Point 4: joined as the page's line ends give them, the misprints kept: 2:12 *homiminum*, 11:22 *fu.it* (the stop stands where the hyphen belongs; no space is printed).

## For you

1. **Approve the printed text for now?** `text/orig/draft/NEH.usfm`: every word from the lines read on the page, on
   the KJV's numbering, 406 verse ids (the KJV's 406), the same words as the draft's verse for verse (6,310 words; 12:34
   counts one more only for 1738's *Semeia,. Ieremia*); 19 paragraphs (each chapter's start and six of 1738's indents;
   the one place the hOCR and the readers differed checked on the page, below). Castellio's marks are printed as 1738
   has them; the footnotes are not.
2. **The versification** (41 edits, `data/versification/Neh1-13.draft.edits.tsv`: 19 split, 20 merge, 2 chapter;
   applied to the draft and the printed text; decision 30's standing rule). Made by one aligner (`neh1-13-readers/
   align-1.md`), tested on both texts; the checks pass. Calls you may want to see:
   - **Two chapter breaks moved**: 1738's ch. 2 opens with *Eram autem regis prægustator.* (the KJV's 1:11b), and its
     8:1 holds the KJV's 7:73b (*Iamque propinquante … in suis oppidis:*) before 8:1. The printed text opens the KJV's
     chapters with a paragraph (2:1 *Igitur*, 8:1 *conuenit*, lower case as printed mid-sentence) and has none where
     1738's chapters began, now inside 1:11 and 7:73.
   - **1738 prints no 13:31**: the KJV's last verse is split from 1738's 13:30 at *et de aduehendis*.
   - **1738 divides otherwise** in ch. 9 (its 9:6–8 are the KJV's 9:5b–8) and at a clause's distance in about fifteen
     places (1:7, 2:3, 2:9, 2:12, 2:18, 5:9, 7:65, 9:17, 9:26, 9:29, 9:37, 10:27, 12:25, 12:45, 13:5, 13:8, 13:19): each
     split where the KJV verse's words begin. 12:45 is worth a look: split at *et Dei sui lustrationisque disciplinam
     seruare*, so that the KJV's 12:44b stays in 44, though in Castellio's sentence the priests and Levites keep the ward.
   - **Left as Castellio divides**: 13:6/7 (*quum aliquanto post regis concessu Hierosolymam venissem*, KJV 6's end and
     7's start in one clause); speech introductions at their verse's end (1:4, 2:1, 2:4, 2:6, 5:7, 6:5).
3. **The title**: the drafts have the default *Nehemias* (1738: *ESDRAE LIBER II.*). Recommended, with Ezra's choice
   (`ezra1-10-transcription.md` point 3): `\h Esdræ II`, `\toc1 Esdræ Liber Secundus`, `\toc2 Esdræ II`, `\mt1 Esdræ`,
   `\mt2 Liber Secundus` (or *Posterior*, if Ezra is *Prior*); the printed text *Esdrae / Liber Secundus* unmarked.
   **Accept?**
4. **Three line ends** (each read on the page by its reader): **2:12 *homi- / minum*** (leaf 540 col. 1: the syllable
   printed twice across the line end, so the printed text has *homiminum*), **11:22 *fu. / it*** (leaf 551: a full stop
   where the hyphen belongs, so the printed text has *fu. it*). Recommended: print them as the page has them (decision
   58: the misprints stay; *homiminum* is the page's word joined at its hyphen), unlike *Solo mo* and *libe ros*, which
   were line ends with nothing printed; the draft's are fixed in phase 2 (*hominum*, *fuit*). **Or** print *fu-it* and
   *homi-minum* as the page divides them.
5. Nothing else waits on you in phase 1. Phase 2 has the misprints, the nine footnotes, one asterisk, Castellio's *L.*
   … *H.* at 9:7, and the numbers and omissions (below).

## How the lines were read

- **Leaves**: 1738 (archive.org `bibliasacraexseb01cast`) leaves **539–554** (pp. 467–482). The book begins on leaf
  539 col. 0 under *ESDRAE LIBER II.* and *CAPVT I.* (drop capital *ANNO*), below the end of Ezra; it ends at the top of
  leaf 554 col. 1 (*Memento mei, mi Deus, ad meam vtilitatem.*), above the ornaments and *ESDRAE LIBER III.* (1 Esdras,
  not read here). Wikisource has no Nehemiah and `TXT/1` none; 1750 was the only other voter.
- **Voted** with `python -m pipeline lines Neh 1-13 --leaves 539-554`: 1,398 lines; 975 words the OCR's alone, 161 from
  1750; 0 doubts. All thirteen `\c` rows were found.
- **Read** on the page by five readers (leaves 539–541, 542–544, 545–547, 548–550, 551–554), at most two at a time,
  with the quota checked before each (2026-11-27); the aligner after them.
- **Result**: `data/witnesses/read-1738/Neh1-13.tsv`, 1,473 rows: 13 chapter rows, 9 lettered footnotes and the
  signatures and catchwords as `%` rows. `Neh1-13.corrections.tsv`: 1,110 changed lines, 79 added, 4 removed. **Lines
  the OCR lost, restored from the page**: 30 lines at the feet of both columns of leaf 545 (7:5–7 and 7:34–44, in the
  list of families), the book's last 31 lines at the top of leaf 554 col. 1 (13:25–31), two lines of 6:16 the vote had
  pasted onto col. 0 of leaf 544. The vote's verse numbers were placed again from 1738's margins throughout.
- **Margins lost in the gutter**: 2:17–19, 3:1–9, 5:1–5, 7:5–6, 8:10–15, 13:2–5: placed by slivers, the sequence, the
  sense and 1750's margins.

## Checked by Claude on the page

Looked at on the reading sheets: row 221 *Henadadì* (3:18, a grave: a slanted stroke over the last *i*); row 78 (2:6)
flush, not indented. No correction was needed; `merge.py` has no `FIXES`. The readers' other asks are left as they read
them at 6–10× (`neh1-13-transcription-readers.md`, its head).

## Paragraphs (checked 2026-11-27)

`orig --read-lines` took the paragraphs from the hOCR's indents; the readers list six. They agree but at one place,
seen on the page (`data/decisions/Neh.orig.tsv`): **2:6 *Et rex adsidente*** starts flush beside its margin numeral:
the hOCR took the numeral for an indent.

## For phase 2 (found in phase 1, not decided here)

- **Footnotes** (9, kept as `%` rows, not printed): 1:1 *b) scilicet regni Artaxerxis.* (on *ANNO*); 3:7 *c) vsque ad
  eum locum, secundum quem solium prætoris erat.*; 4:12 *d) sæpe.* (on *decies*); 5:14 *e) collato a populo cellæ
  nomine, vt solebat prætoribus conferri.* (on *prætorio*); 7:63 *f) Galaadita factus fuerat.* (on *in illorum nomen*);
  7:65 *g) Is erat Nehemias, vt sequenti capite declaratur.* (on *Atersatha*); 8:15 *h) hæc extra vrbem fieri iusserat
  Deus, Sed hic metuebantur hostes.* (on *vmbracula*); 10:31 *i) vide Deuteron, 15, 1.* (on *debitum*); 10:38 *k) vide
  Numer. 18, 8. et infra.* (on *Pontifex*).
- **Castellio's marks**: 9:7 *… Deus es, L. inquit Esdras, H. qui Abramum elegisti*: "said Ezra", not in the Hebrew or
  the Clementine Vulgate (*Tu ipse, Domine, solus*, 9:6); where Castellio took it is phase 2's (the Greek: not checked,
  Brenton's Nehemiah is not in `sources/parallel/lxx/`).
- **Asterisk without a footnote** (taken out, for the notes): 4:12 after *accolebant,*.
- **Misprints kept in the printed text** (for the draft fixes): 2:12 *homiminum*, 4:15 *hostibns*, 11:22 *fu. it*, 12:34
  *Semeia,. Ieremia*; accents printed: 3:18 *Henadadì*, 11:7 *Sàllus*, 12:32 *Osäia*, 7:55 *Barçoso* (a cedilla).
- **Names printed as one**: 11:8 *Gabbaisallais* (Gabbai, Sallai; 1750 the same).
- **Numbers against the Hebrew**: 7:19 *duo millia sexcenti septem* (2,607; the KJV and the Hebrew 2,067; 1750 the same).
- **Omissions noticed against the Hebrew** (1738 and 1750 alike): 4:13 has no "on the higher places"; 10:26 has no
  *Hanan* (*Achias, Anan, Malluchus*); 12:36 has no *Gilalai*.
- **Wording against 1750**: 5:14 *tricesimum* (1750 *trigesimum*), 9:11 *ac fisso* (1750 *scisso*), 7:43 *ex Cadmiele*
  (1750's OCR *et*), 11:15 *Semaias* (1750 *Semeias*), 13:13 *Phadaiæ ex Leuitis* (1750 without *ex*). The printed text
  keeps 1738 throughout.
