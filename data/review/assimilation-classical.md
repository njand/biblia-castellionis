# Prefix assimilation by the classical evidence (settled text and rules)

**Superseded** 2026-12-29 by `familiar-prefixes.md`: familiar spellings throughout (Nathan).

*2026-11-30, on Nathan's "proceed to the next step. I want to follow the classical evidence as best as possible. Where
evidence is sparse or mixed for individual words, draw on the larger patterns to try to maintain consistency." The
evidence by context: `assimilation-survey.md`. This file widens decision 81 (five verbs) to every compound of *ad-*,
*con-*, *in-*, *ob-* and *sub-* in the edition, and replaces decision 37's *ad-* assimilated (which followed Nathan's
2019 chapters, not classical usage). The printed texts (`text/orig/`) keep Castellio's spelling (decision 58).*

*Amended 2026-12-28 by `assimilation-gaffiot.md` (decision 163): near ties go to Gaffiot's headword, and some classical and
Cicero counts below are faulty; the corrected ones are in `assimilation-gaffiot/stems-corrected.tsv`.*

**Decision:** accept (Nathan, 2026-11-30, in the side session: "No, let's just go with your proposals based on the corpus evidence. Can you send the request back to the main chat, so that it can update these spellings in Job, and the rest of the Bible, and save these standards for future readings?"; confirmed in the Job session: "Apply it all, then settle"); applied 2026-11-30

## Method

- **Every word** of the settled books (`data/gold/`), the drafts' previews and the spelling rules that begins with one
  of these prefixes in either spelling (*adf-*/*aff-*, *conl-*/*coll-*, *inr-*/*irr-* …) was keyed by its prefix and
  the next two letters (about one verb or adjective each): 453 keys. Both spellings of each key were counted in the
  corpus (`python -m pipeline latin attest --count`, a prefix match): hits in the republican, classical, augustan and
  silver eras, and Cicero's. Counts: `assimilation-classical/stems.tsv`; each key's decision:
  `assimilation-classical/decisions.tsv`; the scripts beside them.
- **Each key decided** (Nathan's rule): **classical** where one spelling has at least twice the other's classical
  hits (20 or more in all) and Cicero does not clearly prefer the other (57 keys with words to change); else
  **Cicero** where he has at least twice as many of one (10 or more; 6 keys); else the **pattern** of its context in the
  survey (48 keys): *ad-* kept before *f, g, l, n, q, s* + vowel, *st*; assimilated before *c, p, r, sp, sc, t*;
  *con-* kept before *l*, assimilated before *m, p, b, r*; *in-* kept before *l, r*, assimilated before *m, p, b*;
  *ob-* assimilated; *sub-* assimilated but before *r*.
- **Claude's calls** where a key merges two words or the corpus misleads: *acquiēscō* assimilated (Cicero 0 : 16; its
  key held *adquīrō*, which stays as decision 81 has it); *adstringō* kept (the key caught *astrum*); *immittō*
  assimilated (*inmitt-*/*inmis-* 157 : 285 classical, Cicero 13 : 9, so *in-* + *m*'s pattern); *aggregō* (from
  *grex*) assimilated, apart from *aggredior*; *adsūmō* kept (no clear majority: the pattern; the settled *assum* "I am
  present" is *adsum*). Left alone as not compounds of these prefixes: the names (*Astarōth*, *Assur*, *Assuērus*,
  *Adriēl*, *Annās*, *Allōn* …), *ille* words (*illāc*, *illōque*), *allium*, *assus* "roast" (*assāmenta*), *collis*,
  *asser* "plank", *collyris*, *submoenia*.
