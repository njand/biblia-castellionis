# The Psalms in the printed text: readings corrected after its approval

*2026-12-03.* Found in phase 2 (the verse readers, the names reader, notes reader A and the three ſ/f sweeps,
`ps1-151-phase2/STATUS.md`, `fsweep-1-33.md`, `fsweep-34-89.md`, `fsweep-90-151.md`), after the printed text was approved
for now (2026-12-02), as Job's (`job-orig-fixes.md`). Each place was seen on 1738's page image by the reader who found it
and again by a second (a sweeper or Claude). Items 1–9 correct a phase 1 misreading: the read lines are corrected with
them (`ps1-150-readers/merge.py` `FIXES`, `data/witnesses/read-1738/Ps1-150.tsv`, 2026-12-03); the draft already reads
the right word (`ps1-151-draft-fixes.md` §1; items 1–4 added there 2026-12-03, after proofreader p1 found them missing). Items 10–11 follow the printed texts' convention for a drop capital. To
apply once accepted: `python -m pipeline review apply data/review/ps-orig-fixes.md --to text/orig/PSA.usfm --write`.

**Decision:** accept, all thirteen (Nathan, 2026-12-03, `ps1-151-edition.md` point 6: all twelve, and 77:8 too)

**A long ſ read as f** (on 1738's pages ſ has a nub on the left of the stem only; f's bar crosses the stem):

1. **22:21** *adfere* → *adsere*: leaf 655, col. 1, line 96; no bar right of the stem, against *fratribus* two lines
   down (22:22); 1573 *aſſere* (canvas 381); KJV "save me from the lion's mouth" (r3; `fsweep-1-33.md`). The printed
   text's *leo nis* is the page's line break with no hyphen, as printed.
    **Apply:** `Ps.22.21` la: `adfere me a cornibus` → `adsere me a cornibus`
2. **26:11** *adfere* → *adsere*: leaf 657, col. 1, line 56; against *refertæ* the line above (barred f); 1573 *aſſere*
   (canvas 382) (r4; `fsweep-1-33.md`).
    **Apply:** `Ps.26.11` la: `innocenter, adfere me` → `innocenter, adsere me`
3. **34:22** *Adferet* → *Adseret*: leaf 661, col. 0, line 64; 1573 *Aſſeret* (r5; `fsweep-34-89.md`). KJV "the LORD
   redeemeth the soul of his servants".
    **Apply:** `Ps.34.22` la: `Adferet suorum animam` → `Adseret suorum animam`
4. **78:45** *infecta* → *insecta*: leaf 683, col. 1, line 101; KJV "divers sorts of flies" (r11; `fsweep-34-89.md`).
    **Apply:** `Ps.78.45` la: `eis et infecta, quæ` → `eis et insecta, quæ`
5. **119:88** *conferua* → *conserua*: leaf 705, col. 1, line 110 (*confer-* / *ua me*); the letter as *deſero* at the
   start of that line, against the barred *fi* of *ficiunt* the line above; 1573 *conſerua me* (canvas 417);
   *conferua* is no verb (`fsweep-90-151.md`; draft fixes §1.16).
    **Apply:** `Ps.119.88` la: `clementia conferua me` → `clementia conserua me`
6. **142:5** *fortem* → *sortem*: leaf 714, col. 1, line 56; no bar right of the stem, against the *fi* of *fidu-* the
   line above (a soft scan); 1573 *ſortem* (canvas 423, the crop seen by Claude); KJV "my portion" (r22;
   `fsweep-90-151.md`; draft fixes §1.18).
    **Apply:** `Ps.142.5` la: `adpello fortem in` → `adpello sortem in`
7. **144:10** *adferas* → *adseras*: leaf 715, col. 0, line 50; the letter as *ſalutem* the line above, and *falſilo-*
   (144:11) shows the barred f and the ſ side by side; 1573 *aſſeras* (canvas 423); KJV "who delivereth David … from the
   hurtful sword" (r22; `fsweep-90-151.md`).
    **Apply:** `Ps.144.10` la: `noxio adferas gladio` → `noxio adseras gladio`

