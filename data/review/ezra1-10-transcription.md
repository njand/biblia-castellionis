# Ezra 1–10, phase 1: the transcription

*2026-11-27. Decision 85's phase 1 (PLAN.md §4), begun 2026-11-26 after 2 Chronicles reached the end of phase 2, on
Nathan's "Keep working until the weekly quota has been exhausted" (1 Chronicles is being done on the other workstation).
Gate: the printed text `text/orig/draft/EZR.usfm` approved → `text/orig/EZR.usfm`. The readers' own notes, with
Claude's settlements at their head: `ezra1-10-transcription-readers.md`; their rows, the readers' and aligner's briefs
and reports, `STATUS.md` and the merge script: `ezra1-10-readers/`.*

**Decision:** approved for now (Nathan, 2026-11-28: "None, go ahead", after Claude's walk-through of the questions and its revision after the pull of the other workstation's 2026-11-28 work); `text/orig/draft/EZR.usfm` moved to `text/orig/EZR.usfm`, its title set to *Esdrae / Liber Primus* (*Primus*, since 1738 prints an *ESDRAE LIBER III* after Nehemiah). Point 2: no paragraph at 7:27. Point 4: 8:34 *ad numerum* (a hyphen after a whole word divides two words, as 1 Chr 21:16 *in Hierosolymam*) and 10:44 *liberos* (a line end with nothing printed is not a word space).

## For you

1. **Approve the printed text for now?** `text/orig/draft/EZR.usfm`: every word from the lines read on the page, on
   the KJV's numbering, 280 verse ids (the KJV's 280), the same words as the draft's verse for verse (4,322 words); 22
   paragraphs (each chapter's start and twelve of 1738's indents, the two where the hOCR and the readers differed
   checked on the page, below). Castellio's marks are printed as 1738 has them; the footnotes are not.