- **Cautions**: the corpus reproduces modern printed editions (the editors' spellings of the classical authors); a key
  of five letters can still join words of different families (checked by eye in the list below).

## For you

1. **Accept the respelling of the settled text?** 1,493 words in 1,415 verses, 87 stems (below, one item each, grouped by
   stem with its counts and how it was decided; every Apply line checks `ok` against `text/`). The largest:
   *adloquor* 167 and *adlocūtus* 116 (classical 88 : 30, 31 : 11), *adgredior* 138 (449 : 154, Cicero 35 : 0),
   *conlocō* 125 (Cicero 166 : 78), *adferō* 100, *adficiō* 66, *adfectus* 95, *adsum* 47, *inlūstrō* 41,
   *conloquor* 41, *inritus* 38, *summittō*/*summissus* 47 (the other way: 462 : 59), *adflātus* 31, *conlaudō* 30.
   **The closest calls** (the pattern decided against one of the two measures): *adligō* (classical 36 : 265 for
   *allig-*, Cicero 17 : 0 for *adlig-*: kept *ad-*, 16 words), *adlātus* (136 : 161, Cicero 54 : 27: kept *ad-*, 13),
   *conloquor* (169 : 145, 27 : 17), *summittō* (112 : 114, Cicero 5 : 0: assimilated, 10), *offirmō* (2 : 8: 12 words
   of *obfirm-* → *offirm-*), *adserō* (135 : 82; the verb only).
2. **The spelling rules** (`data/rules/orthography.tsv`), for the drafts to come: **262 approved word rows that
   assimilate** these stems set to `rejected` (`assimilation-classical/rules-reject.tsv`: *adfero → affero*, *adficio →
   afficio*, *adloquitur → alloquitur*, *adsideo → assideo* …), **5 changed** to give the kept prefix
   (`rules-modify.tsv`: *assumto → adsumpto*, *ascivisti → adscisti* …), and **92 stem rules added**
   (`rules-add.tsv`: *affer- → adfer-*, *alloq- → adloq-*, *irrit- → inrit-*, *submis- → summis-* …; narrowed where a
   stem would catch another word: *aggred-*, *aggress-* not *aggre-*; the verb *assert-*, *asseru-* … not the noun
   *asser*). Checked: no name in the settled books or the drafts begins with an added stem. **Accept?**
3. **Job 15:8 *adlicuistī* → *adlēxistī*** (the classical perfect of *adliciō*, Gaffiot *lēxī*; *-licuī* is late:
   corpus *adlicu-* 1, *allicu-* 2), with *adliciō* kept by its pattern (classical 19 : 27, Cicero 11 : 17: no clear
   majority). A draft fix for Job (`job1-42-draft-fixes.md` §3), since Job is not settled; the printed text keeps
   *adlicuisti*. **Accept?**
4. **Job's six forms** (`job1-42-edition.md` point 9) follow from 1–2: *adfingēns*, *adlicuistī*/*adlēxistī*,
   *adluentibus*, *adsit* keep *ad-*; *obsepsit* → *obsæpsit* (classical *obsaep-* 24 : 11) is a separate spelling row.

To apply once accepted: the items with `python -m pipeline review apply data/review/assimilation-classical.md
--write`; the rule rows as listed; `python -m pipeline gold` for the books changed; Job's preview rerun.

## The words

**Decision:** accept all (Nathan, 2026-11-30: points 1–4, as the Decision at the head)


### *adcre-* (was *accre-*): classical 24 : 12, Cicero 0 : 0; classical

1. **1Sam 2:33** *accrēverint* → *adcrēverint*.
    **Apply:** `1Sam.2.33` la: `accrēverint` → `adcrēverint`

### *adfab-* (was *affab-*): classical 16 : 4, Cicero 2 : 0; classical

2. **1Pet 3:8** *affābilēs* → *adfābilēs*.
    **Apply:** `1Pet.3.8` la: `affābilēs` → `adfābilēs`
3. **Num 12:8** *affābor* → *adfābor*.
    **Apply:** `Num.12.8` la: `affābor` → `adfābor`

### *adfan-* (was *affan-*): classical 1 : 0, Cicero 0 : 0; pattern

4. **Acts 26:14** *affantem* → *adfantem*.
    **Apply:** `Acts.26.14` la: `affantem` → `adfantem`
5. **Exod 29:42** *affandō* → *adfandō*.
    **Apply:** `Exod.29.42` la: `affandō` → `adfandō`

### *adfar-* (was *affar-*): classical 11 : 1, Cicero 2 : 0; pattern

6. **2Sam 19:7** *affāre* → *adfāre*.
    **Apply:** `2Sam.19.7` la: `affāre` → `adfāre`

### *adfat-* (was *affat-*): classical 111 : 18, Cicero 9 : 0; classical

7. **Deut 31:1** *affātus* → *adfātus*.
    **Apply:** `Deut.31.1` la: `affātus` → `adfātus`
8. **Deut 31:7** *affātus* → *adfātus*.
    **Apply:** `Deut.31.7` la: `affātus` → `adfātus`
9. **Deut 31:16** *affātus* → *adfātus*.
    **Apply:** `Deut.31.16` la: `affātus` → `adfātus`
10. **Deut 32:48** *affātus* → *adfātus*.
    **Apply:** `Deut.32.48` la: `affātus` → `adfātus`
11. **Gen 15:7** *affātus* → *adfātus*.
    **Apply:** `Gen.15.7` la: `affātus` → `adfātus`
12. **Gen 24:25** *affatim* → *adfatim*.
    **Apply:** `Gen.24.25` la: `affatim` → `adfatim`
13. **John 6:61** *affātur* → *adfātur*.
    **Apply:** `John.6.61` la: `affātur` → `adfātur`
14. **John 16:19** *affātus* → *adfātus*.
    **Apply:** `John.16.19` la: `affātus` → `adfātus`
15. **John 19:10** *affātur* → *adfātur*.
    **Apply:** `John.19.10` la: `affātur` → `adfātur`
16. **Luke 2:34** *affātus* → *adfātus*.
    **Apply:** `Luke.2.34` la: `affātus` → `adfātus`
17. **Luke 5:22** *affātus* → *adfātus*.
    **Apply:** `Luke.5.22` la: `affātus` → `adfātus`
18. **Luke 10:2** *affātus* → *adfātus*.
    **Apply:** `Luke.10.2` la: `affātus` → `adfātus`
19. **Luke 14:5** *affātus* → *adfātus*.
    **Apply:** `Luke.14.5` la: `affātus` → `adfātus`
20. **Matt 26:63** *affātus* → *adfātus*.
    **Apply:** `Matt.26.63` la: `affātus` → `adfātus`
21. **Num 12:2** *affātus* → *adfātus*.
    **Apply:** `Num.12.2` la: `Mōsem affātus` → `Mōsem adfātus`
22. **Num 12:2** *affātus* → *adfātus*.
    **Apply:** `Num.12.2` la: `quoque affātus` → `quoque adfātus`
23. **Num 18:25** *affātus* → *adfātus*.
    **Apply:** `Num.18.25` la: `affātus` → `adfātus`
24. **Num 28:1** *affātus* → *adfātus*.
    **Apply:** `Num.28.1` la: `affātus` → `adfātus`
25. **Rev 7:13** *affātus* → *adfātus*.
    **Apply:** `Rev.7.13` la: `affātus` → `adfātus`

### *adfec-* (was *affec-*): classical 725 : 290, Cicero 131 : 78; classical

26. **1Chr 19:2** *affectus* → *adfectus*.
    **Apply:** `1Chr.19.2` la: `affectus` → `adfectus`
27. **1Chr 21:14** *affēcit* → *adfēcit*.
    **Apply:** `1Chr.21.14` la: `affēcit` → `adfēcit`
28. **1Chr 29:18** *affectiōnem* → *adfectiōnem*.
    **Apply:** `1Chr.29.18` la: `affectiōnem` → `adfectiōnem`
29. **1Cor 12:31** *Affectāte* → *Adfectāte*.
    **Apply:** `1Cor.12.31` la: `Affectāte` → `Adfectāte`
30. **1Cor 14:1** *affectāte* → *adfectāte*.
    **Apply:** `1Cor.14.1` la: `affectāte` → `adfectāte`
31. **1Cor 14:12** *affectātōrēs* → *adfectātōrēs*.
    **Apply:** `1Cor.14.12` la: `affectātōrēs` → `adfectātōrēs`
32. **1Kgs 3:6** *affēcistī* → *adfēcistī*.
    **Apply:** `1Kgs.3.6` la: `affēcistī` → `adfēcistī`
33. **1Kgs 8:66** *affēcerat* → *adfēcerat*.
    **Apply:** `1Kgs.8.66` la: `affēcerat` → `adfēcerat`
34. **1Kgs 9:8** *affēcerit* → *adfēcerit*.
    **Apply:** `1Kgs.9.8` la: `affēcerit` → `adfēcerit`
35. **1Kgs 16:3** *affēcī* → *adfēcī*.
    **Apply:** `1Kgs.16.3` la: `affēcī` → `adfēcī`
36. **1Kgs 19:2** *affēcerit* → *adfēcerit*.
    **Apply:** `1Kgs.19.2` la: `affēcerit` → `adfēcerit`
37. **1Kgs 19:2** *affectus* → *adfectus*.
    **Apply:** `1Kgs.19.2` la: `affectus` → `adfectus`
38. **1Kgs 22:34** *affectum* → *adfectum*.
    **Apply:** `1Kgs.22.34` la: `affectum` → `adfectum`
39. **1Pet 3:8** *affectī* → *adfectī*.
    **Apply:** `1Pet.3.8` la: `affectī` → `adfectī`
40. **1Sam 1:15** *affectiōnem* → *adfectiōnem*.
    **Apply:** `1Sam.1.15` la: `affectiōnem` → `adfectiōnem`
41. **1Sam 4:8** *affēcissent* → *adfēcissent*.
    **Apply:** `1Sam.4.8` la: `affēcissent` → `adfēcissent`
42. **1Sam 5:9** *affectīs* → *adfectīs*.
    **Apply:** `1Sam.5.9` la: `affectīs` → `adfectīs`
43. **1Sam 6:9** *affēcit* → *adfēcit*.
    **Apply:** `1Sam.6.9` la: `affēcit` → `adfēcit`
44. **1Sam 16:15** *affectātōrēs* → *adfectātōrēs*.
    **Apply:** `1Sam.16.15` la: `affectātōrēs` → `adfectātōrēs`
45. **1Sam 17:45** *affēcistī* → *adfēcistī*.
    **Apply:** `1Sam.17.45` la: `affēcistī` → `adfēcistī`
46. **1Sam 19:8** *affectōs* → *adfectōs*.
    **Apply:** `1Sam.19.8` la: `affectōs` → `adfectōs`
47. **1Sam 20:34** *affectus* → *adfectus*.
    **Apply:** `1Sam.20.34` la: `affectus` → `adfectus`
48. **1Sam 24:17** *affēcī* → *adfēcī*.
    **Apply:** `1Sam.24.17` la: `affēcī` → `adfēcī`
49. **1Sam 25:7** *affēcimus* → *adfēcimus*.
    **Apply:** `1Sam.25.7` la: `affēcimus` → `adfēcimus`
50. **1Sam 25:15** *affectī* → *adfectī*.
    **Apply:** `1Sam.25.15` la: `affectī` → `adfectī`
51. **1Sam 25:31** *affectus* → *adfectus*.
    **Apply:** `1Sam.25.31` la: `affectus` → `adfectus`
52. **2Chr 1:8** *affēcistī* → *adfēcistī*.
    **Apply:** `2Chr.1.8` la: `affēcistī` → `adfēcistī`
53. **2Chr 6:24** *affectī* → *adfectī*.
    **Apply:** `2Chr.6.24` la: `affectī` → `adfectī`
54. **2Chr 7:10** *affēcerat* → *adfēcerat*.
    **Apply:** `2Chr.7.10` la: `affēcerat` → `adfēcerat`
55. **2Chr 7:21** *affēcerit* → *adfēcerit*.
    **Apply:** `2Chr.7.21` la: `affēcerit` → `adfēcerit`
56. **2Chr 21:18** *affēcit* → *adfēcit*.
    **Apply:** `2Chr.21.18` la: `affēcit` → `adfēcit`
57. **2Chr 24:22** *affectus* → *adfectus*.
    **Apply:** `2Chr.24.22` la: `affectus` → `adfectus`
58. **2Chr 24:25** *affectum* → *adfectum*.
    **Apply:** `2Chr.24.25` la: `affectum` → `adfectum`
59. **2Chr 34:24** *affectūrus* → *adfectūrus*.
    **Apply:** `2Chr.34.24` la: `affectūrus` → `adfectūrus`
60. **2Cor 7:7** *affectus* → *adfectus*.
    **Apply:** `2Cor.7.7` la: `affectus` → `adfectus`
61. **2Cor 7:8** *affēcerim* → *adfēcerim*.
    **Apply:** `2Cor.7.8` la: `affēcerim` → `adfēcerim`
62. **2Cor 7:9** *affectī* → *adfectī*.
    **Apply:** `2Cor.7.9` la: `affectī` → `adfectī`
63. **2Cor 11:24** *affectus* → *adfectus*.
    **Apply:** `2Cor.11.24` la: `affectus` → `adfectus`
64. **2Kgs 8:12** *affectūrus* → *adfectūrus*.
    **Apply:** `2Kgs.8.12` la: `affectūrus` → `adfectūrus`
65. **2Kgs 15:5** *affectus* → *adfectus*.
    **Apply:** `2Kgs.15.5` la: `affectus` → `adfectus`
66. **2Sam 10:2** *affectus* → *adfectus*.
    **Apply:** `2Sam.10.2` la: `affectus` → `adfectus`
67. **2Sam 12:15** *affēcit* → *adfēcit*.
    **Apply:** `2Sam.12.15` la: `affēcit` → `adfēcit`
68. **2Tim 4:14** *affēcit* → *adfēcit*.
    **Apply:** `2Tim.4.14` la: `affēcit` → `adfēcit`
69. **Acts 14:15** *affectiōnibus* → *adfectiōnibus*.
    **Apply:** `Acts.14.15` la: `affectiōnibus` → `adfectiōnibus`
70. **Col 3:12** *affectum* → *adfectum*.
    **Apply:** `Col.3.12` la: `affectum` → `adfectum`
71. **Deut 8:3** *affectōs* → *adfectōs*.
    **Apply:** `Deut.8.3` la: `affectōs` → `adfectōs`
72. **Deut 21:22** *affēceritis* → *adfēceritis*.
    **Apply:** `Deut.21.22` la: `affēceritis` → `adfēceritis`
73. **Deut 29:22** *affēcerit* → *adfēcerit*.
    **Apply:** `Deut.29.22` la: `affēcerit` → `adfēcerit`
74. **Exod 18:1** *affēcisset* → *adfēcisset*.
    **Apply:** `Exod.18.1` la: `affēcisset` → `adfēcisset`
75. **Exod 21:8** *affēcit* → *adfēcit*.
    **Apply:** `Exod.21.8` la: `affēcit` → `adfēcit`
76. **Ezra 6:22** *affēcisset* → *adfēcisset*.
    **Apply:** `Ezra.6.22` la: `affēcisset` → `adfēcisset`
77. **Gen 26:29** *affēcimus* → *adfēcimus*.
    **Apply:** `Gen.26.29` la: `affēcimus` → `adfēcimus`
78. **Gen 32:10** *affēcistī* → *adfēcistī*.
    **Apply:** `Gen.32.10` la: `affēcistī` → `adfēcistī`
79. **Heb 3:3** *affectus* → *adfectus*.
    **Apply:** `Heb.3.3` la: `affectus` → `adfectus`
80. **Heb 10:29** *affēcerit* → *adfēcerit*.
    **Apply:** `Heb.10.29` la: `affēcerit` → `adfēcerit`
81. **Judg 15:8** *affectīs* → *adfectīs*.
    **Apply:** `Judg.15.8` la: `affectīs` → `adfectīs`
82. **Judg 15:18** *affectus* → *adfectus*.
    **Apply:** `Judg.15.18` la: `affectus` → `adfectus`
83. **Judg 18:7** *affectante* → *adfectante*.
    **Apply:** `Judg.18.7` la: `affectante` → `adfectante`
84. **Judg 20:5** *affēcērunt* → *adfēcērunt*.
    **Apply:** `Judg.20.5` la: `affēcērunt` → `adfēcērunt`
85. **Lev 13:3** *affectiōnem* → *adfectiōnem*.
    **Apply:** `Lev.13.3` la: `affectiōnem` → `adfectiōnem`
86. **Lev 13:3** *affectū* → *adfectū*.
    **Apply:** `Lev.13.3` la: `in affectū` → `in adfectū`
87. **Lev 13:3** *affectūs* → *adfectūs*.
    **Apply:** `Lev.13.3` la: `affectūs` → `adfectūs`
88. **Lev 13:6** *affectus* → *adfectus*.
    **Apply:** `Lev.13.6` la: `affectus` → `adfectus`
89. **Lev 13:9** *affectus* → *adfectus*.
    **Apply:** `Lev.13.9` la: `affectus` → `adfectus`
90. **Lev 13:17** *affectum* → *adfectum*.
    **Apply:** `Lev.13.17` la: `affectum` → `adfectum`
91. **Lev 13:21** *affectum* → *adfectum*.
    **Apply:** `Lev.13.21` la: `affectum` → `adfectum`
92. **Lev 13:29** *affectus* → *adfectus*.
    **Apply:** `Lev.13.29` la: `affectus` → `adfectus`
93. **Lev 13:30** *affectus* → *adfectus*.
    **Apply:** `Lev.13.30` la: `affectus` → `adfectus`
94. **Lev 13:31** *affectum* → *adfectum*.
    **Apply:** `Lev.13.31` la: `affectum` → `adfectum`
95. **Lev 13:42** *affectus* → *adfectus*.
    **Apply:** `Lev.13.42` la: `affectus` → `adfectus`
96. **Lev 13:45** *affectus* → *adfectus*.
    **Apply:** `Lev.13.45` la: `affectus` → `adfectus`
97. **Lev 13:56** *affectiōnem* → *adfectiōnem*.
    **Apply:** `Lev.13.56` la: `affectiōnem` → `adfectiōnem`
98. **Lev 13:57** *affectus* → *adfectus*.
    **Apply:** `Lev.13.57` la: `affectus` → `adfectus`
99. **Lev 14:32** *affectī* → *adfectī*.
    **Apply:** `Lev.14.32` la: `affectī` → `adfectī`
100. **Lev 14:34** *affēcerō* → *adfēcerō*.
    **Apply:** `Lev.14.34` la: `affēcerō` → `adfēcerō`
101. **Lev 24:20** *affēcerit* → *adfēcerit*.
    **Apply:** `Lev.24.20` la: `affēcerit` → `adfēcerit`
102. **Luke 20:11** *affectum* → *adfectum*.
    **Apply:** `Luke.20.11` la: `affectum` → `adfectum`
103. **Mark 1:32** *affectī* → *adfectī*.
    **Apply:** `Mark.1.32` la: `affectī` → `adfectī`
104. **Mark 2:17** *affectī* → *adfectī*.
    **Apply:** `Mark.2.17` la: `affectī` → `adfectī`
105. **Mark 6:55** *affectōs* → *adfectōs*.
    **Apply:** `Mark.6.55` la: `affectōs` → `adfectōs`
106. **Matt 4:24** *affectī* → *adfectī*.
    **Apply:** `Matt.4.24` la: `affectī` → `adfectī`
107. **Matt 8:16** *affectōs* → *adfectōs*.
    **Apply:** `Matt.8.16` la: `affectōs` → `adfectōs`
108. **Matt 9:12** *affectī* → *adfectī*.
    **Apply:** `Matt.9.12` la: `affectī` → `adfectī`
109. **Neh 13:18** *affēcit* → *adfēcit*.
    **Apply:** `Neh.13.18` la: `affēcit` → `adfēcit`
110. **Num 11:33** *affēcit* → *adfēcit*.
    **Apply:** `Num.11.33` la: `affēcit` → `adfēcit`
111. **Num 14:37** *affectī* → *adfectī*.
    **Apply:** `Num.14.37` la: `affectī` → `adfectī`
112. **Num 16:10** *affectētis* → *adfectētis*.
    **Apply:** `Num.16.10` la: `affectētis` → `adfectētis`
113. **Phil 1:8** *affectiōne* → *adfectiōne*.
    **Apply:** `Phil.1.8` la: `affectiōne` → `adfectiōne`
114. **Rev 16:2** *affectī* → *adfectī*.
    **Apply:** `Rev.16.2` la: `affectī` → `adfectī`
115. **Rev 18:6** *affēcit* → *adfēcit*.
    **Apply:** `Rev.18.6` la: `affēcit` → `adfēcit`
116. **Rom 8:5** *affectī* → *adfectī*.
    **Apply:** `Rom.8.5` la: `affectī` → `adfectī`
117. **Rom 8:6** *affectiō* → *adfectiō*.
    **Apply:** `Rom.8.6` la: `affectiō` → `adfectiō`
118. **Rom 8:7** *affectiō* → *adfectiō*.
    **Apply:** `Rom.8.7` la: `affectiō` → `adfectiō`
119. **Rom 8:27** *affectiō* → *adfectiō*.
    **Apply:** `Rom.8.27` la: `affectiō` → `adfectiō`
120. **Ruth 1:20** *affēcit* → *adfēcit*.
    **Apply:** `Ruth.1.20` la: `affēcit` → `adfēcit`

### *adfer-* (was *affer-*): classical 721 : 279, Cicero 352 : 117; classical

121. **1Chr 12:40** *afferēbant* → *adferēbant*.
    **Apply:** `1Chr.12.40` la: `afferēbant` → `adferēbant`
122. **1Chr 16:29** *afferte* → *adferte*.
    **Apply:** `1Chr.16.29` la: `afferte` → `adferte`
123. **1Kgs 1:42** *affers* → *adfers*.
    **Apply:** `1Kgs.1.42` la: `affers` → `adfers`
124. **1Kgs 10:25** *afferrent* → *adferrent*.
    **Apply:** `1Kgs.10.25` la: `afferrent` → `adferrent`
125. **1Kgs 17:6** *afferentibus* → *adferentibus*.
    **Apply:** `1Kgs.17.6` la: `afferentibus` → `adferentibus`
126. **1Kgs 17:11** *afferat* → *adferat*.
    **Apply:** `1Kgs.17.11` la: `afferat` → `adferat`
127. **1Kgs 17:13** *affertō* → *adfertō*.
    **Apply:** `1Kgs.17.13` la: `affertō` → `adfertō`
128. **1Pet 1:13** *afferendum* → *adferendum*.
    **Apply:** `1Pet.1.13` la: `afferendum` → `adferendum`
129. **1Sam 2:19** *afferēbat* → *adferēbat*.
    **Apply:** `1Sam.2.19` la: `afferēbat` → `adferēbat`
130. **1Sam 9:7** *afferēmus* → *adferēmus*.
    **Apply:** `1Sam.9.7` la: `afferēmus` → `adferēmus`
131. **1Sam 10:27** *afferrent* → *adferrent*.
    **Apply:** `1Sam.10.27` la: `afferrent` → `adferrent`
132. **1Sam 14:18** *afferret* → *adferret*.
    **Apply:** `1Sam.14.18` la: `afferret` → `adferret`
133. **1Sam 16:20** *afferret* → *adferret*.
    **Apply:** `1Sam.16.20` la: `afferret` → `adferret`
134. **1Sam 18:17** *afferret* → *adferret*.
    **Apply:** `1Sam.18.17` la: `afferret` → `adferret`
135. **1Sam 19:15** *afferrent* → *adferrent*.
    **Apply:** `1Sam.19.15` la: `afferrent` → `adferrent`
136. **1Sam 22:17** *afferre* → *adferre*.
    **Apply:** `1Sam.22.17` la: `afferre` → `adferre`
137. **1Sam 24:6** *afferam* → *adferam*.
    **Apply:** `1Sam.24.6` la: `afferam` → `adferam`
138. **1Sam 24:13** *afferam* → *adferam*.
    **Apply:** `1Sam.24.13` la: `afferam` → `adferam`
139. **1Sam 25:27** *afferō* → *adferō*.
    **Apply:** `1Sam.25.27` la: `afferō` → `adferō`
140. **1Sam 26:11** *afferam* → *adferam*.
    **Apply:** `1Sam.26.11` la: `afferam` → `adferam`
141. **1Sam 26:23** *afferre* → *adferre*.
    **Apply:** `1Sam.26.23` la: `afferre` → `adferre`
142. **2Chr 9:24** *afferrent* → *adferrent*.
    **Apply:** `2Chr.9.24` la: `afferrent` → `adferrent`
143. **2Chr 24:9** *afferrētur* → *adferrētur*.
    **Apply:** `2Chr.24.9` la: `afferrētur` → `adferrētur`
144. **2Chr 24:10** *afferēbant* → *adferēbant*.
    **Apply:** `2Chr.24.10` la: `afferēbant` → `adferēbant`
145. **2Chr 24:11** *Afferēbātur* → *Adferēbātur*.
    **Apply:** `2Chr.24.11` la: `Afferēbātur` → `Adferēbātur`
146. **2Chr 31:6** *afferēbant* → *adferēbant*.
    **Apply:** `2Chr.31.6` la: `afferēbant` → `adferēbant`
147. **2Chr 32:23** *afferēbant* → *adferēbant*.
    **Apply:** `2Chr.32.23` la: `afferēbant` → `adferēbant`
148. **2Cor 6:3** *afferimus* → *adferimus*.
    **Apply:** `2Cor.6.3` la: `afferimus` → `adferimus`
149. **2Kgs 2:20** *afferrī* → *adferrī*.
    **Apply:** `2Kgs.2.20` la: `afferrī` → `adferrī`
150. **2Kgs 4:41** *afferrī* → *adferrī*.
    **Apply:** `2Kgs.4.41` la: `afferrī` → `adferrī`
151. **2Kgs 6:2** *afferrent* → *adferrent*.
    **Apply:** `2Kgs.6.2` la: `afferrent` → `adferrent`
152. **2Kgs 10:6** *afferte* → *adferte*.
    **Apply:** `2Kgs.10.6` la: `afferte` → `adferte`
153. **2Kgs 23:16** *afferenda* → *adferenda*.
    **Apply:** `2Kgs.23.16` la: `afferenda` → `adferenda`
154. **2Sam 1:10** *afferō* → *adferō*.
    **Apply:** `2Sam.1.10` la: `afferō` → `adferō`
155. **2Sam 18:25** *afferre* → *adferre*.
    **Apply:** `2Sam.18.25` la: `afferre` → `adferre`
156. **2Tim 4:13** *affertō* → *adfertō*.
    **Apply:** `2Tim.4.13` la: `affertō` → `adfertō`
157. **Acts 4:34** *afferēbant* → *adferēbant*.
    **Apply:** `Acts.4.34` la: `afferēbant` → `adferēbant`
158. **Acts 17:20** *affers* → *adfers*.
    **Apply:** `Acts.17.20` la: `affers` → `adfers`
159. **Acts 19:12** *afferrentur* → *adferrentur*.
    **Apply:** `Acts.19.12` la: `afferrentur` → `adferrentur`
160. **Deut 12:6** *affertōte* → *adfertōte*.
    **Apply:** `Deut.12.6` la: `affertōte` → `adfertōte`
161. **Deut 12:26** *affertōte* → *adfertōte*.
    **Apply:** `Deut.12.26` la: `affertōte` → `adfertōte`
162. **Deut 26:10** *afferō* → *adferō*.
    **Apply:** `Deut.26.10` la: `afferō` → `adferō`
163. **Exod 7:4** *afferam* → *adferam*.
    **Apply:** `Exod.7.4` la: `afferam` → `adferam`
164. **Exod 14:13** *afferet* → *adferet*.
    **Apply:** `Exod.14.13` la: `afferet` → `adferet`
165. **Exod 27:20** *afferant* → *adferant*.
    **Apply:** `Exod.27.20` la: `afferant` → `adferant`
166. **Exod 29:3** *affertō* → *adfertō*.
    **Apply:** `Exod.29.3` la: `affertō` → `adfertō`
167. **Exod 32:2** *afferrent* → *adferrent*.
    **Apply:** `Exod.32.2` la: `afferrent` → `adferrent`
168. **Exod 34:12** *afferat* → *adferat*.
    **Apply:** `Exod.34.12` la: `afferat` → `adferat`
169. **Exod 34:26** *affertō* → *adfertō*.
    **Apply:** `Exod.34.26` la: `affertō` → `adfertō`
170. **Exod 35:22** *afferēbant* → *adferēbant*.
    **Apply:** `Exod.35.22` la: `afferēbant` → `adferēbant`
171. **Gen 22:12** *afferre* → *adferre*.
    **Apply:** `Gen.22.12` la: `afferre` → `adferre`
172. **Gen 27:4** *afferēs* → *adferēs*.
    **Apply:** `Gen.27.4` la: `afferēs` → `adferēs`
173. **Gen 27:9** *affertō* → *adfertō*.
    **Apply:** `Gen.27.9` la: `affertō` → `adfertō`
174. **Gen 37:22** *afferrent* → *adferrent*.
    **Apply:** `Gen.37.22` la: `afferrent` → `adferrent`
175. **Gen 44:16** *afferēmus* → *adferēmus*.
    **Apply:** `Gen.44.16` la: `afferēmus` → `adferēmus`
176. **John 18:29** *affertis* → *adfertis*.
    **Apply:** `John.18.29` la: `affertis` → `adfertis`
177. **John 20:27** *Affer* → *Adfer*.
    **Apply:** `John.20.27` la: `Affer` → `Adfer`
178. **John 20:27** *affer* → *adfer*.
    **Apply:** `John.20.27` la: `affer` → `adfer`
179. **John 21:10** *Afferte* → *Adferte*.
    **Apply:** `John.21.10` la: `Afferte` → `Adferte`
180. **Judg 6:18** *afferam* → *adferam*.
    **Apply:** `Judg.6.18` la: `afferam` → `adferam`
181. **Judg 16:8** *afferunt* → *adferunt*.
    **Apply:** `Judg.16.8` la: `afferunt` → `adferunt`
182. **Judg 16:18** *afferentēs* → *adferentēs*.
    **Apply:** `Judg.16.18` la: `afferentēs` → `adferentēs`
183. **Lev 1:2** *afferet* → *adferet*.
    **Apply:** `Lev.1.2` la: `afferet` → `adferet`
184. **Lev 1:5** *afferuntō* → *adferuntō*.
    **Apply:** `Lev.1.5` la: `afferuntō` → `adferuntō`
185. **Lev 1:10** *affertō* → *adfertō*.
    **Apply:** `Lev.1.10` la: `affertō` → `adfertō`
186. **Lev 1:14** *affertō* → *adfertō*.
    **Apply:** `Lev.1.14` la: `affertō` → `adfertō`
187. **Lev 2:2** *affertō* → *adfertō*.
    **Apply:** `Lev.2.2` la: `affertō` → `adfertō`
188. **Lev 2:8** *affertō* → *adfertō*.
    **Apply:** `Lev.2.8` la: `affertō` → `adfertō`
189. **Lev 3:6** *affertō* → *adfertō*.
    **Apply:** `Lev.3.6` la: `affertō` → `adfertō`
190. **Lev 3:7** *afferet* → *adferet*.
    **Apply:** `Lev.3.7` la: `afferet` → `adferet`
191. **Lev 4:3** *affertō* → *adfertō*.
    **Apply:** `Lev.4.3` la: `affertō` → `adfertō`
192. **Lev 4:14** *afferuntō* → *adferuntō*.
    **Apply:** `Lev.4.14` la: `afferuntō` → `adferuntō`
193. **Lev 4:32** *afferet* → *adferet*.
    **Apply:** `Lev.4.32` la: `afferet` → `adferet`
194. **Lev 5:7** *affertō* → *adfertō*.
    **Apply:** `Lev.5.7` la: `affertō` → `adfertō`
195. **Lev 5:11** *affertō* → *adfertō*.
    **Apply:** `Lev.5.11` la: `affertō` → `adfertō`
196. **Lev 5:12** *affertō* → *adfertō*.
    **Apply:** `Lev.5.12` la: `affertō` → `adfertō`
197. **Lev 10:15** *afferent* → *adferent*.
    **Apply:** `Lev.10.15` la: `afferent` → `adferent`
198. **Lev 14:23** *affertō* → *adfertō*.
    **Apply:** `Lev.14.23` la: `affertō` → `adfertō`
199. **Lev 15:29** *affertō* → *adfertō*.
    **Apply:** `Lev.15.29` la: `affertō` → `adfertō`
200. **Lev 23:10** *affertōte* → *adfertōte*.
    **Apply:** `Lev.23.10` la: `affertōte` → `adfertōte`
201. **Lev 23:17** *affertōte* → *adfertōte*.
    **Apply:** `Lev.23.17` la: `affertōte` → `adfertōte`
202. **Lev 24:2** *afferant* → *adferant*.
    **Apply:** `Lev.24.2` la: `afferant` → `adferant`
203. **Luke 18:15** *Afferēbant* → *Adferēbant*.
    **Apply:** `Luke.18.15` la: `Afferēbant` → `Adferēbant`
204. **Mark 1:32** *afferēbantur* → *adferēbantur*.
    **Apply:** `Mark.1.32` la: `afferēbantur` → `adferēbantur`
205. **Mark 6:27** *afferret* → *adferret*.
    **Apply:** `Mark.6.27` la: `afferret` → `adferret`
206. **Mark 6:55** *afferre* → *adferre*.
    **Apply:** `Mark.6.55` la: `afferre` → `adferre`
207. **Mark 12:15** *afferte* → *adferte*.
    **Apply:** `Mark.12.15` la: `afferte` → `adferte`
208. **Matt 4:24** *afferrentur* → *adferrentur*.
    **Apply:** `Matt.4.24` la: `afferrentur` → `adferrentur`
209. **Matt 14:18** *Afferte* → *Adferte*.
    **Apply:** `Matt.14.18` la: `Afferte` → `Adferte`
210. **Neh 8:1** *afferret* → *adferret*.
    **Apply:** `Neh.8.1` la: `afferret` → `adferret`
211. **Neh 10:37** *afferrēmus* → *adferrēmus*.
    **Apply:** `Neh.10.37` la: `afferrēmus` → `adferrēmus`
212. **Neh 13:12** *afferrent* → *adferrent*.
    **Apply:** `Neh.13.12` la: `afferrent` → `adferrent`
213. **Neh 13:16** *afferrent* → *adferrent*.
    **Apply:** `Neh.13.16` la: `afferrent` → `adferrent`
214. **Num 6:10** *affertō* → *adfertō*.
    **Apply:** `Num.6.10` la: `affertō` → `adfertō`
215. **Num 6:14** *affertō* → *adfertō*.
    **Apply:** `Num.6.14` la: `affertō` → `adfertō`
216. **Num 13:20** *afferrent* → *adferrent*.
    **Apply:** `Num.13.20` la: `afferrent` → `adferrent`
217. **Num 18:9** *afferent* → *adferent*.
    **Apply:** `Num.18.9` la: `Quidquid afferent` → `Quidquid adferent`
218. **Num 18:9** *afferent* → *adferent*.
    **Apply:** `Num.18.9` la: `mihi afferent` → `mihi adferent`
219. **Num 18:13** *afferendæ* → *adferendæ*.
    **Apply:** `Num.18.13` la: `afferendæ` → `adferendæ`
220. **Rev 2:14** *afferre* → *adferre*.
    **Apply:** `Rev.2.14` la: `afferre` → `adferre`

### *adfic-* (was *affic-*): classical 193 : 83, Cicero 83 : 39; classical

221. **1Chr 16:21** *afficī* → *adficī*.
    **Apply:** `1Chr.16.21` la: `afficī` → `adficī`
222. **1Chr 17:18** *afficī* → *adficī*.
    **Apply:** `1Chr.17.18` la: `afficī` → `adficī`
223. **1Chr 21:17** *afficiātur* → *adficiātur*.
    **Apply:** `1Chr.21.17` la: `afficiātur` → `adficiātur`
224. **1Cor 4:14** *afficiam* → *adficiam*.
    **Apply:** `1Cor.4.14` la: `afficiam` → `adficiam`
225. **1Cor 11:22** *afficitis* → *adficitis*.
    **Apply:** `1Cor.11.22` la: `afficitis` → `adficitis`
226. **1John 1:4** *afficiāminī* → *adficiāminī*.
    **Apply:** `1John.1.4` la: `afficiāminī` → `adficiāminī`
227. **1Kgs 16:3** *afficiam* → *adficiam*.
    **Apply:** `1Kgs.16.3` la: `afficiam` → `adficiam`
228. **1Kgs 20:21** *afficit* → *adficit*.
    **Apply:** `1Kgs.20.21` la: `afficit` → `adficit`
229. **1Kgs 21:29** *afficiam* → *adficiam*.
    **Apply:** `1Kgs.21.29` la: `afficiam` → `adficiam`
230. **1Pet 4:15** *afficiātur* → *adficiātur*.
    **Apply:** `1Pet.4.15` la: `afficiātur` → `adficiātur`
231. **1Sam 11:2** *afficeret* → *adficeret*.
    **Apply:** `1Sam.11.2` la: `afficeret` → `adficeret`
232. **1Sam 17:10** *afficiō* → *adficiō*.
    **Apply:** `1Sam.17.10` la: `afficiō` → `adficiō`
233. **1Sam 17:25** *afficiet* → *adficiet*.
    **Apply:** `1Sam.17.25` la: `afficiet` → `adficiet`
234. **1Sam 17:26** *afficiat* → *adficiat*.
    **Apply:** `1Sam.17.26` la: `afficiat` → `adficiat`
235. **1Tim 5:17** *afficiantur* → *adficiantur*.
    **Apply:** `1Tim.5.17` la: `afficiantur` → `adficiantur`
236. **1Tim 5:20** *afficiantur* → *adficiantur*.
    **Apply:** `1Tim.5.20` la: `afficiantur` → `adficiantur`
237. **2Chr 21:14** *afficiat* → *adficiat*.
    **Apply:** `2Chr.21.14` la: `afficiat` → `adficiat`
238. **2Cor 1:5** *afficimur* → *adficimur*.
    **Apply:** `2Cor.1.5` la: `afficimur` → `adficimur`
239. **2Cor 2:3** *afficerer* → *adficerer*.
    **Apply:** `2Cor.2.3` la: `afficerer` → `adficerer`
240. **2Sam 9:3** *afficeret* → *adficeret*.
    **Apply:** `2Sam.9.3` la: `afficeret` → `adficeret`
241. **2Sam 9:7** *afficiam* → *adficiam*.
    **Apply:** `2Sam.9.7` la: `afficiam` → `adficiam`
242. **2Sam 13:21** *afficere* → *adficere*.
    **Apply:** `2Sam.13.21` la: `afficere` → `adficere`
243. **2Sam 24:13** *afficī* → *adficī*.
    **Apply:** `2Sam.24.13` la: `afficī` → `adficī`
244. **Acts 5:41** *afficerentur* → *adficerentur*.
    **Apply:** `Acts.5.41` la: `afficerentur` → `adficerentur`
245. **Acts 7:24** *afficī* → *adficī*.
    **Apply:** `Acts.7.24` la: `afficī` → `adficī`
246. **Acts 15:3** *afficiēbant* → *adficiēbant*.
    **Apply:** `Acts.15.3` la: `afficiēbant` → `adficiēbant`
247. **Acts 15:19** *afficiendōs* → *adficiendōs*.
    **Apply:** `Acts.15.19` la: `afficiendōs` → `adficiendōs`
248. **Acts 17:3** *afficī* → *adficī*.
    **Apply:** `Acts.17.3` la: `afficī` → `adficī`
249. **Acts 26:23** *afficiendum* → *adficiendum*.
    **Apply:** `Acts.26.23` la: `afficiendum` → `adficiendum`
250. **Deut 7:15** *afficiet* → *adficiet*.
    **Apply:** `Deut.7.15` la: `afficiet` → `adficiet`
251. **Deut 25:3** *afficiātur* → *adficiātur*.
    **Apply:** `Deut.25.3` la: `afficiātur` → `adficiātur`
252. **Deut 28:27** *Afficiet* → *Adficiet*.
    **Apply:** `Deut.28.27` la: `Afficiet` → `Adficiet`
253. **Deut 28:28** *Afficiet* → *Adficiet*.
    **Apply:** `Deut.28.28` la: `Afficiet` → `Adficiet`
254. **Deut 28:35** *Afficiet* → *Adficiet*.
    **Apply:** `Deut.28.35` la: `Afficiet` → `Adficiet`
255. **Deut 28:59** *afficiet* → *adficiet*.
    **Apply:** `Deut.28.59` la: `afficiet` → `adficiet`
256. **Deut 28:66** *afficiet* → *adficiet*.
    **Apply:** `Deut.28.66` la: `afficiet` → `adficiet`
257. **Deut 30:5** *afficiet* → *adficiet*.
    **Apply:** `Deut.30.5` la: `afficiet` → `adficiet`
258. **Exod 5:22** *afficis* → *adficis*.
    **Apply:** `Exod.5.22` la: `afficis` → `adficis`
259. **Exod 9:11** *afficiēbantur* → *adficiēbantur*.
    **Apply:** `Exod.9.11` la: `afficiēbantur` → `adficiēbantur`
260. **Exod 12:13** *afficiēminī* → *adficiēminī*.
    **Apply:** `Exod.12.13` la: `afficiēminī` → `adficiēminī`
261. **Gen 3:16** *afficiam* → *adficiam*.
    **Apply:** `Gen.3.16` la: `afficiam` → `adficiam`
262. **Gen 12:17** *afficerētur* → *adficerētur*.
    **Apply:** `Gen.12.17` la: `afficerētur` → `adficerētur`
263. **Gen 31:7** *afficeret* → *adficeret*.
    **Apply:** `Gen.31.7` la: `afficeret` → `adficeret`
264. **Gen 47:25** *afficī* → *adficī*.
    **Apply:** `Gen.47.25` la: `afficī` → `adficī`
265. **Heb 4:15** *afficī* → *adficī*.
    **Apply:** `Heb.4.15` la: `afficī` → `adficī`
266. **Heb 10:29** *afficiendum* → *adficiendum*.
    **Apply:** `Heb.10.29` la: `afficiendum` → `adficiendum`
267. **John 8:49** *afficitis* → *adficitis*.
    **Apply:** `John.8.49` la: `afficitis` → `adficitis`
268. **John 16:33** *afficiēminī* → *adficiēminī*.
    **Apply:** `John.16.33` la: `afficiēminī` → `adficiēminī`
269. **Judg 11:27** *afficitis* → *adficitis*.
    **Apply:** `Judg.11.27` la: `afficitis` → `adficitis`
270. **Luke 6:28** *afficiunt* → *adficiunt*.
    **Apply:** `Luke.6.28` la: `afficiunt` → `adficiunt`
271. **Luke 18:32** *afficiētur* → *adficiētur*.
    **Apply:** `Luke.18.32` la: `afficiētur` → `adficiētur`
272. **Luke 22:15** *afficiar* → *adficiar*.
    **Apply:** `Luke.22.15` la: `afficiar` → `adficiar`
273. **Luke 24:46** *afficī* → *adficī*.
    **Apply:** `Luke.24.46` la: `afficī` → `adficī`
274. **Num 10:29** *afficere* → *adficere*.
    **Apply:** `Num.10.29` la: `afficere` → `adficere`
275. **Num 10:32** *afficī* → *adficī*.
    **Apply:** `Num.10.32` la: `afficī` → `adficī`
276. **Num 10:32** *afficiēmus* → *adficiēmus*.
    **Apply:** `Num.10.32` la: `afficiēmus` → `adficiēmus`
277. **Num 11:11** *afficis* → *adficis*.
    **Apply:** `Num.11.11` la: `afficis` → `adficis`
278. **Num 14:12** *Afficiam* → *Adficiam*.
    **Apply:** `Num.14.12` la: `Afficiam` → `Adficiam`
279. **Num 16:29** *afficientur* → *adficientur*.
    **Apply:** `Num.16.29` la: `afficientur` → `adficientur`
280. **Phlm 1:7** *afficimur* → *adficimur*.
    **Apply:** `Phlm.1.7` la: `afficimur` → `adficimur`
281. **Rev 18:4** *afficiāminī* → *adficiāminī*.
    **Apply:** `Rev.18.4` la: `afficiāminī` → `adficiāminī`
282. **Rev 18:6** *Afficite* → *Adficite*.
    **Apply:** `Rev.18.6` la: `Afficite` → `Adficite`
283. **Rev 18:7** *afficiar* → *adficiar*.
    **Apply:** `Rev.18.7` la: `afficiar` → `adficiar`
284. **Rom 8:18** *afficiendī* → *adficiendī*.
    **Apply:** `Rom.8.18` la: `afficiendī` → `adficiendī`
285. **Rom 9:2** *afficī* → *adficī*.
    **Apply:** `Rom.9.2` la: `afficī` → `adficī`
286. **Ruth 2:10** *afficiās* → *adficiās*.
    **Apply:** `Ruth.2.10` la: `afficiās` → `adficiās`

### *adfig-* (was *affig-*): classical 24 : 10, Cicero 2 : 0; classical

287. **1Sam 18:11** *affīgere* → *adfīgere*.
    **Apply:** `1Sam.18.11` la: `affīgere` → `adfīgere`
288. **1Sam 19:9** *affīgere* → *adfīgere*.
    **Apply:** `1Sam.19.9` la: `affīgere` → `adfīgere`
289. **1Sam 26:8** *affīgam* → *adfīgam*.
    **Apply:** `1Sam.26.8` la: `affīgam` → `adfīgam`
290. **Deut 15:17** *affīgitō* → *adfīgitō*.
    **Apply:** `Deut.15.17` la: `affīgitō` → `adfīgitō`
291. **Exod 28:23** *affīgās* → *adfīgās*.
    **Apply:** `Exod.28.23` la: `affīgās` → `adfīgās`
292. **Exod 30:4** *affīgitō* → *adfīgitō*.
    **Apply:** `Exod.30.4` la: `affīgitō` → `adfīgitō`
293. **Gen 40:19** *affīgēris* → *adfīgēris*.
    **Apply:** `Gen.40.19` la: `affīgēris` → `adfīgēris`
294. **Judg 4:21** *affīgit* → *adfīgit*.
    **Apply:** `Judg.4.21` la: `affīgit` → `adfīgit`

### *adfin-* (was *affin-*): classical 165 : 50, Cicero 61 : 17; classical

295. **1Kgs 3:1** *affīnitātem* → *adfīnitātem*.
    **Apply:** `1Kgs.3.1` la: `affīnitātem` → `adfīnitātem`
296. **2Chr 18:1** *affīnitātem* → *adfīnitātem*.
    **Apply:** `2Chr.18.1` la: `affīnitātem` → `adfīnitātem`
297. **Deut 7:3** *affīnitātem* → *adfīnitātem*.
    **Apply:** `Deut.7.3` la: `affīnitātem` → `adfīnitātem`
298. **Ezra 9:14** *affīnitātem* → *adfīnitātem*.
    **Apply:** `Ezra.9.14` la: `affīnitātem` → `adfīnitātem`
299. **Gen 34:9** *affīnitātem* → *adfīnitātem*.
    **Apply:** `Gen.34.9` la: `affīnitātem` → `adfīnitātem`
300. **Heb 6:8** *affīnis* → *adfīnis*.
    **Apply:** `Heb.6.8` la: `affīnis` → `adfīnis`
301. **Judg 14:20** *affīnitātis* → *adfīnitātis*.
    **Apply:** `Judg.14.20` la: `affīnitātis` → `adfīnitātis`

### *adfir-* (was *affir-*): classical 302 : 123, Cicero 52 : 29; classical

302. **1Kgs 3:23** *affirmat* → *adfirmat*.
    **Apply:** `1Kgs.3.23` la: `affirmat` → `adfirmat`
303. **1Tim 1:7** *affirment* → *adfirment*.
    **Apply:** `1Tim.1.7` la: `affirment` → `adfirment`
304. **2Chr 32:17** *affirmābat* → *adfirmābat*.
    **Apply:** `2Chr.32.17` la: `affirmābat` → `adfirmābat`
305. **Acts 16:10** *affirmantēs* → *adfirmantēs*.
    **Apply:** `Acts.16.10` la: `affirmantēs` → `adfirmantēs`
306. **Gen 43:3** *Affirmāvit* → *Adfirmāvit*.
    **Apply:** `Gen.43.3` la: `Affirmāvit` → `Adfirmāvit`
307. **Luke 22:59** *affirmābat* → *adfirmābat*.
    **Apply:** `Luke.22.59` la: `affirmābat` → `adfirmābat`
308. **Rev 14:13** *affirmat* → *adfirmat*.
    **Apply:** `Rev.14.13` la: `affirmat` → `adfirmat`
309. **Ruth 1:10** *affirmābant* → *adfirmābant*.
    **Apply:** `Ruth.1.10` la: `affirmābant` → `adfirmābant`

### *adfix-* (was *affix-*): classical 99 : 15, Cicero 7 : 0; classical

310. **1Sam 17:49** *affīxō* → *adfīxō*.
    **Apply:** `1Sam.17.49` la: `affīxō` → `adfīxō`
311. **Acts 27:41** *affīxa* → *adfīxa*.
    **Apply:** `Acts.27.41` la: `affīxa` → `adfīxa`
312. **Col 2:14** *affīxum* → *adfīxum*.
    **Apply:** `Col.2.14` la: `affīxum` → `adfīxum`
313. **John 19:23** *affīxērunt* → *adfīxērunt*.
    **Apply:** `John.19.23` la: `affīxērunt` → `adfīxērunt`
314. **John 19:29** *affīxam* → *adfīxam*.
    **Apply:** `John.19.29` la: `affīxam` → `adfīxam`
315. **Judg 16:13** *affīxeris* → *adfīxeris*.
    **Apply:** `Judg.16.13` la: `affīxeris` → `adfīxeris`
316. **Mark 15:36** *affīxā* → *adfīxā*.
    **Apply:** `Mark.15.36` la: `affīxā` → `adfīxā`
317. **Matt 27:48** *affīxāque* → *adfīxāque*.
    **Apply:** `Matt.27.48` la: `affīxāque` → `adfīxāque`

### *adfla-* (was *affla-*): classical 78 : 20, Cicero 8 : 0; classical

318. **1Chr 12:18** *afflātū* → *adflātū*.
    **Apply:** `1Chr.12.18` la: `afflātū` → `adflātū`
319. **1Cor 12:3** *afflātū* → *adflātū*.
    **Apply:** `1Cor.12.3` la: `afflātū` → `adflātū`
320. **1Sam 10:10** *afflātus* → *adflātus*.
    **Apply:** `1Sam.10.10` la: `afflātus` → `adflātus`
321. **1Sam 11:6** *afflātus* → *adflātus*.
    **Apply:** `1Sam.11.6` la: `afflātus` → `adflātus`
322. **1Thess 1:6** *Afflātūs* → *Adflātūs*.
    **Apply:** `1Thess.1.6` la: `Afflātūs` → `Adflātūs`
323. **2Kgs 19:7** *afflābō* → *adflābō*.
    **Apply:** `2Kgs.19.7` la: `afflābō` → `adflābō`
324. **Acts 11:28** *afflātus* → *adflātus*.
    **Apply:** `Acts.11.28` la: `afflātus` → `adflātus`
325. **Acts 18:5** *afflātus* → *adflātus*.
    **Apply:** `Acts.18.5` la: `afflātus` → `adflātus`
326. **Acts 20:22** *afflātū* → *adflātū*.
    **Apply:** `Acts.20.22` la: `afflātū` → `adflātū`
327. **Acts 21:4** *afflātī* → *adflātī*.
    **Apply:** `Acts.21.4` la: `afflātī` → `adflātī`
328. **Deut 34:9** *afflātō* → *adflātō*.
    **Apply:** `Deut.34.9` la: `afflātō` → `adflātō`
329. **Eph 2:22** *afflātū* → *adflātū*.
    **Apply:** `Eph.2.22` la: `afflātū` → `adflātū`
330. **Exod 35:31** *afflātū* → *adflātū*.
    **Apply:** `Exod.35.31` la: `afflātū` → `adflātū`
331. **John 20:22** *afflāvit* → *adflāvit*.
    **Apply:** `John.20.22` la: `afflāvit` → `adflāvit`
332. **Jude 1:20** *afflātū* → *adflātū*.
    **Apply:** `Jude.1.20` la: `afflātū` → `adflātū`
333. **Judg 11:29** *afflātus* → *adflātus*.
    **Apply:** `Judg.11.29` la: `afflātus` → `adflātus`
334. **Judg 13:25** *afflātū* → *adflātū*.
    **Apply:** `Judg.13.25` la: `afflātū` → `adflātū`
335. **Judg 14:6** *afflātū* → *adflātū*.
    **Apply:** `Judg.14.6` la: `afflātū` → `adflātū`
336. **Judg 14:19** *afflātū* → *adflātū*.
    **Apply:** `Judg.14.19` la: `afflātū` → `adflātū`
337. **Judg 15:14** *afflātus* → *adflātus*.
    **Apply:** `Judg.15.14` la: `afflātus` → `adflātus`
338. **Judg 16:9** *afflāta* → *adflāta*.
    **Apply:** `Judg.16.9` la: `afflāta` → `adflāta`
339. **Matt 22:43** *afflātū* → *adflātū*.
    **Apply:** `Matt.22.43` la: `afflātū` → `adflātū`
340. **Num 5:30** *afflātus* → *adflātus*.
    **Apply:** `Num.5.30` la: `afflātus` → `adflātus`
341. **Num 11:26** *afflātī* → *adflātī*.
    **Apply:** `Num.11.26` la: `afflātī` → `adflātī`
342. **Num 11:29** *afflātus* → *adflātus*.
    **Apply:** `Num.11.29` la: `afflātus` → `adflātus`
343. **Num 24:2** *afflātus* → *adflātus*.
    **Apply:** `Num.24.2` la: `afflātus` → `adflātus`
344. **Rev 1:10** *afflātus* → *adflātus*.
    **Apply:** `Rev.1.10` la: `afflātus` → `adflātus`
345. **Rev 4:2** *afflātus* → *adflātus*.
    **Apply:** `Rev.4.2` la: `afflātus` → `adflātus`
346. **Rev 7:1** *afflāret* → *adflāret*.
    **Apply:** `Rev.7.1` la: `afflāret` → `adflāret`
347. **Rev 17:3** *afflātū* → *adflātū*.
    **Apply:** `Rev.17.3` la: `afflātū` → `adflātū`
348. **Rev 21:10** *afflātū* → *adflātū*.
    **Apply:** `Rev.21.10` la: `afflātū` → `adflātū`

### *adfle-* (was *affle-*): classical 5 : 0, Cicero 0 : 0; pattern

349. **Num 5:14** *afflētur* → *adflētur*.
    **Apply:** `Num.5.14` la: `eam afflētur` → `eam adflētur`
350. **Num 5:14** *afflētur* → *adflētur*.
    **Apply:** `Num.5.14` la: `uxōrem afflētur` → `uxōrem adflētur`

### *adfli-* (was *affli-*): classical 276 : 86, Cicero 123 : 17; classical

351. **1Kgs 8:35** *afflīgente* → *adflīgente*.
    **Apply:** `1Kgs.8.35` la: `afflīgente` → `adflīgente`
352. **1Thess 3:4** *afflīgerēmur* → *adflīgerēmur*.
    **Apply:** `1Thess.3.4` la: `afflīgerēmur` → `adflīgerēmur`
353. **1Tim 5:10** *afflīctīs* → *adflīctīs*.
    **Apply:** `1Tim.5.10` la: `afflīctīs` → `adflīctīs`
354. **2Chr 6:26** *afflīgente* → *adflīgente*.
    **Apply:** `2Chr.6.26` la: `afflīgente` → `adflīgente`
355. **2Cor 1:6** *afflīgimur* → *adflīgimur*.
    **Apply:** `2Cor.1.6` la: `afflīgimur` → `adflīgimur`
356. **2Cor 1:8** *afflīctiōne* → *adflīctiōne*.
    **Apply:** `2Cor.1.8` la: `afflīctiōne` → `adflīctiōne`
357. **2Cor 12:21** *afflīgat* → *adflīgat*.
    **Apply:** `2Cor.12.21` la: `afflīgat` → `adflīgat`
358. **2Sam 12:18** *afflīctūrum* → *adflīctūrum*.
    **Apply:** `2Sam.12.18` la: `afflīctūrum` → `adflīctūrum`
359. **2Thess 1:6** *afflīgentibus* → *adflīgentibus*.
    **Apply:** `2Thess.1.6` la: `afflīgentibus` → `adflīgentibus`
360. **2Thess 1:6** *afflīctiō* → *adflīctiō*.
    **Apply:** `2Thess.1.6` la: `afflīctiō` → `adflīctiō`
361. **2Thess 1:7** *afflīgiminī* → *adflīgiminī*.
    **Apply:** `2Thess.1.7` la: `afflīgiminī` → `adflīgiminī`
362. **Acts 7:6** *afflīctum* → *adflīctum*.
    **Apply:** `Acts.7.6` la: `afflīctum` → `adflīctum`
363. **Acts 7:19** *afflīxit* → *adflīxit*.
    **Apply:** `Acts.7.19` la: `afflīxit` → `adflīxit`
364. **Acts 11:19** *afflīctiōnem* → *adflīctiōnem*.
    **Apply:** `Acts.11.19` la: `afflīctiōnem` → `adflīctiōnem`
365. **Deut 8:2** *afflīgeret* → *adflīgeret*.
    **Apply:** `Deut.8.2` la: `afflīgeret` → `adflīgeret`
366. **Deut 8:3** *afflīxit* → *adflīxit*.
    **Apply:** `Deut.8.3` la: `afflīxit` → `adflīxit`
367. **Deut 8:16** *afflīgeret* → *adflīgeret*.
    **Apply:** `Deut.8.16` la: `afflīgeret` → `adflīgeret`
368. **Exod 9:31** *afflīcta* → *adflīcta*.
    **Apply:** `Exod.9.31` la: `afflīcta` → `adflīcta`
369. **Ezra 9:5** *afflīctiōne* → *adflīctiōne*.
    **Apply:** `Ezra.9.5` la: `afflīctiōne` → `adflīctiōne`
370. **Jas 4:9** *afflīctāte* → *adflīctāte*.
    **Apply:** `Jas.4.9` la: `afflīctāte` → `adflīctāte`
371. **Jas 5:13** *Afflīgitur* → *Adflīgitur*.
    **Apply:** `Jas.5.13` la: `Afflīgitur` → `Adflīgitur`
372. **Phil 1:16** *afflīctiōnem* → *adflīctiōnem*.
    **Apply:** `Phil.1.16` la: `afflīctiōnem` → `adflīctiōnem`
373. **Rev 2:10** *afflīctiōnem* → *adflīctiōnem*.
    **Apply:** `Rev.2.10` la: `afflīctiōnem` → `adflīctiōnem`
374. **Ruth 1:21** *afflīxerit* → *adflīxerit*.
    **Apply:** `Ruth.1.21` la: `afflīxerit` → `adflīxerit`

### *adflu-* (was *afflu-*): classical 45 : 37, Cicero 11 : 8; pattern

375. **2Kgs 3:20** *affluēbat* → *adfluēbat*.
    **Apply:** `2Kgs.3.20` la: `affluēbat` → `adfluēbat`
376. **Deut 33:19** *affluentiam* → *adfluentiam*.
    **Apply:** `Deut.33.19` la: `affluentiam` → `adfluentiam`
377. **Exod 3:8** *affluentem* → *adfluentem*.
    **Apply:** `Exod.3.8` la: `affluentem` → `adfluentem`
378. **Exod 33:1** *affluentem* → *adfluentem*.
    **Apply:** `Exod.33.1` la: `affluentem` → `adfluentem`
379. **Gen 1:10** *affluentiam* → *adfluentiam*.
    **Apply:** `Gen.1.10` la: `affluentiam` → `adfluentiam`
380. **Lev 11:36** *affluentiæ* → *adfluentiæ*.
    **Apply:** `Lev.11.36` la: `affluentiæ` → `adfluentiæ`
381. **Num 14:8** *afflueret* → *adflueret*.
    **Apply:** `Num.14.8` la: `afflueret` → `adflueret`

### *adful-* (was *afful-*): classical 21 : 3, Cicero 0 : 0; classical

382. **Eph 5:14** *affulgēbit* → *adfulgēbit*.
    **Apply:** `Eph.5.14` la: `affulgēbit` → `adfulgēbit`

### *adfun-* (was *affun-*): classical 4 : 11, Cicero 0 : 0; pattern

383. **2Kgs 4:41** *affundī* → *adfundī*.
    **Apply:** `2Kgs.4.41` la: `affundī` → `adfundī`

### *adges-* (was *agges-*): classical 9 : 9, Cicero 0 : 0; pattern

384. **Josh 7:26** *aggessērunt* → *adgessērunt*.
    **Apply:** `Josh.7.26` la: `aggessērunt` → `adgessērunt`

### *adgra-* (was *aggra-*): classical 20 : 5, Cicero 0 : 0; classical

385. **Exod 5:9** *aggravandum* → *adgravandum*.
    **Apply:** `Exod.5.9` la: `aggravandum` → `adgravandum`

### *adgre-* (was *aggre-*): classical 449 : 154, Cicero 35 : 0; classical

386. **1Chr 4:42** *aggressī* → *adgressī*.
    **Apply:** `1Chr.4.42` la: `aggressī` → `adgressī`
387. **1Chr 10:7** *aggressī* → *adgressī*.
    **Apply:** `1Chr.10.7` la: `aggressī` → `adgressī`
388. **1Chr 11:4** *aggressus* → *adgressus*.
    **Apply:** `1Chr.11.4` la: `aggressus` → `adgressus`
389. **1Chr 14:10** *aggrediendīs* → *adgrediendīs*.
    **Apply:** `1Chr.14.10` la: `aggrediendīs` → `adgrediendīs`
390. **1Chr 14:10** *aggredī* → *adgredī*.
    **Apply:** `1Chr.14.10` la: `aggredī` → `adgredī`
391. **1Chr 14:14** *aggredere* → *adgredere*.
    **Apply:** `1Chr.14.14` la: `aggredere` → `adgredere`
392. **1Chr 19:17** *aggressus* → *adgressus*.
    **Apply:** `1Chr.19.17` la: `aggressus` → `adgressus`
393. **1Chr 20:1** *aggressus* → *adgressus*.
    **Apply:** `1Chr.20.1` la: `aggressus` → `adgressus`
394. **1Chr 21:11** *aggressus* → *adgressus*.
    **Apply:** `1Chr.21.11` la: `aggressus` → `adgressus`
395. **1Chr 22:16** *aggredere* → *adgredere*.
    **Apply:** `1Chr.22.16` la: `aggredere` → `adgredere`
396. **1Chr 22:19** *aggrediminī* → *adgrediminī*.
    **Apply:** `1Chr.22.19` la: `aggrediminī` → `adgrediminī`
397. **1Kgs 2:25** *aggressus* → *adgressus*.
    **Apply:** `1Kgs.2.25` la: `aggressus` → `adgressus`
398. **1Kgs 2:29** *aggrediātur* → *adgrediātur*.
    **Apply:** `1Kgs.2.29` la: `aggrediātur` → `adgrediātur`
399. **1Kgs 2:31** *aggredere* → *adgredere*.
    **Apply:** `1Kgs.2.31` la: `aggredere` → `adgredere`
400. **1Kgs 2:34** *aggressus* → *adgressus*.
    **Apply:** `1Kgs.2.34` la: `aggressus` → `adgressus`
401. **1Kgs 2:46** *aggressus* → *adgressus*.
    **Apply:** `1Kgs.2.46` la: `aggressus` → `adgressus`
402. **1Kgs 16:9** *aggressus* → *adgressus*.
    **Apply:** `1Kgs.16.9` la: `aggressus` → `adgressus`
403. **1Kgs 16:17** *aggressī* → *adgressī*.
    **Apply:** `1Kgs.16.17` la: `aggressī` → `adgressī`
404. **1Kgs 20:22** *aggressus* → *adgressus*.
    **Apply:** `1Kgs.20.22` la: `aggressus` → `adgressus`
405. **1Kgs 22:12** *aggrederētur* → *adgrederētur*.
    **Apply:** `1Kgs.22.12` la: `aggrederētur` → `adgrederētur`
406. **1Sam 14:6** *aggrediāmur* → *adgrediāmur*.
    **Apply:** `1Sam.14.6` la: `aggrediāmur` → `adgrediāmur`
407. **1Sam 15:5** *aggressus* → *adgressus*.
    **Apply:** `1Sam.15.5` la: `aggressus` → `adgressus`
408. **1Sam 17:22** *aggressus* → *adgressus*.
    **Apply:** `1Sam.17.22` la: `aggressus` → `adgressus`
409. **1Sam 17:30** *aggressus* → *adgressus*.
    **Apply:** `1Sam.17.30` la: `aggressus` → `adgressus`
410. **1Sam 17:40** *aggreditur* → *adgreditur*.
    **Apply:** `1Sam.17.40` la: `aggreditur` → `adgreditur`
411. **1Sam 17:43** *aggrediāre* → *adgrediāre*.
    **Apply:** `1Sam.17.43` la: `aggrediāre` → `adgrediāre`
412. **1Sam 17:45** *aggrederis* → *adgrederis*.
    **Apply:** `1Sam.17.45` la: `aggrederis` → `adgrederis`
413. **1Sam 17:45** *aggredior* → *adgredior*.
    **Apply:** `1Sam.17.45` la: `aggredior` → `adgredior`
414. **1Sam 17:48** *aggredī* → *adgredī*.
    **Apply:** `1Sam.17.48` la: `aggredī` → `adgredī`
415. **1Sam 20:1** *aggressus* → *adgressus*.
    **Apply:** `1Sam.20.1` la: `aggressus` → `adgressus`
416. **1Sam 23:10** *aggredī* → *adgredī*.
    **Apply:** `1Sam.23.10` la: `aggredī` → `adgredī`
417. **1Sam 28:22** *aggrediāris* → *adgrediāris*.
    **Apply:** `1Sam.28.22` la: `aggrediāris` → `adgrediāris`
418. **1Sam 31:7** *aggressī* → *adgressī*.
    **Apply:** `1Sam.31.7` la: `aggressī` → `adgressī`
419. **2Chr 9:1** *aggressa* → *adgressa*.
    **Apply:** `2Chr.9.1` la: `aggressa` → `adgressa`
420. **2Chr 13:13** *aggrederētur* → *adgrederētur*.
    **Apply:** `2Chr.13.13` la: `aggrederētur` → `adgrederētur`
421. **2Chr 14:11** *aggredimur* → *adgredimur*.
    **Apply:** `2Chr.14.11` la: `aggredimur` → `adgredimur`
422. **2Chr 16:7** *aggressus* → *adgressus*.
    **Apply:** `2Chr.16.7` la: `aggressus` → `adgressus`
423. **2Chr 18:11** *Aggredere* → *Adgredere*.
    **Apply:** `2Chr.18.11` la: `Aggredere` → `Adgredere`
424. **2Chr 23:17** *aggressī* → *adgressī*.
    **Apply:** `2Chr.23.17` la: `aggressī` → `adgressī`
425. **2Chr 24:23** *aggressī* → *adgressī*.
    **Apply:** `2Chr.24.23` la: `aggressī` → `adgressī`
426. **2Chr 25:7** *aggressus* → *adgressus*.
    **Apply:** `2Chr.25.7` la: `aggressus` → `adgressus`
427. **2Chr 31:21** *aggressus* → *adgressus*.
    **Apply:** `2Chr.31.21` la: `aggressus` → `adgressus`
428. **2Chr 32:2** *aggredī* → *adgredī*.
    **Apply:** `2Chr.32.2` la: `aggredī` → `adgredī`
429. **2Chr 35:21** *aggredior* → *adgredior*.
    **Apply:** `2Chr.35.21` la: `aggredior` → `adgredior`
430. **2Kgs 1:9** *aggressus* → *adgressus*.
    **Apply:** `2Kgs.1.9` la: `aggressus` → `adgressus`
431. **2Kgs 4:27** *aggressa* → *adgressa*.
    **Apply:** `2Kgs.4.27` la: `aggressa` → `adgressa`
432. **2Kgs 6:14** *aggressī* → *adgressī*.
    **Apply:** `2Kgs.6.14` la: `aggressī` → `adgressī`
433. **2Kgs 20:14** *aggressus* → *adgressus*.
    **Apply:** `2Kgs.20.14` la: `aggressus` → `adgressus`
434. **2Kgs 25:1** *aggressus* → *adgressus*.
    **Apply:** `2Kgs.25.1` la: `aggressus` → `adgressus`
435. **2Sam 5:6** *Aggressus* → *Adgressus*.
    **Apply:** `2Sam.5.6` la: `Aggressus` → `Adgressus`
436. **2Sam 5:19** *Aggrediarne* → *Adgrediarne*.
    **Apply:** `2Sam.5.19` la: `Aggrediarne` → `Adgrediarne`
437. **2Sam 5:19** *Aggredere* → *Adgredere*.
    **Apply:** `2Sam.5.19` la: `Aggredere` → `Adgredere`
438. **2Sam 12:1** *aggressus* → *adgressus*.
    **Apply:** `2Sam.12.1` la: `aggressus` → `adgressus`
439. **2Sam 12:29** *aggressus* → *adgressus*.
    **Apply:** `2Sam.12.29` la: `aggressus` → `adgressus`
440. **2Sam 17:2** *aggressus* → *adgressus*.
    **Apply:** `2Sam.17.2` la: `aggressus` → `adgressus`
441. **2Sam 24:13** *aggressus* → *adgressus*.
    **Apply:** `2Sam.24.13` la: `aggressus` → `adgressus`
442. **Acts 9:1** *aggressus* → *adgressus*.
    **Apply:** `Acts.9.1` la: `aggressus` → `adgressus`
443. **Acts 17:5** *aggressī* → *adgressī*.
    **Apply:** `Acts.17.5` la: `aggressī` → `adgressī`
444. **Acts 21:11** *aggressus* → *adgressus*.
    **Apply:** `Acts.21.11` la: `aggressus` → `adgressus`
445. **Acts 22:27** *aggressus* → *adgressus*.
    **Apply:** `Acts.22.27` la: `aggressus` → `adgressus`
446. **Deut 1:22** *aggressūrī* → *adgressūrī*.
    **Apply:** `Deut.1.22` la: `aggressūrī` → `adgressūrī`
447. **Deut 19:11** *aggressus* → *adgressus*.
    **Apply:** `Deut.19.11` la: `aggressus` → `adgressus`
448. **Deut 22:26** *aggressus* → *adgressus*.
    **Apply:** `Deut.22.26` la: `aggressus` → `adgressus`
449. **Deut 28:7** *aggressī* → *adgressī*.
    **Apply:** `Deut.28.7` la: `aggressī` → `adgressī`
450. **Deut 31:1** *aggressus* → *adgressus*.
    **Apply:** `Deut.31.1` la: `aggressus` → `adgressus`
451. **Eph 4:14** *aggrediantur* → *adgrediantur*.
    **Apply:** `Eph.4.14` la: `aggrediantur` → `adgrediantur`
452. **Eph 6:11** *aggressiōnēs* → *adgressiōnēs*.
    **Apply:** `Eph.6.11` la: `aggressiōnēs` → `adgressiōnēs`
453. **Exod 10:3** *aggressī* → *adgressī*.
    **Apply:** `Exod.10.3` la: `aggressī` → `adgressī`
454. **Exod 36:2** *aggrediendum* → *adgrediendum*.
    **Apply:** `Exod.36.2` la: `aggrediendum` → `adgrediendum`
455. **Exod 36:3** *aggressūrī* → *adgressūrī*.
    **Apply:** `Exod.36.3` la: `aggressūrī` → `adgressūrī`
456. **Ezra 3:8** *aggressī* → *adgressī*.
    **Apply:** `Ezra.3.8` la: `aggressī` → `adgressī`
457. **Gen 3:1** *aggressus* → *adgressus*.
    **Apply:** `Gen.3.1` la: `aggressus` → `adgressus`
458. **Gen 4:8** *aggressus* → *adgressus*.
    **Apply:** `Gen.4.8` la: `aggressus` → `adgressus`
459. **Gen 14:15** *aggressus* → *adgressus*.
    **Apply:** `Gen.14.15` la: `aggressus` → `adgressus`
460. **Gen 19:2** *aggressūrī* → *adgressūrī*.
    **Apply:** `Gen.19.2` la: `aggressūrī` → `adgressūrī`
461. **Gen 27:18** *aggressus* → *adgressus*.
    **Apply:** `Gen.27.18` la: `aggressus` → `adgressus`
462. **Gen 27:35** *aggressus* → *adgressus*.
    **Apply:** `Gen.27.35` la: `aggressus` → `adgressus`
463. **Gen 30:25** *aggressus* → *adgressus*.
    **Apply:** `Gen.30.25` la: `aggressus` → `adgressus`
464. **Gen 31:24** *aggressus* → *adgressus*.
    **Apply:** `Gen.31.24` la: `aggressus` → `adgressus`
465. **Gen 31:26** *aggressus* → *adgressus*.
    **Apply:** `Gen.31.26` la: `aggressus` → `adgressus`
466. **Josh 6:26** *aggressus* → *adgressus*.
    **Apply:** `Josh.6.26` la: `aggressus` → `adgressus`
467. **Josh 8:3** *aggredī* → *adgredī*.
    **Apply:** `Josh.8.3` la: `aggredī` → `adgredī`
468. **Josh 11:7** *aggreditur* → *adgreditur*.
    **Apply:** `Josh.11.7` la: `aggreditur` → `adgreditur`
469. **Josh 11:21** *aggressus* → *adgressus*.
    **Apply:** `Josh.11.21` la: `aggressus` → `adgressus`
470. **Judg 1:10** *aggressīque* → *adgressīque*.
    **Apply:** `Judg.1.10` la: `aggressīque` → `adgressīque`
471. **Judg 8:15** *aggressus* → *adgressus*.
    **Apply:** `Judg.8.15` la: `aggressus` → `adgressus`
472. **Judg 8:21** *aggressus* → *adgressus*.
    **Apply:** `Judg.8.21` la: `aggressus` → `adgressus`
473. **Judg 9:6** *aggressī* → *adgressī*.
    **Apply:** `Judg.9.6` la: `aggressī` → `adgressī`
474. **Judg 9:52** *aggreditur* → *adgreditur*.
    **Apply:** `Judg.9.52` la: `aggreditur` → `adgreditur`
475. **Judg 11:32** *aggressus* → *adgressus*.
    **Apply:** `Judg.11.32` la: `aggressus` → `adgressus`
476. **Judg 18:10** *aggrediantur* → *adgrediantur*.
    **Apply:** `Judg.18.10` la: `aggrediantur` → `adgrediantur`
477. **Judg 18:27** *aggrediuntur* → *adgrediuntur*.
    **Apply:** `Judg.18.27` la: `aggrediuntur` → `adgrediuntur`
478. **Judg 20:23** *aggrederentur* → *adgrederentur*.
    **Apply:** `Judg.20.23` la: `aggrederentur` → `adgrederentur`
479. **Luke 1:1** *aggressī* → *adgressī*.
    **Apply:** `Luke.1.1` la: `aggressī` → `adgressī`
480. **Luke 7:4** *aggressī* → *adgressī*.
    **Apply:** `Luke.7.4` la: `aggressī` → `adgressī`
481. **Luke 7:20** *aggressī* → *adgressī*.
    **Apply:** `Luke.7.20` la: `aggressī` → `adgressī`
482. **Luke 9:12** *aggressī* → *adgressī*.
    **Apply:** `Luke.9.12` la: `aggressī` → `adgressī`
483. **Luke 20:27** *aggressī* → *adgressī*.
    **Apply:** `Luke.20.27` la: `aggressī` → `adgressī`
484. **Luke 22:4** *aggressus* → *adgressus*.
    **Apply:** `Luke.22.4` la: `aggressus` → `adgressus`
485. **Luke 23:52** *aggressus* → *adgressus*.
    **Apply:** `Luke.23.52` la: `aggressus` → `adgressus`
486. **Mark 1:31** *aggressus* → *adgressus*.
    **Apply:** `Mark.1.31` la: `aggressus` → `adgressus`
487. **Mark 1:40** *Aggressus* → *Adgressus*.
    **Apply:** `Mark.1.40` la: `Aggressus` → `Adgressus`
488. **Mark 6:33** *aggressī* → *adgressī*.
    **Apply:** `Mark.6.33` la: `aggressī` → `adgressī`
489. **Mark 6:34** *aggressus* → *adgressus*.
    **Apply:** `Mark.6.34` la: `aggressus` → `adgressus`
490. **Mark 6:35** *aggressī* → *adgressī*.
    **Apply:** `Mark.6.35` la: `aggressī` → `adgressī`
491. **Mark 10:2** *Aggressī* → *Adgressī*.
    **Apply:** `Mark.10.2` la: `Aggressī` → `Adgressī`
492. **Mark 12:14** *aggressī* → *adgressī*.
    **Apply:** `Mark.12.14` la: `aggressī` → `adgressī`
493. **Matt 4:3** *aggreditur* → *adgreditur*.
    **Apply:** `Matt.4.3` la: `aggreditur` → `adgreditur`
494. **Matt 5:2** *aggressus* → *adgressus*.
    **Apply:** `Matt.5.2` la: `aggressus` → `adgressus`
495. **Matt 8:19** *aggressus* → *adgressus*.
    **Apply:** `Matt.8.19` la: `aggressus` → `adgressus`
496. **Matt 8:25** *aggressī* → *adgressī*.
    **Apply:** `Matt.8.25` la: `aggressī` → `adgressī`
497. **Matt 9:14** *aggressī* → *adgressī*.
    **Apply:** `Matt.9.14` la: `aggressī` → `adgressī`
498. **Matt 9:20** *aggressa* → *adgressa*.
    **Apply:** `Matt.9.20` la: `aggressa` → `adgressa`
499. **Matt 14:15** *aggressī* → *adgressī*.
    **Apply:** `Matt.14.15` la: `aggressī` → `adgressī`
500. **Matt 15:12** *aggressī* → *adgressī*.
    **Apply:** `Matt.15.12` la: `aggressī` → `adgressī`
501. **Matt 15:23** *aggressī* → *adgressī*.
    **Apply:** `Matt.15.23` la: `aggressī` → `adgressī`
502. **Matt 16:1** *aggressī* → *adgressī*.
    **Apply:** `Matt.16.1` la: `aggressī` → `adgressī`
503. **Matt 17:7** *aggressus* → *adgressus*.
    **Apply:** `Matt.17.7` la: `aggressus` → `adgressus`
504. **Matt 17:14** *aggressus* → *adgressus*.
    **Apply:** `Matt.17.14` la: `aggressus` → `adgressus`
505. **Matt 17:19** *aggressī* → *adgressī*.
    **Apply:** `Matt.17.19` la: `aggressī` → `adgressī`
506. **Matt 18:21** *aggressus* → *adgressus*.
    **Apply:** `Matt.18.21` la: `aggressus` → `adgressus`
507. **Matt 20:20** *aggressa* → *adgressa*.
    **Apply:** `Matt.20.20` la: `aggressa` → `adgressa`
508. **Matt 21:28** *aggressus* → *adgressus*.
    **Apply:** `Matt.21.28` la: `aggressus` → `adgressus`
509. **Matt 21:30** *aggressus* → *adgressus*.
    **Apply:** `Matt.21.30` la: `aggressus` → `adgressus`
510. **Matt 24:3** *aggressī* → *adgressī*.
    **Apply:** `Matt.24.3` la: `aggressī` → `adgressī`
511. **Matt 26:14** *aggressus* → *adgressus*.
    **Apply:** `Matt.26.14` la: `aggressus` → `adgressus`
512. **Matt 26:49** *aggressus* → *adgressus*.
    **Apply:** `Matt.26.49` la: `aggressus` → `adgressus`
513. **Matt 26:51** *aggressī* → *adgressī*.
    **Apply:** `Matt.26.51` la: `aggressī` → `adgressī`
514. **Matt 26:69** *aggressa* → *adgressa*.
    **Apply:** `Matt.26.69` la: `aggressa` → `adgressa`
515. **Matt 26:73** *aggrediuntur* → *adgrediuntur*.
    **Apply:** `Matt.26.73` la: `aggrediuntur` → `adgrediuntur`
516. **Matt 27:58** *aggressus* → *adgressus*.
    **Apply:** `Matt.27.58` la: `aggressus` → `adgressus`
517. **Matt 28:18** *aggressus* → *adgressus*.
    **Apply:** `Matt.28.18` la: `aggressus` → `adgressus`
518. **Neh 2:9** *aggressus* → *adgressus*.
    **Apply:** `Neh.2.9` la: `aggressus` → `adgressus`
519. **Neh 2:20** *aggredī* → *adgredī*.
    **Apply:** `Neh.2.20` la: `aggredī` → `adgredī`
520. **Num 32:41** *aggressus* → *adgressus*.
    **Apply:** `Num.32.41` la: `aggressus` → `adgressus`
521. **Rev 2:16** *aggrediar* → *adgrediar*.
    **Apply:** `Rev.2.16` la: `aggrediar` → `adgrediar`
522. **Rev 10:9** *aggressus* → *adgressus*.
    **Apply:** `Rev.10.9` la: `aggressus` → `adgressus`
523. **Rev 11:7** *aggressa* → *adgressa*.
    **Apply:** `Rev.11.7` la: `aggressa` → `adgressa`

### *adlat-* (was *allat-*): classical 136 : 161, Cicero 54 : 27; Cicero

524. **1Kgs 3:24** *Allātōque* → *Adlātōque*.
    **Apply:** `1Kgs.3.24` la: `Allātōque` → `Adlātōque`
525. **1Sam 5:10** *allātam* → *adlātam*.
    **Apply:** `1Sam.5.10` la: `allātam` → `adlātam`
526. **1Sam 24:10** *allātūrum* → *adlātūrum*.
    **Apply:** `1Sam.24.10` la: `allātūrum` → `adlātūrum`
527. **2Kgs 2:20** *allātō* → *adlātō*.
    **Apply:** `2Kgs.2.20` la: `allātō` → `adlātō`
528. **2Kgs 10:8** *allāta* → *adlāta*.
    **Apply:** `2Kgs.10.8` la: `allāta` → `adlāta`
529. **2Sam 18:20** *allātūrus* → *adlātūrus*.
    **Apply:** `2Sam.18.20` la: `allātūrus` → `adlātūrus`
530. **Judg 15:13** *allātūrōs* → *adlātūrōs*.
    **Apply:** `Judg.15.13` la: `allātūrōs` → `adlātūrōs`
531. **Mark 8:22** *allātus* → *adlātus*.
    **Apply:** `Mark.8.22` la: `allātus` → `adlātus`
532. **Matt 9:2** *allātus* → *adlātus*.
    **Apply:** `Matt.9.2` la: `allātus` → `adlātus`
533. **Matt 9:32** *allātus* → *adlātus*.
    **Apply:** `Matt.9.32` la: `allātus` → `adlātus`
534. **Matt 12:22** *allātus* → *adlātus*.
    **Apply:** `Matt.12.22` la: `allātus` → `adlātus`
535. **Matt 14:11** *allātumque* → *adlātumque*.
    **Apply:** `Matt.14.11` la: `allātumque` → `adlātumque`
536. **Neh 13:21** *allātūrum* → *adlātūrum*.
    **Apply:** `Neh.13.21` la: `allātūrum` → `adlātūrum`

### *adleg-* (was *alleg-*): classical 29 : 41, Cicero 8 : 0; pattern

537. **Acts 6:11** *allēgārunt* → *adlēgārunt*.
    **Apply:** `Acts.6.11` la: `allēgārunt` → `adlēgārunt`

### *adleu-* (was *alleu-*): classical 42 : 26, Cicero 7 : 2; pattern

538. **Acts 3:7** *allevāvit* → *adlevāvit*.
    **Apply:** `Acts.3.7` la: `allevāvit` → `adlevāvit`
539. **Acts 9:41** *allevāvit* → *adlevāvit*.
    **Apply:** `Acts.9.41` la: `allevāvit` → `adlevāvit`
540. **Acts 10:26** *allevāvit* → *adlevāvit*.
    **Apply:** `Acts.10.26` la: `allevāvit` → `adlevāvit`
541. **Acts 24:17** *allevārem* → *adlevārem*.
    **Apply:** `Acts.24.17` la: `allevārem` → `adlevārem`
542. **Deut 22:4** *allevātō* → *adlevātō*.
    **Apply:** `Deut.22.4` la: `allevātō` → `adlevātō`
543. **Gen 21:18** *allevā* → *adlevā*.
    **Apply:** `Gen.21.18` la: `allevā` → `adlevā`
544. **Jas 5:15** *allevābit* → *adlevābit*.
    **Apply:** `Jas.5.15` la: `allevābit` → `adlevābit`
545. **Mark 1:31** *allevāvit* → *adlevāvit*.
    **Apply:** `Mark.1.31` la: `allevāvit` → `adlevāvit`
546. **Mark 9:27** *allevāvit* → *adlevāvit*.
    **Apply:** `Mark.9.27` la: `allevāvit` → `adlevāvit`

### *adlic-* (was *allic-*): classical 19 : 27, Cicero 11 : 17; pattern

547. **1Kgs 8:58** *alliciat* → *adliciat*.
    **Apply:** `1Kgs.8.58` la: `alliciat` → `adliciat`

### *adlig-* (was *allig-*): classical 36 : 265, Cicero 17 : 0; pattern (classical and Cicero disagree)

548. **1Sam 6:7** *alligāte* → *adligāte*.
    **Apply:** `1Sam.6.7` la: `alligāte` → `adligāte`
549. **1Sam 6:10** *alligārunt* → *adligārunt*.
    **Apply:** `1Sam.6.10` la: `alligārunt` → `adligārunt`
550. **Acts 2:23** *alligātum* → *adligātum*.
    **Apply:** `Acts.2.23` la: `alligātum` → `adligātum`
551. **Deut 6:8** *alligātōte* → *adligātōte*.
    **Apply:** `Deut.6.8` la: `alligātōte` → `adligātōte`
552. **Deut 11:18** *alligātōte* → *adligātōte*.
    **Apply:** `Deut.11.18` la: `alligātōte` → `adligātōte`
553. **Exod 28:26** *alligātō* → *adligātō*.
    **Apply:** `Exod.28.26` la: `alligātō` → `adligātō`
554. **Exod 28:28** *alligētur* → *adligētur*.
    **Apply:** `Exod.28.28` la: `alligētur` → `adligētur`
555. **Exod 37:13** *alligābat* → *adligābat*.
    **Apply:** `Exod.37.13` la: `alligābat` → `adligābat`
556. **Exod 39:19** *alligābant* → *adligābant*.
    **Apply:** `Exod.39.19` la: `alligābant` → `adligābant`
557. **Exod 39:21** *alligābant* → *adligābant*.
    **Apply:** `Exod.39.21` la: `alligābant` → `adligābant`
558. **Exod 39:31** *alligābant* → *adligābant*.
    **Apply:** `Exod.39.31` la: `alligābant` → `adligābant`
559. **Gen 38:28** *alligāvit* → *adligāvit*.
    **Apply:** `Gen.38.28` la: `alligāvit` → `adligāvit`
560. **Gen 40:22** *alligāvit* → *adligāvit*.
    **Apply:** `Gen.40.22` la: `alligāvit` → `adligāvit`
561. **Gen 49:11** *alligābit* → *adligābit*.
    **Apply:** `Gen.49.11` la: `alligābit` → `adligābit`
562. **Josh 2:18** *alligābis* → *adligābis*.
    **Apply:** `Josh.2.18` la: `alligābis` → `adligābis`
563. **Josh 2:21** *alligāvit* → *adligāvit*.
    **Apply:** `Josh.2.21` la: `alligāvit` → `adligāvit`

### *adloc-* (was *alloc-*): classical 31 : 11, Cicero 0 : 0; classical

564. **1Chr 13:1** *allocūtus* → *adlocūtus*.
    **Apply:** `1Chr.13.1` la: `allocūtus` → `adlocūtus`
565. **1Chr 21:16** *allocūtus* → *adlocūtus*.
    **Apply:** `1Chr.21.16` la: `allocūtus` → `adlocūtus`
566. **1Chr 28:2** *allocūtus* → *adlocūtus*.
    **Apply:** `1Chr.28.2` la: `allocūtus` → `adlocūtus`
567. **1Cor 14:6** *allocūtum* → *adlocūtum*.
    **Apply:** `1Cor.14.6` la: `allocūtum` → `adlocūtum`
568. **1Kgs 17:1** *allocūtus* → *adlocūtus*.
    **Apply:** `1Kgs.17.1` la: `allocūtus` → `adlocūtus`
569. **1Kgs 17:2** *allocūtus* → *adlocūtus*.
    **Apply:** `1Kgs.17.2` la: `allocūtus` → `adlocūtus`
570. **1Kgs 18:17** *allocūtus* → *adlocūtus*.
    **Apply:** `1Kgs.18.17` la: `allocūtus` → `adlocūtus`
571. **1Sam 1:8** *allocūtus* → *adlocūtus*.
    **Apply:** `1Sam.1.8` la: `allocūtus` → `adlocūtus`
572. **1Sam 4:1** *allocūtō* → *adlocūtō*.
    **Apply:** `1Sam.4.1` la: `allocūtō` → `adlocūtō`
573. **1Sam 16:1** *allocūtus* → *adlocūtus*.
    **Apply:** `1Sam.16.1` la: `allocūtus` → `adlocūtus`
574. **1Sam 21:8** *allocūtus* → *adlocūtus*.
    **Apply:** `1Sam.21.8` la: `allocūtus` → `adlocūtus`
575. **1Sam 28:1** *allocūtus* → *adlocūtus*.
    **Apply:** `1Sam.28.1` la: `allocūtus` → `adlocūtus`
576. **1Sam 28:15** *allocūtus* → *adlocūtus*.
    **Apply:** `1Sam.28.15` la: `allocūtus` → `adlocūtus`
577. **2Chr 1:8** *allocūtus* → *adlocūtus*.
    **Apply:** `2Chr.1.8` la: `allocūtus` → `adlocūtus`
578. **2Chr 15:2** *allocūtus* → *adlocūtus*.
    **Apply:** `2Chr.15.2` la: `allocūtus` → `adlocūtus`
579. **2Chr 29:4** *allocūtus* → *adlocūtus*.
    **Apply:** `2Chr.29.4` la: `allocūtus` → `adlocūtus`
580. **2Chr 33:18** *allocūtī* → *adlocūtī*.
    **Apply:** `2Chr.33.18` la: `allocūtī` → `adlocūtī`
581. **2Kgs 1:9** *allocūtus* → *adlocūtus*.
    **Apply:** `2Kgs.1.9` la: `allocūtus` → `adlocūtus`
582. **2Kgs 1:11** *allocūtus* → *adlocūtus*.
    **Apply:** `2Kgs.1.11` la: `allocūtus` → `adlocūtus`
583. **2Kgs 4:30** *allocūta* → *adlocūta*.
    **Apply:** `2Kgs.4.30` la: `allocūta` → `adlocūta`
584. **2Kgs 22:14** *allocūtī* → *adlocūtī*.
    **Apply:** `2Kgs.22.14` la: `allocūtī` → `adlocūtī`
585. **2Kgs 25:28** *allocūtus* → *adlocūtus*.
    **Apply:** `2Kgs.25.28` la: `allocūtus` → `adlocūtus`
586. **2Sam 4:8** *allocūtī* → *adlocūtī*.
    **Apply:** `2Sam.4.8` la: `allocūtī` → `adlocūtī`
587. **2Sam 7:4** *allocūtus* → *adlocūtus*.
    **Apply:** `2Sam.7.4` la: `allocūtus` → `adlocūtus`
588. **2Sam 9:6** *allocūtus* → *adlocūtus*.
    **Apply:** `2Sam.9.6` la: `allocūtus` → `adlocūtus`
589. **2Sam 13:20** *allocūtus* → *adlocūtus*.
    **Apply:** `2Sam.13.20` la: `allocūtus` → `adlocūtus`
590. **2Sam 15:33** *allocūtus* → *adlocūtus*.
    **Apply:** `2Sam.15.33` la: `allocūtus` → `adlocūtus`
591. **2Sam 19:19** *allocūtus* → *adlocūtus*.
    **Apply:** `2Sam.19.19` la: `allocūtus` → `adlocūtus`
592. **2Sam 19:33** *allocūtus* → *adlocūtus*.
    **Apply:** `2Sam.19.33` la: `allocūtus` → `adlocūtus`
593. **Acts 5:8** *allocūtus* → *adlocūtus*.
    **Apply:** `Acts.5.8` la: `allocūtus` → `adlocūtus`
594. **Acts 9:10** *allocūtus* → *adlocūtus*.
    **Apply:** `Acts.9.10` la: `allocūtus` → `adlocūtus`
595. **Acts 9:27** *allocūtus* → *adlocūtus*.
    **Apply:** `Acts.9.27` la: `allocūtus` → `adlocūtus`
596. **Acts 19:2** *allocūtus* → *adlocūtus*.
    **Apply:** `Acts.19.2` la: `allocūtus` → `adlocūtus`
597. **Acts 20:18** *allocūtus* → *adlocūtus*.
    **Apply:** `Acts.20.18` la: `allocūtus` → `adlocūtus`
598. **Acts 23:9** *allocūtus* → *adlocūtus*.
    **Apply:** `Acts.23.9` la: `allocūtus` → `adlocūtus`
599. **Acts 28:17** *allocūtus* → *adlocūtus*.
    **Apply:** `Acts.28.17` la: `allocūtus` → `adlocūtus`
600. **Acts 28:25** *allocūtus* → *adlocūtus*.
    **Apply:** `Acts.28.25` la: `allocūtus` → `adlocūtus`
601. **Deut 2:17** *allocūtus* → *adlocūtus*.
    **Apply:** `Deut.2.17` la: `allocūtus` → `adlocūtus`
602. **Deut 4:12** *allocūtus* → *adlocūtus*.
    **Apply:** `Deut.4.12` la: `allocūtus` → `adlocūtus`
603. **Deut 4:15** *allocūtus* → *adlocūtus*.
    **Apply:** `Deut.4.15` la: `allocūtus` → `adlocūtus`
604. **Gen 4:9** *allocūtus* → *adlocūtus*.
    **Apply:** `Gen.4.9` la: `allocūtus` → `adlocūtus`
605. **Gen 7:1** *allocūtus* → *adlocūtus*.
    **Apply:** `Gen.7.1` la: `allocūtus` → `adlocūtus`
606. **Gen 12:1** *allocūtus* → *adlocūtus*.
    **Apply:** `Gen.12.1` la: `allocūtus` → `adlocūtus`
607. **Gen 15:12** *allocūtus* → *adlocūtus*.
    **Apply:** `Gen.15.12` la: `allocūtus` → `adlocūtus`
608. **Gen 16:13** *allocūtus* → *adlocūtus*.
    **Apply:** `Gen.16.13` la: `allocūtus` → `adlocūtus`
609. **Gen 17:23** *allocūtus* → *adlocūtus*.
    **Apply:** `Gen.17.23` la: `allocūtus` → `adlocūtus`
610. **Gen 26:24** *allocūtus* → *adlocūtus*.
    **Apply:** `Gen.26.24` la: `allocūtus` → `adlocūtus`
611. **Gen 48:3** *allocūtus* → *adlocūtus*.
    **Apply:** `Gen.48.3` la: `allocūtus` → `adlocūtus`
612. **Heb 1:1** *allocūtus* → *adlocūtus*.
    **Apply:** `Heb.1.1` la: `allocūtus` → `adlocūtus`
613. **Heb 1:2** *allocūtus* → *adlocūtus*.
    **Apply:** `Heb.1.2` la: `allocūtus` → `adlocūtus`
614. **Heb 5:5** *allocūtus* → *adlocūtus*.
    **Apply:** `Heb.5.5` la: `allocūtus` → `adlocūtus`
615. **John 2:18** *allocūtī* → *adlocūtī*.
    **Apply:** `John.2.18` la: `allocūtī` → `adlocūtī`
616. **John 3:2** *allocūtus* → *adlocūtus*.
    **Apply:** `John.3.2` la: `allocūtus` → `adlocūtus`
617. **John 3:26** *allocūtī* → *adlocūtī*.
    **Apply:** `John.3.26` la: `allocūtī` → `adlocūtī`
618. **John 6:67** *allocūtus* → *adlocūtus*.
    **Apply:** `John.6.67` la: `allocūtus` → `adlocūtus`
619. **John 7:3** *allocūtī* → *adlocūtī*.
    **Apply:** `John.7.3` la: `allocūtī` → `adlocūtī`
620. **John 8:12** *allocūtus* → *adlocūtus*.
    **Apply:** `John.8.12` la: `allocūtus` → `adlocūtus`
621. **John 8:21** *allocūtus* → *adlocūtus*.
    **Apply:** `John.8.21` la: `allocūtus` → `adlocūtus`
622. **John 8:31** *allocūtus* → *adlocūtus*.
    **Apply:** `John.8.31` la: `allocūtus` → `adlocūtus`
623. **John 9:35** *allocūtus* → *adlocūtus*.
    **Apply:** `John.9.35` la: `allocūtus` → `adlocūtus`
624. **John 10:32** *allocūtus* → *adlocūtus*.
    **Apply:** `John.10.32` la: `allocūtus` → `adlocūtus`
625. **John 11:21** *allocūta* → *adlocūta*.
    **Apply:** `John.11.21` la: `allocūta` → `adlocūta`
626. **John 13:12** *allocūtus* → *adlocūtus*.
    **Apply:** `John.13.12` la: `allocūtus` → `adlocūtus`
627. **John 15:22** *allocūtus* → *adlocūtus*.
    **Apply:** `John.15.22` la: `allocūtus` → `adlocūtus`
628. **John 20:12** *allocūtī* → *adlocūtī*.
    **Apply:** `John.20.12` la: `allocūtī` → `adlocūtī`
629. **John 20:21** *allocūtus* → *adlocūtus*.
    **Apply:** `John.20.21` la: `allocūtus` → `adlocūtus`
630. **Josh 1:1** *allocūtus* → *adlocūtus*.
    **Apply:** `Josh.1.1` la: `allocūtus` → `adlocūtus`
631. **Josh 6:8** *allocūtō* → *adlocūtō*.
    **Apply:** `Josh.6.8` la: `allocūtō` → `adlocūtō`
632. **Josh 10:12** *allocūtus* → *adlocūtus*.
    **Apply:** `Josh.10.12` la: `allocūtus` → `adlocūtus`
633. **Judg 6:11** *allocūtus* → *adlocūtus*.
    **Apply:** `Judg.6.11` la: `allocūtus` → `adlocūtus`
634. **Judg 13:3** *allocūtus* → *adlocūtus*.
    **Apply:** `Judg.13.3` la: `allocūtus` → `adlocūtus`
635. **Judg 19:23** *allocūtus* → *adlocūtus*.
    **Apply:** `Judg.19.23` la: `allocūtus` → `adlocūtus`
636. **Lev 6:1** *allocūtus* → *adlocūtus*.
    **Apply:** `Lev.6.1` la: `allocūtus` → `adlocūtus`
637. **Lev 21:1** *allocūtus* → *adlocūtus*.
    **Apply:** `Lev.21.1` la: `allocūtus` → `adlocūtus`
638. **Luke 1:13** *allocūtus* → *adlocūtus*.
    **Apply:** `Luke.1.13` la: `allocūtus` → `adlocūtus`
639. **Luke 2:10** *allocūtus* → *adlocūtus*.
    **Apply:** `Luke.2.10` la: `allocūtus` → `adlocūtus`
640. **Luke 2:48** *allocūta* → *adlocūta*.
    **Apply:** `Luke.2.48` la: `allocūta` → `adlocūta`
641. **Luke 3:16** *allocūtus* → *adlocūtus*.
    **Apply:** `Luke.3.16` la: `allocūtus` → `adlocūtus`
642. **Luke 4:6** *allocūtus* → *adlocūtus*.
    **Apply:** `Luke.4.6` la: `allocūtus` → `adlocūtus`
643. **Luke 4:9** *allocūtus* → *adlocūtus*.
    **Apply:** `Luke.4.9` la: `allocūtus` → `adlocūtus`
644. **Luke 7:40** *allocūtus* → *adlocūtus*.
    **Apply:** `Luke.7.40` la: `allocūtus` → `adlocūtus`
645. **Luke 8:50** *allocūtus* → *adlocūtus*.
    **Apply:** `Luke.8.50` la: `allocūtus` → `adlocūtus`
646. **Luke 9:43** *allocūtus* → *adlocūtus*.
    **Apply:** `Luke.9.43` la: `allocūtus` → `adlocūtus`
647. **Luke 9:49** *allocūtus* → *adlocūtus*.
    **Apply:** `Luke.9.49` la: `allocūtus` → `adlocūtus`
648. **Luke 11:45** *allocūtus* → *adlocūtus*.
    **Apply:** `Luke.11.45` la: `allocūtus` → `adlocūtus`
649. **Luke 15:21** *allocūtus* → *adlocūtus*.
    **Apply:** `Luke.15.21` la: `allocūtus` → `adlocūtus`
650. **Luke 16:2** *allocūtus* → *adlocūtus*.
    **Apply:** `Luke.16.2` la: `allocūtus` → `adlocūtus`
651. **Luke 20:1** *allocūtī* → *adlocūtī*.
    **Apply:** `Luke.20.1` la: `allocūtī` → `adlocūtī`
652. **Luke 22:15** *allocūtus* → *adlocūtus*.
    **Apply:** `Luke.22.15` la: `allocūtus` → `adlocūtus`
653. **Luke 22:48** *allocūtus* → *adlocūtus*.
    **Apply:** `Luke.22.48` la: `allocūtus` → `adlocūtus`
654. **Luke 23:13** *allocūtus* → *adlocūtus*.
    **Apply:** `Luke.23.13` la: `allocūtus` → `adlocūtus`
655. **Luke 24:5** *allocūtī* → *adlocūtī*.
    **Apply:** `Luke.24.5` la: `allocūtī` → `adlocūtī`
656. **Mark 3:23** *allocūtus* → *adlocūtus*.
    **Apply:** `Mark.3.23` la: `allocūtus` → `adlocūtus`
657. **Mark 6:50** *allocūtus* → *adlocūtus*.
    **Apply:** `Mark.6.50` la: `allocūtus` → `adlocūtus`
658. **Mark 9:5** *allocūtus* → *adlocūtus*.
    **Apply:** `Mark.9.5` la: `allocūtus` → `adlocūtus`
659. **Mark 9:38** *allocūtus* → *adlocūtus*.
    **Apply:** `Mark.9.38` la: `allocūtus` → `adlocūtus`
660. **Mark 11:14** *allocūtus* → *adlocūtus*.
    **Apply:** `Mark.11.14` la: `allocūtus` → `adlocūtus`
661. **Mark 12:26** *allocūtus* → *adlocūtus*.
    **Apply:** `Mark.12.26` la: `allocūtus` → `adlocūtus`
662. **Mark 14:48** *allocūtus* → *adlocūtus*.
    **Apply:** `Mark.14.48` la: `allocūtus` → `adlocūtus`
663. **Mark 16:19** *allocūtus* → *adlocūtus*.
    **Apply:** `Mark.16.19` la: `allocūtus` → `adlocūtus`
664. **Matt 15:15** *allocūtus* → *adlocūtus*.
    **Apply:** `Matt.15.15` la: `allocūtus` → `adlocūtus`
665. **Matt 22:1** *allocūtus* → *adlocūtus*.
    **Apply:** `Matt.22.1` la: `allocūtus` → `adlocūtus`
666. **Matt 23:1** *allocūtus* → *adlocūtus*.
    **Apply:** `Matt.23.1` la: `allocūtus` → `adlocūtus`
667. **Matt 26:1** *allocūtus* → *adlocūtus*.
    **Apply:** `Matt.26.1` la: `allocūtus` → `adlocūtus`
668. **Matt 27:63** *allocūtī* → *adlocūtī*.
    **Apply:** `Matt.27.63` la: `allocūtī` → `adlocūtī`
669. **Matt 28:5** *allocūtus* → *adlocūtus*.
    **Apply:** `Matt.28.5` la: `allocūtus` → `adlocūtus`
670. **Neh 2:1** *allocūtus* → *adlocūtus*.
    **Apply:** `Neh.2.1` la: `allocūtus` → `adlocūtus`
671. **Neh 9:13** *allocūtus* → *adlocūtus*.
    **Apply:** `Neh.9.13` la: `allocūtus` → `adlocūtus`
672. **Num 8:5** *allocūtus* → *adlocūtus*.
    **Apply:** `Num.8.5` la: `allocūtus` → `adlocūtus`
673. **Num 25:10** *allocūtus* → *adlocūtus*.
    **Apply:** `Num.25.10` la: `allocūtus` → `adlocūtus`
674. **Rev 1:12** *allocūta* → *adlocūta*.
    **Apply:** `Rev.1.12` la: `allocūta` → `adlocūta`
675. **Rev 14:18** *allocūtus* → *adlocūtus*.
    **Apply:** `Rev.14.18` la: `allocūtus` → `adlocūtus`
676. **Rev 17:1** *allocūtus* → *adlocūtus*.
    **Apply:** `Rev.17.1` la: `allocūtus` → `adlocūtus`
677. **Rev 19:17** *allocūtus* → *adlocūtus*.
    **Apply:** `Rev.19.17` la: `allocūtus` → `adlocūtus`
678. **Rev 21:9** *allocūtus* → *adlocūtus*.
    **Apply:** `Rev.21.9` la: `allocūtus` → `adlocūtus`
679. **Ruth 1:15** *allocūta* → *adlocūta*.
    **Apply:** `Ruth.1.15` la: `allocūta` → `adlocūta`

### *adloq-* (was *alloq-*): classical 88 : 30, Cicero 0 : 0; classical

680. **1Chr 17:7** *alloquēns* → *adloquēns*.
    **Apply:** `1Chr.17.7` la: `alloquēns` → `adloquēns`
681. **1Chr 21:13** *alloquēns* → *adloquēns*.
    **Apply:** `1Chr.21.13` la: `alloquēns` → `adloquēns`
682. **1Chr 21:15** *alloquēns* → *adloquēns*.
    **Apply:** `1Chr.21.15` la: `alloquēns` → `adloquēns`
683. **1Chr 28:20** *alloquēns* → *adloquēns*.
    **Apply:** `1Chr.28.20` la: `alloquēns` → `adloquēns`
684. **1Cor 3:1** *alloquī* → *adloquī*.
    **Apply:** `1Cor.3.1` la: `alloquī` → `adloquī`
685. **1Cor 10:15** *alloquor* → *adloquor*.
    **Apply:** `1Cor.10.15` la: `alloquor` → `adloquor`
686. **1Cor 14:2** *alloquitur* → *adloquitur*.
    **Apply:** `1Cor.14.2` la: `alloquitur` → `adloquitur`
687. **1Cor 14:3** *alloquitur* → *adloquitur*.
    **Apply:** `1Cor.14.3` la: `alloquitur` → `adloquitur`
688. **1Cor 14:21** *alloquar* → *adloquar*.
    **Apply:** `1Cor.14.21` la: `alloquar` → `adloquar`
689. **1Kgs 2:42** *alloquitur* → *adloquitur*.
    **Apply:** `1Kgs.2.42` la: `alloquitur` → `adloquitur`
690. **1Kgs 10:5** *alloquitur* → *adloquitur*.
    **Apply:** `1Kgs.10.5` la: `alloquitur` → `adloquitur`
691. **1Kgs 11:31** *alloquitur* → *adloquitur*.
    **Apply:** `1Kgs.11.31` la: `alloquitur` → `adloquitur`
692. **1Kgs 13:6** *alloquitur* → *adloquitur*.
    **Apply:** `1Kgs.13.6` la: `alloquitur` → `adloquitur`
693. **1Kgs 13:7** *alloquitur* → *adloquitur*.
    **Apply:** `1Kgs.13.7` la: `alloquitur` → `adloquitur`
694. **1Kgs 20:34** *alloquitur* → *adloquitur*.
    **Apply:** `1Kgs.20.34` la: `alloquitur` → `adloquitur`
695. **1Kgs 22:18** *alloquēns* → *adloquēns*.
    **Apply:** `1Kgs.22.18` la: `alloquēns` → `adloquēns`
696. **1Sam 3:9** *alloquitur* → *adloquitur*.
    **Apply:** `1Sam.3.9` la: `alloquitur` → `adloquitur`
697. **1Sam 9:5** *alloquitur* → *adloquitur*.
    **Apply:** `1Sam.9.5` la: `alloquitur` → `adloquitur`
698. **1Sam 9:18** *alloquitur* → *adloquitur*.
    **Apply:** `1Sam.9.18` la: `alloquitur` → `adloquitur`
699. **1Sam 14:12** *alloquuntur* → *adloquuntur*.
    **Apply:** `1Sam.14.12` la: `alloquuntur` → `adloquuntur`
700. **1Sam 14:19** *alloquente* → *adloquente*.
    **Apply:** `1Sam.14.19` la: `alloquente` → `adloquente`
701. **1Sam 14:41** *alloquitur* → *adloquitur*.
    **Apply:** `1Sam.14.41` la: `alloquitur` → `adloquitur`
702. **1Sam 14:43** *alloquitur* → *adloquitur*.
    **Apply:** `1Sam.14.43` la: `alloquitur` → `adloquitur`
703. **1Sam 21:14** *alloquitur* → *adloquitur*.
    **Apply:** `1Sam.21.14` la: `alloquitur` → `adloquitur`
704. **1Sam 22:17** *alloquēns* → *adloquēns*.
    **Apply:** `1Sam.22.17` la: `alloquēns` → `adloquēns`
705. **1Sam 24:6** *alloquitur* → *adloquitur*.
    **Apply:** `1Sam.24.6` la: `alloquitur` → `adloquitur`
706. **1Sam 26:8** *alloquitur* → *adloquitur*.
    **Apply:** `1Sam.26.8` la: `alloquitur` → `adloquitur`
707. **1Sam 28:12** *alloquēns* → *adloquēns*.
    **Apply:** `1Sam.28.12` la: `alloquēns` → `adloquēns`
708. **1Sam 29:6** *alloquitur* → *adloquitur*.
    **Apply:** `1Sam.29.6` la: `alloquitur` → `adloquitur`
709. **1Thess 2:16** *alloquāmur* → *adloquāmur*.
    **Apply:** `1Thess.2.16` la: `alloquāmur` → `adloquāmur`
710. **2Chr 9:4** *alloquitur* → *adloquitur*.
    **Apply:** `2Chr.9.4` la: `alloquitur` → `adloquitur`
711. **2Chr 16:7** *alloquitur* → *adloquitur*.
    **Apply:** `2Chr.16.7` la: `alloquitur` → `adloquitur`
712. **2Chr 18:17** *alloquitur* → *adloquitur*.
    **Apply:** `2Chr.18.17` la: `alloquitur` → `adloquitur`
713. **2Chr 25:9** *alloquitur* → *adloquitur*.
    **Apply:** `2Chr.25.9` la: `alloquitur` → `adloquitur`
714. **2Chr 32:6** *alloquitur* → *adloquitur*.
    **Apply:** `2Chr.32.6` la: `alloquitur` → `adloquitur`
715. **2Kgs 3:13** *alloquitur* → *adloquitur*.
    **Apply:** `2Kgs.3.13` la: `alloquitur` → `adloquitur`
716. **2Kgs 4:15** *alloquitur* → *adloquitur*.
    **Apply:** `2Kgs.4.15` la: `alloquitur` → `adloquitur`
717. **2Kgs 4:29** *alloquitur* → *adloquitur*.
    **Apply:** `2Kgs.4.29` la: `alloquitur` → `adloquitur`
718. **2Kgs 6:21** *alloquitur* → *adloquitur*.
    **Apply:** `2Kgs.6.21` la: `alloquitur` → `adloquitur`
719. **2Kgs 7:12** *alloquitur* → *adloquitur*.
    **Apply:** `2Kgs.7.12` la: `alloquitur` → `adloquitur`
720. **2Kgs 13:18** *alloquēns* → *adloquēns*.
    **Apply:** `2Kgs.13.18` la: `alloquēns` → `adloquēns`
721. **2Kgs 18:26** *alloquātur* → *adloquātur*.
    **Apply:** `2Kgs.18.26` la: `alloquātur` → `adloquātur`
722. **2Kgs 20:16** *alloquēns* → *adloquēns*.
    **Apply:** `2Kgs.20.16` la: `alloquēns` → `adloquēns`
723. **2Sam 6:20** *alloquitur* → *adloquitur*.
    **Apply:** `2Sam.6.20` la: `alloquitur` → `adloquitur`
724. **2Sam 14:21** *alloquēns* → *adloquēns*.
    **Apply:** `2Sam.14.21` la: `alloquēns` → `adloquēns`
725. **2Sam 16:11** *alloquēns* → *adloquēns*.
    **Apply:** `2Sam.16.11` la: `alloquēns` → `adloquēns`
726. **2Sam 18:28** *alloquēns* → *adloquēns*.
    **Apply:** `2Sam.18.28` la: `alloquēns` → `adloquēns`
727. **2Sam 20:9** *alloquēns* → *adloquēns*.
    **Apply:** `2Sam.20.9` la: `alloquēns` → `adloquēns`
728. **Acts 2:37** *alloquuntur* → *adloquuntur*.
    **Apply:** `Acts.2.37` la: `alloquuntur` → `adloquuntur`
729. **Acts 8:26** *alloquēns* → *adloquēns*.
    **Apply:** `Acts.8.26` la: `alloquēns` → `adloquēns`
730. **Acts 8:34** *alloquēns* → *adloquēns*.
    **Apply:** `Acts.8.34` la: `alloquēns` → `adloquēns`
731. **Acts 13:43** *alloquentēs* → *adloquentēs*.
    **Apply:** `Acts.13.43` la: `alloquentēs` → `adloquentēs`
732. **Acts 16:13** *alloquēbāmur* → *adloquēbāmur*.
    **Apply:** `Acts.16.13` la: `alloquēbāmur` → `adloquēbāmur`
733. **Acts 17:19** *alloquuntur* → *adloquuntur*.
    **Apply:** `Acts.17.19` la: `alloquuntur` → `adloquuntur`
734. **Acts 21:20** *alloquuntur* → *adloquuntur*.
    **Apply:** `Acts.21.20` la: `alloquuntur` → `adloquuntur`
735. **Acts 21:37** *alloquitur* → *adloquitur*.
    **Apply:** `Acts.21.37` la: `alloquitur` → `adloquitur`
736. **Acts 22:9** *alloquentis* → *adloquentis*.
    **Apply:** `Acts.22.9` la: `alloquentis` → `adloquentis`
737. **Acts 22:25** *alloquitur* → *adloquitur*.
    **Apply:** `Acts.22.25` la: `alloquitur` → `adloquitur`
738. **Acts 23:23** *alloquitur* → *adloquitur*.
    **Apply:** `Acts.23.23` la: `alloquitur` → `adloquitur`
739. **Acts 26:1** *alloquitur* → *adloquitur*.
    **Apply:** `Acts.26.1` la: `alloquitur` → `adloquitur`
740. **Acts 28:20** *alloquerer* → *adloquerer*.
    **Apply:** `Acts.28.20` la: `alloquerer` → `adloquerer`
741. **Deut 25:8** *alloquuntor* → *adloquuntor*.
    **Apply:** `Deut.25.8` la: `alloquuntor` → `adloquuntor`
742. **Deut 31:25** *alloquitur* → *adloquitur*.
    **Apply:** `Deut.31.25` la: `alloquitur` → `adloquitur`
743. **Exod 3:11** *alloquēns* → *adloquēns*.
    **Apply:** `Exod.3.11` la: `alloquēns` → `adloquēns`
744. **Exod 7:14** *alloquitur* → *adloquitur*.
    **Apply:** `Exod.7.14` la: `alloquitur` → `adloquitur`
745. **Exod 10:7** *alloquuntur* → *adloquuntur*.
    **Apply:** `Exod.10.7` la: `alloquuntur` → `adloquuntur`
746. **Exod 32:21** *alloquitur* → *adloquitur*.
    **Apply:** `Exod.32.21` la: `alloquitur` → `adloquitur`
747. **Exod 32:30** *alloquitur* → *adloquitur*.
    **Apply:** `Exod.32.30` la: `alloquitur` → `adloquitur`
748. **Exod 33:9** *alloquente* → *adloquente*.
    **Apply:** `Exod.33.9` la: `alloquente` → `adloquente`
749. **Exod 33:11** *Alloquēbātur* → *Adloquēbātur*.
    **Apply:** `Exod.33.11` la: `Alloquēbātur` → `Adloquēbātur`
750. **Exod 34:27** *alloquēns* → *adloquēns*.
    **Apply:** `Exod.34.27` la: `alloquēns` → `adloquēns`
751. **Ezra 10:2** *alloquitur* → *adloquitur*.
    **Apply:** `Ezra.10.2` la: `alloquitur` → `adloquitur`
752. **Gen 1:28** *alloquēns* → *adloquēns*.
    **Apply:** `Gen.1.28` la: `alloquēns` → `adloquēns`
753. **Gen 17:18** *alloquēns* → *adloquēns*.
    **Apply:** `Gen.17.18` la: `alloquēns` → `adloquēns`
754. **Gen 18:27** *alloquar* → *adloquar*.
    **Apply:** `Gen.18.27` la: `alloquar` → `adloquar`
755. **Gen 20:9** *alloquitur* → *adloquitur*.
    **Apply:** `Gen.20.9` la: `alloquitur` → `adloquitur`
756. **Gen 20:16** *alloquēns* → *adloquēns*.
    **Apply:** `Gen.20.16` la: `alloquēns` → `adloquēns`
757. **Gen 24:2** *alloquitur* → *adloquitur*.
    **Apply:** `Gen.24.2` la: `alloquitur` → `adloquitur`
758. **Gen 24:23** *alloquitur* → *adloquitur*.
    **Apply:** `Gen.24.23` la: `alloquitur` → `adloquitur`
759. **Gen 27:1** *alloquitur* → *adloquitur*.
    **Apply:** `Gen.27.1` la: `alloquitur` → `adloquitur`
760. **Gen 27:26** *alloquitur* → *adloquitur*.
    **Apply:** `Gen.27.26` la: `alloquitur` → `adloquitur`
761. **Gen 31:35** *alloquitur* → *adloquitur*.
    **Apply:** `Gen.31.35` la: `alloquitur` → `adloquitur`
762. **Gen 34:11** *alloquēns* → *adloquēns*.
    **Apply:** `Gen.34.11` la: `alloquēns` → `adloquēns`
763. **Gen 41:15** *alloquitur* → *adloquitur*.
    **Apply:** `Gen.41.15` la: `alloquitur` → `adloquitur`
764. **Gen 43:19** *alloquuntur* → *adloquuntur*.
    **Apply:** `Gen.43.19` la: `alloquuntur` → `adloquuntur`
765. **Gen 45:3** *alloquēns* → *adloquēns*.
    **Apply:** `Gen.45.3` la: `alloquēns` → `adloquēns`
766. **Gen 46:30** *alloquitur* → *adloquitur*.
    **Apply:** `Gen.46.30` la: `alloquitur` → `adloquitur`
767. **Gen 46:31** *alloquēns* → *adloquēns*.
    **Apply:** `Gen.46.31` la: `alloquēns` → `adloquēns`
768. **Gen 48:21** *alloquēns* → *adloquēns*.
    **Apply:** `Gen.48.21` la: `alloquēns` → `adloquēns`
769. **Heb 12:5** *alloquitur* → *adloquitur*.
    **Apply:** `Heb.12.5` la: `alloquitur` → `adloquitur`
770. **John 1:45** *alloquitur* → *adloquitur*.
    **Apply:** `John.1.45` la: `alloquitur` → `adloquitur`
771. **John 1:49** *alloquēns* → *adloquēns*.
    **Apply:** `John.1.49` la: `alloquēns` → `adloquēns`
772. **John 2:3** *alloquitur* → *adloquitur*.
    **Apply:** `John.2.3` la: `alloquitur` → `adloquitur`
773. **John 2:10** *alloquitur* → *adloquitur*.
    **Apply:** `John.2.10` la: `alloquitur` → `adloquitur`
774. **John 4:34** *alloquitur* → *adloquitur*.
    **Apply:** `John.4.34` la: `alloquitur` → `adloquitur`
775. **John 5:14** *alloquitur* → *adloquitur*.
    **Apply:** `John.5.14` la: `alloquitur` → `adloquitur`
776. **John 6:8** *alloquitur* → *adloquitur*.
    **Apply:** `John.6.8` la: `alloquitur` → `adloquitur`
777. **John 6:25** *alloquuntur* → *adloquuntur*.
    **Apply:** `John.6.25` la: `alloquuntur` → `adloquuntur`
778. **John 6:70** *alloquēns* → *adloquēns*.
    **Apply:** `John.6.70` la: `alloquēns` → `adloquēns`
779. **John 8:4** *alloquuntur* → *adloquuntur*.
    **Apply:** `John.8.4` la: `alloquuntur` → `adloquuntur`
780. **John 8:28** *alloquitur* → *adloquitur*.
    **Apply:** `John.8.28` la: `alloquitur` → `adloquitur`
781. **John 10:24** *alloquuntur* → *adloquuntur*.
    **Apply:** `John.10.24` la: `alloquuntur` → `adloquuntur`
782. **John 11:11** *alloquitur* → *adloquitur*.
    **Apply:** `John.11.11` la: `alloquitur` → `adloquitur`
783. **John 16:25** *alloquar* → *adloquar*.
    **Apply:** `John.16.25` la: `alloquar` → `adloquar`
784. **John 18:17** *alloquitur* → *adloquitur*.
    **Apply:** `John.18.17` la: `alloquitur` → `adloquitur`
785. **John 19:4** *alloquitur* → *adloquitur*.
    **Apply:** `John.19.4` la: `alloquitur` → `adloquitur`
786. **John 19:14** *alloquitur* → *adloquitur*.
    **Apply:** `John.19.14` la: `alloquitur` → `adloquitur`
787. **John 21:5** *alloquitur* → *adloquitur*.
    **Apply:** `John.21.5` la: `alloquitur` → `adloquitur`
788. **Josh 7:19** *alloquitur* → *adloquitur*.
    **Apply:** `Josh.7.19` la: `alloquitur` → `adloquitur`
789. **Josh 17:17** *alloquēns* → *adloquēns*.
    **Apply:** `Josh.17.17` la: `alloquēns` → `adloquēns`
790. **Judg 6:35** *alloquitur* → *adloquitur*.
    **Apply:** `Judg.6.35` la: `alloquitur` → `adloquitur`
791. **Judg 6:39** *alloquitur* → *adloquitur*.
    **Apply:** `Judg.6.39` la: `alloquitur` → `adloquitur`
792. **Judg 8:15** *alloquitur* → *adloquitur*.
    **Apply:** `Judg.8.15` la: `alloquitur` → `adloquitur`
793. **Judg 8:18** *alloquitur* → *adloquitur*.
    **Apply:** `Judg.8.18` la: `alloquitur` → `adloquitur`
794. **Lev 11:2** *Alloquiminī* → *Adloquiminī*.
    **Apply:** `Lev.11.2` la: `Alloquiminī` → `Adloquiminī`
795. **Lev 23:33** *alloquere* → *adloquere*.
    **Apply:** `Lev.23.33` la: `alloquere` → `adloquere`
796. **Luke 1:19** *alloquerer* → *adloquerer*.
    **Apply:** `Luke.1.19` la: `alloquerer` → `adloquerer`
797. **Luke 1:22** *alloquī* → *adloquī*.
    **Apply:** `Luke.1.22` la: `alloquī` → `adloquī`
798. **Luke 8:25** *alloquitur* → *adloquitur*.
    **Apply:** `Luke.8.25` la: `alloquitur` → `adloquitur`
799. **Luke 12:15** *alloquēns* → *adloquēns*.
    **Apply:** `Luke.12.15` la: `alloquēns` → `adloquēns`
800. **Luke 13:14** *alloquitur* → *adloquitur*.
    **Apply:** `Luke.13.14` la: `alloquitur` → `adloquitur`
801. **Luke 14:3** *alloquēns* → *adloquēns*.
    **Apply:** `Luke.14.3` la: `alloquēns` → `adloquēns`
802. **Luke 14:7** *alloquēns* → *adloquēns*.
    **Apply:** `Luke.14.7` la: `alloquēns` → `adloquēns`
803. **Luke 17:22** *alloquēns* → *adloquēns*.
    **Apply:** `Luke.17.22` la: `alloquēns` → `adloquēns`
804. **Luke 17:37** *alloquentēs* → *adloquentēs*.
    **Apply:** `Luke.17.37` la: `alloquentēs` → `adloquentēs`
805. **Luke 19:8** *alloquī* → *adloquī*.
    **Apply:** `Luke.19.8` la: `alloquī` → `adloquī`
806. **Luke 20:39** *alloquuntur* → *adloquuntur*.
    **Apply:** `Luke.20.39` la: `alloquuntur` → `adloquuntur`
807. **Luke 23:22** *alloquēns* → *adloquēns*.
    **Apply:** `Luke.23.22` la: `alloquēns` → `adloquēns`
808. **Luke 24:32** *alloquerētur* → *adloquerētur*.
    **Apply:** `Luke.24.32` la: `alloquerētur` → `adloquerētur`
809. **Mark 3:4** *alloquēns* → *adloquēns*.
    **Apply:** `Mark.3.4` la: `alloquēns` → `adloquēns`
810. **Mark 4:34** *alloquēbātur* → *adloquēbātur*.
    **Apply:** `Mark.4.34` la: `alloquēbātur` → `adloquēbātur`
811. **Mark 10:24** *alloquitur* → *adloquitur*.
    **Apply:** `Mark.10.24` la: `alloquitur` → `adloquitur`
812. **Mark 10:51** *alloquitur* → *adloquitur*.
    **Apply:** `Mark.10.51` la: `alloquitur` → `adloquitur`
813. **Mark 11:17** *alloquēns* → *adloquēns*.
    **Apply:** `Mark.11.17` la: `alloquēns` → `adloquēns`
814. **Mark 12:1** *alloquī* → *adloquī*.
    **Apply:** `Mark.12.1` la: `alloquī` → `adloquī`
815. **Mark 15:12** *alloquēns* → *adloquēns*.
    **Apply:** `Mark.15.12` la: `alloquēns` → `adloquēns`
816. **Matt 2:20** *alloquitur* → *adloquitur*.
    **Apply:** `Matt.2.20` la: `alloquitur` → `adloquitur`
817. **Matt 4:6** *alloquitur* → *adloquitur*.
    **Apply:** `Matt.4.6` la: `alloquitur` → `adloquitur`
818. **Matt 8:13** *alloquēns* → *adloquēns*.
    **Apply:** `Matt.8.13` la: `alloquēns` → `adloquēns`
819. **Matt 9:37** *alloquitur* → *adloquitur*.
    **Apply:** `Matt.9.37` la: `alloquitur` → `adloquitur`
820. **Matt 12:46** *alloquente* → *adloquente*.
    **Apply:** `Matt.12.46` la: `alloquente` → `adloquente`
821. **Matt 12:46** *alloquī* → *adloquī*.
    **Apply:** `Matt.12.46` la: `alloquī` → `adloquī`
822. **Matt 12:47** *alloquī* → *adloquī*.
    **Apply:** `Matt.12.47` la: `alloquī` → `adloquī`
823. **Matt 13:3** *alloquerētur* → *adloquerētur*.
    **Apply:** `Matt.13.3` la: `alloquerētur` → `adloquerētur`
824. **Matt 13:10** *alloqueris* → *adloqueris*.
    **Apply:** `Matt.13.10` la: `alloqueris` → `adloqueris`
825. **Matt 13:13** *alloquor* → *adloquor*.
    **Apply:** `Matt.13.13` la: `alloquor` → `adloquor`
826. **Matt 13:34** *alloquēbātur* → *adloquēbātur*.
    **Apply:** `Matt.13.34` la: `alloquēbātur` → `adloquēbātur`
827. **Matt 14:27** *alloquēns* → *adloquēns*.
    **Apply:** `Matt.14.27` la: `alloquēns` → `adloquēns`
828. **Matt 17:4** *alloquēns* → *adloquēns*.
    **Apply:** `Matt.17.4` la: `alloquēns` → `adloquēns`
829. **Matt 18:32** *alloquitur* → *adloquitur*.
    **Apply:** `Matt.18.32` la: `alloquitur` → `adloquitur`
830. **Matt 19:23** *alloquēns* → *adloquēns*.
    **Apply:** `Matt.19.23` la: `alloquēns` → `adloquēns`
831. **Matt 26:36** *alloquitur* → *adloquitur*.
    **Apply:** `Matt.26.36` la: `alloquitur` → `adloquitur`
832. **Num 10:30** *alloquitur* → *adloquitur*.
    **Apply:** `Num.10.30` la: `alloquitur` → `adloquitur`
833. **Num 16:5** *alloquēns* → *adloquēns*.
    **Apply:** `Num.16.5` la: `alloquēns` → `adloquēns`
834. **Num 16:8** *alloquēns* → *adloquēns*.
    **Apply:** `Num.16.8` la: `alloquēns` → `adloquēns`
835. **Num 17:2** *Alloquere* → *Adloquere*.
    **Apply:** `Num.17.2` la: `Alloquere` → `Adloquere`
836. **Num 22:9** *alloquitur* → *adloquitur*.
    **Apply:** `Num.22.9` la: `alloquitur` → `adloquitur`
837. **Num 23:11** *alloquitur* → *adloquitur*.
    **Apply:** `Num.23.11` la: `alloquitur` → `adloquitur`
838. **Rev 5:5** *alloquēns* → *adloquēns*.
    **Apply:** `Rev.5.5` la: `alloquēns` → `adloquēns`
839. **Rev 10:11** *alloquēns* → *adloquēns*.
    **Apply:** `Rev.10.11` la: `alloquēns` → `adloquēns`
840. **Rev 17:15** *alloquēns* → *adloquēns*.
    **Apply:** `Rev.17.15` la: `alloquēns` → `adloquēns`
841. **Rev 19:9** *alloquēns* → *adloquēns*.
    **Apply:** `Rev.19.9` la: `alloquēns` → `adloquēns`
842. **Rev 21:5** *alloquēns* → *adloquēns*.
    **Apply:** `Rev.21.5` la: `alloquēns` → `adloquēns`
843. **Rev 22:6** *alloquēns* → *adloquēns*.
    **Apply:** `Rev.22.6` la: `alloquēns` → `adloquēns`
844. **Rom 7:1** *alloquor* → *adloquor*.
    **Apply:** `Rom.7.1` la: `alloquor` → `adloquor`
845. **Ruth 2:5** *alloquēns* → *adloquēns*.
    **Apply:** `Ruth.2.5` la: `alloquēns` → `adloquēns`
846. **Ruth 4:3** *alloquitur* → *adloquitur*.
    **Apply:** `Ruth.4.3` la: `alloquitur` → `adloquitur`

### *adlue-* (was *allue-*): classical 8 : 2, Cicero 0 : 0; pattern

847. **1Kgs 22:38** *alluerētur* → *adluerētur*.
    **Apply:** `1Kgs.22.38` la: `alluerētur` → `adluerētur`

### *adnec-* (was *annec-*): classical 28 : 3, Cicero 3 : 0; classical

848. **Exod 39:17** *annectēbant* → *adnectēbant*.
    **Apply:** `Exod.39.17` la: `annectēbant` → `adnectēbant`

### *annex-* (was *adnex-*): classical 28 : 59, Cicero 2 : 2; classical

849. **1Sam 25:29** *adnexa* → *annexa*.
    **Apply:** `1Sam.25.29` la: `adnexa` → `annexa`
850. **2Sam 18:9** *adnexō* → *annexō*.
    **Apply:** `2Sam.18.9` la: `adnexō` → `annexō`
851. **Num 19:15** *adnexō* → *annexō*.
    **Apply:** `Num.19.15` la: `adnexō` → `annexō`

### *adnue-* (was *annue-*): classical 48 : 9, Cicero 0 : 0; classical

852. **1Kgs 18:24** *annuerit* → *adnuerit*.
    **Apply:** `1Kgs.18.24` la: `annuerit` → `adnuerit`

### *adpre-* (was *appre-*): classical 63 : 29, Cicero 0 : 0; classical

853. **Num 22:25** *appressit* → *adpressit*.
    **Apply:** `Num.22.25` la: `appressit` → `adpressit`

### *adrid-* (was *arrid-*): classical 24 : 8, Cicero 6 : 0; classical

854. **Gen 21:6** *arrīdēbit* → *adrīdēbit*.
    **Apply:** `Gen.21.6` la: `arrīdēbit` → `adrīdēbit`

### *adscis-* (was *ascis-*): classical 34 : 4, Cicero 12 : 3; classical

855. **1Sam 14:52** *ascīscēbat* → *adscīscēbat*.
    **Apply:** `1Sam.14.52` la: `ascīscēbat` → `adscīscēbat`
856. **2Chr 25:19** *ascīscās* → *adscīscās*.
    **Apply:** `2Chr.25.19` la: `ascīscās` → `adscīscās`
857. **Acts 15:14** *ascīscendum* → *adscīscendum*.
    **Apply:** `Acts.15.14` la: `ascīscendum` → `adscīscendum`
858. **Exod 34:16** *ascīscātis* → *adscīscātis*.
    **Apply:** `Exod.34.16` la: `ascīscātis` → `adscīscātis`
859. **Ezra 9:2** *ascīscere* → *adscīscere*.
    **Apply:** `Ezra.9.2` la: `ascīscere` → `adscīscere`
860. **Ezra 9:12** *ascīscerēmus* → *adscīscerēmus*.
    **Apply:** `Ezra.9.12` la: `ascīscerēmus` → `adscīscerēmus`
861. **Gen 24:3** *ascīscās* → *adscīscās*.
    **Apply:** `Gen.24.3` la: `ascīscās` → `adscīscās`
862. **Gen 24:38** *ascīscerem* → *adscīscerem*.
    **Apply:** `Gen.24.38` la: `ascīscerem` → `adscīscerem`
863. **Gen 34:21** *ascīscant* → *adscīscant*.
    **Apply:** `Gen.34.21` la: `ascīscant` → `adscīscant`
864. **Judg 14:3** *ascīscat* → *adscīscat*.
    **Apply:** `Judg.14.3` la: `ascīscat` → `adscīscat`
865. **Matt 1:20** *ascīscere* → *adscīscere*.
    **Apply:** `Matt.1.20` la: `ascīscere` → `adscīscere`
866. **Matt 23:15** *ascīscātis* → *adscīscātis*.
    **Apply:** `Matt.23.15` la: `ascīscātis` → `adscīscātis`
867. **Num 18:2** *ascīscitō* → *adscīscitō*.
    **Apply:** `Num.18.2` la: `ascīscitō` → `adscīscitō`

### *adscit-* (was *ascit-*): classical 54 : 13, Cicero 8 : 0; classical

868. **1Kgs 11:18** *ascītīsque* → *adscītīsque*.
    **Apply:** `1Kgs.11.18` la: `ascītīsque` → `adscītīsque`
869. **Acts 1:17** *ascītus* → *adscītus*.
    **Apply:** `Acts.1.17` la: `ascītus` → `adscītus`
870. **Acts 2:11** *ascītī* → *adscītī*.
    **Apply:** `Acts.2.11` la: `ascītī` → `adscītī`
871. **Acts 21:32** *ascītīs* → *adscītīs*.
    **Apply:** `Acts.21.32` la: `ascītīs` → `adscītīs`
872. **Eph 1:11** *ascītī* → *adscītī*.
    **Apply:** `Eph.1.11` la: `ascītī` → `adscītī`
873. **Exod 6:7** *ascītūrum* → *adscītūrum*.
    **Apply:** `Exod.6.7` la: `ascītūrum` → `adscītūrum`
874. **Judg 3:13** *ascītīs* → *adscītīs*.
    **Apply:** `Judg.3.13` la: `ascītīs` → `adscītīs`
875. **Judg 12:1** *ascītīs* → *adscītīs*.
    **Apply:** `Judg.12.1` la: `ascītīs` → `adscītīs`
876. **Matt 12:45** *ascītum* → *adscītum*.
    **Apply:** `Matt.12.45` la: `ascītum` → `adscītum`
877. **Neh 10:30** *ascītūrōs* → *adscītūrōs*.
    **Apply:** `Neh.10.30` la: `ascītūrōs` → `adscītūrōs`
878. **Neh 13:25** *ascītūrōs* → *adscītūrōs*.
    **Apply:** `Neh.13.25` la: `ascītūrōs` → `adscītūrōs`

### *adsciu-* (was *asciu-*): classical 31 : 12, Cicero 10 : 6; classical

879. **1Sam 20:8** *ascīvistī* → *adscīvistī*.
    **Apply:** `1Sam.20.8` la: `ascīvistī` → `adscīvistī`
880. **2Sam 7:8** *ascīvī* → *adscīvī*.
    **Apply:** `2Sam.7.8` la: `ascīvī` → `adscīvī`
881. **2Sam 11:27** *ascīvit* → *adscīvit*.
    **Apply:** `2Sam.11.27` la: `ascīvit` → `adscīvit`
882. **Acts 18:26** *ascīvērunt* → *adscīvērunt*.
    **Apply:** `Acts.18.26` la: `ascīvērunt` → `adscīvērunt`
883. **Exod 19:4** *ascīverim* → *adscīverim*.
    **Apply:** `Exod.19.4` la: `ascīverim` → `adscīverim`
884. **Ezra 10:17** *ascīverant* → *adscīverant*.
    **Apply:** `Ezra.10.17` la: `ascīverant` → `adscīverant`
885. **Judg 1:3** *ascīvērunt* → *adscīvērunt*.
    **Apply:** `Judg.1.3` la: `ascīvērunt` → `adscīvērunt`
886. **Judg 12:9** *ascīvit* → *adscīvit*.
    **Apply:** `Judg.12.9` la: `ascīvit` → `adscīvit`
887. **Matt 1:24** *ascīvitque* → *adscīvitque*.
    **Apply:** `Matt.1.24` la: `ascīvitque` → `adscīvitque`

### *adsed-* (was *assed-*): classical 28 : 3, Cicero 13 : 0; classical

888. **1Kgs 2:19** *assēdit* → *adsēdit*.
    **Apply:** `1Kgs.2.19` la: `assēdit` → `adsēdit`
889. **Eph 1:21** *assēdit* → *adsēdit*.
    **Apply:** `Eph.1.21` la: `assēdit` → `adsēdit`
890. **Ruth 2:14** *assēdisset* → *adsēdisset*.
    **Apply:** `Ruth.2.14` la: `assēdisset` → `adsēdisset`

### *adsen-* (was *assen-*): classical 378 : 132, Cicero 188 : 89; classical

891. **1Thess 2:5** *assentātōriā* → *adsentātōriā*.
    **Apply:** `1Thess.2.5` la: `assentātōriā` → `adsentātōriā`
892. **2Sam 2:14** *Assēnsōque* → *Adsēnsōque*.
    **Apply:** `2Sam.2.14` la: `Assēnsōque` → `Adsēnsōque`
893. **Acts 24:9** *assēnsērunt* → *adsēnsērunt*.
    **Apply:** `Acts.24.9` la: `assēnsērunt` → `adsēnsērunt`
894. **Lev 19:15** *assentātor* → *adsentātor*.
    **Apply:** `Lev.19.15` la: `assentātor` → `adsentātor`
895. **Luke 23:51** *assēnsus* → *adsēnsus*.
    **Apply:** `Luke.23.51` la: `assēnsus` → `adsēnsus`
896. **Rom 1:32** *assentiuntur* → *adsentiuntur*.
    **Apply:** `Rom.1.32` la: `assentiuntur` → `adsentiuntur`

### *adser-* (was *asser-*): classical 135 : 82, Cicero 0 : 0; pattern

897. **2Kgs 17:7** *assertī* → *adsertī*.
    **Apply:** `2Kgs.17.7` la: `assertī` → `adsertī`
898. **2Sam 4:9** *asseruistī* → *adseruistī*.
    **Apply:** `2Sam.4.9` la: `asseruistī` → `adseruistī`
899. **2Sam 22:49** *asseris* → *adseris*.
    **Apply:** `2Sam.22.49` la: `asseris` → `adseris`
900. **Acts 23:35** *asservārī* → *adservārī*.
    **Apply:** `Acts.23.35` la: `asservārī` → `adservārī`
901. **Acts 24:23** *asservārētur* → *adservārētur*.
    **Apply:** `Acts.24.23` la: `asservārētur` → `adservārētur`
902. **Acts 25:4** *asservārī* → *adservārī*.
    **Apply:** `Acts.25.4` la: `asservārī` → `adservārī`
903. **Acts 25:21** *asservārētur* → *adservārētur*.
    **Apply:** `Acts.25.21` la: `asservārētur` → `adservārētur`
904. **Deut 13:5** *assertī* → *adsertī*.
    **Apply:** `Deut.13.5` la: `assertī` → `adsertī`
905. **Deut 28:68** *assertōre* → *adsertōre*.
    **Apply:** `Deut.28.68` la: `assertōre` → `adsertōre`
906. **Eph 1:14** *asserendam* → *adserendam*.
    **Apply:** `Eph.1.14` la: `asserendam` → `adserendam`
907. **Exod 6:6** *assertūrum* → *adsertūrum*.
    **Apply:** `Exod.6.6` la: `assertūrum` → `adsertūrum`
908. **Exod 16:34** *asservandum* → *adservandum*.
    **Apply:** `Exod.16.34` la: `asservandum` → `adservandum`
909. **Exod 36:23** *asserum* → *adserum*.
    **Apply:** `Exod.36.23` la: `asserum` → `adserum`
910. **Gal 3:13** *asseruit* → *adseruit*.
    **Apply:** `Gal.3.13` la: `asseruit` → `adseruit`
911. **Gal 5:1** *asseruit* → *adseruit*.
    **Apply:** `Gal.5.1` la: `asseruit` → `adseruit`
912. **Num 3:36** *asserum* → *adserum*.
    **Apply:** `Num.3.36` la: `asserum` → `adserum`
913. **Rom 8:21** *asserātur* → *adserātur*.
    **Apply:** `Rom.8.21` la: `asserātur` → `adserātur`

### *adseu-* (was *asseu-*): classical 71 : 17, Cicero 0 : 0; classical

914. **Titus 3:8** *assevērāre* → *adsevērāre*.
    **Apply:** `Titus.3.8` la: `assevērāre` → `adsevērāre`

### *adsid-* (was *assid-*): classical 434 : 301, Cicero 82 : 0; Cicero

915. **2Kgs 4:9** *assiduō* → *adsiduō*.
    **Apply:** `2Kgs.4.9` la: `assiduō` → `adsiduō`
916. **2Pet 1:15** *assiduam* → *adsiduam*.
    **Apply:** `2Pet.1.15` la: `assiduam` → `adsiduam`
917. **2Tim 1:3** *assiduam* → *adsiduam*.
    **Apply:** `2Tim.1.3` la: `assiduam` → `adsiduam`
918. **Acts 2:46** *assiduī* → *adsiduī*.
    **Apply:** `Acts.2.46` la: `assiduī` → `adsiduī`
919. **Acts 6:4** *assiduī* → *adsiduī*.
    **Apply:** `Acts.6.4` la: `assiduī` → `adsiduī`
920. **Acts 8:13** *assiduus* → *adsiduus*.
    **Apply:** `Acts.8.13` la: `assiduus` → `adsiduus`
921. **Acts 10:7** *assiduī* → *adsiduī*.
    **Apply:** `Acts.10.7` la: `assiduī` → `adsiduī`
922. **Acts 26:7** *assiduē* → *adsiduē*.
    **Apply:** `Acts.26.7` la: `assiduē` → `adsiduē`
923. **Col 3:1** *assidēns* → *adsidēns*.
    **Apply:** `Col.3.1` la: `assidēns` → `adsidēns`
924. **Col 4:12** *assiduīs* → *adsiduīs*.
    **Apply:** `Col.4.12` la: `assiduīs` → `adsiduīs`
925. **Exod 16:3** *assidērent* → *adsidērent*.
    **Apply:** `Exod.16.3` la: `assidērent` → `adsidērent`
926. **Exod 18:26** *assiduē* → *adsiduē*.
    **Apply:** `Exod.18.26` la: `assiduē` → `adsiduē`
927. **Gen 48:2** *assidēns* → *adsidēns*.
    **Apply:** `Gen.48.2` la: `assidēns` → `adsidēns`
928. **Heb 13:15** *assiduum* → *adsiduum*.
    **Apply:** `Heb.13.15` la: `assiduum` → `adsiduum`
929. **Luke 5:17** *assīdentibus* → *adsīdentibus*.
    **Apply:** `Luke.5.17` la: `assīdentibus` → `adsīdentibus`
930. **Luke 10:39** *assidēns* → *adsidēns*.
    **Apply:** `Luke.10.39` la: `assidēns` → `adsidēns`
931. **Luke 18:5** *assiduē* → *adsiduē*.
    **Apply:** `Luke.18.5` la: `assiduē` → `adsiduē`
932. **Mark 10:37** *assideāmus* → *adsideāmus*.
    **Apply:** `Mark.10.37` la: `assideāmus` → `adsideāmus`
933. **Mark 10:40** *assideātur* → *adsideātur*.
    **Apply:** `Mark.10.40` la: `assideātur` → `adsideātur`
934. **Matt 20:21** *assideant* → *adsideant*.
    **Apply:** `Matt.20.21` la: `assideant` → `adsideant`
935. **Matt 20:23** *assideātur* → *adsideātur*.
    **Apply:** `Matt.20.23` la: `assideātur` → `adsideātur`
936. **Neh 2:6** *assidente* → *adsidente*.
    **Apply:** `Neh.2.6` la: `assidente` → `adsidente`
937. **Neh 5:15** *assiduē* → *adsiduē*.
    **Apply:** `Neh.5.15` la: `assiduē` → `adsiduē`
938. **Rom 12:12** *assiduī* → *adsiduī*.
    **Apply:** `Rom.12.12` la: `assiduī` → `adsiduī`
939. **Rom 13:6** *assiduī* → *adsiduī*.
    **Apply:** `Rom.13.6` la: `assiduī` → `adsiduī`

### *adsim-* (was *assim-*): classical 54 : 10, Cicero 6 : 0; classical

940. **Luke 13:18** *assimulem* → *adsimulem*.
    **Apply:** `Luke.13.18` la: `assimulem` → `adsimulem`
941. **Luke 13:20** *assimulem* → *adsimulem*.
    **Apply:** `Luke.13.20` la: `assimulem` → `adsimulem`
942. **Mark 4:30** *assimilābimus* → *adsimilābimus*.
    **Apply:** `Mark.4.30` la: `assimilābimus` → `adsimilābimus`

### *aspic-* (was *adspic-*): classical 61 : 593, Cicero 6 : 80; classical

943. **Judg 3:25** *adspiciunt* → *aspiciunt*.
    **Apply:** `Judg.3.25` la: `adspiciunt` → `aspiciunt`

### *adsui-* (was *assui-*): classical 3 : 10, Cicero 0 : 0; pattern

944. **Mark 2:21** *assuit* → *adsuit*.
    **Apply:** `Mark.2.21` la: `assuit` → `adsuit`

### *adsum-* (was *assum-*): classical 246 : 110, Cicero 62 : 53; classical

945. **1Chr 17:7** *assūmptum* → *adsūmptum*.
    **Apply:** `1Chr.17.7` la: `assūmptum` → `adsūmptum`
946. **1Sam 9:3** *assūmptō* → *adsūmptō*.
    **Apply:** `1Sam.9.3` la: `assūmptō` → `adsūmptō`
947. **2Chr 23:8** *assūmunt* → *adsūmunt*.
    **Apply:** `2Chr.23.8` la: `assūmunt` → `adsūmunt`
948. **2Kgs 11:9** *assūmptīsque* → *adsūmptīsque*.
    **Apply:** `2Kgs.11.9` la: `assūmptīsque` → `adsūmptīsque`
949. **2Tim 4:11** *assūmptum* → *adsūmptum*.
    **Apply:** `2Tim.4.11` la: `assūmptum` → `adsūmptum`
950. **Acts 12:25** *assūmptō* → *adsūmptō*.
    **Apply:** `Acts.12.25` la: `assūmptō` → `adsūmptō`
951. **Acts 15:37** *assūmere* → *adsūmere*.
    **Apply:** `Acts.15.37` la: `assūmere` → `adsūmere`
952. **Acts 15:38** *assūmendum* → *adsūmendum*.
    **Apply:** `Acts.15.38` la: `assūmendum` → `adsūmendum`
953. **Acts 15:39** *assūmptō* → *adsūmptō*.
    **Apply:** `Acts.15.39` la: `assūmptō` → `adsūmptō`
954. **Acts 17:5** *assūmptīs* → *adsūmptīs*.
    **Apply:** `Acts.17.5` la: `assūmptīs` → `adsūmptīs`
955. **Acts 20:13** *Assum* → *Adsum*.
    **Apply:** `Acts.20.13` la: `Assum` → `Adsum`
956. **Acts 20:14** *Assum* → *Adsum*.
    **Apply:** `Acts.20.14` la: `Assum` → `Adsum`
957. **Acts 21:24** *assūme* → *adsūme*.
    **Apply:** `Acts.21.24` la: `assūme` → `adsūme`
958. **Acts 21:26** *assūmptīs* → *adsūmptīs*.
    **Apply:** `Acts.21.26` la: `assūmptīs` → `adsūmptīs`
959. **Acts 23:18** *assūmptō* → *adsūmptō*.
    **Apply:** `Acts.23.18` la: `assūmptō` → `adsūmptō`
960. **Acts 23:31** *assūmptum* → *adsūmptum*.
    **Apply:** `Acts.23.31` la: `assūmptum` → `adsūmptum`
961. **Eph 6:16** *assūmptō* → *adsūmptō*.
    **Apply:** `Eph.6.16` la: `assūmptō` → `adsūmptō`
962. **Exod 24:15** *assūmptō* → *adsūmptō*.
    **Apply:** `Exod.24.15` la: `assūmptō` → `adsūmptō`
963. **Gal 2:1** *assūmptō* → *adsūmptō*.
    **Apply:** `Gal.2.1` la: `assūmptō` → `adsūmptō`
964. **Gen 7:2** *assūmitō* → *adsūmitō*.
    **Apply:** `Gen.7.2` la: `assūmitō` → `adsūmitō`
965. **Gen 17:23** *assūmptō* → *adsūmptō*.
    **Apply:** `Gen.17.23` la: `assūmptō` → `adsūmptō`
966. **Gen 24:61** *assūmptā* → *adsūmptā*.
    **Apply:** `Gen.24.61` la: `assūmptā` → `adsūmptā`
967. **Gen 43:13** *assūmptōque* → *adsūmptōque*.
    **Apply:** `Gen.43.13` la: `assūmptōque` → `adsūmptōque`
968. **Gen 43:15** *assūmptōque* → *adsūmptōque*.
    **Apply:** `Gen.43.15` la: `assūmptōque` → `adsūmptōque`
969. **Gen 45:18** *assūmptō* → *adsūmptō*.
    **Apply:** `Gen.45.18` la: `assūmptō` → `adsūmptō`
970. **Heb 2:16** *assūmpsit* → *adsūmpsit*.
    **Apply:** `Heb.2.16` la: `assūmpsit` → `adsūmpsit`
971. **John 14:3** *assūmam* → *adsūmam*.
    **Apply:** `John.14.3` la: `assūmam` → `adsūmam`
972. **Judg 6:27** *assūmptīs* → *adsūmptīs*.
    **Apply:** `Judg.6.27` la: `assūmptīs` → `adsūmptīs`
973. **Judg 10:18** *assūmerētur* → *adsūmerētur*.
    **Apply:** `Judg.10.18` la: `assūmerētur` → `adsūmerētur`
974. **Luke 9:10** *assūmptīs* → *adsūmptīs*.
    **Apply:** `Luke.9.10` la: `assūmptīs` → `adsūmptīs`
975. **Luke 9:28** *assūmptō* → *adsūmptō*.
    **Apply:** `Luke.9.28` la: `assūmptō` → `adsūmptō`
976. **Luke 9:51** *assūmptiōnis* → *adsūmptiōnis*.
    **Apply:** `Luke.9.51` la: `assūmptiōnis` → `adsūmptiōnis`
977. **Luke 17:34** *assūmētur* → *adsūmētur*.
    **Apply:** `Luke.17.34` la: `assūmētur` → `adsūmētur`
978. **Luke 17:35** *assūmētur* → *adsūmētur*.
    **Apply:** `Luke.17.35` la: `assūmētur` → `adsūmētur`
979. **Luke 17:36** *assūmētur* → *adsūmētur*.
    **Apply:** `Luke.17.36` la: `assūmētur` → `adsūmētur`
980. **Luke 18:31** *Assūmptīs* → *Adsūmptīs*.
    **Apply:** `Luke.18.31` la: `Assūmptīs` → `Adsūmptīs`
981. **Mark 5:40** *assūmptō* → *adsūmptō*.
    **Apply:** `Mark.5.40` la: `assūmptō` → `adsūmptō`
982. **Mark 9:2** *assūmit* → *adsūmit*.
    **Apply:** `Mark.9.2` la: `assūmit` → `adsūmit`
983. **Mark 10:32** *assūmptīs* → *adsūmptīs*.
    **Apply:** `Mark.10.32` la: `assūmptīs` → `adsūmptīs`
984. **Mark 14:33** *Assūmptīsque* → *Adsūmptīsque*.
    **Apply:** `Mark.14.33` la: `Assūmptīsque` → `Adsūmptīsque`
985. **Matt 2:13** *assūmptō* → *adsūmptō*.
    **Apply:** `Matt.2.13` la: `assūm­ptō` → `adsūm­ptō`
986. **Matt 2:21** *assūmptō* → *adsūmptō*.
    **Apply:** `Matt.2.21` la: `assūmptō` → `adsūmptō`
987. **Matt 20:17** *assūmpsit* → *adsūmpsit*.
    **Apply:** `Matt.20.17` la: `assūmpsit` → `adsūmpsit`
988. **Matt 24:40** *assūmētur* → *adsūmētur*.
    **Apply:** `Matt.24.40` la: `assūmētur` → `adsūmētur`
989. **Matt 24:41** *assūmētur* → *adsūmētur*.
    **Apply:** `Matt.24.41` la: `assūmētur` → `adsūmētur`
990. **Matt 26:37** *assūmptō* → *adsūmptō*.
    **Apply:** `Matt.26.37` la: `assūmptō` → `adsūmptō`
991. **Num 20:25** *Assūme* → *Adsūme*.
    **Apply:** `Num.20.25` la: `Assūme` → `Adsūme`

### *conlac-* (was *collac-*): classical 4 : 2, Cicero 3 : 1; pattern

992. **1Sam 20:41** *collacrimārunt* → *conlacrimārunt*.
    **Apply:** `1Sam.20.41` la: `collacrimārunt` → `conlacrimārunt`
993. **Gen 45:15** *collacrimāns* → *conlacrimāns*.
    **Apply:** `Gen.45.15` la: `collacrimāns` → `conlacrimāns`
994. **Gen 46:29** *collacrimātus* → *conlacrimātus*.
    **Apply:** `Gen.46.29` la: `collacrimātus` → `conlacrimātus`

### *conlap-* (was *collap-*): classical 59 : 12, Cicero 0 : 0; classical

995. **1Kgs 20:30** *collāpsō* → *conlāpsō*.
    **Apply:** `1Kgs.20.30` la: `collāpsō` → `conlāpsō`
996. **2Sam 2:23** *collāpsus* → *conlāpsus*.
    **Apply:** `2Sam.2.23` la: `collāpsus` → `conlāpsus`
997. **Acts 9:4** *collāpsus* → *conlāpsus*.
    **Apply:** `Acts.9.4` la: `collāpsus` → `conlāpsus`
998. **Acts 15:16** *collāpsum* → *conlāpsum*.
    **Apply:** `Acts.15.16` la: `collāpsum` → `conlāpsum`
999. **Acts 22:7** *collāpsus* → *conlāpsus*.
    **Apply:** `Acts.22.7` la: `collāpsus` → `conlāpsus`
1000. **Acts 26:14** *collāpsīs* → *conlāpsīs*.
    **Apply:** `Acts.26.14` la: `collāpsīs` → `conlāpsīs`
1001. **Heb 11:30** *collāpsa* → *conlāpsa*.
    **Apply:** `Heb.11.30` la: `collāpsa` → `conlāpsa`
1002. **Josh 6:20** *collāpsīsque* → *conlāpsīsque*.
    **Apply:** `Josh.6.20` la: `collāpsīsque` → `conlāpsīsque`
1003. **Judg 16:30** *collāpsæ* → *conlāpsæ*.
    **Apply:** `Judg.16.30` la: `collāpsæ` → `conlāpsæ`
1004. **Mark 9:20** *collāpsus* → *conlāpsus*.
    **Apply:** `Mark.9.20` la: `collāpsus` → `conlāpsus`
1005. **Rev 11:13** *collāpsa* → *conlāpsa*.
    **Apply:** `Rev.11.13` la: `collāpsa` → `conlāpsa`

### *conlat-* (was *collat-*): classical 191 : 145, Cicero 27 : 0; Cicero

1006. **1Cor 1:4** *collātum* → *conlātum*.
    **Apply:** `1Cor.1.4` la: `collātum` → `conlātum`
1007. **1Cor 3:10** *collātō* → *conlātō*.
    **Apply:** `1Cor.3.10` la: `collātō` → `conlātō`
1008. **1Sam 2:32** *collātīs* → *conlātīs*.
    **Apply:** `1Sam.2.32` la: `collātīs` → `conlātīs`
1009. **1Tim 4:14** *collāta* → *conlāta*.
    **Apply:** `1Tim.4.14` la: `collāta` → `conlāta`
1010. **2Cor 1:11** *collātum* → *conlātum*.
    **Apply:** `2Cor.1.11` la: `collātum` → `conlātum`
1011. **2Cor 8:1** *collātō* → *conlātō*.
    **Apply:** `2Cor.8.1` la: `collātō` → `conlātō`
1012. **Acts 4:9** *collātō* → *conlātō*.
    **Apply:** `Acts.4.9` la: `collātō` → `conlātō`
1013. **Eph 3:2** *collātum* → *conlātum*.
    **Apply:** `Eph.3.2` la: `collātum` → `conlātum`
1014. **Eph 3:7** *collātum* → *conlātum*.
    **Apply:** `Eph.3.7` la: `collātum` → `conlātum`
1015. **Eph 3:8** *collātum* → *conlātum*.
    **Apply:** `Eph.3.8` la: `collātum` → `conlātum`
1016. **Eph 4:7** *collātum* → *conlātum*.
    **Apply:** `Eph.4.7` la: `collātum` → `conlātum`
1017. **Exod 30:15** *collātiōne* → *conlātiōne*.
    **Apply:** `Exod.30.15` la: `collātiōne` → `conlātiōne`
1018. **Ezra 1:6** *collāta* → *conlāta*.
    **Apply:** `Ezra.1.6` la: `collāta` → `conlāta`
1019. **Ezra 8:25** *collātum* → *conlātum*.
    **Apply:** `Ezra.8.25` la: `collātum` → `conlātum`
1020. **Gal 2:9** *collātum* → *conlātum*.
    **Apply:** `Gal.2.9` la: `collātum` → `conlātum`
1021. **Josh 10:5** *collātīs* → *conlātīs*.
    **Apply:** `Josh.10.5` la: `collātīs` → `conlātīs`
1022. **Josh 11:5** *collātīsque* → *conlātīsque*.
    **Apply:** `Josh.11.5` la: `collātīsque` → `conlātīsque`
1023. **Josh 23:15** *collātūrum* → *conlātūrum*.
    **Apply:** `Josh.23.15` la: `collātūrum` → `conlātūrum`
1024. **Judg 6:33** *collātīs* → *conlātīs*.
    **Apply:** `Judg.6.33` la: `collātīs` → `conlātīs`
1025. **Luke 5:36** *collātiōnem* → *conlātiōnem*.
    **Apply:** `Luke.5.36` la: `collātiōnem` → `conlātiōnem`
1026. **Neh 9:35** *collātīs* → *conlātīs*.
    **Apply:** `Neh.9.35` la: `collātīs` → `conlātīs`
1027. **Neh 10:34** *collātiōne* → *conlātiōne*.
    **Apply:** `Neh.10.34` la: `collātiōne` → `conlātiōne`
1028. **Num 13:33** *collātī* → *conlātī*.
    **Apply:** `Num.13.33` la: `collātī` → `conlātī`
1029. **Phil 1:7** *collātī* → *conlātī*.
    **Apply:** `Phil.1.7` la: `collātī` → `conlātī`
1030. **Rom 12:3** *collātum* → *conlātum*.
    **Apply:** `Rom.12.3` la: `collātum` → `conlātum`
1031. **Rom 12:6** *collātō* → *conlātō*.
    **Apply:** `Rom.12.6` la: `collātō` → `conlātō`
1032. **Rom 15:15** *collātum* → *conlātum*.
    **Apply:** `Rom.15.15` la: `collātum` → `conlātum`

### *conlau-* (was *collau-*): classical 39 : 30, Cicero 11 : 5; Cicero

1033. **1Chr 16:4** *collaudārent* → *conlaudārent*.
    **Apply:** `1Chr.16.4` la: `collaudārent` → `conlaudārent`
1034. **1Chr 29:13** *collaudantēs* → *conlaudantēs*.
    **Apply:** `1Chr.29.13` la: `collaudantēs` → `conlaudantēs`
1035. **1Kgs 8:35** *collaudābunt* → *conlaudābunt*.
    **Apply:** `1Kgs.8.35` la: `collaudābunt` → `conlaudābunt`
1036. **1Pet 4:14** *collaudātur* → *conlaudātur*.
    **Apply:** `1Pet.4.14` la: `collaudātur` → `conlaudātur`
1037. **2Chr 6:26** *collaudābunt* → *conlaudābunt*.
    **Apply:** `2Chr.6.26` la: `collaudābunt` → `conlaudābunt`
1038. **2Chr 23:12** *collaudantium* → *conlaudantium*.
    **Apply:** `2Chr.23.12` la: `collaudantium` → `conlaudantium`
1039. **2Chr 31:2** *collaudandum* → *conlaudandum*.
    **Apply:** `2Chr.31.2` la: `collaudandum` → `conlaudandum`
1040. **2Cor 1:3** *Collaudandus* → *Conlaudandus*.
    **Apply:** `2Cor.1.3` la: `Collaudandus` → `Conlaudandus`
1041. **2Cor 9:13** *collaudantēs* → *conlaudantēs*.
    **Apply:** `2Cor.9.13` la: `collaudantēs` → `conlaudantēs`
1042. **2Cor 11:31** *collaudandus* → *conlaudandus*.
    **Apply:** `2Cor.11.31` la: `collaudandus` → `conlaudandus`
1043. **Acts 16:25** *collaudābant* → *conlaudābant*.
    **Apply:** `Acts.16.25` la: `collaudābant` → `conlaudābant`
1044. **Heb 2:12** *collaudāns* → *conlaudāns*.
    **Apply:** `Heb.2.12` la: `collaudāns` → `conlaudāns`
1045. **Jas 3:9** *collaudāmus* → *conlaudāmus*.
    **Apply:** `Jas.3.9` la: `collaudāmus` → `conlaudāmus`
1046. **Luke 2:20** *collaudantēs* → *conlaudantēs*.
    **Apply:** `Luke.2.20` la: `collaudantēs` → `conlaudantēs`
1047. **Luke 5:26** *collaudāre* → *conlaudāre*.
    **Apply:** `Luke.5.26` la: `collaudāre` → `conlaudāre`
1048. **Luke 7:16** *collaudāre* → *conlaudāre*.
    **Apply:** `Luke.7.16` la: `collaudāre` → `conlaudāre`
1049. **Luke 7:29** *collaudārunt* → *conlaudārunt*.
    **Apply:** `Luke.7.29` la: `collaudārunt` → `conlaudārunt`
1050. **Luke 17:15** *collaudāns* → *conlaudāns*.
    **Apply:** `Luke.17.15` la: `collaudāns` → `conlaudāns`
1051. **Luke 18:43** *collaudāns* → *conlaudāns*.
    **Apply:** `Luke.18.43` la: `collaudāns` → `conlaudāns`
1052. **Luke 24:53** *collaudantēs* → *conlaudantēs*.
    **Apply:** `Luke.24.53` la: `collaudantēs` → `conlaudantēs`
1053. **Mark 2:12** *collaudārent* → *conlaudārent*.
    **Apply:** `Mark.2.12` la: `collaudārent` → `conlaudārent`
1054. **Matt 5:16** *collaudent* → *conlaudent*.
    **Apply:** `Matt.5.16` la: `collaudent` → `conlaudent`
1055. **Matt 6:2** *collaudentur* → *conlaudentur*.
    **Apply:** `Matt.6.2` la: `collaudentur` → `conlaudentur`
1056. **Matt 9:8** *collaudāvit* → *conlaudāvit*.
    **Apply:** `Matt.9.8` la: `collaudāvit` → `conlaudāvit`
1057. **Matt 15:31** *collaudārent* → *conlaudārent*.
    **Apply:** `Matt.15.31` la: `collaudārent` → `conlaudārent`
1058. **Neh 8:6** *collaudāvit* → *conlaudāvit*.
    **Apply:** `Neh.8.6` la: `collaudāvit` → `conlaudāvit`
1059. **Neh 9:5** *collaudāte* → *conlaudāte*.
    **Apply:** `Neh.9.5` la: `collaudāte` → `conlaudāte`
1060. **Neh 11:2** *Collaudāvitque* → *Conlaudāvitque*.
    **Apply:** `Neh.11.2` la: `Collaudāvitque` → `Conlaudāvitque`
1061. **Rom 9:5** *collaudandus* → *conlaudandus*.
    **Apply:** `Rom.9.5` la: `collaudandus` → `conlaudandus`
1062. **Rom 15:11** *collaudāte* → *conlaudāte*.
    **Apply:** `Rom.15.11` la: `collaudāte` → `conlaudāte`

### *conlid-* (was *collid-*): classical 11 : 20, Cicero 0 : 0; pattern

1063. **Judg 7:19** *collīdunt* → *conlīdunt*.
    **Apply:** `Judg.7.19` la: `collīdunt` → `conlīdunt`
1064. **Luke 20:18** *collīdētur* → *conlīdētur*.
    **Apply:** `Luke.20.18` la: `collīdētur` → `conlīdētur`

### *conloc-* (was *colloc-*): classical 528 : 281, Cicero 166 : 78; Cicero

1065. **1Chr 16:1** *collocātā* → *conlocātā*.
    **Apply:** `1Chr.16.1` la: `collocātā` → `conlocātā`
1066. **1Cor 12:18** *collocāvit* → *conlocāvit*.
    **Apply:** `1Cor.12.18` la: `collocāvit` → `conlocāvit`
1067. **1Kgs 2:24** *collocāvit* → *conlocāvit*.
    **Apply:** `1Kgs.2.24` la: `collocāvit` → `conlocāvit`
1068. **1Kgs 5:5** *collocātus* → *conlocātus*.
    **Apply:** `1Kgs.5.5` la: `collocātus` → `conlocātus`
1069. **1Kgs 6:19** *collocāret* → *conlocāret*.
    **Apply:** `1Kgs.6.19` la: `collocāret` → `conlocāret`
1070. **1Kgs 6:27** *collocābat* → *conlocābat*.
    **Apply:** `1Kgs.6.27` la: `collocābat` → `conlocābat`
1071. **1Kgs 7:39** *collocābat* → *conlocābat*.
    **Apply:** `1Kgs.7.39` la: `collocābat` → `conlocābat`
1072. **1Kgs 8:29** *collocandō* → *conlocandō*.
    **Apply:** `1Kgs.8.29` la: `collocandō` → `conlocandō`
1073. **1Kgs 9:3** *collocem* → *conlocem*.
    **Apply:** `1Kgs.9.3` la: `collocem` → `conlocem`
1074. **1Kgs 11:36** *collocandō* → *conlocandō*.
    **Apply:** `1Kgs.11.36` la: `collocandō` → `conlocandō`
1075. **1Kgs 12:29** *collocāvit* → *conlocāvit*.
    **Apply:** `1Kgs.12.29` la: `collocāvit` → `conlocāvit`
1076. **1Kgs 12:32** *collocāvit* → *conlocāvit*.
    **Apply:** `1Kgs.12.32` la: `collocāvit` → `conlocāvit`
1077. **1Kgs 14:21** *collocāret* → *conlocāret*.
    **Apply:** `1Kgs.14.21` la: `collocāret` → `conlocāret`
1078. **1Kgs 16:34** *collocandīs* → *conlocandīs*.
    **Apply:** `1Kgs.16.34` la: `collocandīs` → `conlocandīs`
1079. **1Kgs 17:20** *collocātō* → *conlocātō*.
    **Apply:** `1Kgs.17.20` la: `collocātō` → `conlocātō`
1080. **1Kgs 21:9** *collocāte* → *conlocāte*.
    **Apply:** `1Kgs.21.9` la: `collocāte` → `conlocāte`
1081. **1Pet 1:21** *collocāta* → *conlocāta*.
    **Apply:** `1Pet.1.21` la: `collocāta` → `conlocāta`
1082. **1Sam 2:8** *collocātōs* → *conlocātōs*.
    **Apply:** `1Sam.2.8` la: `collocātōs` → `conlocātōs`
1083. **1Sam 5:2** *collocārunt* → *conlocārunt*.
    **Apply:** `1Sam.5.2` la: `collocārunt` → `conlocārunt`
1084. **1Sam 7:2** *collocāta* → *conlocāta*.
    **Apply:** `1Sam.7.2` la: `collocāta` → `conlocāta`
1085. **1Sam 7:12** *collocāvit* → *conlocāvit*.
    **Apply:** `1Sam.7.12` la: `collocāvit` → `conlocāvit`
1086. **1Sam 9:25** *collocūtus* → *conlocūtus*.
    **Apply:** `1Sam.9.25` la: `collocūtus` → `conlocūtus`
1087. **1Sam 10:23** *collocātus* → *conlocātus*.
    **Apply:** `1Sam.10.23` la: `collocātus` → `conlocātus`
1088. **1Sam 12:8** *collocārunt* → *conlocārunt*.
    **Apply:** `1Sam.12.8` la: `collocārunt` → `conlocārunt`
1089. **1Sam 12:11** *collocāvit* → *conlocāvit*.
    **Apply:** `1Sam.12.11` la: `collocāvit` → `conlocāvit`
1090. **1Sam 13:3** *collocātum* → *conlocātum*.
    **Apply:** `1Sam.13.3` la: `collocātum` → `conlocātum`
1091. **1Sam 18:21** *collocāre* → *conlocāre*.
    **Apply:** `1Sam.18.21` la: `collocāre` → `conlocāre`
1092. **1Tim 3:13** *collocandā* → *conlocandā*.
    **Apply:** `1Tim.3.13` la: `collocandā` → `conlocandā`
1093. **2Chr 4:10** *collocābat* → *conlocābat*.
    **Apply:** `2Chr.4.10` la: `collocābat` → `conlocābat`
1094. **2Chr 6:6** *collocāret* → *conlocāret*.
    **Apply:** `2Chr.6.6` la: `collocāret` → `conlocāret`
1095. **2Chr 6:13** *collocāverat* → *conlocāverat*.
    **Apply:** `2Chr.6.13` la: `collocāverat` → `conlocāverat`
1096. **2Chr 6:20** *collocandō* → *conlocandō*.
    **Apply:** `2Chr.6.20` la: `collocandō` → `conlocandō`
1097. **2Chr 12:13** *collocāret* → *conlocāret*.
    **Apply:** `2Chr.12.13` la: `collocāret` → `conlocāret`
1098. **2Chr 23:19** *collocātīs* → *conlocātīs*.
    **Apply:** `2Chr.23.19` la: `collocātīs` → `conlocātīs`
1099. **2Chr 23:20** *collocātur* → *conlocātur*.
    **Apply:** `2Chr.23.20` la: `collocātur` → `conlocātur`
1100. **2Chr 33:7** *collocātūrum* → *conlocātūrum*.
    **Apply:** `2Chr.33.7` la: `collocātūrum` → `conlocātūrum`
1101. **2Chr 35:24** *collocātus* → *conlocātus*.
    **Apply:** `2Chr.35.24` la: `collocātus` → `conlocātus`
1102. **2John 1:12** *collocūtūrum* → *conlocūtūrum*.
    **Apply:** `2John.1.12` la: `collocūtūrum` → `conlocūtūrum`
1103. **2Kgs 4:21** *collocātum* → *conlocātum*.
    **Apply:** `2Kgs.4.21` la: `collocātum` → `conlocātum`
1104. **2Kgs 6:8** *collocandīs* → *conlocandīs*.
    **Apply:** `2Kgs.6.8` la: `collocandīs` → `conlocandīs`
1105. **2Kgs 10:3** *collocētis* → *conlocētis*.
    **Apply:** `2Kgs.10.3` la: `collocētis` → `conlocētis`
1106. **2Kgs 11:19** *collocātō* → *conlocātō*.
    **Apply:** `2Kgs.11.19` la: `collocātō` → `conlocātō`
1107. **2Kgs 16:14** *collocāvit* → *conlocāvit*.
    **Apply:** `2Kgs.16.14` la: `collocāvit` → `conlocāvit`
1108. **2Kgs 17:6** *collocāvit* → *conlocāvit*.
    **Apply:** `2Kgs.17.6` la: `collocāvit` → `conlocāvit`
1109. **2Kgs 18:11** *collocāvit* → *conlocāvit*.
    **Apply:** `2Kgs.18.11` la: `collocāvit` → `conlocāvit`
1110. **2Kgs 18:24** *collocās* → *conlocās*.
    **Apply:** `2Kgs.18.24` la: `collocās` → `conlocās`
1111. **2Kgs 21:4** *collocātūrum* → *conlocātūrum*.
    **Apply:** `2Kgs.21.4` la: `collocātūrum` → `conlocātūrum`
1112. **2Kgs 21:7** *collocātūrum* → *conlocātūrum*.
    **Apply:** `2Kgs.21.7` la: `collocātūrum` → `conlocātūrum`
1113. **2Kgs 25:28** *collocāvit* → *conlocāvit*.
    **Apply:** `2Kgs.25.28` la: `collocāvit` → `conlocāvit`
1114. **2Sam 6:17** *collocāta* → *conlocāta*.
    **Apply:** `2Sam.6.17` la: `collocāta` → `conlocāta`
1115. **2Sam 11:15** *collocārētur* → *conlocārētur*.
    **Apply:** `2Sam.11.15` la: `collocārētur` → `conlocārētur`
1116. **2Sam 22:34** *collocat* → *conlocat*.
    **Apply:** `2Sam.22.34` la: `collocat` → `conlocat`
1117. **Acts 2:30** *collocātūrum* → *conlocātūrum*.
    **Apply:** `Acts.2.30` la: `collocātūrum` → `conlocātūrum`
1118. **Acts 4:7** *collocātīs* → *conlocātīs*.
    **Apply:** `Acts.4.7` la: `collocātīs` → `conlocātīs`
1119. **Acts 10:7** *collocūtus* → *conlocūtus*.
    **Apply:** `Acts.10.7` la: `collocūtus` → `conlocūtus`
1120. **Acts 14:13** *collocātī* → *conlocātī*.
    **Apply:** `Acts.14.13` la: `collocātī` → `conlocātī`
1121. **Acts 20:11** *collocūtus* → *conlocūtus*.
    **Apply:** `Acts.20.11` la: `collocūtus` → `conlocūtus`
1122. **Acts 25:12** *collocūtus* → *conlocūtus*.
    **Apply:** `Acts.25.12` la: `collocūtus` → `conlocūtus`
1123. **Col 2:12** *collocātam* → *conlocātam*.
    **Apply:** `Col.2.12` la: `collocātam` → `conlocātam`
1124. **Deut 12:21** *collocandum* → *conlocandum*.
    **Apply:** `Deut.12.21` la: `collocandum` → `conlocandum`
1125. **Deut 16:2** *collocandō* → *conlocandō*.
    **Apply:** `Deut.16.2` la: `collocandō` → `conlocandō`
1126. **Deut 16:6** *collocandum* → *conlocandum*.
    **Apply:** `Deut.16.6` la: `collocandum` → `conlocandum`
1127. **Deut 16:11** *collocandō* → *conlocandō*.
    **Apply:** `Deut.16.11` la: `collocandō` → `conlocandō`
1128. **Deut 26:2** *collocandō* → *conlocandō*.
    **Apply:** `Deut.26.2` la: `collocandō` → `conlocandō`
1129. **Eph 1:12** *collocāvimus* → *conlocāvimus*.
    **Apply:** `Eph.1.12` la: `collocāvimus` → `conlocāvimus`
1130. **Eph 1:13** *collocāstis* → *conlocāstis*.
    **Apply:** `Eph.1.13` la: `collocāstis` → `conlocāstis`
1131. **Eph 1:15** *collocātam* → *conlocātam*.
    **Apply:** `Eph.1.15` la: `collocātam` → `conlocātam`
1132. **Eph 2:6** *collocāverit* → *conlocāverit*.
    **Apply:** `Eph.2.6` la: `collocāverit` → `conlocāverit`
1133. **Exod 15:27** *collocārunt* → *conlocārunt*.
    **Apply:** `Exod.15.27` la: `collocārunt` → `conlocārunt`
1134. **Exod 19:2** *collocātīs* → *conlocātīs*.
    **Apply:** `Exod.19.2` la: `collocātīs` → `conlocātīs`
1135. **Exod 25:27** *collocātī* → *conlocātī*.
    **Apply:** `Exod.25.27` la: `collocātī` → `conlocātī`
1136. **Exod 27:5** *collocātō* → *conlocātō*.
    **Apply:** `Exod.27.5` la: `collocātō` → `conlocātō`
1137. **Exod 38:4** *collocābat* → *conlocābat*.
    **Apply:** `Exod.38.4` la: `collocābat` → `conlocābat`
1138. **Exod 40:3** *collocātō* → *conlocātō*.
    **Apply:** `Exod.40.3` la: `collocātō` → `conlocātō`
1139. **Exod 40:18** *collocāvit* → *conlocāvit*.
    **Apply:** `Exod.40.18` la: `collocāvit` → `conlocāvit`
1140. **Exod 40:29** *collocāvit* → *conlocāvit*.
    **Apply:** `Exod.40.29` la: `collocāvit` → `conlocāvit`
1141. **Ezra 4:10** *collocāverat* → *conlocāverat*.
    **Apply:** `Ezra.4.10` la: `collocāverat` → `conlocāverat`
1142. **Ezra 6:12** *collocāvit* → *conlocāvit*.
    **Apply:** `Ezra.6.12` la: `collocāvit` → `conlocāvit`
1143. **Gal 2:16** *collocandā* → *conlocandā*.
    **Apply:** `Gal.2.16` la: `collocandā` → `conlocandā`
1144. **Gen 1:17** *collocāvit* → *conlocāvit*.
    **Apply:** `Gen.1.17` la: `collocāvit` → `conlocāvit`
1145. **Gen 2:8** *collocāvit* → *conlocāvit*.
    **Apply:** `Gen.2.8` la: `collocāvit` → `conlocāvit`
1146. **Gen 3:24** *collocāvit* → *conlocāvit*.
    **Apply:** `Gen.3.24` la: `collocāvit` → `conlocāvit`
1147. **Gen 6:16** *collocātō* → *conlocātō*.
    **Apply:** `Gen.6.16` la: `collocātō` → `conlocātō`
1148. **Gen 24:7** *collocūtus* → *conlocūtus*.
    **Apply:** `Gen.24.7` la: `collocūtus` → `conlocūtus`
1149. **Gen 26:25** *collocāvit* → *conlocāvit*.
    **Apply:** `Gen.26.25` la: `collocāvit` → `conlocāvit`
1150. **Gen 29:26** *collocāret* → *conlocāret*.
    **Apply:** `Gen.29.26` la: `collocāret` → `conlocāret`
1151. **Gen 30:40** *collocābat* → *conlocābat*.
    **Apply:** `Gen.30.40` la: `collocābat` → `conlocābat`
1152. **Gen 33:2** *collocāret* → *conlocāret*.
    **Apply:** `Gen.33.2` la: `collocāret` → `conlocāret`
1153. **Gen 38:14** *collocātam* → *conlocātam*.
    **Apply:** `Gen.38.14` la: `collocātam` → `conlocātam`
1154. **Gen 43:33** *collocātus* → *conlocātus*.
    **Apply:** `Gen.43.33` la: `collocātus` → `conlocātus`
1155. **Gen 47:6** *collocā* → *conlocā*.
    **Apply:** `Gen.47.6` la: `collocā` → `conlocā`
1156. **Gen 47:11** *collocāvit* → *conlocāvit*.
    **Apply:** `Gen.47.11` la: `collocāvit` → `conlocāvit`
1157. **Jas 2:1** *collocātam* → *conlocātam*.
    **Apply:** `Jas.2.1` la: `collocātam` → `conlocātam`
1158. **Josh 6:26** *collocet* → *conlocet*.
    **Apply:** `Josh.6.26` la: `collocet` → `conlocet`
1159. **Josh 8:2** *collocet* → *conlocet*.
    **Apply:** `Josh.8.2` la: `collocet` → `conlocet`
1160. **Josh 8:9** *collocant* → *conlocant*.
    **Apply:** `Josh.8.9` la: `collocant` → `conlocant`
1161. **Josh 8:13** *collocātīs* → *conlocātīs*.
    **Apply:** `Josh.8.13` la: `collocātīs` → `conlocātīs`
1162. **Judg 8:27** *collocāvit* → *conlocāvit*.
    **Apply:** `Judg.8.27` la: `collocāvit` → `conlocāvit`
1163. **Judg 9:34** *collocat* → *conlocat*.
    **Apply:** `Judg.9.34` la: `collocat` → `conlocat`
1164. **Judg 12:9** *collocāvit* → *conlocāvit*.
    **Apply:** `Judg.12.9` la: `collocāvit` → `conlocāvit`
1165. **Judg 13:11** *collocūtus* → *conlocūtus*.
    **Apply:** `Judg.13.11` la: `collocūtus` → `conlocūtus`
1166. **Judg 16:9** *collocātīs* → *conlocātīs*.
    **Apply:** `Judg.16.9` la: `collocātīs` → `conlocātīs`
1167. **Judg 16:12** *collocātīs* → *conlocātīs*.
    **Apply:** `Judg.16.12` la: `collocātīs` → `conlocātīs`
1168. **Judg 18:21** *collocant* → *conlocant*.
    **Apply:** `Judg.18.21` la: `collocant` → `conlocant`
1169. **Judg 20:29** *collocātīs* → *conlocātīs*.
    **Apply:** `Judg.20.29` la: `collocātīs` → `conlocātīs`
1170. **Judg 20:36** *collocāverant* → *conlocāverant*.
    **Apply:** `Judg.20.36` la: `collocāverant` → `conlocāverant`
1171. **Judg 21:20** *collocāte* → *conlocāte*.
    **Apply:** `Judg.21.20` la: `collocāte` → `conlocāte`
1172. **Lev 22:1** *collocūtus* → *conlocūtus*.
    **Apply:** `Lev.22.1` la: `collocūtus` → `conlocūtus`
1173. **Lev 23:43** *collocāsse* → *conlocāsse*.
    **Apply:** `Lev.23.43` la: `collocāsse` → `conlocāsse`
1174. **Lev 26:11** *collocābō* → *conlocābō*.
    **Apply:** `Lev.26.11` la: `collocābō` → `conlocābō`
1175. **Luke 4:9** *collocāvit* → *conlocāvit*.
    **Apply:** `Luke.4.9` la: `collocāvit` → `conlocāvit`
1176. **Matt 18:2** *collocāvit* → *conlocāvit*.
    **Apply:** `Matt.18.2` la: `collocāvit` → `conlocāvit`
1177. **Matt 21:7** *collocārunt* → *conlocārunt*.
    **Apply:** `Matt.21.7` la: `collocārunt` → `conlocārunt`
1178. **Neh 1:9** *collocandō* → *conlocandō*.
    **Apply:** `Neh.1.9` la: `collocandō` → `conlocandō`
1179. **Neh 4:13** *collocāvī* → *conlocāvī*.
    **Apply:** `Neh.4.13` la: `collocāvī` → `conlocāvī`
1180. **Neh 4:16** *collocātīs* → *conlocātīs*.
    **Apply:** `Neh.4.16` la: `collocātīs` → `conlocātīs`
1181. **Neh 4:17** *collocābant* → *conlocābant*.
    **Apply:** `Neh.4.17` la: `collocābant` → `conlocābant`
1182. **Neh 6:1** *collocāveram* → *conlocāveram*.
    **Apply:** `Neh.6.1` la: `collocāveram` → `conlocāveram`
1183. **Neh 7:1** *collocāvī* → *conlocāvī*.
    **Apply:** `Neh.7.1` la: `collocāvī` → `conlocāvī`
1184. **Neh 13:19** *collocāvī* → *conlocāvī*.
    **Apply:** `Neh.13.19` la: `collocāvī` → `conlocāvī`
1185. **Num 11:24** *collocāvit* → *conlocāvit*.
    **Apply:** `Num.11.24` la: `collocāvit` → `conlocāvit`
1186. **Num 14:29** *collocātūrum* → *conlocātūrum*.
    **Apply:** `Num.14.29` la: `collocātūrum` → `conlocātūrum`
1187. **Phil 3:19** *collocant* → *conlocant*.
    **Apply:** `Phil.3.19` la: `collocant` → `conlocant`
1188. **Phlm 1:6** *collocātæ* → *conlocātæ*.
    **Apply:** `Phlm.1.6` la: `collocātæ` → `conlocātæ`
1189. **Rom 3:25** *collocandam* → *conlocandam*.
    **Apply:** `Rom.3.25` la: `collocandam` → `conlocandam`

### *conloq-* (was *colloq-*): classical 169 : 145, Cicero 27 : 17; pattern

1190. **1Cor 15:33** *colloquia* → *conloquia*.
    **Apply:** `1Cor.15.33` la: `colloquia` → `conloquia`
1191. **1Kgs 1:14** *colloquente* → *conloquente*.
    **Apply:** `1Kgs.1.14` la: `colloquente` → `conloquente`
1192. **1Sam 17:23** *colloquente* → *conloquente*.
    **Apply:** `1Sam.17.23` la: `colloquente` → `conloquente`
1193. **1Sam 18:1** *colloquendī* → *conloquendī*.
    **Apply:** `1Sam.18.1` la: `colloquendī` → `conloquendī`
1194. **2Kgs 2:11** *colloquentibus* → *conloquentibus*.
    **Apply:** `2Kgs.2.11` la: `colloquentibus` → `conloquentibus`
1195. **2Kgs 8:4** *colloquēbātur* → *conloquēbātur*.
    **Apply:** `2Kgs.8.4` la: `colloquēbātur` → `conloquēbātur`
1196. **2Sam 3:27** *colloquiī* → *conloquiī*.
    **Apply:** `2Sam.3.27` la: `colloquiī` → `conloquiī`
1197. **2Sam 13:13** *colloquere* → *conloquere*.
    **Apply:** `2Sam.13.13` la: `colloquere` → `conloquere`
1198. **2Sam 20:16** *colloquar* → *conloquar*.
    **Apply:** `2Sam.20.16` la: `colloquar` → `conloquar`
1199. **3John 1:14** *colloquēmur* → *conloquēmur*.
    **Apply:** `3John.1.14` la: `colloquēmur` → `conloquēmur`
1200. **Acts 9:29** *colloquī* → *conloquī*.
    **Apply:** `Acts.9.29` la: `colloquī` → `conloquī`
1201. **Acts 10:27** *colloquēns* → *conloquēns*.
    **Apply:** `Acts.10.27` la: `colloquēns` → `conloquēns`
1202. **Acts 24:12** *colloquentem* → *conloquentem*.
    **Apply:** `Acts.24.12` la: `colloquentem` → `conloquentem`
1203. **Deut 5:24** *colloquī* → *conloquī*.
    **Apply:** `Deut.5.24` la: `colloquī` → `conloquī`
1204. **Eph 5:19** *colloquentēs* → *conloquentēs*.
    **Apply:** `Eph.5.19` la: `colloquentēs` → `conloquentēs`
1205. **Exod 4:15** *colloquēris* → *conloquēris*.
    **Apply:** `Exod.4.15` la: `colloquēris` → `conloquēris`
1206. **Exod 12:3** *Colloquiminī* → *Conloquiminī*.
    **Apply:** `Exod.12.3` la: `Colloquiminī` → `Conloquiminī`
1207. **Exod 16:11** *colloquentis* → *conloquentis*.
    **Apply:** `Exod.16.11` la: `colloquentis` → `conloquentis`
1208. **Exod 34:29** *colloquiō* → *conloquiō*.
    **Apply:** `Exod.34.29` la: `colloquiō` → `conloquiō`
1209. **Exod 34:34** *colloquium* → *conloquium*.
    **Apply:** `Exod.34.34` la: `colloquium` → `conloquium`
1210. **Exod 34:35** *colloquium* → *conloquium*.
    **Apply:** `Exod.34.35` la: `colloquium` → `conloquium`
1211. **Gen 18:31** *colloquar* → *conloquar*.
    **Apply:** `Gen.18.31` la: `colloquar` → `conloquar`
1212. **Gen 27:6** *colloquitur* → *conloquitur*.
    **Apply:** `Gen.27.6` la: `colloquitur` → `conloquitur`
1213. **Gen 29:9** *colloquente* → *conloquente*.
    **Apply:** `Gen.29.9` la: `colloquente` → `conloquente`
1214. **Gen 34:6** *colloquendum* → *conloquendum*.
    **Apply:** `Gen.34.6` la: `colloquendum` → `conloquendum`
1215. **Gen 45:12** *colloquar* → *conloquar*.
    **Apply:** `Gen.45.12` la: `colloquar` → `conloquar`
1216. **Judg 10:18** *colloquī* → *conloquī*.
    **Apply:** `Judg.10.18` la: `colloquī` → `conloquī`
1217. **Judg 14:7** *colloquium* → *conloquium*.
    **Apply:** `Judg.14.7` la: `colloquium` → `conloquium`
1218. **Judg 21:13** *colloquerentur* → *conloquerentur*.
    **Apply:** `Judg.21.13` la: `colloquerentur` → `conloquerentur`
1219. **Luke 4:36** *colloquī* → *conloquī*.
    **Apply:** `Luke.4.36` la: `colloquī` → `conloquī`
1220. **Luke 6:11** *colloquī* → *conloquī*.
    **Apply:** `Luke.6.11` la: `colloquī` → `conloquī`
1221. **Luke 9:30** *colloquēbantur* → *conloquēbantur*.
    **Apply:** `Luke.9.30` la: `colloquēbantur` → `conloquēbantur`
1222. **Luke 24:14** *colloquēbantur* → *conloquēbantur*.
    **Apply:** `Luke.24.14` la: `colloquēbantur` → `conloquēbantur`
1223. **Luke 24:15** *colloquentibus* → *conloquentibus*.
    **Apply:** `Luke.24.15` la: `colloquentibus` → `conloquentibus`
1224. **Mark 9:4** *colloquēbantur* → *conloquēbantur*.
    **Apply:** `Mark.9.4` la: `colloquēbantur` → `conloquēbantur`
1225. **Matt 17:3** *colloquentēs* → *conloquentēs*.
    **Apply:** `Matt.17.3` la: `colloquentēs` → `conloquentēs`
1226. **Num 7:89** *colloquendum* → *conloquendum*.
    **Apply:** `Num.7.89` la: `colloquendum` → `conloquendum`
1227. **Num 7:89** *colloquentis* → *conloquentis*.
    **Apply:** `Num.7.89` la: `colloquentis` → `conloquentis`
1228. **Num 7:89** *colloquēbātur* → *conloquēbātur*.
    **Apply:** `Num.7.89` la: `colloquēbātur` → `conloquēbātur`
1229. **Num 11:17** *colloquendum* → *conloquendum*.
    **Apply:** `Num.11.17` la: `colloquendum` → `conloquendum`
1230. **Num 33:51** *Colloquere* → *Conloquere*.
    **Apply:** `Num.33.51` la: `Colloquere` → `Conloquere`

### *conluc-* (was *colluc-*): classical 44 : 22, Cicero 3 : 0; classical

1231. **Gen 32:24** *colluctātus* → *conluctātus*.
    **Apply:** `Gen.32.24` la: `colluctātus` → `conluctātus`
1232. **Gen 32:25** *colluctandō* → *conluctandō*.
    **Apply:** `Gen.32.25` la: `colluctandō` → `conluctandō`

### *conlus-* (was *collus-*): classical 30 : 7, Cicero 14 : 0; classical

1233. **1Sam 14:29** *collūstrātī* → *conlūstrātī*.
    **Apply:** `1Sam.14.29` la: `collūstrātī` → `conlūstrātī`
1234. **2Cor 4:4** *collūstret* → *conlūstret*.
    **Apply:** `2Cor.4.4` la: `collūstret` → `conlūstret`
1235. **2Tim 1:10** *collūstrāvit* → *conlūstrāvit*.
    **Apply:** `2Tim.1.10` la: `collūstrāvit` → `conlūstrāvit`
1236. **Gen 1:15** *collūstrārent* → *conlūstrārent*.
    **Apply:** `Gen.1.15` la: `collūstrārent` → `conlūstrārent`
1237. **Gen 1:17** *collūstrandās* → *conlūstrandās*.
    **Apply:** `Gen.1.17` la: `collūstrandās` → `conlūstrandās`
1238. **Heb 6:4** *collūstrātī* → *conlūstrātī*.
    **Apply:** `Heb.6.4` la: `collūstrātī` → `conlūstrātī`
1239. **Heb 10:32** *collūstrātī* → *conlūstrātī*.
    **Apply:** `Heb.10.32` la: `collūstrātī` → `conlūstrātī`
1240. **John 1:9** *collūstrat* → *conlūstrat*.
    **Apply:** `John.1.9` la: `collūstrat` → `conlūstrat`
1241. **Luke 11:36** *collūstret* → *conlūstret*.
    **Apply:** `Luke.11.36` la: `collūstret` → `conlūstret`
1242. **Neh 9:12** *collūstrārēs* → *conlūstrārēs*.
    **Apply:** `Neh.9.12` la: `collūstrārēs` → `conlūstrārēs`
1243. **Rev 18:1** *collūstrāta* → *conlūstrāta*.
    **Apply:** `Rev.18.1` la: `collūstrāta` → `conlūstrāta`
1244. **Rev 21:23** *collūstrat* → *conlūstrat*.
    **Apply:** `Rev.21.23` la: `collūstrat` → `conlūstrat`
1245. **Rev 22:5** *collūstrābit* → *conlūstrābit*.
    **Apply:** `Rev.22.5` la: `collūstrābit` → `conlūstrābit`

### *conpin-* (was *compin-*): classical 20 : 5, Cicero 0 : 0; classical

1246. **1Sam 17:46** *compingit* → *conpingit*.
    **Apply:** `1Sam.17.46` la: `compingit` → `conpingit`
1247. **1Sam 26:8** *Compingit* → *Conpingit*.
    **Apply:** `1Sam.26.8` la: `Compingit` → `Conpingit`
1248. **Gen 40:15** *compingerer* → *conpingerer*.
    **Apply:** `Gen.40.15` la: `compingerer` → `conpingerer`
1249. **Matt 22:13** *compingerent* → *conpingerent*.
    **Apply:** `Matt.22.13` la: `compingerent` → `conpingerent`

### *inlap-* (was *illap-*): classical 7 : 4, Cicero 1 : 0; pattern

1250. **Acts 20:37** *illāpsī* → *inlāpsī*.
    **Apply:** `Acts.20.37` la: `illāpsī` → `inlāpsī`
1251. **Gen 50:1** *illāpsus* → *inlāpsus*.
    **Apply:** `Gen.50.1` la: `illāpsus` → `inlāpsus`
1252. **Lev 11:32** *illāpsum* → *inlāpsum*.
    **Apply:** `Lev.11.32` la: `illāpsum` → `inlāpsum`

### *inlat-* (was *illat-*): classical 148 : 45, Cicero 13 : 0; classical

1253. **1Sam 5:2** *illātam* → *inlātam*.
    **Apply:** `1Sam.5.2` la: `illātam` → `inlātam`
1254. **1Sam 6:19** *illātā* → *inlātā*.
    **Apply:** `1Sam.6.19` la: `illātā` → `inlātā`
1255. **1Sam 14:30** *illāta* → *inlāta*.
    **Apply:** `1Sam.14.30` la: `illāta` → `inlāta`
1256. **1Sam 23:5** *illātā* → *inlātā*.
    **Apply:** `1Sam.23.5` la: `illātā` → `inlātā`
1257. **2Chr 26:20** *illātum* → *inlātum*.
    **Apply:** `2Chr.26.20` la: `illātum` → `inlātum`
1258. **2Chr 28:27** *illātus* → *inlātus*.
    **Apply:** `2Chr.28.27` la: `illātus` → `inlātus`
1259. **2Chr 31:12** *illāta* → *inlāta*.
    **Apply:** `2Chr.31.12` la: `illāta` → `inlāta`
1260. **2Chr 34:14** *illāta* → *inlāta*.
    **Apply:** `2Chr.34.14` la: `illāta` → `inlāta`
1261. **2Kgs 12:4** *illāta* → *inlāta*.
    **Apply:** `2Kgs.12.4` la: `illāta` → `inlāta`
1262. **2Kgs 12:9** *illātam* → *inlātam*.
    **Apply:** `2Kgs.12.9` la: `illātam` → `inlātam`
1263. **2Kgs 22:4** *illātæ* → *inlātæ*.
    **Apply:** `2Kgs.22.4` la: `illātæ` → `inlātæ`
1264. **2Kgs 22:20** *illātūrus* → *inlātūrus*.
    **Apply:** `2Kgs.22.20` la: `illātūrus` → `inlātūrus`
1265. **2Sam 13:10** *illātās* → *inlātās*.
    **Apply:** `2Sam.13.10` la: `illātās` → `inlātās`
1266. **Deut 4:34** *illāta* → *inlāta*.
    **Apply:** `Deut.4.34` la: `illāta` → `inlāta`
1267. **Exod 4:20** *illātīs* → *inlātīs*.
    **Apply:** `Exod.4.20` la: `illātīs` → `inlātīs`
1268. **Exod 11:1** *illātō* → *inlātō*.
    **Apply:** `Exod.11.1` la: `illātō` → `inlātō`
1269. **Exod 15:26** *illātūrum* → *inlātūrum*.
    **Apply:** `Exod.15.26` la: `illātūrum` → `inlātūrum`
1270. **Exod 40:20** *illātō* → *inlātō*.
    **Apply:** `Exod.40.20` la: `illātō` → `inlātō`
1271. **Exod 40:21** *illātam* → *inlātam*.
    **Apply:** `Exod.40.21` la: `illātam` → `inlātam`
1272. **Judg 1:8** *illātō* → *inlātō*.
    **Apply:** `Judg.1.8` la: `illātō` → `inlātō`
1273. **Judg 9:57** *illātīs* → *inlātīs*.
    **Apply:** `Judg.9.57` la: `illātīs` → `inlātīs`
1274. **Judg 11:5** *illātō* → *inlātō*.
    **Apply:** `Judg.11.5` la: `illātō` → `inlātō`
1275. **Judg 15:13** *illātūrōs* → *inlātūrōs*.
    **Apply:** `Judg.15.13` la: `illātūrōs` → `inlātūrōs`
1276. **Lev 6:30** *illātum* → *inlātum*.
    **Apply:** `Lev.6.30` la: `illātum` → `inlātum`
1277. **Lev 10:18** *illātus* → *inlātus*.
    **Apply:** `Lev.10.18` la: `illātus` → `inlātus`
1278. **Lev 16:27** *illātus* → *inlātus*.
    **Apply:** `Lev.16.27` la: `illātus` → `inlātus`
1279. **Rev 12:17** *illātum* → *inlātum*.
    **Apply:** `Rev.12.17` la: `illātum` → `inlātum`

### *inlec-* (was *illec-*): classical 55 : 20, Cicero 12 : 0; classical

1280. **Judg 19:3** *illectam* → *inlectam*.
    **Apply:** `Judg.19.3` la: `illectam` → `inlectam`

### *inleu-* (was *illeu-*): classical 1 : 1, Cicero 0 : 0; pattern

1281. **John 9:6** *illēvit* → *inlēvit*.
    **Apply:** `John.9.6` la: `illēvit` → `inlēvit`
1282. **John 9:11** *illēvit* → *inlēvit*.
    **Apply:** `John.9.11` la: `illēvit` → `inlēvit`

### *inlid-* (was *illid-*): classical 19 : 5, Cicero 1 : 0; classical

1283. **1Pet 2:7** *illīdant* → *inlīdant*.
    **Apply:** `1Pet.2.7` la: `illīdant` → `inlīdant`
1284. **2Kgs 8:12** *illīdēs* → *inlīdēs*.
    **Apply:** `2Kgs.8.12` la: `illīdēs` → `inlīdēs`
1285. **Gen 3:15** *illīdās* → *inlīdās*.
    **Apply:** `Gen.3.15` la: `illīdās` → `inlīdās`

### *inlig-* (was *illig-*): classical 53 : 14, Cicero 9 : 0; classical

1286. **Exod 28:17** *illigātārum* → *inligātārum*.
    **Apply:** `Exod.28.17` la: `illigātārum` → `inligātārum`
1287. **Exod 31:5** *illiget* → *inliget*.
    **Apply:** `Exod.31.5` la: `illiget` → `inliget`

### *inlit-* (was *illit-*): classical 36 : 11, Cicero 3 : 0; classical

1288. **1Cor 14:16** *illitterātī* → *inlitterātī*.
    **Apply:** `1Cor.14.16` la: `illitterātī` → `inlitterātī`
1289. **1Cor 14:23** *illitterātī* → *inlitterātī*.
    **Apply:** `1Cor.14.23` la: `illitterātī` → `inlitterātī`
1290. **1Cor 14:24** *illitterātus* → *inlitterātus*.
    **Apply:** `1Cor.14.24` la: `illitterātus` → `inlitterātus`
1291. **Acts 4:13** *illitterātōs* → *inlitterātōs*.
    **Apply:** `Acts.4.13` la: `illitterātōs` → `inlitterātōs`
1292. **Exod 26:37** *illitās* → *inlitās*.
    **Apply:** `Exod.26.37` la: `illitās` → `inlitās`
1293. **Gen 6:14** *illitam* → *inlitam*.
    **Apply:** `Gen.6.14` la: `illitam` → `inlitam`
1294. **Lev 2:4** *illita* → *inlita*.
    **Apply:** `Lev.2.4` la: `illita` → `inlita`

### *inlot-* (was *illot-*): classical 5 : 6, Cicero 0 : 0; pattern

1295. **Mark 7:2** *illōtīs* → *inlōtīs*.
    **Apply:** `Mark.7.2` la: `illōtīs` → `inlōtīs`
1296. **Mark 7:5** *illōtīs* → *inlōtīs*.
    **Apply:** `Mark.7.5` la: `illōtīs` → `inlōtīs`
1297. **Matt 15:20** *illōtīs* → *inlōtīs*.
    **Apply:** `Matt.15.20` la: `illōtīs` → `inlōtīs`

### *inlus-* (was *illus-*): classical 409 : 131, Cicero 156 : 56; classical

1298. **1Chr 5:24** *illūstrēs* → *inlūstrēs*.
    **Apply:** `1Chr.5.24` la: `illūstrēs` → `inlūstrēs`
1299. **1Chr 12:30** *illūstrissimī* → *inlūstrissimī*.
    **Apply:** `1Chr.12.30` la: `illūstrissimī` → `inlūstrissimī`
1300. **1Kgs 6:4** *illūstrābat* → *inlūstrābat*.
    **Apply:** `1Kgs.6.4` la: `illūstrābat` → `inlūstrābat`
1301. **1Sam 2:8** *illūstribus* → *inlūstribus*.
    **Apply:** `1Sam.2.8` la: `illūstribus` → `inlūstribus`
1302. **1Sam 14:27** *illūstrātī* → *inlūstrātī*.
    **Apply:** `1Sam.14.27` la: `illūstrātī` → `inlūstrātī`
1303. **2Pet 3:3** *illūsōrēs* → *inlūsōrēs*.
    **Apply:** `2Pet.3.3` la: `illūsōrēs` → `inlūsōrēs`
1304. **2Thess 1:10** *illūstrētur* → *inlūstrētur*.
    **Apply:** `2Thess.1.10` la: `illūstrētur` → `inlūstrētur`
1305. **2Thess 3:1** *illūstrētur* → *inlūstrētur*.
    **Apply:** `2Thess.3.1` la: `illūstrētur` → `inlūstrētur`
1306. **Acts 3:13** *illūstrāvit* → *inlūstrāvit*.
    **Apply:** `Acts.3.13` la: `illūstrāvit` → `inlūstrāvit`
1307. **Eph 1:18** *Illūstrātīs* → *Inlūstrātīs*.
    **Apply:** `Eph.1.18` la: `Illūstrātīs` → `Inlūstrātīs`
1308. **Exod 14:20** *illūstrāret* → *inlūstrāret*.
    **Apply:** `Exod.14.20` la: `illūstrāret` → `inlūstrāret`
1309. **Exod 14:31** *illūstre* → *inlūstre*.
    **Apply:** `Exod.14.31` la: `illūstre` → `inlūstre`
1310. **Ezra 9:8** *illūstrāret* → *inlūstrāret*.
    **Apply:** `Ezra.9.8` la: `illūstrāret` → `inlūstrāret`
1311. **Gal 2:2** *illūstrēs* → *inlūstrēs*.
    **Apply:** `Gal.2.2` la: `illūstrēs` → `inlūstrēs`
1312. **Gal 2:6** *illūstrēs* → *inlūstrēs*.
    **Apply:** `Gal.2.6` la: `illūstrēs` → `inlūstrēs`
1313. **John 12:16** *illūstrātus* → *inlūstrātus*.
    **Apply:** `John.12.16` la: `illūstrātus` → `inlūstrātus`
1314. **John 12:23** *illūstrētur* → *inlūstrētur*.
    **Apply:** `John.12.23` la: `illūstrētur` → `inlūstrētur`
1315. **John 12:28** *illūstrā* → *inlūstrā*.
    **Apply:** `John.12.28` la: `Pater illūstrā` → `Pater inlūstrā`
1316. **John 12:28** *illūstrāvī* → *inlūstrāvī*.
    **Apply:** `John.12.28` la: `illūstrāvī` → `inlūstrāvī`
1317. **John 12:28** *illūstrābō* → *inlūstrābō*.
    **Apply:** `John.12.28` la: `illūstrābō` → `inlūstrābō`
1318. **John 13:31** *illūstrātur* → *inlūstrātur*.
    **Apply:** `John.13.31` la: `Hominis illūstrātur` → `Hominis inlūstrātur`
1319. **John 13:31** *illūstrātur* → *inlūstrātur*.
    **Apply:** `John.13.31` la: `Deus illūstrātur` → `Deus inlūstrātur`
1320. **John 13:32** *illūstrātur* → *inlūstrātur*.
    **Apply:** `John.13.32` la: `illūstrātur` → `inlūstrātur`
1321. **John 13:32** *illūstrābit* → *inlūstrābit*.
    **Apply:** `John.13.32` la: `ipsō illūstrābit` → `ipsō inlūstrābit`
1322. **John 13:32** *illūstrābit* → *inlūstrābit*.
    **Apply:** `John.13.32` la: `mox illūstrābit` → `mox inlūstrābit`
1323. **John 14:13** *illūstrētur* → *inlūstrētur*.
    **Apply:** `John.14.13` la: `illūstrētur` → `inlūstrētur`
1324. **John 15:8** *illūstrātur* → *inlūstrātur*.
    **Apply:** `John.15.8` la: `illūstrātur` → `inlūstrātur`
1325. **John 16:14** *illūstrābit* → *inlūstrābit*.
    **Apply:** `John.16.14` la: `illūstrābit` → `inlūstrābit`
1326. **John 17:1** *illūstrā* → *inlūstrā*.
    **Apply:** `John.17.1` la: `illūstrā` → `inlūstrā`
1327. **John 17:1** *illūstret* → *inlūstret*.
    **Apply:** `John.17.1` la: `illūstret` → `inlūstret`
1328. **John 17:4** *illūstrāvī* → *inlūstrāvī*.
    **Apply:** `John.17.4` la: `illūstrāvī` → `inlūstrāvī`
1329. **John 17:5** *illūstrā* → *inlūstrā*.
    **Apply:** `John.17.5` la: `illūstrā` → `inlūstrā`
1330. **John 17:10** *illūstrātus* → *inlūstrātus*.
    **Apply:** `John.17.10` la: `illūstrātus` → `inlūstrātus`
1331. **John 21:19** *illūstrātūrus* → *inlūstrātūrus*.
    **Apply:** `John.21.19` la: `illūstrātūrus` → `inlūstrātūrus`
1332. **Jude 1:18** *illūsōrēs* → *inlūsōrēs*.
    **Apply:** `Jude.1.18` la: `illūsōrēs` → `inlūsōrēs`
1333. **Mark 15:20** *illūsērunt* → *inlūsērunt*.
    **Apply:** `Mark.15.20` la: `illūsērunt` → `inlūsērunt`
1334. **Matt 2:16** *illūsum* → *inlūsum*.
    **Apply:** `Matt.2.16` la: `illūsum` → `inlūsum`
1335. **Matt 27:16** *illūstrem* → *inlūstrem*.
    **Apply:** `Matt.27.16` la: `illūstrem` → `inlūstrem`
1336. **Matt 27:31** *illūsērunt* → *inlūsērunt*.
    **Apply:** `Matt.27.31` la: `illūsērunt` → `inlūsērunt`
1337. **Num 6:25** *illūstret* → *inlūstret*.
    **Apply:** `Num.6.25` la: `illūstret` → `inlūstret`
1338. **Rom 11:13** *illūstrō* → *inlūstrō*.
    **Apply:** `Rom.11.13` la: `illūstrō` → `inlūstrō`

### *inluu-* (was *illuu-*): classical 16 : 10, Cicero 0 : 0; pattern

1339. **Gen 9:16** *illuviem* → *inluviem*.
    **Apply:** `Gen.9.16` la: `illuviem` → `inluviem`

### *inlux-* (was *illux-*): classical 37 : 7, Cicero 11 : 0; classical

1340. **2Cor 4:6** *illūxit* → *inlūxit*.
    **Apply:** `2Cor.4.6` la: `illūxit` → `inlūxit`

### *inrem-* (was *irrem-*): classical 7 : 13, Cicero 0 : 0; pattern

1341. **2Chr 36:16** *irremediābilī* → *inremediābilī*.
    **Apply:** `2Chr.36.16` la: `irremediābilī` → `inremediābilī`
1342. **Rom 9:2** *irremissō* → *inremissō*.
    **Apply:** `Rom.9.2` la: `irremissō` → `inremissō`

### *inrep-* (was *irrep-*): classical 56 : 12, Cicero 6 : 0; classical

1343. **1Tim 3:2** *irreprehēnsibilis* → *inreprehēnsibilis*.
    **Apply:** `1Tim.3.2` la: `irreprehēnsibilis` → `inreprehēnsibilis`
1344. **1Tim 6:14** *irreprehēnsibilis* → *inreprehēnsibilis*.
    **Apply:** `1Tim.6.14` la: `irreprehēnsibilis` → `inreprehēnsibilis`
1345. **Jude 1:4** *Irrēpsērunt* → *Inrēpsērunt*.
    **Apply:** `Jude.1.4` la: `Irrēpsērunt` → `Inrēpsērunt`
1346. **Phil 2:15** *irreprehēnsī* → *inreprehēnsī*.
    **Apply:** `Phil.2.15` la: `irreprehēnsī` → `inreprehēnsī`

### *inret-* (was *irret-*): classical 11 : 5, Cicero 9 : 0; pattern

1347. **Mark 12:13** *irrētīrent* → *inrētīrent*.
    **Apply:** `Mark.12.13` la: `irrētīrent` → `inrētīrent`

### *inrig-* (was *irrig-*): classical 49 : 28, Cicero 0 : 0; pattern

1348. **1Cor 3:6** *irrigāvit* → *inrigāvit*.
    **Apply:** `1Cor.3.6` la: `irrigāvit` → `inrigāvit`
1349. **1Cor 3:7** *irrigātor* → *inrigātor*.
    **Apply:** `1Cor.3.7` la: `irrigātor` → `inrigātor`
1350. **1Cor 3:8** *irrigātor* → *inrigātor*.
    **Apply:** `1Cor.3.8` la: `irrigātor` → `inrigātor`
1351. **1Kgs 8:36** *irrigātō* → *inrigātō*.
    **Apply:** `1Kgs.8.36` la: `irrigātō` → `inrigātō`
1352. **2Chr 6:27** *irrigātō* → *inrigātō*.
    **Apply:** `2Chr.6.27` la: `irrigātō` → `inrigātō`
1353. **Deut 11:10** *irrigābātis* → *inrigābātis*.
    **Apply:** `Deut.11.10` la: `irrigābātis` → `inrigābātis`
1354. **Deut 11:14** *irrigābō* → *inrigābō*.
    **Apply:** `Deut.11.14` la: `irrigābō` → `inrigābō`
1355. **Gen 2:6** *irrigāvit* → *inrigāvit*.
    **Apply:** `Gen.2.6` la: `irrigāvit` → `inrigāvit`
1356. **Gen 2:10** *irrigandum* → *inrigandum*.
    **Apply:** `Gen.2.10` la: `irrigandum` → `inrigandum`
1357. **Gen 13:10** *irriguam* → *inriguam*.
    **Apply:** `Gen.13.10` la: `irriguam` → `inriguam`

### *inris-* (was *irris-*): classical 41 : 9, Cicero 18 : 0; classical

1358. **2Chr 30:10** *irrīsiōne* → *inrīsiōne*.
    **Apply:** `2Chr.30.10` la: `irrīsiōne` → `inrīsiōne`

### *inrit-* (was *irrit-*): classical 223 : 107, Cicero 0 : 0; classical

1359. **1Cor 10:22** *Irrītandusne* → *Inrītandusne*.
    **Apply:** `1Cor.10.22` la: `Irrītandusne` → `Inrītandusne`
1360. **1Cor 13:5** *irrītābilis* → *inrītābilis*.
    **Apply:** `1Cor.13.5` la: `irrītābilis` → `inrītābilis`
1361. **1Kgs 14:9** *irrītandī* → *inrītandī*.
    **Apply:** `1Kgs.14.9` la: `irrītandī` → `inrītandī`
1362. **1Kgs 14:15** *irrītārunt* → *inrītārunt*.
    **Apply:** `1Kgs.14.15` la: `irrītārunt` → `inrītārunt`
1363. **1Kgs 14:22** *irrītārunt* → *inrītārunt*.
    **Apply:** `1Kgs.14.22` la: `irrītārunt` → `inrītārunt`
1364. **1Kgs 14:22** *irrītāverant* → *inrītāverant*.
    **Apply:** `1Kgs.14.22` la: `irrītāverant` → `inrītāverant`
1365. **1Sam 1:6** *irrītābat* → *inrītābat*.
    **Apply:** `1Sam.1.6` la: `irrītābat` → `inrītābat`
1366. **1Sam 2:3** *irritī* → *inritī*.
    **Apply:** `1Sam.2.3` la: `irritī` → `inritī`
1367. **1Sam 3:19** *irritum* → *inritum*.
    **Apply:** `1Sam.3.19` la: `irritum` → `inritum`
1368. **2Chr 28:25** *irrītāvit* → *inrītāvit*.
    **Apply:** `2Chr.28.25` la: `irrītāvit` → `inrītāvit`
1369. **2Chr 33:6** *irrītāvit* → *inrītāvit*.
    **Apply:** `2Chr.33.6` la: `irrītāvit` → `inrītāvit`
1370. **2Chr 34:25** *irrītārent* → *inrītārent*.
    **Apply:** `2Chr.34.25` la: `irrītārent` → `inrītārent`
1371. **2Kgs 10:10** *irritum* → *inritum*.
    **Apply:** `2Kgs.10.10` la: `irritum` → `inritum`
1372. **2Kgs 17:11** *irrītandum* → *inrītandum*.
    **Apply:** `2Kgs.17.11` la: `irrītandum` → `inrītandum`
1373. **2Kgs 17:17** *irrītandum* → *inrītandum*.
    **Apply:** `2Kgs.17.17` la: `irrītandum` → `inrītandum`
1374. **2Kgs 21:6** *irrītāvit* → *inrītāvit*.
    **Apply:** `2Kgs.21.6` la: `irrītāvit` → `inrītāvit`
1375. **2Kgs 21:15** *irrītāre* → *inrītāre*.
    **Apply:** `2Kgs.21.15` la: `irrītāre` → `inrītāre`
1376. **2Kgs 22:17** *irrītārent* → *inrītārent*.
    **Apply:** `2Kgs.22.17` la: `irrītārent` → `inrītārent`
1377. **2Kgs 23:19** *irrītandum* → *inrītandum*.
    **Apply:** `2Kgs.23.19` la: `irrītandum` → `inrītandum`
1378. **Col 3:21** *irrītāte* → *inrītāte*.
    **Apply:** `Col.3.21` la: `irrītāte` → `inrītāte`
1379. **Deut 1:26** *irrītāstis* → *inrītāstis*.
    **Apply:** `Deut.1.26` la: `irrītāstis` → `inrītāstis`
1380. **Deut 4:25** *irrītāveritis* → *inrītāveritis*.
    **Apply:** `Deut.4.25` la: `irrītāveritis` → `inrītāveritis`
1381. **Deut 31:29** *irrītandō* → *inrītandō*.
    **Apply:** `Deut.31.29` la: `irrītandō` → `inrītandō`
1382. **Deut 32:16** *irrītārunt* → *inrītārunt*.
    **Apply:** `Deut.32.16` la: `irrītārunt` → `inrītārunt`
1383. **Deut 32:21** *irrītārunt* → *inrītārunt*.
    **Apply:** `Deut.32.21` la: `irrītārunt` → `inrītārunt`
1384. **Deut 32:21** *irrītābō* → *inrītābō*.
    **Apply:** `Deut.32.21` la: `irrītābō` → `inrītābō`
1385. **Eph 6:4** *irrītāte* → *inrītāte*.
    **Apply:** `Eph.6.4` la: `irrītāte` → `inrītāte`
1386. **Exod 23:21** *irrītātō* → *inrītātō*.
    **Apply:** `Exod.23.21` la: `irrītātō` → `inrītātō`
1387. **Ezra 5:12** *irrītātus* → *inrītātus*.
    **Apply:** `Ezra.5.12` la: `irrītātus` → `inrītātus`
1388. **Josh 22:18** *irrītārētis* → *inrītārētis*.
    **Apply:** `Josh.22.18` la: `irrītārētis` → `inrītārētis`
1389. **Josh 22:19** *irrītāte* → *inrītāte*.
    **Apply:** `Josh.22.19` la: `irrītāte` → `inrītāte`
1390. **Judg 18:25** *irrītābilēs* → *inrītābilēs*.
    **Apply:** `Judg.18.25` la: `irrītābilēs` → `inrītābilēs`
1391. **Num 6:12** *irritī* → *inritī*.
    **Apply:** `Num.6.12` la: `irritī` → `inritī`
1392. **Num 30:5** *irrita* → *inrita*.
    **Apply:** `Num.30.5` la: `irrita` → `inrita`
1393. **Num 30:12** *irritum* → *inritum*.
    **Apply:** `Num.30.12` la: `irritum` → `inritum`
1394. **Num 30:13** *irritam* → *inritam*.
    **Apply:** `Num.30.13` la: `irritam` → `inritam`
1395. **Rom 4:14** *irrita* → *inrita*.
    **Apply:** `Rom.4.14` la: `irrita` → `inrita`
1396. **Rom 10:19** *irrītābō* → *inrītābō*.
    **Apply:** `Rom.10.19` la: `irrītābō` → `inrītābō`

### *inrog-* (was *irrog-*): classical 27 : 8, Cicero 9 : 0; classical

1397. **2Chr 22:8** *irrogat* → *inrogat*.
    **Apply:** `2Chr.22.8` la: `irrogat` → `inrogat`
1398. **2Chr 24:24** *irrogārunt* → *inrogārunt*.
    **Apply:** `2Chr.24.24` la: `irrogārunt` → `inrogārunt`
1399. **2Chr 32:26** *irrogāta* → *inrogāta*.
    **Apply:** `2Chr.32.26` la: `irrogāta` → `inrogāta`
1400. **2Thess 1:8** *irrogātūrus* → *inrogātūrus*.
    **Apply:** `2Thess.1.8` la: `irrogātūrus` → `inrogātūrus`
1401. **Exod 34:7** *IRROGANDĀ* → *InrOGANDĀ*.
    **Apply:** `Exod.34.7` la: `IRROGANDĀ` → `InrOGANDĀ`
1402. **Josh 22:23** *irroget* → *inroget*.
    **Apply:** `Josh.22.23` la: `irroget` → `inroget`
1403. **Lev 26:28** *irrogābō* → *inrogābō*.
    **Apply:** `Lev.26.28` la: `irrogābō` → `inrogābō`
1404. **Num 14:18** *IRROGANDĀ* → *InrOGANDĀ*.
    **Apply:** `Num.14.18` la: `IRROGANDĀ` → `InrOGANDĀ`
1405. **Rom 3:5** *irroget* → *inroget*.
    **Apply:** `Rom.3.5` la: `irroget` → `inroget`
1406. **Rom 13:4** *irrogandās* → *inrogandās*.
    **Apply:** `Rom.13.4` la: `irrogandās` → `inrogandās`

### *inrue-* (was *irrue-*): classical 20 : 3, Cicero 5 : 0; classical

1407. **Matt 7:25** *irruentibus* → *inruentibus*.
    **Apply:** `Matt.7.25` la: `irruentibus` → `inruentibus`

### *inrum-* (was *irrum-*): classical 97 : 47, Cicero 0 : 0; classical

1408. **Luke 16:16** *irrumpunt* → *inrumpunt*.
    **Apply:** `Luke.16.16` la: `irrumpunt` → `inrumpunt`

### *inrup-* (was *irrup-*): classical 119 : 24, Cicero 13 : 0; classical

1409. **1Chr 11:5** *irruptūrum* → *inruptūrum*.
    **Apply:** `1Chr.11.5` la: `irruptūrum` → `inruptūrum`
1410. **2Sam 5:6** *irruptūrum* → *inruptūrum*.
    **Apply:** `2Sam.5.6` la: `eō irruptūrum` → `eō inruptūrum`
1411. **2Sam 5:6** *irruptūrum* → *inruptūrum*.
    **Apply:** `2Sam.5.6` la: `quod irruptūrum` → `quod inruptūrum`

### *offir-* (was *obfir-*): classical 2 : 8, Cicero 0 : 1; pattern

1412. **1Sam 6:6** *obfirmētis* → *offirmētis*.
    **Apply:** `1Sam.6.6` la: `obfirmētis` → `offirmētis`
1413. **1Sam 6:6** *obfirmārunt* → *offirmārunt*.
    **Apply:** `1Sam.6.6` la: `obfirmārunt` → `offirmārunt`
1414. **2Chr 30:8** *obfirmāre* → *offirmāre*.
    **Apply:** `2Chr.30.8` la: `obfirmāre` → `offirmāre`
1415. **2Chr 36:13** *obfirmātā* → *offirmātā*.
    **Apply:** `2Chr.36.13` la: `obfirmātā` → `offirmātā`
1416. **Exod 4:21** *obfirmābō* → *offirmābō*.
    **Apply:** `Exod.4.21` la: `obfirmābō` → `offirmābō`
1417. **Exod 7:13** *obfirmātō* → *offirmātō*.
    **Apply:** `Exod.7.13` la: `obfirmātō` → `offirmātō`
1418. **Exod 8:15** *obfirmāvit* → *offirmāvit*.
    **Apply:** `Exod.8.15` la: `obfirmāvit` → `offirmāvit`
1419. **Exod 9:34** *obfirmāvit* → *offirmāvit*.
    **Apply:** `Exod.9.34` la: `obfirmāvit` → `offirmāvit`
1420. **Exod 10:1** *obfirmāvī* → *offirmāvī*.
    **Apply:** `Exod.10.1` la: `obfirmāvī` → `offirmāvī`
1421. **Exod 10:20** *obfirmante* → *offirmante*.
    **Apply:** `Exod.10.20` la: `obfirmante` → `offirmante`
1422. **Exod 14:8** *obfirmante* → *offirmante*.
    **Apply:** `Exod.14.8` la: `obfirmante` → `offirmante`
1423. **Neh 9:29** *obfirmātīs* → *offirmātīs*.
    **Apply:** `Neh.9.29` la: `obfirmātīs` → `offirmātīs`

### *offus-* (was *obfus-*): classical 1 : 24, Cicero 0 : 4; classical

1424. **Rev 8:12** *obfuscātā* → *offuscātā*.
    **Apply:** `Rev.8.12` la: `obfuscātā` → `offuscātā`

### *summer-* (was *submer-*): classical 23 : 18, Cicero 0 : 0; pattern

1425. **Rev 12:15** *submergeret* → *summergeret*.
    **Apply:** `Rev.12.15` la: `submergeret` → `summergeret`

### *summis-* (was *submis-*): classical 59 : 462, Cicero 0 : 103; classical

1426. **1Chr 21:21** *submissō* → *summissō*.
    **Apply:** `1Chr.21.21` la: `submissō` → `summissō`
1427. **1Chr 29:20** *submissē* → *summissē*.
    **Apply:** `1Chr.29.20` la: `submissē` → `summissē`
1428. **1Kgs 1:16** *submissē* → *summissē*.
    **Apply:** `1Kgs.1.16` la: `submissē` → `summissē`
1429. **1Kgs 1:23** *submissē* → *summissē*.
    **Apply:** `1Kgs.1.23` la: `submissē` → `summissē`
1430. **1Kgs 1:48** *submissē* → *summissē*.
    **Apply:** `1Kgs.1.48` la: `submissē` → `summissē`
1431. **1Kgs 1:53** *submissē* → *summissē*.
    **Apply:** `1Kgs.1.53` la: `submissē` → `summissē`
1432. **1Kgs 18:7** *submissō* → *summissō*.
    **Apply:** `1Kgs.18.7` la: `submissō` → `summissō`
1433. **1Sam 20:41** *submissē* → *summissē*.
    **Apply:** `1Sam.20.41` la: `submissē` → `summissē`
1434. **2Chr 7:14** *submīserint* → *summīserint*.
    **Apply:** `2Chr.7.14` la: `submīserint` → `summīserint`
1435. **2Chr 12:6** *submīsērunt* → *summīsērunt*.
    **Apply:** `2Chr.12.6` la: `submīsērunt` → `summīsērunt`
1436. **2Chr 12:7** *submīsisse* → *summīsisse*.
    **Apply:** `2Chr.12.7` la: `submīsisse` → `summīsisse`
1437. **2Chr 12:7** *submīsērunt* → *summīsērunt*.
    **Apply:** `2Chr.12.7` la: `submīsērunt` → `summīsērunt`
1438. **2Chr 12:12** *submīsisset* → *summīsisset*.
    **Apply:** `2Chr.12.12` la: `submīsisset` → `summīsisset`
1439. **2Chr 20:18** *submīsit* → *summīsit*.
    **Apply:** `2Chr.20.18` la: `submīsit` → `summīsit`
1440. **2Chr 29:29** *submissē* → *summissē*.
    **Apply:** `2Chr.29.29` la: `submissē` → `summissē`
1441. **2Chr 30:11** *submissius* → *summissius*.
    **Apply:** `2Chr.30.11` la: `submissius` → `summissius`
1442. **2Chr 33:12** *submīsit* → *summīsit*.
    **Apply:** `2Chr.33.12` la: `submīsit` → `summīsit`
1443. **2Chr 33:19** *submīsisset* → *summīsisset*.
    **Apply:** `2Chr.33.19` la: `submīsisset` → `summīsisset`
1444. **2Chr 33:23** *submīsit* → *summīsit*.
    **Apply:** `2Chr.33.23` la: `submīsit` → `summīsit`
1445. **2Chr 34:27** *submīsistī* → *summīsistī*.
    **Apply:** `2Chr.34.27` la: `submīsistī` → `summīsistī`
1446. **2Chr 34:27** *submissus* → *summissus*.
    **Apply:** `2Chr.34.27` la: `submissus` → `summissus`
1447. **2Chr 36:12** *submīsit* → *summīsit*.
    **Apply:** `2Chr.36.12` la: `submīsit` → `summīsit`
1448. **2Kgs 2:15** *submissē* → *summissē*.
    **Apply:** `2Kgs.2.15` la: `submissē` → `summissē`
1449. **2Kgs 5:18** *submissiōnī* → *summissiōnī*.
    **Apply:** `2Kgs.5.18` la: `submissiōnī` → `summissiōnī`
1450. **2Kgs 22:19** *submīsistī* → *summīsistī*.
    **Apply:** `2Kgs.22.19` la: `submīsistī` → `summīsistī`
1451. **2Sam 1:2** *submissē* → *summissē*.
    **Apply:** `2Sam.1.2` la: `submissē` → `summissē`
1452. **2Sam 14:22** *submissē* → *summissē*.
    **Apply:** `2Sam.14.22` la: `submissē` → `summissē`
1453. **2Sam 16:4** *submissē* → *summissē*.
    **Apply:** `2Sam.16.4` la: `submissē` → `summissē`
1454. **2Sam 24:20** *submissē* → *summissē*.
    **Apply:** `2Sam.24.20` la: `submissē` → `summissē`
1455. **Exod 11:8** *submissē* → *summissē*.
    **Apply:** `Exod.11.8` la: `submissē` → `summissē`
1456. **Exod 12:27** *submīsit* → *summīsit*.
    **Apply:** `Exod.12.27` la: `submīsit` → `summīsit`
1457. **Ezra 8:21** *submissī* → *summissī*.
    **Apply:** `Ezra.8.21` la: `submissī` → `summissī`
1458. **Gen 37:10** *submissē* → *summissē*.
    **Apply:** `Gen.37.10` la: `submissē` → `summissē`
1459. **Num 22:31** *submissō* → *summissō*.
    **Apply:** `Num.22.31` la: `submissō` → `summissō`
1460. **Rom 8:20** *submīsit* → *summīsit*.
    **Apply:** `Rom.8.20` la: `submīsit` → `summīsit`
1461. **Rom 11:4** *submīsērunt* → *summīsērunt*.
    **Apply:** `Rom.11.4` la: `submīsērunt` → `summīsērunt`
1462. **Ruth 2:10** *submissē* → *summissē*.
    **Apply:** `Ruth.2.10` la: `submissē` → `summissē`

### *summit-* (was *submit-*): classical 112 : 114, Cicero 5 : 0; pattern

1463. **1Cor 14:32** *submittunt* → *summittunt*.
    **Apply:** `1Cor.14.32` la: `submittunt` → `summittunt`
1464. **1Kgs 21:29** *submittat* → *summittat*.
    **Apply:** `1Kgs.21.29` la: `submittat` → `summittat`
1465. **1Kgs 21:29** *submittit* → *summittit*.
    **Apply:** `1Kgs.21.29` la: `submittit` → `summittit`
1466. **1Pet 5:6** *submittite* → *summittite*.
    **Apply:** `1Pet.5.6` la: `submittite` → `summittite`
1467. **2Kgs 5:18** *submittō* → *summittō*.
    **Apply:** `2Kgs.5.18` la: `submittō` → `summittō`
1468. **Exod 10:3** *submittere* → *summittere*.
    **Apply:** `Exod.10.3` la: `submittere` → `summittere`
1469. **Exod 33:10** *submittēbant* → *summittēbant*.
    **Apply:** `Exod.33.10` la: `submittēbant` → `summittēbant`
1470. **Gen 49:15** *submittet* → *summittet*.
    **Apply:** `Gen.49.15` la: `submittet` → `summittet`
1471. **Jas 4:10** *Submittite* → *Summittite*.
    **Apply:** `Jas.4.10` la: `Submittite` → `Summittite`
1472. **Lev 27:10** *submittitor* → *summittitor*.
    **Apply:** `Lev.27.10` la: `submittitor` → `summittitor`

### *summot-* (was *submot-*): classical 28 : 86, Cicero 0 : 0; classical

1473. **Deut 21:16** *submōtō* → *summōtō*.
    **Apply:** `Deut.21.16` la: `submōtō` → `summōtō`
1474. **Neh 13:3** *submōta* → *summōta*.
    **Apply:** `Neh.13.3` la: `submōta` → `summōta`

### *summou-* (was *submou-*): classical 78 : 135, Cicero 0 : 0; pattern

1475. **2Kgs 4:4** *submoveat* → *summoveat*.
    **Apply:** `2Kgs.4.4` la: `submoveat` → `summoveat`
1476. **2Kgs 4:27** *submovendam* → *summovendam*.
    **Apply:** `2Kgs.4.27` la: `submovendam` → `summovendam`
1477. **Deut 27:17** *submōverit* → *summōverit*.
    **Apply:** `Deut.27.17` la: `submōverit` → `summōverit`

### *subrec-* (was *surrec-*): classical 10 : 4, Cicero 0 : 0; pattern

1478. **1Sam 9:26** *surrēctum* → *subrēctum*.
    **Apply:** `1Sam.9.26` la: `surrēctum` → `subrēctum`
1479. **2Chr 20:20** *surrēctum* → *subrēctum*.
    **Apply:** `2Chr.20.20` la: `surrēctum` → `subrēctum`
1480. **2Kgs 19:35** *surrēctum* → *subrēctum*.
    **Apply:** `2Kgs.19.35` la: `surrēctum` → `subrēctum`
1481. **Gen 24:54** *surrēctum* → *subrēctum*.
    **Apply:** `Gen.24.54` la: `surrēctum` → `subrēctum`
1482. **Gen 26:31** *surrēctum* → *subrēctum*.
    **Apply:** `Gen.26.31` la: `surrēctum` → `subrēctum`

### *subrep-* (was *surrep-*): classical 38 : 6, Cicero 0 : 0; classical

1483. **Exod 22:7** *surreptum* → *subreptum*.
    **Apply:** `Exod.22.7` la: `surreptum` → `subreptum`
1484. **Gen 40:15** *surreptus* → *subreptus*.
    **Apply:** `Gen.40.15` la: `surreptus` → `subreptus`
1485. **Matt 27:64** *surrēptum* → *subrēptum*.
    **Apply:** `Matt.27.64` la: `surrēptum` → `subrēptum`

### *subrip-* (was *surrip-*): classical 43 : 36, Cicero 5 : 9; pattern

1486. **2Chr 22:11** *surripuit* → *subripuit*.
    **Apply:** `2Chr.22.11` la: `surripuit` → `subripuit`
1487. **2Kgs 11:2** *surripuit* → *subripuit*.
    **Apply:** `2Kgs.11.2` la: `surripuit` → `subripuit`
1488. **2Sam 21:12** *surripuerant* → *subripuerant*.
    **Apply:** `2Sam.21.12` la: `surripuerant` → `subripuerant`
1489. **Exod 22:2** *surripiendō* → *subripiendō*.
    **Apply:** `Exod.22.2` la: `surripiendō` → `subripiendō`
1490. **Gen 31:19** *surripuerat* → *subripuerat*.
    **Apply:** `Gen.31.19` la: `surripuerat` → `subripuerat`
1491. **Gen 44:8** *surripuerīmus* → *subripuerīmus*.
    **Apply:** `Gen.44.8` la: `surripuerīmus` → `subripuerīmus`
1492. **Judg 17:2** *surripuisse* → *subripuisse*.
    **Apply:** `Judg.17.2` la: `surripuisse` → `subripuisse`
1493. **Matt 28:13** *surripuisse* → *subripuisse*.
    **Apply:** `Matt.28.13` la: `surripuisse` → `subripuisse`
