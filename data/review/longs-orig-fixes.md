# The printed text: long ſ read as f (and ff as ſſ), seen on 1738's pages

*2026-12-19.* The final audit fixed these words in the edited text from 1554's and 1573's pages (HUMAN.md rows 144, 154, 157,
158); 1738's own pages had not been read for them, so `text/orig/` kept the read lines' letters. Claude has now read each on
1738's page image (`sources/archive/crops/1738-page-<leaf>.jpg`, each word enlarged three times), comparing the letter with a
sure ſ and a sure f on the same line or the next. The read lines (`data/witnesses/read-1738/`) are corrected in the same pass.
To apply: `python -m pipeline review apply data/review/longs-orig-fixes.md --items N… --to text/orig/<BOOK>.usfm --write`
(items 1–6 to `EZK.usfm`, 7 `SIR.usfm`, 8 `2ES.usfm`, 9 `1MA.usfm`, 10 `1SA.usfm`).

**Decision:** accept (Nathan, 2026-12-19: "Yes, as recommended", on Claude's walk-through of the audit's open questions);
applied to `text/orig/`.

1. **Ezek 22:15** *fordibus* → *sordibus*. Leaf 967, column 1, line 61: *et a ſor-*; the letter has the nub on the left only,
   like the ſ of *ſparſim* and *disſipabo* on the same line.
    **Apply:** `Ezek.22.15` la: `et a fordibus tuis` → `et a sordibus tuis`
2. **Ezek 24:4** *ossas* → *offas* (the reverse: ff read as ſſ). Leaf 970, column 0, lines 16–17: *eius offas* and *quasque
   offas*; both show the ff ligature, one crossbar through both stems. *Offās*, the pieces of meat, as the edited text has it.
    **Apply:** `Ezek.24.4` la: `congere eius ossas in eam, optimas quasque ossas,` → `congere eius offas in eam, optimas quasque offas,`
3. **Ezek 24:6** *forte* → *sorte*. Leaf 970, column 0, line 27: *iacta ſorte.*; the same letter as *ſuper* on that line, no
   crossbar on the right.
    **Apply:** `Ezek.24.6` la: `iacta forte.` → `iacta sorte.`
4. **Ezek 30:23** *fauciorum* → *sauciorum* (30:24 in the edited text). Leaf 977, column 0, line 5: *illo ſauciorum mo-*.
    **Apply:** `Ezek.30.23` la: `illo fauciorum` → `illo sauciorum`
5. **Ezek 35:8** *fauciis* → *sauciis*. Leaf 982, column 0, line 43: *ſauciis ferro.*; beside it *ferro*'s f has the crossbar.
    **Apply:** `Ezek.35.8` la: `fauciis ferro.` → `sauciis ferro.`
6. **Ezek 35:15** *sias* (edited *fīās*): **left as it is.** Leaf 982, column 0, line 66: the scan does not show whether the
   letter before *ias* is ſ or f (it is joined to the i, as *ſic* on line 65 is); another copy of 1738 would settle it. No
   Apply line.
7. **Sir 36:28** *confidenti* → *considenti*. Leaf 805, column 0, line 22: *conſidenti?*, the same letter as in *adueſperauerit*
   before it. 1554 prints *conſidenti* (canvas 413, seen, `sir-audit.md`).
    **Apply:** `Sir.36.28` la: `confidenti?` → `considenti?`
8. **2 Esd 14:31** *forte* → *sorte*. Leaf 1091, column 1, line 70: *terra ſorte data foret*; *foret* on the same line has the
   crossbar, *ſorte* none. 1573 *ſorte* (canvas 658, seen, `2esd-audit.md`).
    **Apply:** `2Esd.14.31` la: `terra forte data` → `terra sorte data`
9. **1 Macc 1:7** *adfectatores* → *adsectatores*. Leaf 1096, column 0, line 38: *adſectatores ſuos*, the same letter as *ſuos*.
   1573 *aſſectatores* (canvas 669, seen, `1macc-audit.md`).
    **Apply:** `1Macc.1.7` la: `adfectatores suos` → `adsectatores suos`
10. **1 Sam 16:15** *adfectatores* → *adsectatores*. Leaf 339, column 0, line 53: *adſectatores,*, the same letter as
    *ſuaſerunt* on the line above. The edited text is corrected by `audit-open-questions.md` item 1.
    **Apply:** `1Sam.16.15` la: `eius adfectatores,` → `eius adsectatores,`
