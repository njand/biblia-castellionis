# Psalms 1–150, phase 1: the transcription

*2026-12-02. Decision 85's phase 1 (PLAN.md §4), begun 2026-11-30 (Nathan: "Pull, then start the next set of
transcriptions"), read 2026-12-01/02. Gate: the printed text `text/orig/draft/PSA.usfm` approved →
`text/orig/PSA.usfm`. The readers' own notes, the briefs, the aligners' and checkers' reports, `STATUS.md` and the
merge script: `ps1-150-readers/`.*

**Decision:** approved for now (Nathan, 2026-12-02: "Yes, approve", after this summary, with its recommendations):
`text/orig/draft/PSA.usfm` moved to `text/orig/PSA.usfm` with
- the titles as `\d` (146, Psalm 151's notice among them);
- `\mt1 PSALMORVM`, `\mt2 LIBER I.` and `\ms PSALMORVM LIBER II.` (III., IIII., V.) before Psalms 42, 73, 90 and 107,
  as the pages print them (`\ms` new to the edition: `publish.parse` gives it to the chapter it stands before, and
  the site, EPUB, PDF (`\Pars`) and TXT set it, with a test);
- **Psalm 151** as `\c 151`: the notice its `\d`, the psalm in the seven verses proposed in point 3 (its drop-capital
  word *QVum* as *Quum*, as `orig.opening_word` sets every opening), on leaf 717 in `data/orig/Ps.pages.tsv`.

The draft `text/draft/PSA.usfm` still has the titles as `\v 0` and Psalm 151 inside 150:6. Phase 2 makes the same
changes there.


## For you

1. **Approve the printed text for now?** `text/orig/draft/PSA.usfm`: every word from the lines read on the page, on
   the KJV's numbering, every psalm the KJV's verse count (the titles, verse 0, not counted); the same words as the
   draft verse for verse; 150 paragraphs, one at each psalm's start (point 7). The footnotes are not printed (191,
   kept as `%` rows of the read lines for phase 2).
2. **The versification** (242 edits, `data/versification/Ps1-150.draft.edits.tsv`: 115 title, 91 split, 34 merge,
   2 range; applied to the draft and the printed text; decision 30's standing rule). Made by four aligners one after
   another (`ps1-150-readers/align-1.md` … `align-4.md`: 1–41, 42–72, 73–106, 107–150), each read verse by verse
   against the KJV and checked by Claude on both texts.
   - **Titles numbered as verse 1** (115 `title` edits): where 1738 follows the Hebrew and prints *1* beside a
     psalm's title, the title becomes verse 0 and the verses after it move up one, to the KJV's numbering. Where the
     title and the psalm's opening clause share verse 1, the edit splits the title off.
   - **Two ranges**, where no split keeps a KJV verse whole inside Castellio's sentence: **102:27–28** and
     **104:7–8** (`align-3.md`).
   - **Left as Castellio divides**, where one clause holds the end of one KJV verse and the start of the next:
     8:1–2, 18:43–45, 22:29–30, 30:6–7, 73:23–24 (the reasons in the aligners' reports).
3. **Psalm 151 and the notice before it.** After 150:6 *Halleluia.* the page prints, in italic, *Hactenus ex
   hebræo. Quod sequitur carmen, apud Græcos exstat, extra centum quinquaginta carminum numerum, et Dauidi
   adscribitur, quum singulari certamine cum Golia pugnasset.*, then the psalm itself (drop capital *QVum fratrum
   meorum infimus*, 18 lines, unnumbered, with note m) *scilicet Samuele.*). Both drafts now hold the notice and the
   psalm inside 150:6. **Recommended**: its own chapter `\c 151`, the notice as its title (`\d`, as Castellio's own
   words introducing it), and the psalm in seven verses after the Septuagint's (Brenton's Ps 151:1–7, in
   `sources/parallel/lxx/`), marked as not the KJV's; or the psalm left unnumbered as one paragraph; or moved to
   the Apocrypha. Which?
   - **The division proposed** (read against Brenton's Greek, 2026-12-02); each verse begins at a clear clause and
     the seven fall in order:
     1 *QVum fratrum meorum infimus, … pascerem mei patris oues,* · 2 *feci meis manibus instrumentum, …
     psalterium concinnaui.* · 3 *Quod quis meo Domino renuntiauit? ipse ipse Dominus exaudit.* · 4 *Ipse me suo
     misso nuntio, … suoque vnctorio inunxit oleo.* · 5 *Quumque mei fratres pulchri magnique forent, … Dominus.* ·
     6 *Ego ad congrediendum cum Palæstino illo processi: qui quum me per suos deastros exsecraretur,* · 7 *ego
     ipsius ense stricto, … ignominiam aboleui.*
   - **The notice**: Brenton's 151:1 opens with the Greek superscription (*Οὗτος ὁ ψαλμὸς ἰδιόγραφος εἰς Δαυὶδ, καὶ
     ἔξωθεν τοῦ ἀριθμοῦ, ὅτε ἐμονομάχησε τῷ Γολιάδ*), which Castellio's second sentence renders (*extra centum
     quinquaginta carminum numerum … cum Golia pugnasset*); *Hactenus ex hebræo.* is his own. So the notice is
     text, not an editor's note: as `\d` it keeps both, and verse 1 begins at *QVum*.
   - 1738 prints 151 unnumbered and with no *PSAL.* heading; `\c 151` is the edition's, and the KJV checks must
     allow it (the KJV has 150).
