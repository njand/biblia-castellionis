# Song of Songs 1–8, phase 1: the transcription

*2026-12-03. Decision 85's phase 1 (PLAN.md §4), begun on Nathan's "Pull. Then start work on the next book." and
continued on "Yes, go ahead" and "Continue." Gate: the printed text `text/orig/draft/SNG.usfm` approved →
`text/orig/SNG.usfm`. The readers' rows and notes, Claude's page checks, the merge script and its overrides:
`data/witnesses/read-1738/partial/` (`Song-r1…r3.tsv`, `Song-*.notes.md`, `merge.py`, `fix.py`).*

**Decision:** approved for now (Nathan, 2026-12-03: "Yes, approve", after the summary below, with its recommendations: the versification (point 2), the title (point 3)); `text/orig/draft/SNG.usfm` moved to `text/orig/SNG.usfm`, its title set to `\mt1 CANTICVM CANTICORVM.` as the page prints it (`\h Canticum canticorum` kept).

## For you

1. **Approve the printed text for now?** `text/orig/draft/SNG.usfm`: every word comes from the lines read on the page,
   on the KJV's numbering. Every chapter has the KJV's verse count (117 verses), and the words match the draft verse
   for verse (`versify` checks: same words, KJV verse counts). It has ten paragraphs: each chapter's start, and 1738's
   own chapter openings at 2:2 (*QValis*) and 6:2 (*MEus*), which the versification leaves inside chapters 2 and 6
   (`data/decisions/Song.orig.tsv`). The footnotes are not printed (eight for the Song: *q, r* on 751, *a* 753, *t, u*
   754, *x, y, z* 755; kept as `%` rows of the read lines for phase 2). There are no *G.*, *L.* or *H.* marks.
