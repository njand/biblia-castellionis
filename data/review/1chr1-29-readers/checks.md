# 1 Chronicles, phase 1: the readers' flagged places, looked at on the page (checker, 2026-11-25)

All 38 places in `CHECKS.md` were looked at on `sources/archive/crops/1738-page-0LLL.jpg`. Each crop was cut with ffmpeg
from the hOCR line boxes: the line with one either side, the column's full width with its margin, and 4–16× on the
letter or stop in doubt. 1750 (`sources/archive/1750/text.txt`) was used only as a check. It is a line-for-line
reprint of 1738 here.

**Rule applied for verse starts**, following the 2 Kings merge and keeping the calls below consistent: the start is
in the numeral's line at its start after a stop and a wide space (or at the line's start). Where the numeral's line
opens mid-word and has no such start, the start moves to the line above, at the sense break. Where a mid-word line
does have a wide-space start (6:7, 6:59, 15:6, 27:40, 29:4), that start is kept.

**Result: 32 places kept, 5 corrected (7 `FIXES` rows), 1 footnote row to move (not a `FIXES` change).** Some places
the page cannot settle (listed at the end).

## FIXES for `merge.py`

```python
FIXES = {
    138: ("Postea congressus Hesron cum Ma-", "#21 Postea congressus Hesron cum Ma-"),
    139: ("chiris patris Galaadi filia, #21 quam", "chiris patris Galaadi filia, quam"),
    509: ("#6 Buquis Ozim. Ozis Zaraiam. #7 Za-", "#6 Buquis Ozim. Ozis Zaraiam. Za-"),
    510: ("raias Meraiothum. Meraiothus", "raias Meraiothum. #7 Meraiothus"),
    695: ("Bela, Becher et Iadiael. #7 Belæ filii", "Bela, Becher et ladiael. #7 Belæ filii"),
    1166: ("Ira, Iccis filius, Thecuanus, #28 Abie-", "#28 Ira, Iccis filius, Thecuanus, Abie-"),
    1979: ("gigantibus prognati, a Dauide Da-", "gigantibus prognati, a Danide Da-"),
}
```

**Footnote c) (place 32), to move by hand (FIXES changes text only):** in `reader-08.tsv`, move the row
`+	484	0	900	% c) hic veterem versionem secutus sum.` from after row 2288 to after row 2338, as
`+	484	1	900	% c) hic veterem versionem secutus sum.`, and renumber the catchword row after it to
`+	484	1	901	% fue-`. (Alternatively, `merge.py` could reorder it.) The reason is given at place 32.

## The places

1. **1:1–20** (leaf 461 col. 0). Not a single numeral fragment is left. The gutter has cut the margin and even the first
   letters (*Semus*, *pheti*, *dais*, …). The starts stand at stops followed by wide spaces: *Iaphetus.  Ia-*,
   *Thiras.  Gomeris*, *Thogormas.  Iauanis*, *Dodanimus.  Chami*, *hacham.  Regma*, *nem.  Chus*, *terris.
   Misraimus*, or at commas with the justification's wide spaces (*Ger-/gesem,  Heuem*). **Keep.** The page cannot
   settle the numbers. They come from 1750 and Wikisource, whose division here differs from the KJV's (1738's
   10 *Regma* = KJV 9b; 11–16 = KJV 10–15; 17 *Semi* = KJV 17, so KJV 16 falls inside 1738's 16). This is for `versify`.
2. **2:21** (rows 138–139). The cut *2[1]* stands beside row 139, *chiris patris Galaadi filia, quam*, which opens
   mid-word (*Ma-/chiris*). It has no wide-space start (*filia, quam* is an ordinary space). The line above opens with
   *Postea*, a new sentence after *Beseleelem.* (row 137, where the *2[0]* stands), and the KJV's 21 begins there too.
   1750, line for line, sets its 21 beside the same line. **Fix**: 21 at *Postea* (two rows above).
3. **Row 182 *Seliumum*** (463/0/12). At 8×, the fourth letter has a short stem below the *l*'s height and a separate dot
   over it: an *i*. **Keep** *Seliumum* (a misprint for *Sellumum*; row 183 has *Sellumus*).
4. **3:6** (row 238). The *6* stands beside *Præterea nouem, videlicet Ieba-*. *Præterea* opens the line after
   *filia.*, and *videlicet* sits inside the clause. **Keep.** (The asterisk after *Bethsaba* in row 237 is seen and
   rightly taken out.)
5. **5:6** (row 418). The *6* stands beside *qui Rubenensium princeps captiuus*, at the line's start; *trinepos Beera,*
   ends the line above, which has no numeral. **Keep.**