4. **Titles as verse 0**: 145 psalms have a title (30 printed unnumbered, 115 numbered 1 by 1738); kept as `\v 0`
   through the drafts and set as `\d` when the book is settled (PLAN.md §3). The *Halleluia* that heads Psalms
   106, 111–113, 135 and 146–150 is kept as a title (`align-3.md`, `align-4.md`), not as part of verse 1 (the KJV's 106:1 and the
   others begin "Praise ye the LORD"). **Accept?**
5. **The book's title**: leaf 647 prints ***PSALMORVM*** across the page in large capitals, ***LIBER I.*** below it
   (reader 01; not in the vote); Books II–V are headed ***PSALMORVM LIBER II.*** … across the pages before Psalms
   42, 73, 90 and 107. Recommended: the draft `\h Psalterium` as built (or *Psalmi*?), the printed text `\mt1
   PSALMORVM`, `\mt2 LIBER I.`, and the four later book headings as `\ms` before their psalms, as the pages print
   them. **Accept?**
6. **Selah**: the KJV has 71, the draft 65 *Sela* (compared verse by verse, 2026-12-02). No *Sela* in the draft at
   the KJV's **3:4, 60:4, 61:4, 66:4, 83:8, 88:10, 89:48**; 60:4 seen on the page by checker 1 (an asterisk in its
   place, taken out), 83:8, 88:10 and 89:48 noted by the readers; 3:4 (leaf 647, *exaudis:* then a space), 61:4 (674,
   *præsidio.*) and 66:4 (676, *cantabit,*) seen by Claude: no *Sela* printed. 1738 has one the KJV lacks, at
   **59:12** (673 col. 1, *quæ comminiscuntur. Sela.*, then 59:13 *… vltimas terras. Sela.*: both on the page, so
   not a split in the wrong place). Kept as printed; phase 2 may note them. (Looking at 66:4 found *cantabit,* with
   a clear comma, where the reader had a full stop: `merge.py` row 2600.)
