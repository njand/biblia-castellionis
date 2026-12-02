# Proverbs 1–31, phase 1: the transcription

*2026-12-02. Decision 85's phase 1 (PLAN.md §4), begun 2026-12-01 on Nathan's "Another workstation is currently
working on Psalms. Start work on the next book.", continued on "Continue now, and go until you think the next run will
send you past 95%. Then wait for the quota reset, and resume then" and "Continue now." Gate: the printed text
`text/orig/draft/PRO.usfm` approved → `text/orig/PRO.usfm`. The readers' own notes, with Claude's settlements at their
head: `prov1-31-transcription-readers.md`; their rows, the readers' and aligners' briefs and reports, `STATUS.md` and
the merge script: `prov1-31-readers/`.*

**Decision:** approved for now (Nathan, 2026-12-02: "Yes, approve", after the summary above, with its recommendations: the versification calls (point 2), the title as recommended (point 3)); `text/orig/draft/PRO.usfm` moved to `text/orig/PRO.usfm`, its title set to `\h Proverbia`, `\mt1 SOLOMONIS PROVERBIA`, as the page prints it (the word joined across the line break).

## For you

1. **Approve the printed text for now?** `text/orig/draft/PRO.usfm`: every word comes from the lines read on the page,
   on the KJV's numbering. Every chapter has the KJV's verse count (915 verses), and the words match the draft verse
   for verse (`versify` checks: same words, KJV verse counts). It has 36 paragraphs: each chapter's start, and the four
   headings with the drop capitals after them (below). The footnotes are not printed (206, kept as `%` rows of the read
   lines for phase 2). Castellio's *G.*, *L.* and *H.* marks are kept as printed.