6. **6:7** (rows 509–510). The *7* stands beside row 510, *raias Meraiothum.   Meraiothus*, and that line has a stop
   and a wide space before *Meraiothus*. The printer's other numerals on this page sit the same way (5 *nees
   Abisuam.  Abisua*, 9 *chimaam.  Achimaas*). KJV 6:7 begins "Meraioth begat Amariah". **Fix**: 7 at *Meraiothus*,
   not *Za-*.
7. **6:10** (row 514). The *10* stands beside *Azarias Ioannem.   Ioannes Aza-*, with a wide space before *Ioannes*, as
   at 5, 7 and 9. KJV 10 begins "Johanan begat Azariah". **Keep** *Ioannes*.
8. **6:37** (row 570). The cut *3[7]* stands beside *Tahathi pronepotis,   Assiris ab-*. The line has only two spaces,
   so the justification makes both wide. The KJV's 37 begins "son of Tahath", and 36 starts at *Elcanæ* after
   *abnepotis,* in the same way. **Keep** *Tahathi* (the line's start). The page alone cannot rule out *Assiris*.
9. **6:58–59** (rows 613–616). *58* stands beside *Lebna … pomœriis.   Iattir*, and *59* beside *len cum suis
   pomœriis,   Dabir*, which opens mid-word with a wide space before *Dabir*. The next line, which has *Asan*, has no
   numeral. **Keep** 59 at *Dabir* (the printer's start; the KJV's is at *Asan*, for `versify`).
10. **Row 695 *Iadiael***. At 6×, the first letter has a top flag on the left only and a narrow foot, the same shape
    as the final *l* of the word. Compare the capital *I* of *Ierimothus* on the next line, which has full serifs on
    both sides at the top and foot. **Fix**: *ladiael* (a lowercase *l* set for *I*, kept as printed, decision 58). The
    letter is small, but the foot decides it.
11. **Row 861 *bellicosos,et***. A thin, faint mark descends below the baseline right before *et*: a weakly inked comma
    set after the space (1738 sets a space before its commas), with no space after it. **Keep** *bellicosos,et*.
12. **7:21, 7:26, 8:31.** *21* beside *Zabadi Suthela, Ezer et Eleadus,* and *26* beside *Thahan Ladanem, Ladan
    Ammiu-*: in both, the line's start is the only start. **Keep** both. *31* stands beside *Nadabus, Gedor, Ahio,
    Zacher.*, which has no wide space, and both *Nadabus* (line start) and *Gedor* are possible. **Keep** *Gedor* (the
    KJV's 31). **The page cannot settle it.**
13. **9:43** (row 996). *43* stands beside *Zamrim,   Zamris Mosam,*, with a wide space before *Zamris*, as at 42
    (*Achazum,   Achazus*). **Keep.** 44 at *Mosa* and 45 at *Aseli* sit beside their lines, so 1738 has 45 verses.
14. **10:9** (row 1033): the *9* stands beside *et detractis eius armis, caput ei ab-*, the line's only start. **Keep.**
    **11:14** (row 1109): the *14* stands beside *defenderunt,    et, cæsis Palæsti-*, with a wide space. **Keep.**
15. **11:17–19** (leaf 472 col. 1). The numerals are cut away. The starts stand after wide spaces: *posito,   optauit*,
    *portam.   Tum illi*, *libauit.   Absit*. **Keep.** In 20–29, fragments stand beside rows 1133, 1139, 1141, 1147,
    1155, 1158, 1162, 1164, 1166 and 1167, and all fit the readers' places but one: **28**. Its fragment *2[8]* stands
    beside row 1166, *Ira, Iccis filius, Thecuanus, Abie-*. That line opens a new name (the line above ends
    *Phalonius,*) and has no wide space before *Abie-*. KJV 28 is "Ira the son of Ikkesh the Tekoite, Abiezer the
    Antothite", and 27 *Sammothus … Phalonius*. **Fix**: 28 at *Ira*. 29 stays at *Sobbochais*, after the wide space in
    the next line (KJV 29 *Sibbecai*). Row 1133 is indented (*Hæc fecere*), as reader 04 says.
16. **Row 1133 *heroes***. At 7×, one dot stands over the *o*, none over the *e*. A diaeresis would be two dots over the
    *e*. It is a speck. **Keep** *heroes*.
17. **12:35–38** (leaf 474 col. 1). No trace of a numeral survives. The starts are at *Ex Daniis*, *octo … sexcenti.
    Ex Aseria-*, the indented *Ex Transiordaninis* and the indented *Omnes hi*. **Keep.** (Placed by sense; the page
    cannot confirm the numbers.)
18. **13:8, 10, 12, 15** (leaf 475 col. 0). There are fragments beside rows 1369, 1376, 1381, 1386, 1389 and 1391, and
    none beside 1363, 1373, 1379 or 1380. 8 *cum qui-/bus* and 10 *Dauide autem* are **kept**. They stand after
    *petendam:* and *agentibus,* at their only sense breaks. 12 *et iratus* is **kept**: *et* ends row 1379 and *iratus
    in eum* opens row 1380. 15: the fragment stands beside row 1389, *Dauidis inuehi noluit;   sed in*, whose line has
    a wide-space start at *sed* (KJV 13:13 begins "So David brought not the ark home" = *eam ad se in vrbem*, row
    1388). **Kept** at *eam* by sense and the KJV. 1750's OCR has no numerals here. **The page cannot settle 15**:
    *sed in* (the numeral's line) is possible.
19. **14:16** (row 1441). *16* stands beside row 1440 (*-ndum agmen Palæstinorum præ-*), which has no start. Row 1441
    has *-it.   Hoc Dauid* with a wide space. **Keep.**
20. **Row 1404 *israeliticum***. The first letter is in the gutter. 1750 has *ifracliticum* (lowercase), and every
    *israelitic-* word in the read 1738 lines of 1 Samuel–2 Kings is lowercase (25 of them). **Keep** *israeliticum*.
21. **Row 1381**: a short dash stands after *Eo* in the gap between the columns, and *Eo* is a whole word (row 1382
    *ibi ante Deum mortuo*). It is not a hyphen. **Keep** (left out).
22. **15:5** (row 1462). *5* stands beside row 1463 *rielem principem*, which opens mid-word (*V-/rielem*) and has no
    wide-space start. The verse moves to the line above, at *ex Cahathinis* (KJV "Of the sons of Kohath"). **Keep.**
    (15:6 is beside the mid-word *guineos* line, with a wide-space start *Ex Me-*: kept.)
23. **16:1–16** (leaf 477 col. 0). Only the slivers by *gnati*, *patet* and *le ætates* remain. Every placement stands at
    a stop followed by a wide space or at a line start: *darent :   quorum*, *pulsante.   Banaias*, *diuini.   Eo*,
    *declarate,   hunc*, *meditamini,   in hu-*, *student.   Quærite*, *expetite :   huius*, *recolite.   O*,
    *electi :   is*, *terrarum.   Recordami-*, *decretæ)   quod*. 4 and 8 are indented. **Keep** all.
24. **16:37–38** (leaf 478 col. 0). The *37* stands clear, apart from the text, beside *Tum vniuersus populus respon-*.
    That line **is indented**, a paragraph (row 1657). The *38* stands beside *Igitur statuit*, flush. **Keep** (1738's
    37 = KJV 36b, for `versify`).
25. **Row 1641 *Iouam, Intonet***. At 8×, the stop is a dot on the baseline with a short tail below it. A comma, but much
    lighter than the comma after *mare* in the same line. 1750 has a full stop (*louam. Intonet*). **Keep** the comma
    (the tail is there). **The page cannot settle it firmly**: a full stop with a speck is possible.
26. **17:4, 17:10, 17:17**: *4* beside *meo Dauidi.   Sic dicit*, *10* beside *præfeci.   Igitur*, *17* beside *Deus :
    nisi etiam*. Each is the start in the numeral's line. **Keep** all (the KJV's starts are earlier, for `versify`).
27. **17:24–27, 18:2–4**. No trace of a numeral. The starts are all after full stops with wide spaces (*facito.   Ita*,
    *erit.   Nam*, *ausus.   Et nunc*, *beneficium.   Qua-*, *eripuit.   Vicit*, *tem,   et ei mille*) or at a line
    start after a full stop (*Vicit etiam*). **Keep.**
28. **Row 1956 *serris***. At 8×, the first letter of 1 Chr 20:3 (leaf 481) has a nub on the left only and no bar on
    the right: a long s. The real *f* of *ferreis* has a crossbar on both sides. **Keep** *serris*. **The 2 Samuel page
    (leaf 369 col. 1 line 57, 2 Sam 12:31) shows the same: a long s with a left nub only, against the *f* of
    *ferreis* on the same line.** So `text/orig/2SA.usfm` *ferris* at 12:31 looks wrong, and
    `data/witnesses/read-1738/2Sam1-24.tsv` (its line 1193) has the same mistake. That file is approved, so this is
    for Nathan, as a proposal against `text/orig/` (not changed here).
29. **Row 1979 *Dauide***. At 9×, the second letter after *Da* has a closed arch at the top, two stems and foot serifs
    on both stems, with no bowl at the bottom. It is an *n*, a turned *u*. **Fix**: *Danide* (as printed; 1750 *Dauide*).
    **Row 1758 *tanta***: the first letter shows only a stem and a right ear at x-height (*r*-like), but the fourth
    letter, which must be a *t*, looks exactly the same: this word is weakly inked at the tops. **Keep** *tanta*.
30. **20:6** (row 1971). The half-cut numeral beside *textorium.   Item alia* looks like a 5. At 22:16, the half-cut *16*
    beside row 2160 also looks like a 5, so a cut 6 reads as 5 on these pages. **Keep** 6.
31. **22:15–16** (rows 2159–2160). There are fragments beside 2151 (*3*), 2155 (*4*), 2159 (top of *5*), 2160 (a cut *6*)
    and 2167 (*7*). They fit *Esto fortis* (after *da.* and a wide space) and *E-quidem* (after *impauidus.* and a wide
    space). **Keep.**
32. **Footnote c)** (leaf 484). The note is printed at the page's foot under col. 0. Its call, a small italic *c*,
    stands in col. 1, row 2338, *Solomothi Iahathus, c   cuius filii* (24:23). The call's place is confirmed. Reader 09
    placed f) and g) after col. 1's text, and they are the same case (set under col. 0, called in col. 1). For
    consistency, **move** c) to after row 2338, before the catchword *fue-* (see above). The note is on the call's
    column, as with d), e), f), g).
