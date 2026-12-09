# Zechariah, the edited text: printer's slips corrected in the draft

*2026-12-09.* 1738's misprints stay in the printed text (`text/orig/ZEC.usfm`, decision 58); the edited text reads the word meant. Applied to
`text/draft/ZEC.usfm` (KJV numbering) before phase 2's verse readers start. Each word was checked on the page image (crops of leaves 1061 and
1064). Wikisource has no Zechariah; 1750 (`sources/archive/1750/text.txt`, as the readers quote it) reads the word meant in each place.

**Decision:** accept (Claude, 2026-12-09, under Nathan's standing order of 2026-12-09).

1. **9:1** the parenthesis's opening mark: row 471 prints *… tribus adspicere,)* with no opening mark anywhere in the verse (leaf 1061 col. 0,
   lines 72–75, seen). The aside is *nam Jovae est, etiam ceteros omnes homines, non solum israeliticas tribus adspicere*, 1750 prints *Damascus (nam … adspicere)* (reader 03); the explanation
   inside the oracle (KJV 'when the eyes of man, as of all the tribes of Israel, shall be toward the LORD'); the mark opens before *nam*.
    **Apply:** `Zech.9.1` la: `Damascus, nam Jovae est,` → `Damascus, (nam Jovae est,`
2. **9:13** *natus* → *natos*: row 515 prints *excibo natus, Sion, in tuos natos, Græcia* (leaf 1061 col. 1 line 41, seen; 1750 *natos*, reader 03); the object of
   *excibo* is the accusative plural, as in the parallel *tuos natos* (KJV 'raised up thy sons, O Zion, against thy sons, O Greece').
    **Apply:** `Zech.9.13` la: `excibo natus, Sion` → `excibo natos, Sion`
3. **13:4** *in duent* → *induent*: rows 740–741 print *gestamen in-* / *duent*, hyphenated across the line where 1738's margin numbers its
   verse 5 (leaf 1064 col. 0 lines 6–7); the read lines keep the two halves apart because the verse number falls between them, and the
   versification (`Zech.draft.edits.tsv`) joined them again inside KJV 13:4. The word is *induent* ('neither shall they wear a rough
   garment').
    **Apply:** `Zech.13.4` la: `gestamen in duent,` → `gestamen induent,`
4. **13:7** *disspergentur* → *dispergentur*: row 752 prints *disspergentur* (leaf 1064 col. 0 line 18, seen; 1750 *dispergentur*, reader 05); the same verse quoted in
   Matthew 26:31 and Mark 14:27 is *dispergentur* in 1573, and the printed text has no other *dissperg-*.
    **Apply:** `Zech.13.7` la: `et disspergentur oves` → `et dispergentur oves`

Also corrected in the read lines, not here: row 71 (1:17) was read *eiigat*; the page prints *eligat* (leaf 1056 col. 1 line 79, seen at full size: an l; reader 01 had kept *eiigat* and asked for it to be checked; 1750 *eligat*), so
`Zech1-14.tsv`, the printed-text draft and the edited draft were corrected to *eligat* in the same pass.
5. **14:16** *quicum que* → *quicumque*: rows 815–816 print *quicum* / *que* across the line end with no hyphen (reader 05, at 4x); one word.
    **Apply:** `Zech.14.16` la: `Ac quicum que ex` → `Ac quicumque ex`
6. **1:15** *adivvere* → *adjuvere*: 1738 prints *adiuuere* (row 62, the readers; `text/orig/ZEC.usfm` the same); the draft's u/v and i/j step turned both *u*'s
   into *v* (verse reader r1).
    **Apply:** `Zech.1.15` la: `irascerer, adivvere malum` → `irascerer, adjuvere malum`
7. **3:1** *O stendit* → *Ostendit*: 1738's drop capital *O* with *Stendit* beside it (row 136 *OStendit*), split into two words when the read line was
   built into verses (verse reader r1); the printed text has the same split, corrected by `zech-orig-fixes.md` item 2.
    **Apply:** `Zech.3.1` la: `\v 1 O stendit autem` → `\v 1 Ostendit autem`
8. **6:10, 6:14** *Holdajanis*, *Idajanis*, *Idajas* → *Holdaianis*, *Idaianis*, *Idaias*: 1738 (and 1573, canvas 639) print *Holdaianis*, *Idaianis*, *Idaias*;
   the draft's i/j step made the *i* between vowels a *j*, but in these names it is a vowel, as the settled *Banaiās*, *Jadaiās*, *Ēsāiās* (proofreader p1).
    **Apply:** `Zech.6.10` la: `Holdajanis` → `Holdaianis`
    **Apply:** `Zech.6.10` la: `Idajanis` → `Idaianis`
    **Apply:** `Zech.6.14` la: `Idajas` → `Idaias`
