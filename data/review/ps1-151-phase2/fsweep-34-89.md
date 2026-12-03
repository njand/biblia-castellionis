# Psalms 34–89: every *f* word against 1573 (ſ read as f?)

*2026-12-02. Done (the whole range). Scripts in the scratchpad `fsweep34/` (`sweep34.py`, `verse_align.py`,
`fpos.py`, `crop.py`, `zoom.py`), adapted from `fsweep/`.*

**Checked:** 549 words containing *f* in `text/orig/PSA.usfm`, Psalms 34–89 (titles `\d` included). Each was set
against 1573's hOCR (canvases 384–407) at the same place: 459 anchored on the words either side, 90 more by placing
the whole verse in 1573's stream and aligning word by word. For 519 of the 549 1573's word at that place was found;
for 30 (where the hOCR splits or garbles the neighbours, or the anchor caught the wrong place: 34:7 *defendit*,
34:13 *fraudulenter*, 34:20 *frangatur*, 37:15 *frangentur*, 39:10 *Aufer*, *deficio*, 40:2 *confirmans*, 40:13
*festina*, 41:2 *felix*, 58:3 *falsiloqui*, 64:2 *maleficorum*, 65:5 *fiducia*, 68:17 and 68:24 *fano*, 68:19
*munificus*, 68:29 *adferent*, 69:30 *magnificans*, 70:1 *festina*, 71:1 *confido*, 71:5 *fiducia*, 71:12 *festina*,
72:10 *adferent*, 73:28 *fiduciam*, 75:5 *præfracta*, 76:9 *defendendos*, 78:37 *fideles*, 82:6 *filios*, 88:6
*profundæ*, 88:15 *perfero*, 89:21 *confirmabo*) the word was judged on sense alone (none of them gives a Latin word,
or any sense, with *s*), and 68:29 and 72:10 on the page. A letter-by-letter comparison (`fpos.py`) found no place
where 1573's word has ſ or s against 1738's f (four hits, all wrong alignments). 1573's OCR mostly reads its own ſ as f
(34:22 *Afferet* where r5 saw *Aſſeret* on the image; 78:45 *infecta*), so its f proves little; sense was the main test.
Every word was read with *s* for each *f*, and every *s*-form that is a word in the settled text was looked at
(*adser-*, *sui*, *salsum*, *sanum*, *seram*, *sero*, *ser*, *secundas*, *sumus*, *sama*, *sontem*/*sontes*, *seris*,
*insecta*, *sines*/*sinem*, *sidus*, *considentes*, *surem*).

Wikisource's Psalms (`data/witnesses/wikisource/Ps.tsv`) stop at Psalm 20: no witness here.

## Suspects

| Verse | Read line (`Ps1-150.tsv`) | 1573 (hOCR) | 1738 page | Verdict |
|---|---|---|---|---|
| 34:22 | leaf 661 col. 0 l. 64 *storum inimici. #23 Adferet suorum* | *Afferet* (canvas 385; r5 saw *Aſſeret* on the image) | *Adſeret*: nub on the left only, no bar to the right, as *ſuorum* beside it | **misread** (r5's finding, seen again) |
| 55:20 | leaf 671 col. 1 l. 77–78 *manus ad-* / *fert, qui erant* | *affert* (canvas 392) | *fert*: bar crossing the stem into the *e* | **printed f** (r8; *manus adferre*) |
| 68:29 | leaf 677 col. 1 l. 79 *reges adferent.* | not found by the script | bar runs right from the stem into the *e*; compare 34:22's *Adſeret*, no bar | **printed f** (r9; "kings shall bring presents") |
| 72:10 | leaf 679 col. 1 l. 102 *stipendium adfe-* | *afferent* (r10) | *adfe-*: bar to the right of the stem | **printed f** (r10) |
| 76:11 | leaf 682 col. 0 l. 24 *adferte munera terribili.* | *afferte* (r11) | barred on both sides of the stem | **printed f** (r11; "bring presents") |
| 77:8 | leaf 682 col. 1 l. 54–55 *#10 De-* / *fieruntne eius promissa* | *deſierúntne* (canvas 400) | at 8× the first letter of l. 55 has the left nub and its hook runs over the *i* (no dot); no bar to the right is visible, but the stem nearly touches the *i*. *finita* in l. 54 (fi ligature, bar faint) looks much the same: **not to be told at this scan**, as Claude and r11 found | *defieruntne* is no Latin word; *desieruntne* (*desino*: "is his promise come to an end?", KJV "doth his promise fail") is the only reading: **ſ by sense**. Whether the printed text should have *Desieruntne* is for Claude/Nathan (the draft already has it) |
| 78:45 | leaf 683 col. 1 l. 101 *serat eis et infecta, quæ eos con-* | *infecta* (canvas 401; OCR f for ſ) | *inſecta*: no bar, as *ſerat* at the start of the line | **misread** (r11's finding, seen again) |
| 89:37 | leaf 689 col. 1 l. 107 *stis fidus in æthere. Sela.* | *fi … dus* (split by *ſcilicet*, canvas 405) | *fidus*: the fi ligature, its bar into the *i*; compare *ſtis* at the line's start, nub left only | **printed f** (*testis fidus*, "faithful witness") |

Also looked at on the page, all barred f: 37:25 *Puer fui* (leaf 663 col. 0 l. 27; *ſenui* beside it unbarred), 40:6
*fertum* (664/1/88; the cake offering, "sacrifice and offering"), 65:10 *fecundas* (675/1/89; 1573 *fœcundas*), 87:7
*fontes ſunt* (688/0/22). The rest read rightly with f by sense and by 1573's word: 35:19 *falso*, 41:6 *falsum*, 42:4,
48:9, 55:14, 63:2, 68:17, 68:24, 79:1 *fano/fanum*, 50:18 *furem*, 55:12 *feram*, 59:9 *acceptas fero*, 60:11 *Fer*,
68:2 *fumus*, 72:3 *Ferent*, 72:17 *ferentes*, 72:17 *fama*, 74:15 *fontem*, 74:19 and 80:13 *feris*, 78:54 *fines*,
80:4 *finem*, 40:3 *confidentes* ("shall trust in the LORD"), 78:40 *facesserunt*, 71:9 *effetum* (1573 *effœtum*).
Every *adf-* other than the five *adfer-* above is *afficere*, *affligere*, *affluere*, *affulgere* or *affatim*
(1573 *aff-* where found): 38:6 *Adfligor*, 34:18 *adflictos*, 35:13 *adflictabam*, 62:8 *adfectus*, 66:11
*adfecisti*, 80:1 *adfulge*, 89:51 *adficiant* and the rest.

**No new misreadings in 34–89.** The two found here (34:22, 78:45) were already confirmed by r5 and r11.

## Noticed on the way (not swept)

- 55:20: the page prints footnote mark q) after *adfert,* (671/1/78); the read line has no mark, as the read lines'
  convention is (r8 recorded it: footnote q) *mihi.*).
- 76:9: 1573's *ad euertendos funditus* (canvas 399) is 74:3, not 76:9; the script's anchor caught it. No variant.
- 38:6: 1573's hOCR has the running head *LIBER I.* inside the verse (*Affligor LIBERI Affligor*): an OCR artefact.
- Capitals: none seen wrong on the lines viewed (only those lines were looked at).
