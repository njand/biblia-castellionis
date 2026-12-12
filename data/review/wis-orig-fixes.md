# Wisdom in the printed text: corrections after its approval

*2026-12-12.* Found in phase 2 (verse readers r2 and r4) after the printed text was approved (Nathan, 2026-12-12), checked by Claude on
the read lines and the line sheets. The same places are in the draft, which items 2 and 5 correct now. To apply items 1, 3 and 4 once
accepted: `python -m pipeline review apply data/review/wis-orig-fixes.md --items 1 3 4 --to text/orig/WIS.usfm --write`.

**Decision:** items 2 and 5 applied to the draft (Claude, 2026-12-12; the draft is unsettled). Items 1, 3 and 4 accepted (Nathan, 2026-12-12: "Yes, as recommended", on `wis1-19-edition.md`) and applied to `text/orig/WIS.usfm`.

1. **Wis 9:17–18** *de* | *deris* → *dederis,* | *sanctumque*. 1738 breaks *dederis* at its page turn: leaf 762, column 1, line 105
   *cognoscere, nisi tu sapientiam de-*, catchword *deris*; leaf 763, column 0, line 4 *#18 deris, sanctumque tuum spiri-*. The verse
   number 18 stands in the margin of the line that begins with the word's second half, and the build split the word at it. The verse
   begins at *sanctumque*, as Wikisource has it (*sapientiam dederis,* in 9:17); the Vulgate's 9:17 and the Greek's likewise end with the
   giving of wisdom and go on with the sending of the spirit. A division, not a reading: the words stay as printed.
    **Apply:** `Wis.9.17` la: `nisi tu sapientiam de` → `nisi tu sapientiam dederis,`
    **Apply:** `Wis.9.18` la: `deris, sanctumque tuum` → `sanctumque tuum`
2. **The draft, the same.**
    **Apply:** `Wis.9.17` la: `nisi tu sapientiam de` → `nisi tu sapientiam dederis,`
    **Apply:** `Wis.9.18` la: `deris, sanctumque tuum` → `sanctumque tuum`
3. **Wis 19:12** *fontes* → *sontes* (long ſ read as f, as Isaiah 33:14 *sontes*). Leaf 771, column 1, line 100 (sheet
   `Wis1-19.voted-107.jpg`, row 1507): *c ſontes inuaſiſſent pœnæ, non ſine*; its first letter has no crossbar and matches the ſ of
   *ſupplicio* and *ſeruitutem* on the same sheet (rows 1514–1515). The sense wants the guilty (the Greek 19:13 *αἱ τιμωρίαι τοῖς ἁμαρτωλοῖς ἐπῆλθον*, the Vulgate 19:12
   *peccatoribus*; Wikisource *sontes*), and 1738's own footnote *c) Ægyptios*, called just before the word, glosses a word for people
   (reader r4).
    **Apply:** `Wis.19.12` la: `quum interim fontes inuasissent` → `quum interim sontes inuasissent`
4. **Wis 19:15** *ve ro* → *vero*: a word broken at a line end with no hyphen printed (leaf 772, column 0, lines 8–9, *Iam ve* / *ro
   quonam*; sheet 107, rows 1514–1515), not a word division; the read lines joined the two lines with a space. Proposed as the line
   break it is; if Nathan prefers the page's lines kept literally, leave the printed text and fix only the draft (item 5).
    **Apply:** `Wis.19.15` la: `Iam ve ro quonam` → `Iam vero quonam`
5. **The draft, items 3 and 4.**
    **Apply:** `Wis.19.12` la: `quum interim fontes invasissent` → `quum interim sontes invasissent`
    **Apply:** `Wis.19.15` la: `Jam ve ro quonam` → `Jam vero quonam`
