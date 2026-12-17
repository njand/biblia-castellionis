# 1 Maccabees: fixes to the edited draft (2026-12-17)

Fixes to the edited draft (`text/draft/1MA.usfm`) where 1738's misprint, or a word the read lines split at a line end, is kept in
the printed text (decision 58) but not in the edited one. Found by the verse readers (`1macc1-16-phase2/rN.md`, their evidence
there); each checked by Claude against the read lines (`data/witnesses/read-1738/1Macc1-16.tsv`) and 1750
(`sources/archive/1750/text.txt`, line numbers given), which prints 1 Maccabees line for line. The printed text
(`text/orig/1MA.usfm`) is not touched.

**Decision:** to apply to the draft by Claude as the readers' rows are merged (not settled; the edition summary lists them).

## Chapters 1–9 (r1–r3)

1. **2:1** *Matthathias* → *Mattathias*: 1738 prints *Matthathias* here only, *Mattathias* in every other verse; 1750 *Mattathias*
   (143688).
    **Apply:** `1Macc.2.1` la: `exstitit Matthathias Joannis filius` → `exstitit Mattathias Joannis filius`
2. **3:44** *con venit* → *convenit*: 1738 *Itaque con* at a line's end with no hyphen; 1750 *con-/venit* (144147–50).
    **Apply:** `1Macc.3.44` la: `Itaque con venit aliquanta` → `Itaque convenit aliquanta`
3. **5:8** *occupavit.Deinde* → *occupavit. Deinde*: no space after the stop in 1738.
    **Apply:** `1Macc.5.8` la: `occupavit.Deinde eo` → `occupavit. Deinde eo`
4. **7:5** *adpetebet* → *adpetebat*: 1738 *adpe-/tebet*; 1750 *appetebat* (145176).
    **Apply:** `1Macc.7.5` la: `qui pontificatum adpetebet,` → `qui pontificatum adpetebat,`
5. **8:23** *ab ei* → *ab eis*: 1750 *ab eis* (145552); the Vulgate *ab eis*.
    **Apply:** `1Macc.8.23` la: `hostis ab ei procul` → `hostis ab eis procul`
6. **8:30** *detraxerintue* → *detraxerintve*: u for v in the enclitic, missed by the draft's u/v pass (1750 the same).
    **Apply:** `1Macc.8.30` la: `addiderint detraxerintue, ratum` → `addiderint detraxerintve, ratum`
7. **9:9** *inquinnt* → *inquiunt*: a turned u; 1750 *inquiunt* (145709).
    **Apply:** `1Macc.9.9` la: `Non possumus, inquinnt:` → `Non possumus, inquiunt:`
8. **7:41** *Sennacheribo* → *Senacheribo*: the settled books' *Senacheribus* (one n, 21 times; 4 Esdras 7:40 *Senacheribī* set the
   same way, decision 132). One person, one form.
    **Apply:** `1Macc.7.41` la: `rege Sennacheribo tibi` → `rege Senacheribo tibi`