33. **21:29** (row 2100): the page prints *ne:   non potuit Dauid eo in con-/spectum ad eius sciscitandum ora-*, with
    no *Dei*. **Keep** (1750's *Dei* is its own).
34. **24:31** (row 2355): the cut numeral stands beside *Dauide rege,   quum quidem Sa-*, with a wide space. **Keep.**
    **27:33–34**: *33* beside *vineis Semeis Ramathensis.   Rem*, *34* beside *vinariam a cellis vinariis procura-*.
    The *34*'s line has no start, so 33 *vineis* (line start) and 34 *Rem* (wide space, line above) are the only fit.
    **Keep.** **27:40**: *40* beside *dias Meronothensis;   oues et ca-* (mid-word line with a wide-space start).
    **Keep** *oues*.
35. **Footnote d) *dicitur***. The *c* has the same inner mark as the *c* of *videlicet* in the same note, a worn sort.
    **Keep** *dicitur*.
36. **27:1–16** (leaf 487 col. 0). Fragments stand beside *ferens.* (10), *Nonus* (11), *Decimus* (12),
    *Netophathita* (13), *Duodecimus* (14), *Tribuum* (15) and *duces erant* (16). Every start is at a line start or
    after a stop and a wide space. **Keep** all.
37. **Row 2632 *Ioabus.***: a round dot on the baseline with only a trace below it, like the full stop after
    *Abiathar.* a line above. **Keep** the full stop. **Row 2884 *omnî***: an accent is printed over the final *i*. At
    7–16×, it shows as a single short stroke, heavier at the left. The scan's resolution cannot tell a circumflex
    from a grave. 1738's other final-*i* accents in the read lines are circumflexes (*hîc*, *quî*, ablative *abortuî*),
    so **keep** *omnî*. **The page cannot settle the accent's form.**