**Other misreadings**:

8. **72:14** *corum* → *eorum*: leaf 680, col. 0, line 4 (*et eo-*), the e's bar faint, seen by Claude at 5×; 1573
   *eorum*, 1750 *eo-|rum* (draft fixes §1.10).
    **Apply:** `Ps.72.14` la: `et corum sanguinem` → `et eorum sanguinem`
9. **114:1** *Iacobea* → *iacobea*: leaf 702, col. 0, line 19: a dotted *i* at x-height beside the capitals of
   *Iudæi*, *Israelitæ* (r17, zoomed). The edition capitalizes it (the names reader's capital rule).
    **Apply:** `Ps.114.1` la: `quum Iacobea domus` → `quum iacobea domus`

**A stop** (added 2026-12-03):

12. **32:8** *ostendam.* → *ostendam,*: leaf 660, col. 0, line 26: the mark has a tail curving down to the left below
   the baseline, the shape of the comma on the line above (proofreader p1, zoomed; r4 had doubted the point). The
   sentence runs on (*vobis oculo meo consulens*); 1573 has no stop to settle it (r4). The read line (reader row 1176)
   is corrected with it.
    **Apply:** `Ps.32.8` la: `ostendam. vobis oculo` → `ostendam, vobis oculo`

**A drop capital's next letter** (r21): leaves 710 and 711 print the psalm's first word as a drop capital *O* and the
next word with a capital, the printer's habit after a drop capital (as *MEmento* 132:1, which the printed text writes
*Memento*: `orig.opening_word` lowers the letters after a drop capital in the first word only). The read lines keep the
page; the printed text, like the draft, carried the capital. A grep of every verse 1 in `text/orig/PSA.usfm` for a
short first word followed by a capital found only these two (Claude, 2026-12-02).

10. **133:1** *O Quam* → *O quam*.
    **Apply:** `Ps.133.1` la: `O Quam suaue` → `O quam suaue`
11. **134:1** *O Collaudate* → *O collaudate*.
    **Apply:** `Ps.134.1` la: `O Collaudate Iouam` → `O collaudate Iouam`

**A long *ſ* by sense** (Nathan, 2026-12-03, `ps1-151-edition.md` point 6: "Yes, correct it"):

13. **77:8** *Defieruntne* → *Desieruntne*: the read line 682/1/54–55 has *De-* / *fieruntne*. At this scan's
   resolution the letter cannot be told from the *f* of *finita* the line above (Claude at 6×, the 34–89 sweeper at 8×).
   *defieruntne* is no word; 1573 *deſierúntne* (canvas 400, its hOCR keeps the ſ); *desieruntne* (*desino*) is the KJV's
   "doth his promise fail". Corrected by sense, on Nathan's judgement; the read line (reader row 3194) with it.
    **Apply:** `Ps.77.8` la: `Defieruntne eius promissa` → `Desieruntne eius promissa`

**Not proposed:**

- **119:83's footnote d)** (leaf 705) prints *arco et conta-* / *tabesco.*: the doubled *ta* is the printer's, and
  *arco* likely (the small type is smudged), both misprints against 1573's *areo … contabesco*. The read line matches
  the page; footnotes are not in the printed text. Nothing to do.
- **647/1/81** `% crepati,`: not a footnote but the last word of Psalm 4's summary (*Principes Israelis increpati.*;
  notes reader A, seen on leaf 647). The read line's text is right; only its `%` mark is wrong. Not in the printed
  text; left for whoever next touches the read lines' summaries.
- **714, col. 0**: the first 29 lines (141:1–10) are numbered 900–928 in `Ps1-150.tsv`, a range otherwise used for
  footnotes, and about 80 more text lines on other leaves (698, 713 …) are numbered 900+ (the 90–151 sweeper). The
  printed text has these verses; the numbering is phase 1's vote's, to look at when the read lines are next rebuilt.