2. **The versification** (19 edits, `data/versification/Song1-8.draft.edits.tsv`: 2 opens, 8 merges, 9 splits;
   applied to the draft and the printed text; decision 30's standing rule). Claude made them, reading every verse of
   both texts against the KJV. 1738 divides otherwise in every chapter but 3 and 8:
   - **Chapter openings moved**: 1738's 1:18 *Ego flos saronius* is the KJV's 2:1; its 5:17 *Quo iuit tuus amicus* is
     the KJV's 6:1.
   - **Merged**: 2:9 (*Similis … En is post nostrum*), 2:14 (*nam et voculam*), 5:2 (*Ego dormio* + *Aperi mihi*), 5:16
     (*Is amicus*, after the split below), 6:5 (*Auerte* + *Tuus capillus*), 6:13 (*Quid Sulamitham*).
   - **Split**: 2:12 *adparent humi*, 5:5 *surrexi ad aperiendum* (the participle *atque eo adfectu commota* stays
     with 5:4, whose "my bowels were moved" it renders), 5:16 *guttur suauissimum*, 7:9 *et tuum guttur* (1738 prints
     no number there), 7:13 *Mandragoræ*.
   - **Chapter 4, by sense**: the scan's gutter cuts every margin numeral of leaf 753's left column (reader 2; Claude
     on the full leaf: only the digits' right edges show), so its six splits (*Tui dentes*, *Dum adspirat*, *Mecum ex
     Libano, sponsa*, *Quanto formosiores*, *Fauo manant*, *Surge, aquilo*) are placed on the KJV's verse starts, each
     where a mark of a numeral shows. 1738's own numbering in 4:1–10 and 8:2–6 (also in the gutter) is unverified.
3. **The title**: leaf 751 prints, across both columns under Ecclesiastes' end, ***CANTICVM CAN-/TICORVM.*** (seen).
   Recommended, as for Ecclesiastes and the other books (`orig-titles.md`): the printed text gets `\mt1 CANTICVM
   CANTICORVM.`; the draft keeps `\h`, `\toc1`/`\toc2`, `\mt1 Canticum canticorum` (phase 2 decides the edition's
   title). **Accept?**
4. Nothing else waits on you in phase 1. Phase 2 has the footnotes, the modern spelling and the wording against
   1750.

## How the lines were read

- **Leaves**: 1738 (archive.org `bibliasacraexseb01cast`) leaves **751–755**. The book begins on leaf 751 col. 1
  under the title, with *CAPVT I.*, an italic summary (*Christi et piorum cœtus dialogus. Insectatores ecclesiæ
  domestici.*) and the drop capital of *CANTICVM musicum*; every chapter has a summary. None of these is text
  (decision 67). It ends on leaf 755 col. 1 with 8:14 *… per montes odo-/riferos.*; Wisdom begins on leaf 756.
- **Voted** with `python -m pipeline lines Song 1-8 --leaves 751-755`: 394 lines; 1,537 words from the OCR, 64 from
  1750, 30 from Wikisource, 185 unknown; 31 doubts. The vote found `\c` rows for chapters 1 and 4–8 only.
- **Read** on the page by three readers in parallel (sheets 1–10, 11–19, 20–28), then three checks on the full leaves
  (754 col. 0; 755; 753 col. 1) and Claude's own crops. **Result**: `data/witnesses/read-1738/Song1-8.tsv`, 399 rows,
  `\c 1`–`\c 8`; `Song1-8.corrections.tsv` records 310 changed lines, 15 added and 10 removed (the chapter headings
  and summaries the vote had kept, and a footnote's last word moved to its line).
- **Restored from the page**: `CAPVT II.` (head of 752 col. 0) and `\c 3` (752 col. 1); `\c 4`, which fell between
  readers 1 and 2; 2:17's last line *thrios.* (752 col. 0 l. 93, lost by the vote); 754 col. 0 ll. 64–65 and 73–81
  (6:5, 6:8–10a), which the OCR had run into col. 1's lines (reader 3, confirmed word for word by the 754 check);
  the book's last line *riferos.* put after 8:14's line.
- **Doubts the readers asked about, checked on the page** (all 31 vote doubts were read; the page agrees with the other
  witnesses at each, e.g. *amica*, *meus*, *florent*, *nec*, *sibi*, *eum*, *vittæ*, *tuus*, *dentes*, *darem*,
  *sini-/stra*, *enixa*, *mammulas*, *meæ*).

## Checked by Claude on the page

Each place below was cropped from the full leaf images at 2.5–3×.

- **5:16 *legans.*** and **7:13 *punicæ.***: a full stop each, before the capitals *Is* and *Illic*; the short tail
  under each is the spotting under other letters on those lines (Nathan's call on 5:16, 2026-12-03; 7:13 rechecked on
  it). The 753 and 755 checks had read commas.
- **Footnote y) *læderet.*** (755): the final *t* is clear at 2.5×; the 755 check had read *læderes*.
- **Footnote q) *meretrice, nam*** (751): lower-case *nam*.
- **Footnote letters *t)* and *u)*** (754 l. 83): a crossbar on the first, the second open at the top; *x) y) z)* follow
  on 755. The 755 check read *v) w)*: a doubt, recorded for phase 2.
- **Footnote p) *hac*** (751, Ecclesiastes' last note, kept with these lines): the first letter's bowl is filled with
  ink; it could be a misprinted *bac*. Kept *hac*.
- **The footnote marks in the text** (1:7 *q*, 1:14 *r*, 5:12 *a* at *quæ lacte*, *t*, *u*, *x* after *VTinam*, *y*
  before *despectui*, *z* before *mille*) are not written in the read lines, as in Ruth; reader 1 had written *q* and
  *r* into 1:7 and 1:14, taken out.

## Paragraphs

1738 sets the Song as running prose in two columns. The hOCR's indents give each chapter's opening; one line it read
as indented, 2:3 *Qualis malus*, is only set in to clear the tail of 2:2's drop capital (seen; `¶-`). 1738's chapter
openings at 2:2 and 6:2 stay paragraphs inside the KJV's chapters (`¶` at 2:2; 6:2 from its indent). Phase 2 lays out
the edition from the BSB.

## For phase 2 (found in phase 1, not decided here)

- The eight footnotes (above), and the doubtful *t) u)*.
- The draft's modern spelling shows `vj` for 1738's *ui* before a vowel in some words (1:2 *Dissuavjare*, *suavjo*,
  *suavjores*; 1:3 *suavjum*; 1:4 *conclavja*; 6:11 *fluvjaticas*; 8:1 *dissuavjarer*): `ocrdraft.modern` reading *ui* as *vi* with
  a consonantal *i*. To fix in `propose`, or in `modern` before it.
- 5:7 *multitiis* as printed; 8:6 *(feruor)* in italics and *iouano* in lower case, as printed.