2. **The versification** (62 edits, `data/versification/Ezra1-10.draft.edits.tsv`: 31 split, 30 merge, 1 chapter;
   applied to the draft and the printed text; decision 30's standing rule). Made by one aligner (`ezra1-10-readers/
   align-1.md`), tested on both texts; the checks pass (the same words, the KJV's verse counts). Calls you may want to
   see:
   - **One chapter break moved**: 1738's ch. 7 ends with KJV 7:26; its 8:1–2 (*Gratias ago Iouæ …*, Ezra's thanks) are
     the KJV's 7:27–28, so ch. 8 opens at *Atque hi sunt*. The printed text has no paragraph at 7:27, where 1738's chapter began
     (as 2 Chronicles' moved chapters); say if you want one there.
   - **1738 divides otherwise**: ch. 2's list runs one or two verses behind the KJV in the middle (1738's 17 holds
     Bezai and Jorah, 25 Ramah and Michmas; re-cut so each family lands on its KJV verse); 1738 has no numeral at KJV
     4:16; its 7:1 holds the whole genealogy (KJV 7:1–5); KJV 10:1's last clause and 10:5's "And they sware" open
     1738's next verses.
   - **Left as Castellio divides** (one Latin sentence across two KJV verses, no clear place for the second): 2:68/69;
     4:9 keeps *Exemplar epistolæ, quam … miserunt*, the KJV's 4:11 "This is the copy of the letter", which Castellio
     moved up; 7:1 keeps *ad Aharonem pontificem* (KJV 7:5); 8:31's end inside 8:32's clause; list and speech
     introductions stay at their verse's end (1:8, 5:6, 5:14, 9:5).
3. **The title**: the drafts have the default *Esdras* (1738: *ESDRAE LIBER I.*, Nehemiah being *ESDRAE LIBER II.*).
   Recommended: `\h Esdræ I`, `\toc1 Esdræ Liber Prīmus`, `\toc2 Esdræ I`, `\mt1 Esdræ`, `\mt2 Liber Prīmus` (*Primus*
   rather than Kings' *Prior*, since the Apocrypha may bring further books of Esdras), the printed text *Esdrae / Liber
   Primus* unmarked, set on approval. **Or** *Liber Prior*, as *Rēgum*.
4. **8:34 *ad- / numerum***: the page prints a hyphen after the whole word *ad* at the line's end (leaf 536 col. 1,
   row 777; reader 03 at 6×), so `orig --read-lines` (which joins at a printed hyphen) gives *adnumerum*. Recommended:
   print *ad numerum* when the printed text is set in `text/orig/` (the hyphen is a printer's slip, not a word joined;
   as 2 Chronicles' *Solo mo*, point 5 there, the other way round). Likewise **10:44 *libe / ros*** (leaf 539 col. 1,
   row 1004: no hyphen printed, so the printed text has *libe ros*): recommended *liberos*. The draft's are fixed in
   phase 2.
5. Nothing else waits on you in phase 1. Phase 2 has the misprints, the two footnotes and two asterisks, Castellio's
   two *G.* … *H.* marks, and the wording (below).

## How the lines were read

- **Leaves**: 1738 (archive.org `bibliasacraexseb01cast`) leaves **529–539** (pp. 457–467). The book begins on leaf
  529 col. 0 line 30 under *ESDRAE LIBER I.* and *CAPVT I.* (drop capital *ANNO*); it ends on leaf 539 col. 1 line 41
  (*… quarum nonnullae liberos genuerant.*, *libe / ros* with no hyphen), above Nehemiah's title *ESDRAE LIBER II.*
  Wikisource has no Ezra and `TXT/1` none; 1750 was the only other voter.
- **Voted** with `python -m pipeline lines Ezra 1-10 --leaves 529-539`: 1,004 lines; 625 words the OCR's alone, 164
  from 1750; 0 doubts (one other witness). The vote found no `\c 4` (it read *CAPVT IIII.* as text, row 259).
- **Read** on the page by four readers (leaves 529–531, 532–534, 535–537, 538–539), two at a time, with the quota
  checked before each (2026-11-26); the aligner after them (2026-11-27).
- **Result**: `data/witnesses/read-1738/Ezra1-10.tsv`, 1,007 rows: 10 chapter rows, 2 lettered footnotes and the
  signatures and catchwords as `%` rows (13 `%` rows in all). `Ezra1-10.corrections.tsv`: 760 changed lines, 16 added,
  13 removed (the title, stray OCR from the heading, the last lines of chapter summaries, a running head). `\c 4` set at
  row 259 where the page's *CAPVT IIII.* stands; the vote's verse numbers placed again from 1738's margins throughout.
  Lines the OCR lost, restored: the first five lines of ch. 10 (*INterea dum flens Esdras … mulierum, puerorum
  frequentia.*); words the vote dropped restored at row 285 *eorum*, 364 *solymam*, 760 *Le-*; the vote's *Michaelis*
  (8:8) is the page's *Haccatanis*, its *Abana* the page's *Ahaua*.
- **Margins lost in the gutter**: 2:18–19, 4:16–24, 6:19–22, 8:34–36 (wholly), 10:23–31, and the first letters of about
  35 lines of leaf 537 col. 0: placed or supplied by slivers, the sequence, the sense and 1750 (which agrees on every
  one). The aligner put every verse at the KJV's start in any case.

## Checked by Claude on the page

Looked at on the reading sheets: row 11 *rex;* (1:2, a semicolon), row 520 *et* (6:16, the *t*'s top broken; the vote's
*er*), row 923 *Deo,gloriam* (10:11, a comma). No correction was needed; `merge.py` has no `FIXES`. The readers' other
asks (stops at rows 46, 235, 879; a stroke over row 319's *eiusque* and faint marks over 6:19–20's *pascha*, not
written; row 642 *dúbita-* with an acute, written; row 800's tight comma, written; a speck at 807, not written; 999
*Azarel*) are left as they read them at 6–10×.

## Paragraphs (checked 2026-11-27)

`orig --read-lines` took the paragraphs from the hOCR's indents; the readers list the indents they saw (twelve). They
agree but at two places, each seen on the page (`data/decisions/Ezra.orig.tsv`):
- **6:13 *Tum Thathanais*** (row 508) indented after the short line *pero.*: the hOCR missed it.
- **6:8 *ne opus intermittatur.*** (row 484) starts flush beside the margin 9: the hOCR took the numeral for an
  indent.

## For phase 2 (found in phase 1, not decided here)

- **Footnotes** (2, kept as `%` rows, not printed): 2:63 *d) qui ex Dei oraculo (adhibito Aharonis monili, in quo
  CLARITAS ET INTEGRITAS scriptum erat) sciscitaretur, an illi ex sacerdotum genere essent* (on *pontifex*, before
  *claritatis*: Urim and Thummim; no full stop printed); 9:8 *a) firmitatem et mansionem.* (on *palum*, printed under
  the other column).
- **Castellio's marks**: 8:5 *Ex G. Zathoe H.* and 8:10 *Ex G. Baani H.*: family names the Greek adds (Zattu,
  Bani) where the Hebrew has only "of the sons of Shechaniah", "of the sons of Shelomith".
- **Asterisks without a footnote** (taken out, for the notes): 6:2 after *Ecbatanis* (Achmetha), 7:6 after
  *eruditus,* (Ezra "a ready scribe").
- **Misprints kept in the printed text** (for the draft fixes): 6:13 *prætora* (1750 *prætor*); 8:34 *ad-numerum*
  (point 4).
- **Accents printed**: 7:26 *dúbitatione*.
- **Wording against 1750**: **5:3 *venerunt ad nos*** (1738, clear; 1750 *ad eos*, the KJV "came to them": the
  letter's "we" begins only at 5:4); 3:3 *ceterarum* (1750 *ceterorum*); 8:24 *vt Deo nostro submissi* (1750's OCR
  *et*); 2:57 *Thelmela* (1750 *Thelelma*); 7:1 *Eleazarum* (1750 *Elazarum*). The printed text keeps 1738 throughout.
- **Names printed two ways**: 10:22 *Elionais*, 10:27 *Elioenais*; 2:26 *Hajenses* with a *j*.
- **Omission noticed against the Hebrew** (1738 and 1750 alike): 6:3 has no words for "and let the foundations
  thereof be strongly laid".