2. **The versification** (56 edits, `data/versification/Prov1-31.draft.edits.tsv`: 22 split, 34 merge; applied to
   the draft and the printed text; decision 30's standing rule). Two aligners made them one after another
   (`prov1-31-readers/align-1.md`, `align-2.md`). Each tested the edits on both texts and read every verse against the
   KJV. The checks pass. Calls you may want to see:
   - **Castellio's Greek additions**: 1738 numbers them as verses of their own. Under your rule for Esther (option
     (a), 2026-11-28), each stays where Castellio set it, inside the KJV verse it follows, by a merge; none is
     `absent` and none has a number of its own. All sixteen are listed below (they render the Septuagint, read
     against Brenton's Greek).
   - **1738 divides otherwise** in chapters 1, 2, 4, 6–9, 17, 22–27, 30 and 31. Each verse was split where the
     KJV verse's words begin, or merged where the KJV has no break. Chapters 30–31 shift most: 1738's 30:2 is the
     KJV's 1b–2 (*Ait vir Ithieli* stays in verse 1, *equidem sum* begins verse 2), and 1738's 31:6 is the KJV's 6–7.
   - **Splits inside one of Castellio's sentences**, where the KJV verse's words begin a clause of their own: 2:18–19,
     4:3–4, 6:3–4, 6:22–23, 7:8–9, 7:21–22, 8:30–31, 9:13–14, 9:15–16, 22:26–27, 24:33–34, 26:18–19, 30:1–2,
     30:15–16, 30:18–19, 30:22–23, 31:6–7.
   - **KJV verses 1738 never numbered**, now given a number by a split: 7:20 (*ferens secum*), 9:14 (*sedet pro
     foribus*), 9:16 (the parenthesis *(qui incautus …)*), 24:23 (the heading *Hæc quoqué sunt sapientum.*).
   - **Left as Castellio divides** (`align-1.md`): 1:20–21, where *apud frequentiores turbas* (KJV 21a "in the chief
     place of concourse") hangs on 20's *edens* and has no verb of its own; and 8:2–3, where *adstans apud portas*
     is one participle phrase holding KJV 2's "she standeth" and KJV 3's "at the gates".
   - **Closing *H.* marks** stand at the start of the next KJV verse, before its first words, because 1738 prints them
     there: 3:29, 4:11 (*Nam H. per*), 6:9, 6:12, 9:13, 17:17, 25:11 (*H,*), 27:22. They stay as printed.
3. **The title**: the page prints ***SOLOMONIS PRO-/VERBIA*** under the head rule of leaf 718, with no stop (seen).
   Recommended, as for the other books: the draft keeps `\h Proverbia`, `\toc1`/`\toc2 Proverbia`, `\mt1 Proverbia`
   as built (macrons come in phase 2). The printed text gets `\mt1 SOLOMONIS PROVERBIA`, the word joined across the
   line break (2026-11-28, `orig-titles.md`). **Accept?**
4. Nothing else waits on you in phase 1. Phase 2 has the misprints, the 206 footnotes, the asterisk at 24:16 and the
   wording against 1750 (below).

### Castellio's additions (each inside the KJV verse it follows)

| 1738 | First words, marks | Now in KJV | Septuagint (Brenton) |
|---|---|---|---|
| 3:28 (inside) | *G. nescis enim, … crastina pariet.*; *H.* opens 3:29 | 3:28 | 3:28 end |
| 4:10 (inside) | *G. ut multas habeas vivendi vias.*; *H.* inside 4:11 | 4:10 | 4:10 end |
| 4:28–29 | *G. L. Dextras enim vias novit Deus … H.* | 4:27 | 4:27a–b (the Vulgate too) |
| 6:9–12 | *G. Aut apem adi …*; *H.* opens 6:9 | 6:8 | 6:8a–c |
| 6:16 | *G. L. Sin autem impiger fueris …*; *H.* opens 6:12 | 6:11 | 6:11a (the Vulgate too) |
| 9:6 (inside) | *G. aeternumque regnabitis, … H.* | 9:6 | 9:6 |
| 9:12 (inside)–14 | *G. Filius eruditus sapiens erit …*; *H.* opens 9:13 | 9:12 | 10:4a, then 9:12a–c |
| 9:18 (inside)–20 | *G. Verum resili … H.* | 9:18 | 9:18a–d |
| 17:17 | *G. L. Qui altam facit domum suam …*; *H.* opens 17:17 | 17:16 | 17:16a |
| 22:10 | *G. L.* … *H.* | 22:9 | 22:9a |
| 23:31 | *G. Nolite vino inebriari … H.* (an *H. … G.* inside it) | 23:30 | end of 23:30 |
| 24:16 (inside) | *G. L. in die H.* | 24:16 | neither Brenton nor the Clementine Vulgate has *in die* there |
| 24:23–26 | *G. Præcepta seruans filius …* | 24:22 | 24:22a–e |
| 25:11 | *G. L. Gratia et amicitia defendunt …*; *H,* opens 25:11 | 25:10 | 25:10a |
| 25:24 | *G. L. Vt tinea pannum …* (no *H.* read after it) | 25:22 | 25:20a (the Vulgate's 25:20 too); Castellio set it after KJV 22, and it stays there |
| 27:23 | *G. L.* …; *H.* opens 27:22 | 27:21 | 27:21a |

## How the lines were read

- **Leaves**: 1738 (archive.org `bibliasacraexseb01cast`) leaves **718–741**. The book begins on leaf 718 col. 0
  under the head rule with the title *SOLOMONIS PRO-/VERBIA*, then *CAPVT I.* and its italic summary. Chapters 11–31
  have no summaries. The book ends on leaf 741 with 31:31 *… in curiis sua laudent opera.*, then the catchword
  *ECCLE-*. Leaf 742 is Ecclesiastes. Neither Wikisource nor `TXT/1` has Proverbs, so 1750 was the only other witness.
- **Voted** with `python -m pipeline lines Prov 1-31 --leaves 718-741`: 1,984 lines; 7,762 words came from the OCR
  alone, 233 from 1750, and 947 were unknown; there were no doubts, since only one other witness voted. The vote
  found no `\c 22` or `\c 23`, labelled row 1316 `\c 21`, and took leaf 736's catchword *CAPVT* for a second `\c 26`.
  The readers set all 31 chapters where the page's *CAPVT* stands.
- **Read** on the page by eight readers (three leaves each), two at a time with the quota checked before each
  (2026-12-01 to 2026-12-02), each saving after every column. Then two aligners worked, one at a time.
- **Result**: `data/witnesses/read-1738/Prov1-31.tsv`, 2,300 rows: 31 chapter rows; 206 footnotes (205 lettered
  a)–z) in runs on each page, and one *(u)* on 738); and the signatures and catchwords as `%` rows.
  `Prov1-31.corrections.tsv` records 1,642 changed lines, 324 added and 8 removed. **Lines the OCR lost, restored from
  the page**: most chapters' opening verses under the *CAPVT* headings (11:1–4, 13:1–8, 14:1–3, 15:1–8, 16:1–2,
  17:1–9, 18:1–2, 19:1, 20:1–2, 21:1, 22:1–5, 24:1, 25:1, 27:1–2, 28:1–2, 29:1–9, and the 30:1 and 31:1 headings);
  nine lines of 726 col. 0; and four lines of 719 col. 1 that the vote had joined to col. 0. The vote's verse numbers
  were placed again from 1738's margins throughout.
