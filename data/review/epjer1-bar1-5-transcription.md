# The Letter of Jeremiah and Baruch, phase 1: the transcription

*2026-12-13. Decision 85's phase 1 (PLAN.md §4), the next books of the Apocrypha after Sirach in 1738's order (decision 93).
The Letter is a book of its own before Baruch (decision 112). Gate: the printed texts → `text/orig/LJE.usfm`,
`text/orig/BAR.usfm`. **Approved by Nathan 2026-12-14** ("Approve, phase 2"; decision 113), moved to `text/orig/`. Readers' notes, brief and merge: `bar-epjer-readers/`.*

## Questions for you

1. **Approve the printed texts**: `text/orig/draft/LJE.usfm` (the Letter, 58 verses) and `text/orig/draft/BAR.usfm` (Baruch,
   136 verses in five chapters), in 1738's own numbering (decision 90; maps in phase 2). **Recommended**: approve.
2. **The Letter's title** (item 3): 1738 prints an italic *G. L.* on a line of its own above the title *Exemplum Epistolæ, quam
   Ieremias … in mandatis habebat.* The draft keeps it as a smaller title line, `\mt2 G. L.`, above `\mt1 Exemplum Epistolæ …`,
   as the page sets it (decision 58). What it means is for phase 2's notes search (Castellio's *L.* … *G.* elsewhere marks words
   from the Latin; here the letters stand alone, the other way round). **Recommended**: keep as set.
3. **Verse numbers placed where the scan hides 1738's margin, and line ends restored from 1750** (item 4). **Recommended**: keep
   them; a second copy of 1738 could confirm them later.

**Decision:** approved as recommended, items 1–3 (Nathan, 2026-12-14, "Approve, phase 2"; decision 113).

## What was done

1. **What was read.** 1738 leaves **938–945**. The Letter: 938 (from the top) to the upper half of 940, both columns; Baruch:
   940 below a band of ornaments (*BARVCHVS.*, *CAPVT I.*) to 945, where Ezekiel begins below Baruch's last verse (5:9 *ipse
   auctor est.*), after ornaments, with no FINIS. `pipeline lines EpJer 1 --leaves 938-940` (the Letter has no *CAPVT*:
   `ocrdraft.HEADLESS` takes its rows before Baruch's `\c 1`, under a `\c 1` of its own) voted 235 rows; `pipeline lines Bar 1-5
   --leaves 940-945` 463. Witnesses only 1738's OCR and 1750 (no Wikisource, no 1726): **0 doubts**, every line rested on the
   readers. Three readers read every line on the page in parallel (01 the Letter; 02 Baruch 940–942; 03 943–945);
   `bar-epjer-readers/merge.py` merged them: `data/witnesses/read-1738/EpJer1.tsv` **231 rows** (200 corrections listed),
   `Bar1-5.tsv` **477 rows** (401). Removed: the italic summaries (the Letter's and chapters 1, 2 and 4's; chapter 3's was not in the vote), running heads, a junk row.
   Added: the *G. L.* line, catchwords (*quum*, *sol*, *tis*, *prodi-*, *Domi-*, *nume-*), the signature *Iii*, footnotes the
   vote missed, and lines the vote ran from one column into the other (941 from row 74, ten lines; 944, three).
2. **The drafts.** `pipeline draft EpJer 1 --from-ocr`, `draft Bar 1-5 --from-ocr` → `text/draft/LJE.usfm`, `BAR.usfm` (for
   phase 2); `pipeline orig … --read-lines` → `text/orig/draft/LJE.usfm`, `BAR.usfm` and `data/orig/EpJer.pages.tsv`,
   `Bar.pages.tsv`. Verse runs complete, no gaps; each chapter one paragraph (the readers found no indent but the drop capitals).
   `orig --read-lines` now names a one-chapter span as `lines` does (`EpJer1`, not `EpJer1-1`).
3. **The Letter's title**: `\mt2 G. L.` / `\mt1 Exemplum Epistolæ, quam Ieremias ad abducendos Babylonem a Babyloniæ rege
   captiuos misit, vt eis exponeret, quæ a Deo in mandatis habebat.`, as 938 prints it (reader 01: *G. L.* italic on its own
   line, 1750 the same); `\h` *Jeremiae epistola* (the running head *IEREMIAE EPISTOLA.*). Baruch: `\mt1 BARVCHVS.` Castellio's
   marks inside the Letter: one pair, verse 33 *sunt L. istorum numina G. lignea* (the vote had lost the *G.*). None in Baruch.
4. **The numbering** (1738's margin, 1750's the same):
   - **The Letter 1–58** in one run, no gap or repeat; the Vulgate's Baruch 6 has 72 verses, the KJV 73. The uneven margin
     the brief expected was the gutter, hiding the tens on 939's left column (24–36, not 14–21). Placed from 1750's margin
     at a sentence start: 13–23 (938, the image's right edge), 31–32 (939, the gutter), 53–58 (940, the edge).
   - **Baruch**: chapter 1, 20 verses (the Vulgate 22; the same to 1:15, then 1738's 16–20 for the Vulgate's 16–22); 2, 35
     (= the Vulgate); 3, 36 (38); 4, 36 (37); 5, 9 (= 9). Placed from 1750: 1:5–10 (940's edge), 1:16–20 (941's gutter), 2:26–35
     (942, only the first digit shows), 4:18–33 (944's edge), 4:34–36 and 5:1–3 (945's gutter).
   - The vote's own numbers were mostly misplaced (chapter 3's three to five verses out); every number placed again.
   - Doubts on where a verse begins, each on a line with two sentence starts: the Letter 3 (*postea*, not *ad septem*), 20
     (*Quapropter*, not *Nam quod auro*); Baruch 1:15 (*Domini Dei nostri iustitia*, at the printer's wide space; the Vulgate
     earlier, at *atque ita dicetis*), 2:32 (*daboque*; 1750's numeral a line lower, perhaps *meque*), 3:4 (*et natorum*, at a
     wide space), 4:20 (*et meo*).
5. **Line ends restored.** The photograph cuts the line ends of 940's column 1 (both the Letter's end and Baruch 1) and of
   940's right column above; the readers restored them from traces, the sense and 1750 (same line breaks), each listed in
   `reader-01.md` and `reader-02.md`; 940 row 30's *a* and row 21's *et* are not visible at all.
6. **Footnotes** (lettered, as `%` rows in the read lines, calls taken out of the text): the Letter's *c) sæculum vocat decem
   annos.*, *d) simulacrorum.* (938), *a) tectorio.* (940's foot, under Baruch, its call in verse 57); Baruch's b) *Latinus legit,
   Sadei.* (1:1), c)–f) on 941–942, h), i), k), l), n), o) on 943–945 (o) *honorifice gestatos.* printed under Ezekiel, for 5:6;
   943's first printed *ff)* in call and note). For phase 2's notes search.
7. **Kept as printed** (decision 58): Baruch 1:4 *audientibns* (a turned u), *solemni-*, *coege-*; commas with no space
   (*principum,et*, *Domine,et* and others); 4:18 *berabit Vadite* with no stop (1750 a full stop); 4:30 *Bono es animo*;
   5:5 *Hierosolyma.* (1750 a comma); 5:4 *sempiterno*, its *t* barely inked; the Letter 43 *pendentes. inter* (a low point,
   perhaps a speck). 2:15's stray vertical rule left out.
8. **Edition history**: `docs/editions.md`, "The Letter of Jeremiah and Baruch in 1738".
