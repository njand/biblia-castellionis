# Ecclesiastes 1–12: 1738's slips taken out of the draft

*2026-12-03, phase 2, as `prov1-31-draft-fixes.md`. The draft (`text/draft/ECC.usfm`) was built from the lines read on
the page, so 1738's printing slips came through into the edition's starting text. The printed text
(`text/orig/ECC.usfm`) keeps them all (decision 58); the edition reads the words Castellio meant. Each slip was read on
the page in phase 1 (`eccl1-12-transcription.md`, § For phase 2) and is checked here against **1573** (Basel, Perna;
MDZ bsb10141277, Ecclesiastes on canvases 440–445, their hOCR fetched to `sources/mdz-1573/`, and a page crop where the
hOCR was unclear) and 1750's OCR. Ecclesiastes has no *G.*, *L.* or *H.* marks to drop.*

*Checked and needing no fix (1573 prints as 1738): 1:6 *abit* (1750 and Wikisource *abiit*; canvas 440 *abit ad
Auſtrum*), 1:9 *nec est quidquam* (1750 and Wikisource without *est*; 1573 *nec eſt quicquam*), 2:21 *scientia*
(1750 lacks it; 1573 *cum ſapientia, ſcientia officioq;*), 7:2 *insinuat* (1750 *insinuet*; 1573 *inſinuat*), 8:17
*inveniat* (1750 *inuenit*; 1573 *inueniat*). 10:8 *saepem* is Gaffiot's *sæpes* (1573 *ſepem*, 1750 *sepem*), not a
slip. 11:2 *In terris*'s capital is the layout's (the verse readers').*

**Applied to the draft** (§1) under decision 30's standing rule; §5 on Nathan's word (2026-12-03).

## 1. Printing slips (2 items) and a u/v slip of the draft (1)

**Decision:** accept (Claude, under the standing rule of decision 30, 2026-12-03)

1. **6:12** *transsigit* → *transigit*: 1738 prints a round *s* and then a long *ſ* (reader 02, row 417; seen by Claude
   at 2.5×), a doubled letter; 1573 *tranſigit* (canvas 443, hOCR); 1750's OCR *tranfigit*.
    **Apply:** `Eccl.6.12` la: `umbrae ritu transsigit?` → `umbrae ritu transigit?`
2. **10:8** *angui* → *anguis*: 1738 shows no final *s* (leaf 749, column 1, line 75; seen by Claude at 4–7×,
   `eccl1-12-transcription.md` point 4); 1573 *eum mordebit anguis.* (canvas 444, search API and hOCR), 1750 *anguis.*;
   the nominative is the verb's subject (KJV "a serpent shall bite him").
    **Apply:** `Eccl.10.8` la: `eum mordebit angui.` → `eum mordebit anguis.`

3. **9:11** *interuenire* → *intervenire*: not 1738's slip but the draft's: its u/v conversion left 1738's *interuenire*
   (the printed text keeps it, as printed) unconverted (verse reader r2, `eccl1-12-phase2/r2.md`). Applied by hand
   (the item numbers restart in §5, so `review apply --items` would take §5's item 1 with it).
    **Apply:** `Eccl.9.11` la: `fortunam omnibus interuenire.` → `fortunam omnibus intervenire.`

## 5. One word 1738 prints otherwise than 1573 (for Nathan: `eccl1-12-edition.md`)

**Decision:** accept (Nathan, 2026-12-03: "Add 10:17's note too", answering "Settle Ecclesiastes with the summary's recommendations?")

The printed text keeps 1738's word either way. Recommended: the draft follows 1573 where 1750 agrees with it, as the
edition did for Job, Ezra, Nehemiah and Proverbs (9:18 *in alienam*).

1. **5:12** *sive paruum sive multum comederit* → *sive parum sive multum*: 1738's *paruum* is clear (reader 02, row
   343; seen by Claude at 2.5×), a good word (*parvum*, "a little"), so not a slip by its look; 1573 *ſiue parum ſiue
   multũ comederit* (canvas 442, seen on the page image, with its margin gloss *nam labor cibum conficit quamuis
   copiosum*), 1750 *siue parum*. The adverb *parum* answers *multum* as the Hebrew's מְעַט וְאִם־הַרְבֵּה ("little or
   much").
    **Apply:** `Eccl.5.12` la: `sive parvum sive multum` → `sive parum sive multum`
