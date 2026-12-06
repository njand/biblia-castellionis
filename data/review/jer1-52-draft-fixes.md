# Jeremiah 1–52: 1738's slips taken out of the draft

*2026-12-05, phase 2, as `isa1-66-draft-fixes.md`. The draft (`text/draft/JER.usfm`) was built from the lines read on
the page, so 1738's printing slips came through into the edition's starting text. The printed text
(`text/orig/JER.usfm`) keeps them all (decision 58); the edition reads the words Castellio meant. Each slip was read on
the page in phase 1 (`jer1-52-transcription.md`, § Misprints and odd forms kept as printed and § For phase 2, and the
readers' notes `jer1-52-readers/reader-NN.md`; the leaf, column and line given are the read lines',
`data/witnesses/read-1738/Jer1-52.tsv`) and is checked here against **1573** (Basel, Perna; MDZ bsb10141277, Jeremiah on
canvases 519–553, their hOCR cached in `sources/mdz-1573/`, and fourteen page crops where a letter or a stop mattered,
`sources/mdz-1573/crops/j*.jpg`) and 1750's OCR. 1750 has no aligned witness for Jeremiah, so it was read by phrase in
the whole OCR (`sources/archive/1750/text.txt`, lines 112790–121600). Where 1738 and 1573 differ in a word, 1554 (MDZ
bsb10196330) was looked up through the search API (its hits only, page images not seen). Besides the readers' lists, the
draft was aligned word by word against 1573's hOCR and 1750's OCR, each as one stream (Python's `difflib`; words folded:
case, accents, ſ/s/f, u/v, i/j, c/e, æ/ae, & → *et*, *q;* → *que*; scratch scripts, not in the repo), and every place
where 1573 and 1750 agree against the draft was read: 47 places, nearly all spellings the draft makes (*adscitos*,
*adpendi*, *caussam*, *dumtaxat*), OCR slips (*loua*, *lacemus*), drop capitals (*Gè*, *Ic*), or the slips below.
Jeremiah has no *G.*, *L.* or *H.* marks to drop. A word-by-word comparison of the draft with the printed text (u/v,
i/j, æ and accents folded) found them identical but for the drop capitals the draft brought to lower case (*Stato*,
*Audite*, *Luget*, *Age*, *Sic*) and seven places where the draft has no space after a stop or a parenthesis that the
printed text spaces (item 40). A sweep of the draft's words against the settled books' (u/v and i/j folded) and of its
*u*/*v* after a consonant found the draft's own slips (items 41–47).*

*Checked and needing no fix (1573 prints as 1738): 2:24 *auras irrevocabilis* (1750 and Wikisource *irreuocabiles*;
1573 *ras irreuocabilis*, canvas 520, hOCR; with *onagra*), 3:19 *nec a sequendo me avocareris* (1750 without *me*;
1573 *nec à sequendo me auocareris*, canvas 521, hOCR), 4:16 *en significate* (1573 *Commemorate gentibus , en
significate*, canvas 521, hOCR; 1750 the same), 9:2 *viatorium … diversorium* (1750 *viatorum*; 1573 *viatorium*,
canvas 524, hOCR: the adjective *viātōrius*, "a wayfarers' lodging"), 23:31 *ad inquiendum* (1573 *ad inquienduın*,
canvas 533, hOCR; 1750 the same), 26:19 *ita temperavit* (the *ita* the reader supplied from 1750 at the gutter: 1573
*atq; ita temperauit Ioua malo*, canvas 535, hOCR), 29:3 *quos Sedecias Judaeae rex Babylonem ad Babyloniae regem …
mittebat* (1750 without *Babylonem*; 1573 *rex Baby-/lonem ad Babyloniæ regẽ Nabuchodonosorem mit-/tebat*, canvas
536, hOCR), 36:26 *Jerameeli* (1750's OCR *Ieramecli*; 1573 *Ierameeli Amelechi*, canvas 542, hOCR; the settled
1 Chronicles 2 has *Jerameēl*), 47:7 *quum tibi Jova* (1750's OCR *dum*; 1573 *cùm tibi Ioua*, canvas 548, hOCR), 52:31
*die vicesimoquarto* (1573 *die vigesimoquarto*, canvas 553, hOCR; 1750 *vicesimoquarto*: the Septuagint's day,
Castellio's reading, not a slip), 3:6 *Osiae regis* (1573 *Osiæ*, canvas 520, hOCR; 1750 the same; see §7, item 1).
52:15 lacks the Hebrew's "certain of the poor of the people" in 1573 too, where Castellio's annotation says he emended
the redundant place from 2 Kings (*Hunc locum redundantem emendaui ex 4. Reg.24*, canvas 553, hOCR): not a slip. 52:1
*Lebnensi* (1573 *Lab-/nensi*, canvas 552, seen on a crop; 1750 *Labnensi*) is kept: 1554 prints *Lebnensi*
(search API) and the settled 2 Kings has *Lebnēnsī*. Where 1738 and 1573 differ in a word but 1554 reads as 1738, the
place is in §6. The accents of 10:11 *Quì* and 18:13 *dìcit* are already gone from the draft. The capitals of the drop
capitals 1:4 *JOVA* and 46:2 *IN* are layout (as Isaiah 13:2's *IN* was set *In* by its layout row); 50:2 *PVblicate*
needs a letter changed (item 46). The draft's thirteen *,(* set tight (*adsum,(inquit*, *vos,(inquit*, …) are as the
printed text sets them; their space is the layout rows' (as Isaiah 48:11's *faciam,(alioqui*). The footnotes' slips
(923 *Nabuchodanosoris*, 928 *cum* for *eum*) are not in the draft. No spelling the sense needs (Isaiah's §6) was found
beyond item 4's *fetificaveritis*.*

**Applied to the draft** (2026-12-05, `review apply --to text/draft/JER.usfm`: §1, §5 and §7, 57 items, 96 Apply lines; §6
rejected; `propose` rerun) under decision 30's standing rule and Nathan's 2026-12-04 instruction to apply Claude's
recommendations.

## 1. Printing slips (39 items) and the draft's own u/v, i/j and spacing slips (8)

**Decision:** accept (Claude, under the standing rule of decision 30, 2026-12-05)

1. **1:13** *Cui ego? ollam* → *Cui ego: ollam*: a question mark for the colon (leaf 874, column 1, line 50); 1573 *Cui
   ego: Ollam ebullientem* (canvas 519, seen on a crop), as 1:11 *Cui ego: baculum* in both. 1750 has 1738's *?*.
    **Apply:** `Jer.1.13` la: `Cui ego? ollam` → `Cui ego: ollam`
2. **2:2** *sequerere terram,* → *terram.*: a comma ending the sentence before 2:3's capital *Quum* (leaf 874, column 1,
   line 89); 1573 *sequerere terram .* (canvas 519, hOCR), 1750 *terram. Quum*.
    **Apply:** `Jer.2.2` la: `incultam sequerere terram,` → `incultam sequerere terram.`
3. **2:35** *Ego vere hoc* → *Ego vero hoc* (leaf 876, column 0, line 29); 1573 *Ego verò hoc ipsum* (canvas 520, hOCR),
   1750 *Ego vero hoc*; as 1:18 *Ego vero ex te*.
    **Apply:** `Jer.2.35` la: `Ego vere hoc` → `Ego vero hoc`
4. **3:16** *fedificaveritis* → *fetificaveritis*: a *d* for the *t* (leaf 877, column 0, line 17; the *f* confirmed on
   the page in phase 1); 1573 *fœtificaueri-/tis* (canvas 521, seen on a crop), "multiplied and bred" (KJV "multiplied and
   increased"), the verb of 23:3 *fetificabuntque* and the settled *fētificāte*. 1750 has 1738's letters
   (*fcdificaueritis*); *fedificaveritis* is no Latin word.
    **Apply:** `Jer.3.16` la: `multiplicati fedificaveritis in terra` → `multiplicati fetificaveritis in terra`
5. **8:3** *ubicumqe* → *ubicumque*: the *u* dropped (leaf 882, column 1, line 73); 1573 *vbicunq;* (canvas 524, hOCR),
   1750 *vbicumque*.
    **Apply:** `Jer.8.3` la: `ubicumqe locorum` → `ubicumque locorum`
6. **8:8** *Potestis ne* → *Potestisne*: 1738 divides *Pote-/stis ne* (leaf 882, column 1, lines 90–91); 1573
   *Potestis'ne* (canvas 524, seen on a crop), 1750 *Potestisne*; the enclitic joined, as Isaiah 16:5 *jusque*.
    **Apply:** `Jer.8.8` la: `Potestis ne dicere` → `Potestisne dicere`
7. **9:21** *utivvenes* → *ut juvenes*: 1738 prints a hyphen after the whole word *vt* at the line's end (*vt-/iuuenes*,
   leaf 884, column 0, lines 30–31), which the draft joined into one word and then converted wrongly; the printed text
   has *vtiuuenes*. 1573 *vt iuuenes excin-/dat* (canvas 525, hOCR), 1750 *wt / iuuenes*; as *ut infantes* before it.
    **Apply:** `Jer.9.21` la: `ut infantes ex vicis, utivvenes exscindat` → `ut infantes ex vicis, ut juvenes exscindat`
8. **11:20** *caussam* with no stop at the verse's end (leaf 886, column 0, line 39, a wide space and no point before
   *Itaque*); 1573 *patefeci causam .* (canvas 526, hOCR), 1750 *caufam.*; 11:21 begins *Itaque* with a capital.
    **Apply:** `Jer.11.20` la: `meam patefeci caussam` → `meam patefeci caussam.`
9. **13:10** *a dorandique* → *adorandique*: one word printed apart (leaf 887, column 1, line 78); 1573 *colendi
   adorandiq ;* (canvas 527, hOCR), 1750 *adorandique*.
    **Apply:** `Jer.13.10` la: `colendi a dorandique caussa` → `colendi adorandique caussa`
10. **14:9** *somuiculosus* → *somniculosus*: a turned *n* (leaf 888, column 1, line 75); 1573 *vir somniculosus*
   (canvas 528, hOCR), 1750 *fomniculo-/fus*.
    **Apply:** `Jer.14.9` la: `vir somuiculosus` → `vir somniculosus`
11. **16:5** *Jova.:* → *Jova:*: a stray point before the colon (leaf 890, column 1, line 60); 1573 *Nam sic dicit Ioua :
   Ne domum* (canvas 529, hOCR), 1750 *Ioua:*.
    **Apply:** `Jer.16.5` la: `sic dicit Jova.: ne domum` → `sic dicit Jova: ne domum`
12. **17:2** *suas filios suos* → *suos filios suas*: the two possessives transposed (leaf 891, column 0, line 81); 1573
   *quantũ suos filios suas recolunt aras* (canvas 529, hOCR), 1750 *fuos filios fuas*.
    **Apply:** `Jer.17.2` la: `suas filios suos recolunt` → `suos filios suas recolunt`
13. **19:7** *Hierosolimytanorum* → *Hierosolymitanorum*: *-limy-* for *-lymi-* (leaf 893, column 1, line 84); 1573
   *Iudæorum & Hierosolymitano-/rum* (canvas 531, hOCR), 1750 *Hierosolymitanorum*.
    **Apply:** `Jer.19.7` la: `et Hierosolimytanorum consilium` → `et Hierosolymitanorum consilium`
14. **20:4** *radam* → *tradam*: the *t* fell out, a wider space before the word (leaf 894, column 0, line 47); 1573
   *Babylonio regi in manum tradam* (canvas 531, hOCR), 1750 *tradam*; *radam* ("I shall shave") has no sense here.
    **Apply:** `Jer.20.4` la: `in manum radam, qui` → `in manum tradam, qui`
15. **22:7** *cedrorum tuorum* → *tuarum*: *cedrus* is feminine (leaf 896, column 0, line 8); 1573 *cedrorum tuarum*
   (canvas 532, seen on a crop), 1750 *tuarum*.
    **Apply:** `Jer.22.7` la: `cedrorum tuorum exscindant` → `cedrorum tuarum exscindant`
16. **29:25** *Sophaniam* → *Sophoniam* (leaf 904, column 0, lines 43–44, *Sopha-/niam*); 1573 *tum ad Sophoniam Maa-*
   (canvas 537, hOCR), 1750 *Sophoniam*; 1738 itself *Sophonias* at 29:29 and *Sophoniam* at 21:1.
    **Apply:** `Jer.29.25` la: `ad Sophaniam` → `ad Sophoniam`
17. **31:7** *incunde* → *jucunde*: an *n* for the *u* (leaf 905, column 1, line 93); 1573 *Ouetur iucundè* (canvas
   538, hOCR), 1750 *iucunde*.
    **Apply:** `Jer.31.7` la: `ovetur incunde Jacobeis` → `ovetur jucunde Jacobeis`
18. **31:21** *tibe* → *tibi* (leaf 906, column 1, line 32); 1573 *Statue tibi cippos* (canvas 538, hOCR), 1750 *tibi*;
   *pone tibi* follows.
    **Apply:** `Jer.31.21` la: `Statue tibe cippos` → `Statue tibi cippos`
19. **34:1** *popul s* → *populis*: the *i* did not print (leaf 910, column 0, line 52, confirmed on the page in phase
   1); 1573 *regnis ac populis , Hierosoly-* (canvas 541, hOCR), 1750 *populis,*.
    **Apply:** `Jer.34.1` la: `ac popul s, Hierosolymam` → `ac populis, Hierosolymam`
20. **37:5** *Chaldaei.qui* → *Chaldaei, qui*: a full stop set tight where the relative clause goes on (leaf 914,
   column 0, line 14); 1573 *audita fama Chaldæi , qui Hierosolymam* (canvas 543, hOCR), 1750 *Chaldaei,qui*.
    **Apply:** `Jer.37.5` la: `Chaldaei.qui Hierosolymam` → `Chaldaei, qui Hierosolymam`
21. **37:12** *Benjamitidem.ut* → *Benjamitidem, ut*: a full stop set tight before the purpose clause (leaf 914, column
   0, line 38); 1573 *iturus in Ben-/iamitidem , vt inde* (canvas 543, hOCR), 1750 *beniamitidem; vt*.
    **Apply:** `Jer.37.12` la: `in Benjamitidem.ut inde` → `in Benjamitidem, ut inde`
22. **38:7, 38:11** *Abdemelchus* → *Abdemelechus*: an *e* dropped (leaf 915, column 0, lines 10 and 26), where 1738
   itself prints *Abdemelecho* at 38:10 and 39:16 and *Abdemelechum* in chapter 39's summary; 1573 *Abdemelechus* in
   both verses (canvas 543, hOCR), 1554 *Abdemelechus* at 38:7 (search API), 1750 *Abdemelechus*.
    **Apply:** `Jer.38.7` la: `Sed Abdemelchus` → `Sed Abdemelechus`
    **Apply:** `Jer.38.11` la: `Itaque Abdemelchus` → `Itaque Abdemelechus`
23. **38:27** *abstinerunt* → *abstinuerunt*: the *u* dropped, the word letter-spaced (leaf 915, column 1, line 94);
   1573 *se absti-/nuerunt , re inaudita* (canvas 544, hOCR), 1750 *abftinuerunt*.
    **Apply:** `Jer.38.27` la: `se abstinerunt, re inaudita` → `se abstinuerunt, re inaudita`
24. **40:15** *adloutus* → *adlocutus*: the *c* dropped (leaf 917, column 1, lines 59–60, *ad-/loutus*); 1573 *filius eum
   Masphæ clanculum sic est allocutus* (canvas 545, hOCR), 1750 *adlocutus*.
    **Apply:** `Jer.40.15` la: `sic est adloutus:` → `sic est adlocutus:`
25. **41:3** *eum illo Godolia* → *cum illo*: an *e* for the *c* (leaf 917, column 1, line 86); 1573 *qui Masphæ cum illo
   Go-* (canvas 545, hOCR), 1554 *Maſphæ cum illo Godolia erant* (search API), 1750 *cum illoGodolia*.
    **Apply:** `Jer.41.3` la: `Masphae eum illo Godolia` → `Masphae cum illo Godolia`
26. **42:17** *majorum* → *malorum*: an *i* for the *l* (leaf 919, column 0, line 23; an *i* under a stain, confirmed on
   the page in phase 1); 1573 *tantum ego eis malorum inueham* (canvas 546, seen on a crop), 1750 *malorum*; KJV "the
   evil that I will bring upon them". *majorum* ("of the ancestors") has no sense here.
    **Apply:** `Jer.42.17` la: `eis majorum inveham` → `eis malorum inveham`
27. **43:4** *Ita Jova dicto* → *Ita Jovae dicto*: the *æ* dropped (leaf 919, column 1, line 68); 1573 *Ita Iouæ dicto
   audientes* (canvas 546, hOCR), 1750 *Ita Iouae dicto*; *dicto audiens* takes the dative.
    **Apply:** `Jer.43.4` la: `Ita Jova dicto audientes` → `Ita Jovae dicto audientes`
28. **44:8** *infamnes* → *infames* (leaf 920, column 1, lines 54–55, *infa-/mnes?*); 1573 *infames ?* (canvas 546,
   hOCR), 1750 *infa-/mes?*.
    **Apply:** `Jer.44.8` la: `sitis et infamnes?` → `sitis et infames?`
29. **46:10** *qui suos ulciscatur hostes* → *quo*: an *i* for the *o* (leaf 922, column 0, line 30): the day *on which*
   the Lord avenges himself (KJV "a day of vengeance, that he may avenge him"), as *comedatque … gladius* goes on with
   another subject; 1573 *quo suos vlciscatur hostes* (canvas 547, hOCR), 1554 *quo ſuos ulciſcatur* (search API),
   1750 *quo fuos vlcifcatur*.
    **Apply:** `Jer.46.10` la: `ultionis, qui suos ulciscatur` → `ultionis, quo suos ulciscatur`
30. **48:1** *Cariathainam* → *Cariathaimam* (leaf 923, column 0, lines 45–46, *Cariathai-/nam*); 1573 *pudet captam
   Cariathaimam* (canvas 548, seen on a crop), 1750's OCR *Cariathai-/niam*; 1738 itself *Cariathaima* at 48:23.
    **Apply:** `Jer.48.1` la: `captam Cariathainam` → `captam Cariathaimam`
31. **48:20** *Moobitam* → *Moabitam* (leaf 924, column 0, line 18); 1573 *perijsse Moabitam* (canvas 548, hOCR), 1750
   *Moabitam*; *Moabitam* twice more in the verse.
    **Apply:** `Jer.48.20` la: `periisse Moobitam` → `periisse Moabitam`
32. **48:22** *Bethdiblathima* → *Bethdiblathaima*: an *a* dropped (leaf 924, column 0, line 22); 1573 *Bethdiblathaima*
   (canvas 548, hOCR), 1554 *Bethdiblathaima* (search API), 1750 *Bethdiblathaima*; *Cariathaima* follows.
    **Apply:** `Jer.48.22` la: `Nabone, Bethdiblathima,` → `Nabone, Bethdiblathaima,`
33. **49:1** *sova* → *Jova*: a long ſ for the *I* (leaf 925, column 0, line 18, *SIc dicit ſoua:*); 1573 *Sic dicit
   Ioua* (canvas 549, hOCR), 1750 *Ioua:*.
    **Apply:** `Jer.49.1` la: `Sic dicit sova:` → `Sic dicit Jova:`
34. **49:30** *moliatur,* → *moliatur.*: a comma ending the sentence before 49:31's capital *Agite* (leaf 926, column 0,
   line 45); 1573 *aliquid moliatur .* (canvas 550, hOCR), 1750 *moliatur. Agite*.
    **Apply:** `Jer.49.30` la: `et aliquid moliatur,` → `et aliquid moliatur.`
35. **50:27** *snpplicii* → *supplicii*: a turned *u* (leaf 927, column 1, line 90, *snp-/plicii*); 1573 *quorũ sup-/plicij*
   (canvas 550, hOCR), 1750 *sup-/plicii*.
    **Apply:** `Jer.50.27` la: `quorum snpplicii tempus` → `quorum supplicii tempus`
36. **51:4** *transfossi,* → *transfossi.*: a comma ending the sentence before 51:5's capital *Non* (leaf 928, column 1,
   line 90); 1573 *per eius vicos transfossi .* (canvas 551, hOCR), 1750 *transfoffi. Non*.
    **Apply:** `Jer.51.4` la: `vicos transfossi,` → `vicos transfossi.`
37. **51:11** *Me dorum* → *Medorum*: 1738 breaks the word at a line's end with no hyphen (*excit Ioua Me / dorum*, leaf
   929, column 0, lines 16–17); the printed text keeps the two pieces. 1573 *excit Ioua Me-/dorum regum* (canvas 551,
   hOCR), 1750 *Me-/dorum*.
    **Apply:** `Jer.51.11` la: `excit Jova Me dorum regum` → `excit Jova Medorum regum`
38. **51:36** *Itaquo* → *Itaque* (leaf 930, column 0, lines 7–8, *Ita-/quo*); 1573 *Itaq; sic dicit Ioua* (canvas
   552, hOCR), 1750 *Itaque*.
    **Apply:** `Jer.51.36` la: `Itaquo sic dicit` → `Itaque sic dicit`
39. **22:18** *regi.Non* → *regi. Non*: the stop set tight (leaf 896, column 0, line 47, *gi.Non*), which the draft kept
   with no space; the printed text has *regi. Non*, 1573 *regi . Non plangetur* (canvas 532, hOCR).
    **Apply:** `Jer.22.18` la: `regi.Non plangetur` → `regi. Non plangetur`

40. **1:19, 5:18, 14:14, 27:22, 44:24, 49:31** *,)tui* → *,) tui*: not 1738's slips but the draft's: after a closing
   parenthesis set tight on the page (or, at 44:24, at a line's end) the draft has no space, where the printed text has
   one (*Ioua,) tui*, …). Found by the comparison of the draft with the printed text. Items 40–47 are applied with the
   section's decision.
    **Apply:** `Jer.1.19` la: `(inquit Jova,)tui defendendi` → `(inquit Jova,) tui defendendi`
    **Apply:** `Jer.5.18` la: `(inquit Jova,)ad internecionem` → `(inquit Jova,) ad internecionem`
    **Apply:** `Jer.14.14` la: `(inquit mihi,)non missione` → `(inquit mihi,) non missione`
    **Apply:** `Jer.27.22` la: `(inquit Jova,)in locum` → `(inquit Jova,) in locum`
    **Apply:** `Jer.44.24` la: `adloquens Jeremias,)quicumque` → `adloquens Jeremias,) quicumque`
    **Apply:** `Jer.49.31` la: `(inquit Jova,)seorsum` → `(inquit Jova,) seorsum`
41. **6:26** *provolue* → *provolve*: the draft's u/v conversion left the *u* (1738 *prouolue*, leaf 881, column 0, line
   5; 1573 *prouolue*, canvas 523); the imperative of *prōvolvō*, after *amicire*. Found by Claude's sweep of the draft
   for a *u* before a vowel after a consonant, every word of it read.
    **Apply:** `Jer.6.26` la: `provolue te in pulvere` → `provolve te in pulvere`
42. **12:7** *Deservi* → *Deserui*: the draft's conversion took the perfect's vowel *u* for a consonant (1738 *Deserui
   meam domum*, leaf 886, column 1, line 84; 1573 *Deserui*, canvas 527, hOCR); "I have forsaken mine house" (KJV), the
   perfect of *dēserō*, beside *dereliqui*; *deservi* would be "I served".
    **Apply:** `Jer.12.7` la: `Deservi meam domum` → `Deserui meam domum`
43. **16:6** *glabrandisue* → *glabrandisve*: the enclitic *-ue* left unconverted (1738 *glabrandisue*, leaf 890, column
   1, line 68), as Isaiah 19:15 *juncusve*.
    **Apply:** `Jer.16.6` la: `compungendis glabrandisue corporibus` → `compungendis glabrandisve corporibus`
44. **50:9** *cateruam* → *catervam* (1738 *cateruam*, leaf 927, column 0, line 17; 1573 *cateruam*, canvas 550), as
   Isaiah 57:13 *catervarii*.
    **Apply:** `Jer.50.9` la: `gentium cateruam ex` → `gentium catervam ex`
45. **51:25** *devoluam* → *devolvam* (1738 *deuoluam*, leaf 929, column 1, line 58; 1573 *deuoluam*, canvas 551): the
   conversion went wrong both ways; the future of *dēvolvō*.
    **Apply:** `Jer.51.25` la: `te devoluam, et` → `te devolvam, et`
46. **50:2** *PVblicate* → *Publicate*: the drop capital's second letter, which the draft's conversion left as *V* (1738
   *PVblicate*, leaf 926, column 1, line 85; 1573 the same, *Vblicate* after its drop capital, canvas 550, hOCR).
    **Apply:** `Jer.50.2` la: `PVblicate per gentes` → `Publicate per gentes`
47. **The names with *-ai-*, *-ei-*** (17 places) → *Saraias*, *Semeias*, *Dalaias*, *Osaias*, *Maaseias*: 1738 prints
   *Saraiæ*, *Saraiam*, *Saraias*, *Semeia*, *Semeiæ*, *Semeiam*, *Semeias*, *Dalaiæ*, *Dalaiam*, *Osaiæ*, *Maaseiæ*
   (`text/orig/JER.usfm`), and the settled books write *Saraiās*, *Saraiam*, *Semeiās*, *Semeiæ*, *Dalaiās*, *Dalaiæ*,
   *Osaiā*, *Maaseiās*, *Maaseiæ*; the draft's conversion took the *i* between vowels for a consonant, as Isaiah's
   *Esajas* (its item 33). *Jojadae* (29:26) stays, as the settled *Jojāda*.
    **Apply:** `Jer.21.1` la: `Maasejae` → `Maaseiae`
    **Apply:** `Jer.26.20` la: `Semejae` → `Semeiae`
    **Apply:** `Jer.29.24` la: `Semejae` → `Semeiae`
    **Apply:** `Jer.29.31` la: `de Semeja Nehelamita` → `de Semeia Nehelamita`
    **Apply:** `Jer.29.31` la: `est Semejas (Nehelamita,)` → `est Semeias (Nehelamita,)`
    **Apply:** `Jer.29.32` la: `Semejam` → `Semeiam`
    **Apply:** `Jer.36.12` la: `Dalajam Semejae` → `Dalaiam Semeiae`
    **Apply:** `Jer.36.25` la: `Dalajae` → `Dalaiae`
    **Apply:** `Jer.36.26` la: `Sarajae` → `Saraiae`
    **Apply:** `Jer.40.8` la: `Sarajas` → `Saraias`
    **Apply:** `Jer.42.1` la: `Osajae` → `Osaiae`
    **Apply:** `Jer.43.2` la: `Osajae` → `Osaiae`
    **Apply:** `Jer.51.59` la: `Sarajae` → `Saraiae`
    **Apply:** `Jer.51.59` la: `Sarajas` → `Saraias`
    **Apply:** `Jer.51.61` la: `Sarajam` → `Saraiam`
    **Apply:** `Jer.52.24` la: `Sarajam` → `Saraiam`

## 5. Words 1738 prints otherwise than 1573, 1554 and 1750 (for Nathan)

**Decision:** accept all (1573's words where 1573, 1554 and 1750 agree, as Isaiah's §5) (Claude, 2026-12-05, on Nathan's 2026-12-04 "Continue all the way through the end of the book, applying your recommendations at each step")

The printed text keeps 1738's word either way. Recommended: the draft follows 1573 where 1750 agrees with it, as the
edition did for Isaiah (`isa1-66-draft-fixes.md` §5), Job, Proverbs and Ecclesiastes; at 46:23 and 25:13 1554 has
1573's word too (the search API's hits), so 1738's readings look like its printer's (or its editor's).

1. **46:23** *et innumerabiles.* → *et innumerabiles, inquit Jova.*: 1738 ends the verse without the second *inquit
   Ioua* (leaf 922, column 1; the readers' note, reader 17); 1573 *vtpote infiniti , plures locustis , & innumerabi-/les ,
   inquit Ioua .* (canvas 548, seen on a crop), 1554 *& innumerabiles, inquit Ioua. Pudet* (search API), 1750
   *innumerabiles, inquit Ioua. Pudet*. The KJV has *saith the LORD* once, earlier in the verse, where all four print
   it; the second is Castellio's.
    **Apply:** `Jer.46.23` la: `et innumerabiles.` → `et innumerabiles, inquit Jova.`
2. **25:13** *adversus gentes omnes* → *adversum*: 1738 *aduersus*; 1573 *aduersum gẽtes omnes* (canvas 534, seen on a
   crop), 1554 *aduer-/ſum gentes omnes* (search API), 1750 *aduerfum gentes*. Both forms are Castellio's elsewhere; a
   preposition's form only.
    **Apply:** `Jer.25.13` la: `Jeremias adversus gentes` → `Jeremias adversum gentes`
3. **18:3** *Igitur ego degressus in domum figuli* → *digressus*: 1738 *de-* (leaf 892, column 1, lines 66–67,
   *de-/gressus*); 1573 *Igitur ego digressus* (canvas 530, seen on a crop), 1750 *digreffus*; 1554 not found by the
   search API. Either reads: *degressus* "went down" matches 18:2's *descende* and the Hebrew; *digressus* is Castellio's
   usual word for setting off (*Igitur digressus* in 1554's Genesis 4:16, Job 2:7). Recommended: *digressus*, by the rule,
   lightly.
    **Apply:** `Jer.18.3` la: `ego degressus in domum` → `ego digressus in domum`

## 6. Words 1738 prints otherwise than 1573 where 1554 reads as 1738 (for Nathan)

**Decision:** reject: 1738's words kept, 1554 and the Hebrew with them (Claude, 2026-12-05, on Nathan's 2026-12-04 "Continue all the way through the end of the book, applying your recommendations at each step")

1573 and (but for 50:15) 1750 differ from 1738 here, but 1554, Castellio's own revision before 1573, prints 1738's word
(the search API's hits), and 1738's word matches the Hebrew: 1738 looks to follow 1554, and 1573's word looks like its
printer's slip carried into 1750. Recommended: **keep 1738's word** (decide *reject*); the Apply lines are there if
Nathan prefers 1573.

1. **40:10** *qui ad nos venerint* (1738, leaf 917; the readers' note, reader 15): 1573 *qui ad vos venerint* (canvas 545,
   seen on a crop), 1750 *ad vos*; 1554 *qui ad nos uene-* (search API); the Hebrew and the KJV "the Chaldeans, which
   will come unto us". Gedaliah speaks of himself, then turns to *vos quoque*.
    **Apply** (only if 1573 is preferred): `Jer.40.10` la: `qui ad nos venerint` → `qui ad vos venerint`
2. **49:29** *in eos terror undique vocetur* (1738, leaf 926, column 0, line 40): 1573 *in eos error vndique vocetur*
   (canvas 550, seen on a crop), 1750 *error*; 1554 *in eos terror undique uocetur* (search API); the Hebrew and the KJV
   "Fear is on every side".
    **Apply** (only if 1573 is preferred): `Jer.49.29` la: `in eos terror undique` → `in eos error undique`
3. **17:10** *pro suis cuique factis* (1738, leaf 891, column 1, line 63): 1573 *pro suis cuiusque factis* (canvas 529,
   seen on a crop), 1750 *cuiusque*; 1554 *pro ſuis cuique factis* (search API). Both read ("to give each … for his
   deeds", with *soluturus*).
    **Apply** (only if 1573 is preferred): `Jer.17.10` la: `pro suis cuique factis` → `pro suis cuiusque factis`
4. **50:15** *ulciscimini eam* (1738, leaf 927, column 0, line 61): 1573 *vlciscemini eam* (canvas 550, seen on a crop),
   the future; 1554 *ulciſcimini eam* (search API), 1750's OCR *vlcifcemini* (reader 18 took it for its OCR); the KJV's
   imperative "take vengeance upon her", as *referte* after it.
    **Apply** (only if 1573 is preferred): `Jer.50.15` la: `ulciscimini eam` → `ulciscemini eam`

## 7. Names brought to the settled form (for Nathan)

**Decision:** accept all (7 too: the settled Nehemiah 11:7 writes the same Hebrew name *Cōlaiæ*) (Claude, 2026-12-05, on Nathan's 2026-12-04 "Continue all the way through the end of the book, applying your recommendations at each step")

The printed text keeps 1738's forms; 1573 prints them as 1738 does (hOCR: *Osiæ*, *Ahicami* ×10, *Ahichamus*,
*Netophatitæ*, *Chamosi*, *Chamosus*, *Melchomus*, *Maasiæ*, *Coliæ*), so these are Castellio's own inconsistencies
between books or within this one. The edition gives a name one form (PLAN.md, phase 2), as Isaiah's §7. Recommended:
accept 1–6; 7 is optional.

1. **3:6** *Osiae regis* → *Josiae*: King Josiah (KJV "in the days of Josiah the king"), whom the draft names *Josiae*
   sixteen times (1:2, 1:3, 25:1, …); 1738, 1573 (canvas 520) and 1750 all print *Osiæ* here, which would read as
   Hosea's or Uzziah's name (the settled *Oziæ*, *Oseæ*). A slip as old as Castellio's text, perhaps his own.
    **Apply:** `Jer.3.6` la: `Jova mihi Osiae regis` → `Jova mihi Josiae regis`
2. **Ahicami** → *Ahichami* (11 places): Gedaliah's father; 1738 prints *Ahichamus* at 26:24 and the settled 2 Kings
   writes *Ahīchāmī* (25:22, the same sentence as Jer 40:5–7), *Ahīchāmō*, *Ahīchāmus*.
    **Apply:** `Jer.39.14` la: `Ahicami` → `Ahichami`
    **Apply:** `Jer.40.5` la: `Ahicami` → `Ahichami`
    **Apply:** `Jer.40.6` la: `Ahicami` → `Ahichami`
    **Apply:** `Jer.40.7` la: `Ahicami` → `Ahichami`
    **Apply:** `Jer.40.9` la: `Ahicami` → `Ahichami`
    **Apply:** `Jer.40.11` la: `Ahicami` → `Ahichami`
    **Apply:** `Jer.41.1` la: `Ahicami` → `Ahichami`
    **Apply:** `Jer.41.2` la: `Ahicami` → `Ahichami`
    **Apply:** `Jer.41.6` la: `Ahicami` → `Ahichami`
    **Apply:** `Jer.41.10` la: `Ahicami` → `Ahichami`
    **Apply:** `Jer.43.6` la: `Ahicami` → `Ahichami`
3. **40:8** *Netophatitae* → *Nethophatitae*: the settled 2 Kings 25:23, the same sentence, has *Nethōphātīta*, and the
   settled books *Nethōphātēnsis* (6×), never *Netoph-*.
    **Apply:** `Jer.40.8` la: `Netophatitae` → `Nethophatitae`
4. **48:7, 13, 46** *Chamosus*, *Chamosi* → *Chamossus*, *Chamossi*: Chemosh, the settled *Chamōssus*, *Chamōssī*,
   *Chamōssō*, *Chamōssum* (Numbers 21:29, Judges 11:24, 1 Kings 11, 2 Kings 23:13).
    **Apply:** `Jer.48.7` la: `Chamosus` → `Chamossus`
    **Apply:** `Jer.48.13` la: `Chamosi` → `Chamossi`
    **Apply:** `Jer.48.46` la: `Chamosi` → `Chamossi`
5. **49:1, 49:3** *Melchomus* → *Melcomus*: Milcom (KJV "their king", Hebrew *malkam*), the settled *Melcōmum*,
   *Melcōmō* (1 Kings 11:5, 33; 2 Kings 23:13).
    **Apply:** `Jer.49.1` la: `Melchomus` → `Melcomus`
    **Apply:** `Jer.49.3` la: `Melchomus` → `Melcomus`
6. **Maasiae** → *Maaseiae* (6 places): 1738 prints *Maaseiæ* at 21:1 (Zephaniah's father) and *Maasiæ* at 29:25 and 37:3
   (the same man), 29:21, 35:4, and 32:12, 51:59 (Baruch's grandfather, the Hebrew's Mahseiah, which the KJV also writes
   Maaseiah); 1573 mixes the two the same way (*Maaseiæ* at 21:1, *Maasiæ* in the other places its hOCR shows). The settled books write
   *Maaseiās*, *Maaseiā*, *Maaseiæ*, *Maaseiam* (18×), never *Maasi-*; item 47 of §1 makes 21:1's *Maaseiae*.
    **Apply:** `Jer.29.21` la: `Maasiae` → `Maaseiae`
    **Apply:** `Jer.29.25` la: `Maasiae` → `Maaseiae`
    **Apply:** `Jer.32.12` la: `Maasiae` → `Maaseiae`
    **Apply:** `Jer.35.4` la: `Maasiae` → `Maaseiae`
    **Apply:** `Jer.37.3` la: `Maasiae` → `Maaseiae`
    **Apply:** `Jer.51.59` la: `Maasiae` → `Maaseiae`
7. **29:21** *Coliae* → *Colaiae* (optional): Kolaiah, a different man from Nehemiah 11:7's, whose name the settled text
   writes *Cōlaiæ*; the Hebrew name is the same.
    **Apply:** `Jer.29.21` la: `Achabo Coliae` → `Achabo Colaiae`

Not proposed: 46:2 *Charcamis* (the settled 2 Chronicles 35:20 *in Charcamīm*, Isaiah 10:9 *Charcamī*: Castellio
declines the name differently in each book, as here); 48:1, 48:23 *Cariathaimam*, *Cariathaima* (the settled Numbers
32:37 *Cariāthaim*, Joshua 13:19 *Cariāthaimum*: the declension, not the spelling, differs); 40:8 *Jezonias* (2 Kings
25:23 *Jazanias*: the Hebrew differs, Yezanyahu and Yaazanyahu); 50:2 *Merodachus* (the god, not Isaiah 39:1's king
*Merōdacus*); *Phassur* (Jeremiah 20–21, 38; the settled 1 Chronicles 9:12 and Nehemiah *Phasur*: 1738 and 1573 print
*Phassur* throughout Jeremiah, left for Nathan if he wants one form).

## 8. Slips found by the verse readers (phase 2)

**Decision:** accept (Claude, 2026-12-06, under the standing rule of decision 30; the readers' rows carry them in `jer1-52-phase2/merge.py`)

Found by the verse readers (`jer1-52-phase2/r1.md` … `r7.md`) after §1–7 were applied. The *-mt-*/*-ms-* spellings
they also found (*adsumtis*, *consumtus*, *contemtoribus*, *emtionis* …) are not here: eight word rules were added to
`data/rules/orthography.tsv` instead (approved, as the earlier *-mpt-* rows), so the preview respells them.