7. **No paragraphs inside a psalm**: every reader checked each column's left edge and found no indent within a
   psalm; the 48 paragraphs the hOCR gave (lines beside the drop capitals, the titles' indented second lines) are
   not 1738's, so `orig --read-lines` takes none from the hOCR in the Psalms (`pipeline/orig.py`). Phase 2 lays out
   the poetry from the BSB (`\q`).

## How the lines were read

- **Leaves**: 1738 (archive.org `bibliasacraexseb01cast`) leaves **647–717** (pp. 575–645). The book begins on leaf 647
  under an ornament band with *PSALMORVM / LIBER I.*; Job ended on 646 and Proverbs begins on 718. Each psalm is
  headed *PSALMVS I.*, then *PSAL. II.* …, with an italic summary (taken off, as the chapter summaries), then the
  title in roman. Psalm 119's stanza headings (*Aleph.* … *Thau.*) are kept as `%` rows. Wikisource has the Psalms
  (1738) and 1750 has them; `TXT/1` has not.
- **Voted** with `python -m pipeline lines Ps 1-150 --leaves 647-717`: 6,287 lines; 2,985 words the OCR's alone, 992
  from 1750, 69 from Wikisource; 75 doubts, each read on the page by its reader. `ocrdraft.classify` was taught
  the psalm heading (*PSAL.* and its OCR spellings; the numeral's misreadings) and the catchword *PSAL.*.
- **Read** on the page by 24 readers (three leaves each), one at a time with the quota checked before each
  (2026-12-01 to 2026-12-02), each saving after every column; then four aligners and three checkers, one at a
  time.
- **Result**: `data/witnesses/read-1738/Ps1-150.tsv`, 6,461 rows: 150 psalm rows, 191 lettered footnotes and the
  signatures, catchwords and stanza headings as `%` rows. `Ps1-150.corrections.tsv`: 5,043 changed lines, 298
  added, 124 removed. **Lines the vote lost or misplaced, restored from the page**: among them 22:2's three lines
  (655), 31:10–11's five (659), 35:8–12's nine col. 1 lines joined to col. 0 (660), 101:2–3's two (694), six of
  686 col. 0's last lines, sixteen of 698 and 700 col. 1's lines glued onto col. 0, seven of 704 col. 1's, and on
  713–714 139:19–24, 140:11–14 and all of Psalm 141 (57 lines restored by reader 23). Headings the vote lost or
  mislabelled were set where the page prints them (`\c 1`–`\c 150` in order).

## Checked by Claude on the page

Every place the readers asked about that bears on a word or a stop, read by three checkers on the page images at
3–5× (`ps1-150-readers/check-1.md` … `check-3.md`), the decisive zooms seen by Claude. **Corrections** (`merge.py`
`FIXES`, seven): 10:3 *arrogantia,)* (a faint closing parenthesis, seen); note s) on 657 *tonitru,*; 37:38
*exitium.* (seen); 66:4 *cantabit,* (a clear comma, seen by Claude checking the Selahs); 74:17 *terminos;*; 119:149
***Vocem*** (the reader's *Vosem*: a round letter with the c's top and a blot below; 1738 sets ſ inside a word, never
a round s, so a c; seen); 145:13 *sæculorum:* (a colon). Both drafts rebuilt from the corrected lines (2026-12-02):
the printed text changed at exactly these places and at 17:1 *Ioua* (a capital on the page, lowered by
`orig.opening_word` with the tight *AVdi,Ioua,*; fixed). Reader 23's 57 restored lines (139:19–24, 140:11–14, all of
Psalm 141, 143's title) read again against the page: all as read. Note h on 707 and 716 (and 668's): the letter and
its call have a closed bowl like a *b*, where the run g, h, i wants *h*; kept as *h* for phase 2's notes. Reader 17's leaf 695 was read again line by line (96 rows,
every word and stop as read). Misprints confirmed and kept as printed: *Saulnm, carum, impictas, ibi, scelu!,
impiornm, concessissti, olca, eolumba, extraneo, vindicantes, laudissimi, vindieasti, Defieruntne, quicnmque*
(111:10), *qnum* (124:2), *sntentiam*, *arco et conta-/tabesco* (a note, *ta* twice), note p's *Psal. 125. 13*. 116:2 *eum*
(the vote *cum*), 17:1 *Ioua* (a capital on the page) and 137:4 *iouanum* (lower-case on the page) confirmed;
147:18 *fluit aqua* has no stop, and the speck after *suo* (149:4) is not one. Short-tailed points that can be read as a comma
or a full stop are kept as the readers wrote them.

## For phase 2 (found in phase 1, not decided here)

- **Footnotes**: 191, lettered in runs on each page, kept as `%` rows after their columns. Calls and letters that
  do not fit: 662 f printed e; 677 k without a call, l printed k; 680 r printed q; 668 h like b. Note e's Greek
  (*ἃ φημὶ nego.*): its first letter is blotted, one letter, so not the *οὔ* the sense wants.
- **Castellio's marks**: *G. … H.* 39 times (Psalm titles such as *G. Dauidis vatis et regis carmen. H.*); no *L.*
  marks. 1:0 *carmen.H.* has no space in the draft.
- **Drop capitals inside verse 1** where the title shares it, left in capitals by the vote (25:1 *AD*, 26:1, 28:1,
  35:1): the draft sets them; check in phase 2.
- **Split or unhyphenated words** kept as printed: 15:2–3 *ani|mo*, 22:21 *leo nis*, 89:21 *lacer|to* (no hyphen).
- *pergefio* is *expergefio* broken across a line (rows 164 and 886 read *sontes*).
