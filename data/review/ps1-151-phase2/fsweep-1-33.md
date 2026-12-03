# Psalms 1–33: every *f* word against 1573 (ſ read as f?)

*2026-12-02. Psalms 34 on were swept by r5–r22 in their ranges; 1–33 had only 22:21 and 26:11 looked at. Scripts in
the scratchpad `fsweep/` (`sweep.py`, `align.py`, `show.py`).*

**Checked:** 278 words containing *f* in `text/orig/PSA.usfm`, Psalms 1–33 (titles `\d` included). Each was set
against 1573's hOCR (canvases 375–384) at the same place, anchored on the words either side (242 found that way; the
other 36, where the hOCR splits or garbles the neighbours, found by hand or judged on sense), and each read for sense
with *s* in place of every *f* (*adser-*, *insect-*, *sit*, *se*, *suis*, *sines*, *sano*, *seris*, *sortis* …).
1573's OCR reads its own ſ as f throughout (*fuum*, *fibi*, *fint*), so its *f* proves nothing; but at no place does
1573's OCR show ſ, s or ss where 1738's read line has f, except the two below.

## Suspects

| Verse | Read line (`Ps1-150.tsv`) | 1573 (hOCR) | 1738 page | Verdict |
|---|---|---|---|---|
| 22:21 | leaf 655 col. 1 l. 96 *nis: adfere me a cornibus monoce-* | *aſſere* (canvas 381) | leaf 655: *adſere*: the second letter's stem has its nub on the left only, no bar to the right; compare *fratribus* two lines down (22:22), whose f's bar crosses the stem | **misread** (already confirmed by r3; seen again here) |
| 26:11 | leaf 657 col. 1 l. 56 *gero innocenter, adfere me, et* | *aſſere* (canvas 382) | leaf 657: *adſere*, no bar to the right; compare *refertæ* the line above (barred f) and *ſunt*, *miſerere* beside it (ſ) | **misread** (as STATUS records; seen again here) |
| 33:9 | leaf 660 col. 1 l. 62 *ipse dicit, id fit: quod iubet, ex-* | *fit* (canvas 384) | leaf 660: *fit*, the f's bar runs right into the *i* (the fi ligature); compare *ipſe* at the start of the same line, no bar | **printed f** (and *fit* is the sense: "it is done") |

No other f-word in 1–33 makes better sense with *s*; every *adf-* there besides 22:21 and 26:11 is *afficere*
(4:7 *adficis*, 18:20 *adfecit*, 21:3 *adfecisti*, 31:19 *adficis*, 32:10 *adficientur*; 1573 *aff-* each), and the
other look-alikes read rightly with f (7:16 *deferetur* "will come down", 20:2, 29:9 *fano*, 26:8 *fani*, 2:8 *fines*,
3:7 *feris*, 21:10 *fetum*, 28:1 *fiam*).

## Noticed on the way

- **10:12 *effer manum tuam*** (leaf 650 col. 1 l. 78): 1573 *affer* (canvas 377) and Wikisource *affer*; the 1738
  page prints *effer* (looked at: *e* then the barred *ff*). The read line is right for 1738; a 1738 change or slip
  against 1573, not an ſ/f matter. It is not in `../ps1-151-draft-fixes.md`; for whoever weighs 1738's slips (KJV
  "lift up thine hand" fits *effer*).
- Capitals: no proper name in 1–33 was seen capitalised in the read lines against a lower-case print (22:23 the read
  line has *israelitica* in lower case). Only the lines viewed above were looked at for this.