1. **2:30** *exsitiabili* → *exitiabili* (r1): 1573 *exitiabili* (hOCR, r1); the settled books have only *exiti-*.
    **Apply:** `Jer.2.30` la: `tamquam exsitiabili leone` → `tamquam exitiabili leone`
2. **6:20** *Sabea* → *Sabaea* (r2): 1573's OCR *Sabza* (the æ misread); the settled *Sabæā*, *Sabæī*.
    **Apply:** `Jer.6.20` la: `ex Sabea?` → `ex Sabaea?`
3. **24:1** *O stendit* → *Ostendit* (r5): 1738's drop capital set apart from its word, kept as two by the draft (the
   printed text keeps it as printed).
    **Apply:** `Jer.24.1` la: `O stendit mihi` → `Ostendit mihi`
4. **26:20** *Cariathiarimensis* → *Cariathjarimensis* (r5): the draft's i for j; the settled *Cariathjarimēnsēs* (3×).
    **Apply:** `Jer.26.20` la: `Cariathiarimensis` → `Cariathjarimensis`
5. **29:27** *Anathotensem* → *Anathothensem* (r5): the settled *Anāthōthēnsis* and Jeremiah's own 1:1, 11:23, 32:7.
    **Apply:** `Jer.29.27` la: `Jeremiam Anathotensem` → `Jeremiam Anathothensem`
6. **35:14, 16, 18** *Ionadabi* → *Jonadabi* (r6): the draft left the I of 1738's *Ionadabi*; the same chapter has
   *Jonadabus*, *Jonadabo*.
    **Apply:** `Jer.35.14` la: `jussis Ionadabi` → `jussis Jonadabi`
    **Apply:** `Jer.35.16` la: `exsequantur Ionadabi` → `exsequantur Jonadabi`
    **Apply:** `Jer.35.18` la: `vos Ionadabi` → `vos Jonadabi`
7. **38:8** *beniamitica* → *Benjamitica* (r7): as 37:13 *Benjamitica* and the settled *Benjamītic-* (capital, j).
    **Apply:** `Jer.38.8` la: `in porta beniamitica` → `in porta Benjamitica`
8. **48:38** *iniucundum* → *injucundum* (r8): the draft's i for j after the prefix; the settled *jūcundum*, *injūcund-*.
   (48:26 *paviatque* checked: 1573 *pauiatque*, canvas 549, hOCR: Castellio's word, kept.)
    **Apply:** `Jer.48.38` la: `vas iniucundum` → `vas injucundum`