- **Margins lost in the gutter or misprinted**: 16:12–21, 19:11, 25:14–30, 26:10–20 and 31:5–16 were placed by
  fragments, the sequence, the sense and 1750's margins. Misprinted margins: *26* for 27 at 12:27, *72* for 27 at
  22:27, and a second *5* at 24:6 (1738's numbering). The aligners then moved every verse to the KJV's starts.
- **Signatures**: *Ss 4* (719), *Ss 5* (721), *Tt* (729), *Tt 2* (731), *Tt 3* (733), and **735 signed *Tt 3* again**
  (for *Tt 4*), as printed.

## Checked by Claude on the page

Every place the readers asked about that bears on a word or a stop was cut out of the page images at 2–3× and 4–6×,
beside sure stops and commas on the same column (`prov1-31-transcription-readers.md`, its head). **One correction**
(`merge.py` `FIXES`): 4:27 *maleficio,* is a comma, its tail dropping below the line (the reader had a full stop).
Everything else stays as the readers read it, among them: *multornm* (7:26); *serinam* (12:27, a long s, no
crossbar); *quoqué* (24:23, a clear acute); *sundæ* (26:8); the hooked full stops (*mortem.*, *canities.*,
*reprimit.*, *familias.*), told apart from this type's heavy commas; *rex* with no stop (30:31). The marks over
*iusti-* (11:18) and *participare* (16:19) are a damaged dot and a hairline, not accents.

## Paragraphs (checked 2026-12-02)

1738 sets Proverbs as running prose in two columns, each proverb run on. Inside the chapters the only paragraphs are
the four headings, each on its own line or lines, with a drop capital after it (seen on leaves 735, 736, 739–740):

- **24:23** *Hæc quoqué sunt sapientum.* is set in by itself, then *HAbere personarum rationem* opens with a drop
  capital (1738's 24:27, now inside KJV 24:23);
- **25:1** *Hæ quoque sunt Solomonis sententiæ …* (a hanging indent), then **25:2** *DEo rem celare*;
- **30:1** *Dicta Aguris Iacæ filii, oraculum.* at the foot of leaf 739, then *AIt vir Ithieli* opening leaf 740
  (inside KJV 30:1);
- **31:1** *Dicta Lamuelis regis, quo oraculo eum sua mater erudiuit.* (a hanging indent), then **31:2** *QVid, mi
  gnate?*.

`orig --read-lines` took four paragraphs from the hOCR that are not 1738's: 3:29 and 3:31 (flush), 17:16's
addition *G. L. Qui altam* (flush), and 25:2's *regibus rem scrutari* (the second line beside the drop capital D).
`data/decisions/Prov.orig.tsv` sets the paragraphs after the headings at 24:23 (*HAbere*), 25:2, 30:1 (*AIt*) and 31:2,
and takes those four out. Phase 2 lays out the poetry from the BSB (`\q`), since 1738 gives no lines to follow.

## For phase 2 (found in phase 1, not decided here)

- **Footnotes**: 206, kept as `%` rows after their columns (the readers name the word each hangs on). Among the
  battered or odd ones: *frangiturr* (q, 736), *pnniat* (s, 736), *tire* (y, 737), *consnmuntur* (o, 738); *Lege autem Nereum Gr.
  et Lat. non Nir.* (c, 732), as printed. The acrostic of 31:10–31 is unmarked except for note u.
- **Asterisk without a footnote** (taken out, for the notes): 24:16 before *Nam licet septies*.
- **Misprints kept in the printed text** (for the draft's fixes): 7:26 *multornm*, 10:4 *re missa* (1750
  *remissa*), 12:27 *serinam* (for *ferinam*), 13:4 *adpetitus?* (1750's OCR a colon), 26:8 *sundæ* (for
  *fundæ*), 27:11 *mi filii*, 27:14 *surrrexit*. Accent printed: 24:23 *quoqué*.
- **Odd against the sense, but 1750 agrees**: 1:18 *insidentes* (*insidiantes*?), 1:23 *quæ vos adflabo* (*qua*?).
- **Wording against 1750** (1738 kept throughout; 1750 read in its OCR): 9:18 *vt alienam aquam* (1750 *in*), 13:23
  *sunt, quæ inique* (*qui*), 24:22 *ei quisquis traditur* (*et*), 28:8 *benefico* (*beneficio*), 31:5 *ne potus*
  (*potius*). Each 1750 reading may be its OCR.
- **Omissions against the Hebrew**: the readers' verse-by-verse checks against the BSB and KJV found none.