38. **29:4** (row 2771). *4* stands beside *riensis,   et septem millia talen-*, a mid-word line with a wide-space start.
    **Keep** *et septem* (KJV 4 at *tria millia*, for `versify`). **29:22–30** (leaf 490 col. 1, gutter): the fragments
    by rows 2855, 2860, 2865, 2867 and 2872 fit 22 *nomine:   eoque*, 23 *vnxerunt.   Ita*, 24 *milites :   nec*,
    25 *dederunt,   eique* and 26 *Dauid igitur* (indent-free line start). **Keep.** For 27–30 no trace remains. 29
    *Solomo.   Ceterum* has a wide space. 27 *tas, quum regnasset*, 28 *triginta, mortuus* and 30 *fatidici, vna cum*
    stand at commas with ordinary spaces, placed by the KJV. **Keep.** **The page cannot settle 27, 28 and 30.**

## What the page cannot settle

- 1:1–20 numbers (margin lost entirely); 12:35–38 and 17:24–27, 18:2–4 numbers (no trace, starts clear).
- 8:31 *Gedor* or *Nadabus*; 13:15 *eam* or *sed in*; 6:37 *Tahathi* (kept) or *Assiris*; 29:27, 28, 30.
- Row 1641 comma (kept) or full stop; row 2884 circumflex (kept) or grave.
- For Nathan: 2 Sam 12:31 in the approved `text/orig/2SA.usfm` has *ferris*, but 1738 leaf 369 prints a long s
  (*serris*), as at 1 Chr 20:3.