Not applied, for Nathan: **2:65 *Simeon*** (1738 and 1750 alike, the Greek's Συμεών; *Simon* everywhere else): Castellio's own
reading, kept.

## Chapters 10–11 (r4; evidence and 1750 lines in `1macc1-16-phase2/r4.md`)

9. **10:14** *deserverant* → *deseruerant*: 1738 prints *deseruerant*; the draft's u/v pass made a v of the vowel.
    **Apply:** `1Macc.10.14` la: `qui legem praeceptaque deserverant` → `qui legem praeceptaque deseruerant`
10. **10:49** *ugna*, *fugerun* → *pugna*, *fugerunt*: letters not printed in 1738; 1750 has both.
    **Apply:** `1Macc.10.49` la: `congressisque ugna duobus regibus, fugerun Demetriani` → `congressisque pugna duobus regibus, fugerunt Demetriani`
11. **10:68** *dolorc* → *dolore*: a broken e; 1750 *dolore*.
    **Apply:** `1Macc.10.68` la: `magno dolorc adfectus` → `magno dolore adfectus`
12. **11:6** *consalu arunt* → *consalutarunt*: a t not printed; 1750 *consalutarunt*.
    **Apply:** `1Macc.11.6` la: `inter se consalu arunt` → `inter se consalutarunt`
13. **11:9** *v* → *ut*, *elocare* → *elocaret*: letters not printed; 1750 *vt*, *elocaret*.
    **Apply:** `1Macc.11.9` la: `ea lege, v Ptolemaeus` → `ea lege, ut Ptolemaeus`
    **Apply:** `1Macc.11.9` la: `elocare, et Demetrius` → `elocaret, et Demetrius`
14. **11:14** *empestate* → *tempestate*: a t not printed; 1750 *tempestate*.
    **Apply:** `1Macc.11.14` la: `Erat ea empestate` → `Erat ea tempestate`
15. **11:49** *dexreram* → *dexteram*: 1738 *dexre-/ram*; 1750 *dexte-/ram*, one letter from the print (the book's 11:62, 11:66 *dextram*:
    the proofreader may prefer one form).
    **Apply:** `1Macc.11.49` la: `ut sibi dexreram daret` → `ut sibi dexteram daret`
16. **11:71** *Ionathanenses* → *Jonathanenses* (twice): the draft's i/j pass missed the word.
    **Apply:** `1Macc.11.71` la: `in Ionathanenses impetum` → `in Jonathanenses impetum`
    **Apply:** `1Macc.11.71` la: `ad unum Ionathanenses,` → `ad unum Jonathanenses,`

## Chapters 12–16 (r5; evidence and 1750 lines in `1macc1-16-phase2/r5.md`)

17. **12:49, 12:52** *Ionathanenses*, *Ionathanemque* → *J*: the draft's i/j pass missed them (as 11:71).
    **Apply:** `1Macc.12.49` la: `omnes Ionathanenses perimerent` → `omnes Jonathanenses perimerent`
    **Apply:** `1Macc.12.52` la: `pervenerunt, Ionathanemque et suos` → `pervenerunt, Jonathanemque et suos`
18. **14:23** *re ferre* → *referre*: split at a line's end without a hyphen.
    **Apply:** `1Macc.14.23` la: `in litteras publicas re ferre,` → `in litteras publicas referre,`
19. **14:48** *adfigerentnr* → *adfigerentur*: a turned u.
    **Apply:** `1Macc.14.48` la: `in loco celebri, adfigerentnr:` → `in loco celebri, adfigerentur:`
20. **15:10** *ad cum* → *ad eum*: 1750 *ad eum*; a worn e.
    **Apply:** `1Macc.15.10` la: `quum ad cum convenissent` → `quum ad eum convenissent`
21. **16:2** *idue* → *idque*: 1750 *idque*.
    **Apply:** `1Macc.16.2` la: `bella gessimus: idve adeo feliciter` → `bella gessimus: idque adeo feliciter`

## Found by the proofreaders (p2; `1macc1-16-phase2/p2.md`)

22. **10:30** *transiordaninae* → *transjordaninae*: the draft's i/j pass missed it (the settled *Trānsjordānīnæ*).
    **Apply:** `1Macc.10.30` la: `Galilaeae et transiordaninae, et` → `Galilaeae et transjordaninae, et`
23. **15:32** *suppellectile* → *supellectile*: 1750 *supelle-* (147648); the settled books always *supellect-*.
    **Apply:** `1Macc.15.32` la: `et aurea argenteaque suppellectile` → `et aurea argenteaque supellectile`
24. **9:36–37** *Iambris*, *Iambrinos* → *J*: the i/j pass missed the initial I before a vowel; the settled *Jambres* (2 Tim 3:8),
    the Vulgate *Jambri*.
    **Apply:** `1Macc.9.36` la: `Sed Iambris nati` → `Sed Jambris nati`
    **Apply:** `1Macc.9.37` la: `fratri, Iambrinos insignes` → `fratri, Jambrinos insignes`
