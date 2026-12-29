# Prefix spellings: Gaffiot's headword for near ties, on corrected counts

**Superseded** 2026-12-29 by `familiar-prefixes.md`: familiar spellings throughout (Nathan).

*2026-12-28, on Nathan's "If it's a near tie, I maybe want to prefer Gaffiot's head word" and "draft the review file from
the corrected counts". Accepted and applied 2026-12-28 (Nathan,
"Accept all four"; decision 163). It amends decision
89 (`assimilation-classical.md`). The printed texts (`text/orig/`) keep Castellio's spelling.*

**239 words**: A, 183 (near ties, to Gaffiot); B, 43 (the corrected counts are clear against the present
spelling); C, 12 (no real evidence); D, 1 (a mistake). Each section has its own decision line.

## What was wrong with the counts of 2026-11-30

- **Classical hits.** `verbs.py` and `survey.py` read the corpus tool's era list with a pattern that also matched the end
  of "post-classical". Where the tool lists "post-classical" after "classical", its number replaced the classical one:
  *conloq-* was recorded as 169 and is 238 (classical 181, republican 41, silver 15, augustan 1). It changed 168 of the
  906 counts. `scripts/assimilation_survey.py` line 95 has the same fault, so the figures in `assimilation-survey.md` and
  `data/calibration/assimilation.tsv` are affected too; they have not been remade.
- **Cicero.** His count was read from the tool's list of the top eight authors, so "0" could mean only that he was not
  among them: *allig-* was recorded as 0 and is 12. Here his hits are counted from the full listing for the 504 stems
  where it could matter (`cicero_from` in the table says which).
- **All 453 stem pairs were recounted**: `assimilation-gaffiot/stems-corrected.tsv` (old and new classical counts side by
  side), by `recount.py`. The words proposed below were then counted as whole families (`families.py`, `families.tsv`).

## The rule proposed

Decision 89's order stays: a classical majority of two to one or more (20 hits or more), unless Cicero clearly prefers
the other; else Cicero's of two to one (10 or more). **New: where neither is clear and both spellings are really attested
(under two to one), Gaffiot's headword decides**, in place of the pattern. The pattern still decides where the evidence is
sparse but one-sided. A verb is judged with all its forms together.

**Left alone, though close:**

- *conlocō*: classical 494 : 268 (under two to one), Cicero 151 : 72, so Cicero decides, narrowly. Gaffiot heads *collocō*.
- *conlaudō*: classical 59 : 30, Cicero 11 : 5, the same, narrowly. Gaffiot heads *collaudō*.
- *summittō*, *summissus*: the whole verb is 262 : 171, Cicero 25 : 8 for *summ-*. Gaffiot heads *submittō*.
- *summoveō*: 221 : 106 for *summ-*. Gaffiot heads *submoveō*.
- *inlābor*: 31 : 5 for *inl-*; *conlacrimō*: 4 : 1, sparse but one-sided. Gaffiot heads *illābor*, *collacrimō*.

**Cautions.** The corpus reproduces modern editors' spellings, not the manuscripts'. A stem count catches every word that
begins with it.

## A. Near ties: Gaffiot's headword (183 words in 176 verses)

**Decision:** accept (Nathan, 2026-12-28: "Accept all four")

*Adrogō* and *adtrectō* move away from the commoner modern spelling. *Adtrectō* is the thinnest case (19 classical hits in
all, Cicero 5).

| Proposed | Now | Classical, now : proposed | Cicero | Gaffiot heads | Words | Items |
|---|---|---|---|---|---|---|
| *colloquor*, *colloquium*, *collocūtiō* | *conl-* | 272 : 158 | 41 : 23 | *colloquor*, *colloquium*, *collocūtiō* | 67 | 1–67 |
| *collātus*, *collātiō* | *conl-* | 209 : 145 | 27 : 19 | *collātus*, *collātiō* (under *cōnferō*: *collātum*, with *conlātum* in brackets) | 40 | 68–107 |
| *adrogāns*, *adrogantia*, *adrogō* | *arr-* | 73 : 126 | 29 : 57 | *adrogāns*, *adrogantia*, *adrogō* | 29 | 108–136 |
| *irrigō*, *irriguus* | *inr-* | 49 : 28 | 3 : 2 | *irrigō*, *irriguus* | 26 | 137–162 |
| *collīdō* | *conl-* | 11 : 20 | 1 : 0 | *collīdō* | 8 | 163–170 |
| *submergō* | *summ-* | 19 : 23 | 0 : 2 | *submergō* | 8 | 171–178 |
| *adtrectō* | *attr-* | 11 : 8 | 4 : 1 | *adtrectō* | 5 | 179–183 |

**Word:** *colloquor*, *colloquium*, *collocūtiō* (now *conl-*)

1. **1Cor 15:33** *conloquia* → *colloquia*.
    **Apply:** `1Cor.15.33` la: `conloquia` → `colloquia`
2. **1Kgs 1:14** *conloquente* → *colloquente*.
    **Apply:** `1Kgs.1.14` la: `conloquente` → `colloquente`
3. **1Macc 11:22** *conloquium* → *colloquium*.
    **Apply:** `1Macc.11.22` la: `conloquium` → `colloquium`
4. **1Macc 15:28** *conloquium* → *colloquium*.
    **Apply:** `1Macc.15.28` la: `conloquium` → `colloquium`
5. **1Sam 9:25** *conlocūtus* → *collocūtus*.
    **Apply:** `1Sam.9.25` la: `conlocūtus` → `collocūtus`
6. **1Sam 17:23** *conloquente* → *colloquente*.
    **Apply:** `1Sam.17.23` la: `conloquente` → `colloquente`
7. **1Sam 18:1** *conloquendī* → *colloquendī*.
    **Apply:** `1Sam.18.1` la: `conloquendī` → `colloquendī`
8. **2Esd 9:25** *conloquarque* → *colloquarque*.
    **Apply:** `2Esd.9.25` la: `conloquarque` → `colloquarque`
9. **2John 1:12** *conlocūtūrum* → *collocūtūrum*.
    **Apply:** `2John.1.12` la: `conlocūtūrum` → `collocūtūrum`
10. **2Kgs 2:11** *conloquentibus* → *colloquentibus*.
    **Apply:** `2Kgs.2.11` la: `conloquentibus` → `colloquentibus`
11. **2Kgs 8:4** *conloquēbātur* → *colloquēbātur*.
    **Apply:** `2Kgs.8.4` la: `conloquēbātur` → `colloquēbātur`
12. **2Macc 11:20** *conloquantur* → *colloquantur*.
    **Apply:** `2Macc.11.20` la: `conloquantur` → `colloquantur`
13. **2Macc 13:22** *conlocūtus* → *collocūtus*.
    **Apply:** `2Macc.13.22` la: `conlocūtus` → `collocūtus`
14. **2Macc 14:21** *conloquiō* → *colloquiō*.
    **Apply:** `2Macc.14.21` la: `conloquiō` → `colloquiō`
15. **2Macc 14:22** *conloquium* → *colloquium*.
    **Apply:** `2Macc.14.22` la: `conloquium` → `colloquium`
16. **2Sam 3:27** *conloquiī* → *colloquiī*.
    **Apply:** `2Sam.3.27` la: `conloquiī` → `colloquiī`
17. **2Sam 13:13** *conloquere* → *colloquere*.
    **Apply:** `2Sam.13.13` la: `conloquere` → `colloquere`
18. **2Sam 20:16** *conloquar* → *colloquar*.
    **Apply:** `2Sam.20.16` la: `conloquar` → `colloquar`
19. **3John 1:14** *conloquēmur* → *colloquēmur*.
    **Apply:** `3John.1.14` la: `conloquēmur` → `colloquēmur`
20. **Acts 9:29** *conloquī* → *colloquī*.
    **Apply:** `Acts.9.29` la: `conloquī` → `colloquī`
21. **Acts 10:7** *conlocūtus* → *collocūtus*.
    **Apply:** `Acts.10.7` la: `conlocūtus` → `collocūtus`
22. **Acts 10:27** *conloquēns* → *colloquēns*.
    **Apply:** `Acts.10.27` la: `conloquēns` → `colloquēns`
23. **Acts 20:11** *conlocūtus* → *collocūtus*.
    **Apply:** `Acts.20.11` la: `conlocūtus` → `collocūtus`
24. **Acts 24:12** *conloquentem* → *colloquentem*.
    **Apply:** `Acts.24.12` la: `conloquentem` → `colloquentem`
25. **Acts 25:12** *conlocūtus* → *collocūtus*.
    **Apply:** `Acts.25.12` la: `conlocūtus` → `collocūtus`
26. **Deut 5:24** *conloquī* → *colloquī*.
    **Apply:** `Deut.5.24` la: `conloquī` → `colloquī`
27. **Eph 5:19** *conloquentēs* → *colloquentēs*.
    **Apply:** `Eph.5.19` la: `conloquentēs` → `colloquentēs`
28. **Esth 6:14** *conloquentibus* → *colloquentibus*.
    **Apply:** `Esth.6.14` la: `conloquentibus` → `colloquentibus`
29. **Exod 4:15** *conloquēris* → *colloquēris*.
    **Apply:** `Exod.4.15` la: `conloquēris` → `colloquēris`
30. **Exod 12:3** *Conloquiminī* → *Colloquiminī*.
    **Apply:** `Exod.12.3` la: `Conloquiminī` → `Colloquiminī`
31. **Exod 16:11** *conloquentis* → *colloquentis*.
    **Apply:** `Exod.16.11` la: `conloquentis` → `colloquentis`
32. **Exod 34:29** *conloquiō* → *colloquiō*.
    **Apply:** `Exod.34.29` la: `conloquiō` → `colloquiō`
33. **Exod 34:34** *conloquium* → *colloquium*.
    **Apply:** `Exod.34.34` la: `conloquium` → `colloquium`
34. **Exod 34:35** *conloquium* → *colloquium*.
    **Apply:** `Exod.34.35` la: `conloquium` → `colloquium`
35. **Ezek 33:30** *conloquentēs* → *colloquentēs*.
    **Apply:** `Ezek.33.30` la: `conloquentēs` → `colloquentēs`
36. **Gen 18:31** *conloquar* → *colloquar*.
    **Apply:** `Gen.18.31` la: `conloquar` → `colloquar`
37. **Gen 24:7** *conlocūtus* → *collocūtus*.
    **Apply:** `Gen.24.7` la: `conlocūtus` → `collocūtus`
38. **Gen 27:6** *conloquitur* → *colloquitur*.
    **Apply:** `Gen.27.6` la: `conloquitur` → `colloquitur`
39. **Gen 29:9** *conloquente* → *colloquente*.
    **Apply:** `Gen.29.9` la: `conloquente` → `colloquente`
40. **Gen 34:6** *conloquendum* → *colloquendum*.
    **Apply:** `Gen.34.6` la: `conloquendum` → `colloquendum`
41. **Gen 45:12** *conloquar* → *colloquar*.
    **Apply:** `Gen.45.12` la: `conloquar` → `colloquar`
42. **Hos 12:4** *conlocūtus* → *collocūtus*.
    **Apply:** `Hos.12.4` la: `conlocūtus` → `collocūtus`
43. **Job 12:8** *conloquere* → *colloquere*.
    **Apply:** `Job.12.8` la: `conloquere` → `colloquere`
44. **Job 34:34** *conloquerētur* → *colloquerētur*.
    **Apply:** `Job.34.34` la: `conloquerētur` → `colloquerētur`
45. **Judg 10:18** *conloquī* → *colloquī*.
    **Apply:** `Judg.10.18` la: `conloquī` → `colloquī`
46. **Judg 13:11** *conlocūtus* → *collocūtus*.
    **Apply:** `Judg.13.11` la: `conlocūtus` → `collocūtus`
47. **Judg 14:7** *conloquium* → *colloquium*.
    **Apply:** `Judg.14.7` la: `conloquium` → `colloquium`
48. **Judg 21:13** *conloquerentur* → *colloquerentur*.
    **Apply:** `Judg.21.13` la: `conloquerentur` → `colloquerentur`
49. **Lev 22:1** *conlocūtus* → *collocūtus*.
    **Apply:** `Lev.22.1` la: `conlocūtus` → `collocūtus`
50. **Luke 4:36** *conloquī* → *colloquī*.
    **Apply:** `Luke.4.36` la: `conloquī` → `colloquī`
51. **Luke 6:11** *conloquī* → *colloquī*.
    **Apply:** `Luke.6.11` la: `conloquī` → `colloquī`
52. **Luke 9:30** *conloquēbantur* → *colloquēbantur*.
    **Apply:** `Luke.9.30` la: `conloquēbantur` → `colloquēbantur`
53. **Luke 24:14** *conloquēbantur* → *colloquēbantur*.
    **Apply:** `Luke.24.14` la: `conloquēbantur` → `colloquēbantur`
54. **Luke 24:15** *conloquentibus* → *colloquentibus*.
    **Apply:** `Luke.24.15` la: `conloquentibus` → `colloquentibus`
55. **Mal 3:16** *conloquentēs* → *colloquentēs*.
    **Apply:** `Mal.3.16` la: `conloquentēs` → `colloquentēs`
56. **Mark 9:4** *conloquēbantur* → *colloquēbantur*.
    **Apply:** `Mark.9.4` la: `conloquēbantur` → `colloquēbantur`
57. **Matt 17:3** *conloquentēs* → *colloquentēs*.
    **Apply:** `Matt.17.3` la: `conloquentēs` → `colloquentēs`
58. **Num 7:89** *conloquendum* → *colloquendum*.
    **Apply:** `Num.7.89` la: `conloquendum` → `colloquendum`
59. **Num 7:89** *conloquentis* → *colloquentis*.
    **Apply:** `Num.7.89` la: `conloquentis` → `colloquentis`
60. **Num 7:89** *conloquēbātur* → *colloquēbātur*.
    **Apply:** `Num.7.89` la: `conloquēbātur` → `colloquēbātur`
61. **Num 11:17** *conloquendum* → *colloquendum*.
    **Apply:** `Num.11.17` la: `conloquendum` → `colloquendum`
62. **Num 33:51** *Conloquere* → *Colloquere*.
    **Apply:** `Num.33.51` la: `Conloquere` → `Colloquere`
63. **Sir 9:11** *conloquium* → *colloquium*.
    **Apply:** `Sir.9.11` la: `conloquium` → `colloquium`
64. **Sir 9:21** *conloquia* → *colloquia*.
    **Apply:** `Sir.9.21` la: `conloquia` → `colloquia`
65. **Sir 13:14** *conloquī* → *colloquī*.
    **Apply:** `Sir.13.14` la: `conloquī` → `colloquī`
66. **Wis 8:18** *conlocūtiōnis* → *collocūtiōnis*.
    **Apply:** `Wis.8.18` la: `conlocūtiōnis` → `collocūtiōnis`
67. **Zech 6:4** *conloquentem* → *colloquentem*.
    **Apply:** `Zech.6.4` la: `conloquentem` → `colloquentem`

**Word:** *collātus*, *collātiō* (now *conl-*)

68. **1Cor 1:4** *conlātum* → *collātum*.
    **Apply:** `1Cor.1.4` la: `conlātum` → `collātum`
69. **1Cor 3:10** *conlātō* → *collātō*.
    **Apply:** `1Cor.3.10` la: `conlātō` → `collātō`
70. **1Esd 8:12** *conlāta* → *collāta*.
    **Apply:** `1Esd.8.12` la: `conlāta` → `collāta`
71. **1Macc 10:53** *conlātīs* → *collātīs*.
    **Apply:** `1Macc.10.53` la: `conlātīs` → `collātīs`
72. **1Sam 2:32** *conlātīs* → *collātīs*.
    **Apply:** `1Sam.2.32` la: `conlātīs` → `collātīs`
73. **1Tim 4:14** *conlāta* → *collāta*.
    **Apply:** `1Tim.4.14` la: `conlāta` → `collāta`
74. **2Cor 1:11** *conlātum* → *collātum*.
    **Apply:** `2Cor.1.11` la: `conlātum` → `collātum`
75. **2Cor 8:1** *conlātō* → *collātō*.
    **Apply:** `2Cor.8.1` la: `conlātō` → `collātō`
76. **2Macc 5:16** *conlāta* → *collāta*.
    **Apply:** `2Macc.5.16` la: `conlāta` → `collāta`
77. **2Macc 5:20** *conlātōrum* → *collātōrum*.
    **Apply:** `2Macc.5.20` la: `conlātōrum` → `collātōrum`
78. **Acts 4:9** *conlātō* → *collātō*.
    **Apply:** `Acts.4.9` la: `conlātō` → `collātō`
79. **Bar 5:1** *conlātæ* → *collātæ*.
    **Apply:** `Bar.5.1` la: `conlātæ` → `collātæ`
80. **Eph 3:2** *conlātum* → *collātum*.
    **Apply:** `Eph.3.2` la: `conlātum` → `collātum`
81. **Eph 3:7** *conlātum* → *collātum*.
    **Apply:** `Eph.3.7` la: `conlātum` → `collātum`
82. **Eph 3:8** *conlātum* → *collātum*.
    **Apply:** `Eph.3.8` la: `conlātum` → `collātum`
83. **Eph 4:7** *conlātum* → *collātum*.
    **Apply:** `Eph.4.7` la: `conlātum` → `collātum`
84. **Exod 30:15** *conlātiōne* → *collātiōne*.
    **Apply:** `Exod.30.15` la: `conlātiōne` → `collātiōne`
85. **Ezra 1:6** *conlāta* → *collāta*.
    **Apply:** `Ezra.1.6` la: `conlāta` → `collāta`
86. **Ezra 8:25** *conlātum* → *collātum*.
    **Apply:** `Ezra.8.25` la: `conlātum` → `collātum`
87. **Gal 2:9** *conlātum* → *collātum*.
    **Apply:** `Gal.2.9` la: `conlātum` → `collātum`
88. **Isa 25:9** *conlāta* → *collāta*.
    **Apply:** `Isa.25.9` la: `conlāta` → `collāta`
89. **Isa 45:21** *conlātīs* → *collātīs*.
    **Apply:** `Isa.45.21` la: `conlātīs` → `collātīs`
90. **Jer 2:2** *conlāta* → *collāta*.
    **Apply:** `Jer.2.2` la: `conlāta` → `collāta`
91. **Job 30:13** *conlātīs* → *collātīs*.
    **Apply:** `Job.30.13` la: `conlātīs` → `collātīs`
92. **Josh 10:5** *conlātīs* → *collātīs*.
    **Apply:** `Josh.10.5` la: `conlātīs` → `collātīs`
93. **Josh 11:5** *conlātīsque* → *collātīsque*.
    **Apply:** `Josh.11.5` la: `conlātīsque` → `collātīsque`
94. **Josh 23:15** *conlātūrum* → *collātūrum*.
    **Apply:** `Josh.23.15` la: `conlātūrum` → `collātūrum`
95. **Judg 6:33** *conlātīs* → *collātīs*.
    **Apply:** `Judg.6.33` la: `conlātīs` → `collātīs`
96. **Luke 5:36** *conlātiōnem* → *collātiōnem*.
    **Apply:** `Luke.5.36` la: `conlātiōnem` → `collātiōnem`
97. **Neh 9:35** *conlātīs* → *collātīs*.
    **Apply:** `Neh.9.35` la: `conlātīs` → `collātīs`
98. **Neh 10:34** *conlātiōne* → *collātiōne*.
    **Apply:** `Neh.10.34` la: `conlātiōne` → `collātiōne`
99. **Num 13:33** *conlātī* → *collātī*.
    **Apply:** `Num.13.33` la: `conlātī` → `collātī`
100. **Phil 1:7** *conlātī* → *collātī*.
    **Apply:** `Phil.1.7` la: `conlātī` → `collātī`
101. **Rom 12:3** *conlātum* → *collātum*.
    **Apply:** `Rom.12.3` la: `conlātum` → `collātum`
102. **Rom 12:6** *conlātō* → *collātō*.
    **Apply:** `Rom.12.6` la: `conlātō` → `collātō`
103. **Rom 15:15** *conlātum* → *collātum*.
    **Apply:** `Rom.15.15` la: `conlātum` → `collātum`
104. **Tob 12:6** *conlātīs* → *collātīs*.
    **Apply:** `Tob.12.6` la: `conlātīs` → `collātīs`
105. **Wis 7:8** *conlātum* → *collātum*.
    **Apply:** `Wis.7.8` la: `conlātum` → `collātum`
106. **Wis 13:5** *conlātus* → *collātus*.
    **Apply:** `Wis.13.5` la: `conlātus` → `collātus`
107. **Wis 15:18** *conlātīs* → *collātīs*.
    **Apply:** `Wis.15.18` la: `conlātīs` → `collātīs`

**Word:** *adrogāns*, *adrogantia*, *adrogō* (now *arr-*)

108. **1Cor 4:6** *arrogāre* → *adrogāre*.
    **Apply:** `1Cor.4.6` la: `arrogāre` → `adrogāre`
109. **1John 2:16** *arrogantia* → *adrogantia*.
    **Apply:** `1John.2.16` la: `arrogantia` → `adrogantia`
110. **1Macc 1:21** *arroganter* → *adroganter*.
    **Apply:** `1Macc.1.21` la: `arroganter` → `adroganter`
111. **2Macc 9:12** *arroganter* → *adroganter*.
    **Apply:** `2Macc.9.12` la: `arroganter` → `adroganter`
112. **2Tim 3:2** *arrogantēs* → *adrogantēs*.
    **Apply:** `2Tim.3.2` la: `arrogantēs` → `adrogantēs`
113. **Deut 18:20** *arrogāverit* → *adrogāverit*.
    **Apply:** `Deut.18.20` la: `arrogāverit` → `adrogāverit`
114. **Deut 18:22** *arroganter* → *adroganter*.
    **Apply:** `Deut.18.22` la: `arroganter` → `adroganter`
115. **Esth 4:17** *arrogantiā* → *adrogantiā*.
    **Apply:** `Esth.4.17` la: `arrogantiā` → `adrogantiā`
116. **Heb 5:4** *arrogat* → *adrogat*.
    **Apply:** `Heb.5.4` la: `arrogat` → `adrogat`
117. **Isa 13:11** *arrogantium* → *adrogantium*.
    **Apply:** `Isa.13.11` la: `arrogantium` → `adrogantium`
118. **Jer 13:15** *arrogantiā* → *adrogantiā*.
    **Apply:** `Jer.13.15` la: `arrogantiā` → `adrogantiā`
119. **Jer 43:2** *arrogantissimī* → *adrogantissimī*.
    **Apply:** `Jer.43.2` la: `arrogantissimī` → `adrogantissimī`
120. **Jer 48:29** *arrogantiam* → *adrogantiam*.
    **Apply:** `Jer.48.29` la: `arrogantiam` → `adrogantiam`
121. **Neh 6:16** *arrogantiā* → *adrogantiā*.
    **Apply:** `Neh.6.16` la: `arrogantiā` → `adrogantiā`
122. **Prov 8:13** *arrogantiam* → *adrogantiam*.
    **Apply:** `Prov.8.13` la: `arrogantiam` → `adrogantiam`
123. **Prov 30:13** *arrogantēs* → *adrogantēs*.
    **Apply:** `Prov.30.13` la: `arrogantēs` → `adrogantēs`
124. **Prov 30:32** *arrogantiam* → *adrogantiam*.
    **Apply:** `Prov.30.32` la: `arrogantiam` → `adrogantiam`
125. **Ps 10:4** *arrogantiā* → *adrogantiā*.
    **Apply:** `Ps.10.4` la: `arrogantiā` → `adrogantiā`
126. **Ps 31:18** *arroganter* → *adroganter*.
    **Apply:** `Ps.31.18` la: `arroganter` → `adroganter`
127. **Ps 40:4** *arrogantēs* → *adrogantēs*.
    **Apply:** `Ps.40.4` la: `arrogantēs` → `adrogantēs`
128. **Ps 119:51** *Arrogantēs* → *Adrogantēs*.
    **Apply:** `Ps.119.51` la: `Arrogantēs` → `Adrogantēs`
129. **Ps 119:69** *arrogantēs* → *adrogantēs*.
    **Apply:** `Ps.119.69` la: `arrogantēs` → `adrogantēs`
130. **Rom 1:30** *arrogantēs* → *adrogantēs*.
    **Apply:** `Rom.1.30` la: `arrogantēs` → `adrogantēs`
131. **Rom 12:3** *arroget* → *adroget*.
    **Apply:** `Rom.12.3` la: `plūs arroget` → `plūs adroget`
132. **Rom 12:3** *arrogāre* → *adrogāre*.
    **Apply:** `Rom.12.3` la: `arrogāre` → `adrogāre`
133. **Rom 12:3** *arroget* → *adroget*.
    **Apply:** `Rom.12.3` la: `tantum arroget` → `tantum adroget`
134. **Rom 12:3** *arroget* → *adroget*.
    **Apply:** `Rom.12.3` la: `sōbriē arroget` → `sōbriē adroget`
135. **Sir 18:10** *arrogantiam* → *adrogantiam*.
    **Apply:** `Sir.18.10` la: `arrogantiam` → `adrogantiam`
136. **Wis 5:9** *arrogantiā* → *adrogantiā*.
    **Apply:** `Wis.5.9` la: `arrogantiā` → `adrogantiā`

**Word:** *irrigō*, *irriguus* (now *inr-*)

137. **1Cor 3:6** *inrigāvit* → *irrigāvit*.
    **Apply:** `1Cor.3.6` la: `inrigāvit` → `irrigāvit`
138. **1Cor 3:7** *inrigātor* → *irrigātor*.
    **Apply:** `1Cor.3.7` la: `inrigātor` → `irrigātor`
139. **1Cor 3:8** *inrigātor* → *irrigātor*.
    **Apply:** `1Cor.3.8` la: `inrigātor` → `irrigātor`
140. **1Kgs 8:36** *inrigātō* → *irrigātō*.
    **Apply:** `1Kgs.8.36` la: `inrigātō` → `irrigātō`
141. **2Chr 6:27** *inrigātō* → *irrigātō*.
    **Apply:** `2Chr.6.27` la: `inrigātō` → `irrigātō`
142. **2Esd 16:61** *inrigandam* → *irrigandam*.
    **Apply:** `2Esd.16.61` la: `inrigandam` → `irrigandam`
143. **Deut 11:10** *inrigābātis* → *irrigābātis*.
    **Apply:** `Deut.11.10` la: `inrigābātis` → `irrigābātis`
144. **Deut 11:14** *inrigābō* → *irrigābō*.
    **Apply:** `Deut.11.14` la: `inrigābō` → `irrigābō`
145. **Eccl 2:6** *inrigārētur* → *irrigārētur*.
    **Apply:** `Eccl.2.6` la: `inrigārētur` → `irrigārētur`
146. **Ezek 17:5** *inriguum* → *irriguum*.
    **Apply:** `Ezek.17.5` la: `inriguum` → `irriguum`
147. **Ezek 17:7** *inrigārētur* → *irrigārētur*.
    **Apply:** `Ezek.17.7` la: `inrigārētur` → `irrigārētur`
148. **Ezek 31:7** *inriguās* → *irriguās*.
    **Apply:** `Ezek.31.7` la: `inriguās` → `irriguās`
149. **Ezek 31:14** *inriguæ* → *irriguæ*.
    **Apply:** `Ezek.31.14` la: `inriguæ` → `irriguæ`
150. **Ezek 32:6** *inrigābō* → *irrigābō*.
    **Apply:** `Ezek.32.6` la: `inrigābō` → `irrigābō`
151. **Gen 2:6** *inrigāvit* → *irrigāvit*.
    **Apply:** `Gen.2.6` la: `inrigāvit` → `irrigāvit`
152. **Gen 2:10** *inrigandum* → *irrigandum*.
    **Apply:** `Gen.2.10` la: `inrigandum` → `irrigandum`
153. **Gen 13:10** *inriguam* → *irriguam*.
    **Apply:** `Gen.13.10` la: `inriguam` → `irriguam`
154. **Hos 6:3** *inrigāns* → *irrigāns*.
    **Apply:** `Hos.6.3` la: `inrigāns` → `irrigāns`
155. **Isa 27:3** *inrigem* → *irrigem*.
    **Apply:** `Isa.27.3` la: `inrigem` → `irrigem`
156. **Isa 58:11** *inriguī* → *irriguī*.
    **Apply:** `Isa.58.11` la: `inriguī` → `irriguī`
157. **Prov 5:19** *inrigent* → *irrigent*.
    **Apply:** `Prov.5.19` la: `inrigent` → `irrigent`
158. **Prov 11:25** *inrigat* → *irrigat*.
    **Apply:** `Prov.11.25` la: `inrigat` → `irrigat`
159. **Prov 11:25** *inrigābitur* → *irrigābitur*.
    **Apply:** `Prov.11.25` la: `inrigābitur` → `irrigābitur`
160. **Ps 65:10** *inrigās* → *irrigās*.
    **Apply:** `Ps.65.10` la: `inrigās` → `irrigās`
161. **Ps 104:13** *inrigāns* → *irrigāns*.
    **Apply:** `Ps.104.13` la: `inrigāns` → `irrigāns`
162. **Sir 24:42** *inrigāre* → *irrigāre*.
    **Apply:** `Sir.24.42` la: `inrigāre` → `irrigāre`

**Word:** *collīdō* (now *conl-*)

163. **Hos 13:16** *conlīdentur* → *collīdentur*.
    **Apply:** `Hos.13.16` la: `conlīdentur` → `collīdentur`
164. **Jer 13:14** *conlīdam* → *collīdam*.
    **Apply:** `Jer.13.14` la: `conlīdam` → `collīdam`
165. **Jer 48:12** *conlīdant* → *collīdant*.
    **Apply:** `Jer.48.12` la: `conlīdant` → `collīdant`
166. **Job 4:10** *conlīduntur* → *collīduntur*.
    **Apply:** `Job.4.10` la: `conlīduntur` → `collīduntur`
167. **Judg 7:19** *conlīdunt* → *collīdunt*.
    **Apply:** `Judg.7.19` la: `conlīdunt` → `collīdunt`
168. **Luke 20:18** *conlīdētur* → *collīdētur*.
    **Apply:** `Luke.20.18` la: `conlīdētur` → `collīdētur`
169. **Nah 2:4** *conlīdentēs* → *collīdentēs*.
    **Apply:** `Nah.2.4` la: `conlīdentēs` → `collīdentēs`
170. **Ps 2:9** *conlīdās* → *collīdās*.
    **Apply:** `Ps.2.9` la: `conlīdās` → `collīdās`

**Word:** *submergō* (now *summ-*)

171. **2Macc 12:4** *summersērunt* → *submersērunt*.
    **Apply:** `2Macc.12.4` la: `summersērunt` → `submersērunt`
172. **Isa 43:2** *summergent* → *submergent*.
    **Apply:** `Isa.43.2` la: `summergent` → `submergent`
173. **Jdt 5:13** *summersus* → *submersus*.
    **Apply:** `Jdt.5.13` la: `summersus` → `submersus`
174. **Jdt 9:6** *summersī* → *submersī*.
    **Apply:** `Jdt.9.6` la: `summersī` → `submersī`
175. **Luke 5:7** *summergerentur* → *submergerentur*.
    **Apply:** `Luke.5.7` la: `summergerentur` → `submergerentur`
176. **Matt 14:30** *summergī* → *submergī*.
    **Apply:** `Matt.14.30` la: `summergī` → `submergī`
177. **Ps 69:14** *summergar* → *submergar*.
    **Apply:** `Ps.69.14` la: `summergar` → `submergar`
178. **Rev 12:15** *summergeret* → *submergeret*.
    **Apply:** `Rev.12.15` la: `summergeret` → `submergeret`

**Word:** *adtrectō* (now *attr-*)

179. **Col 2:21** *attrectāverīs* → *adtrectāverīs*.
    **Apply:** `Col.2.21` la: `attrectāverīs` → `adtrectāverīs`
180. **Gen 27:12** *attrectāverit* → *adtrectāverit*.
    **Apply:** `Gen.27.12` la: `attrectāverit` → `adtrectāverit`
181. **Isa 59:10** *Attrectāmus* → *Adtrectāmus*.
    **Apply:** `Isa.59.10` la: `Attrectāmus` → `Adtrectāmus`
182. **Luke 7:39** *attrectat* → *adtrectat*.
    **Apply:** `Luke.7.39` la: `attrectat` → `adtrectat`
183. **Luke 24:39** *Attrectāte* → *Adtrectāte*.
    **Apply:** `Luke.24.39` la: `Attrectāte` → `Adtrectāte`

## B. The corrected counts are clear the other way (43 words in 42 verses)

**Decision:** accept (Nathan, 2026-12-28: "Accept all four")

These follow decision 89 as it stands, not the new rule, and in every row but *adnexus* they go against Gaffiot. *Alligō*
was held at *adl-* because Cicero seemed to have only *adlig-*; he has both. *Inrequiētus* and *inrōrō* are sparse but
one-sided, and *in-* before *r* is the pattern. *Inruō* is already *inr-* in its other forms (*inruērunt*, *inruēns*).

| Proposed | Now | Classical, now : proposed | Cicero | Gaffiot heads | Words | Items |
|---|---|---|---|---|---|---|
| *alligō* | *adl-* | 44 : 265 | 17 : 12 | *adligō* | 23 | 184–206 |
| *adnexus* | *ann-* | 2 : 28 | 2 : 2 | *adnexus* (and *adnectō*) | 6 | 207–212 |
| *inruō* (the form *inruit*) | *irr-* | 10 : 50 | 2 : 13 | *irruō* | 4 | 213–216 |
| *inrequiētus* | *irr-* | 2 : 14 | 0 : 0 | *irrequiētus* | 4 | 217–220 |
| *inrōrō* | *irr-* | 0 : 19 | 0 : 0 | *irrōrō* | 3 | 221–223 |
| *summoveō* (two stray forms) | *subm-* | 106 : 221 | 3 : 2 | *submoveō* | 2 | 224–225 |
| *inlacrimō* | *ill-* | 4 : 35 | 1 : 2 | *illacrimō* | 1 | 226 |

**Word:** *alligō* (now *adl-*)

184. **1Macc 6:37** *adligāta* → *alligāta*.
    **Apply:** `1Macc.6.37` la: `adligāta` → `alligāta`
185. **1Sam 6:7** *adligāte* → *alligāte*.
    **Apply:** `1Sam.6.7` la: `adligāte` → `alligāte`
186. **1Sam 6:10** *adligārunt* → *alligārunt*.
    **Apply:** `1Sam.6.10` la: `adligārunt` → `alligārunt`
187. **Acts 2:23** *adligātum* → *alligātum*.
    **Apply:** `Acts.2.23` la: `adligātum` → `alligātum`
188. **Deut 6:8** *adligātōte* → *alligātōte*.
    **Apply:** `Deut.6.8` la: `adligātōte` → `alligātōte`
189. **Deut 11:18** *adligātōte* → *alligātōte*.
    **Apply:** `Deut.11.18` la: `adligātōte` → `alligātōte`
190. **Exod 28:26** *adligātō* → *alligātō*.
    **Apply:** `Exod.28.26` la: `adligātō` → `alligātō`
191. **Exod 28:28** *adligētur* → *alligētur*.
    **Apply:** `Exod.28.28` la: `adligētur` → `alligētur`
192. **Exod 37:13** *adligābat* → *alligābat*.
    **Apply:** `Exod.37.13` la: `adligābat` → `alligābat`
193. **Exod 39:19** *adligābant* → *alligābant*.
    **Apply:** `Exod.39.19` la: `adligābant` → `alligābant`
194. **Exod 39:21** *adligābant* → *alligābant*.
    **Apply:** `Exod.39.21` la: `adligābant` → `alligābant`
195. **Exod 39:31** *adligābant* → *alligābant*.
    **Apply:** `Exod.39.31` la: `adligābant` → `alligābant`
196. **Gen 38:28** *adligāvit* → *alligāvit*.
    **Apply:** `Gen.38.28` la: `adligāvit` → `alligāvit`
197. **Gen 40:22** *adligāvit* → *alligāvit*.
    **Apply:** `Gen.40.22` la: `adligāvit` → `alligāvit`
198. **Gen 49:11** *adligābit* → *alligābit*.
    **Apply:** `Gen.49.11` la: `adligābit` → `alligābit`
199. **Jdt 6:16** *adligātum* → *alligātum*.
    **Apply:** `Jdt.6.16` la: `adligātum` → `alligātum`
200. **Jer 51:63** *adligābis* → *alligābis*.
    **Apply:** `Jer.51.63` la: `adligābis` → `alligābis`
201. **Josh 2:18** *adligābis* → *alligābis*.
    **Apply:** `Josh.2.18` la: `adligābis` → `alligābis`
202. **Josh 2:21** *adligāvit* → *alligāvit*.
    **Apply:** `Josh.2.21` la: `adligāvit` → `alligāvit`
203. **Prov 6:21** *adligāta* → *alligāta*.
    **Apply:** `Prov.6.21` la: `adligāta` → `alligāta`
204. **Prov 7:3** *adligāta* → *alligāta*.
    **Apply:** `Prov.7.3` la: `adligāta` → `alligāta`
205. **Prov 26:8** *adligāre* → *alligāre*.
    **Apply:** `Prov.26.8` la: `adligāre` → `alligāre`
206. **Ps 118:27** *adligāte* → *alligāte*.
    **Apply:** `Ps.118.27` la: `adligāte` → `alligāte`

**Word:** *adnexus* (now *ann-*)

207. **1Sam 25:29** *annexa* → *adnexa*.
    **Apply:** `1Sam.25.29` la: `annexa` → `adnexa`
208. **2Sam 18:9** *annexō* → *adnexō*.
    **Apply:** `2Sam.18.9` la: `annexō` → `adnexō`
209. **Judg 8:21** *annexa* → *adnexa*.
    **Apply:** `Judg.8.21` la: `annexa` → `adnexa`
210. **Num 19:15** *annexō* → *adnexō*.
    **Apply:** `Num.19.15` la: `annexō` → `adnexō`
211. **Prov 6:21** *annexa* → *adnexa*.
    **Apply:** `Prov.6.21` la: `annexa` → `adnexa`
212. **Prov 22:15** *Annexa* → *Adnexa*.
    **Apply:** `Prov.22.15` la: `Annexa` → `Adnexa`

**Word:** *inruō* (the form *inruit*) (now *irr-*)

213. **1Macc 3:23** *irruit* → *inruit*.
    **Apply:** `1Macc.3.23` la: `irruit` → `inruit`
214. **1Sam 17:48** *irruit* → *inruit*.
    **Apply:** `1Sam.17.48` la: `irruit` → `inruit`
215. **Jer 48:32** *irruit* → *inruit*.
    **Apply:** `Jer.48.32` la: `irruit` → `inruit`
216. **Luke 6:49** *irruit* → *inruit*.
    **Apply:** `Luke.6.49` la: `irruit` → `inruit`

**Word:** *inrequiētus* (now *irr-*)

217. **Job 3:26** *irrequiētus* → *inrequiētus*.
    **Apply:** `Job.3.26` la: `irrequiētus` → `inrequiētus`
218. **Lam 2:18** *irrequiēta* → *inrequiēta*.
    **Apply:** `Lam.2.18` la: `irrequiēta` → `inrequiēta`
219. **Lam 3:49** *irrequiētī* → *inrequiētī*.
    **Apply:** `Lam.3.49` la: `irrequiētī` → `inrequiētī`
220. **Lam 5:5** *irrequiētī* → *inrequiētī*.
    **Apply:** `Lam.5.5` la: `irrequiētī` → `inrequiētī`

**Word:** *inrōrō* (now *irr-*)

221. **Lev 4:17** *irrōrātō* → *inrōrātō*.
    **Apply:** `Lev.4.17` la: `irrōrātō` → `inrōrātō`
222. **Lev 5:9** *irrōret* → *inrōret*.
    **Apply:** `Lev.5.9` la: `irrōret` → `inrōret`
223. **Ps 72:6** *irrōrāns* → *inrōrāns*.
    **Apply:** `Ps.72.6` la: `irrōrāns` → `inrōrāns`

**Word:** *summoveō* (two stray forms) (now *subm-*)

224. **Isa 24:20** *submovēbitur* → *summovēbitur*.
    **Apply:** `Isa.24.20` la: `submovēbitur` → `summovēbitur`
225. **Isa 26:15** *submovēns* → *summovēns*.
    **Apply:** `Isa.26.15` la: `submovēns` → `summovēns`

**Word:** *inlacrimō* (now *ill-*)

226. **Sir 12:16** *illacrimābit* → *inlacrimābit*.
    **Apply:** `Sir.12.16` la: `illacrimābit` → `inlacrimābit`

## C. No real evidence in the corpus: Gaffiot's headword (12 words in 12 verses)

**Decision:** accept (Nathan, 2026-12-28: "Accept all four")

*Submoneō* stands 5 times in the settled text already (1Esd 2:21, Job 9:19, Job 34:32, Tob 7:9, Wis 12:2),
beside these forms of *summoneō*, so one of the two has to give way.

| Proposed | Now | Classical, now : proposed | Cicero | Gaffiot heads | Words | Items |
|---|---|---|---|---|---|---|
| *irremediābilis*, *irremissus* | *inr-* | 1 : 0 | 0 : 0 | *irremediābilis*, *irremissus* | 8 | 227–234 |
| *submoneō* | *summ-* | 0 : 1 | 0 : 0 | *submoneō* (with *summoneō* as a second form) | 4 | 235–238 |

**Word:** *irremediābilis*, *irremissus* (now *inr-*)

227. **2Chr 36:16** *inremediābilī* → *irremediābilī*.
    **Apply:** `2Chr.36.16` la: `inremediābilī` → `irremediābilī`
228. **2Macc 9:5** *inremediābilī* → *irremediābilī*.
    **Apply:** `2Macc.9.5` la: `inremediābilī` → `irremediābilī`
229. **Isa 14:6** *inremissō* → *irremissō*.
    **Apply:** `Isa.14.6` la: `inremissō` → `irremissō`
230. **Jdt 5:11** *inremediābilibus* → *irremediābilibus*.
    **Apply:** `Jdt.5.11` la: `inremediābilibus` → `irremediābilibus`
231. **Jer 19:11** *inremediābilī* → *irremediābilī*.
    **Apply:** `Jer.19.11` la: `inremediābilī` → `irremediābilī`
232. **Prov 6:15** *inremediābilī* → *irremediābilī*.
    **Apply:** `Prov.6.15` la: `inremediābilī` → `irremediābilī`
233. **Rom 9:2** *inremissō* → *irremissō*.
    **Apply:** `Rom.9.2` la: `inremissō` → `irremissō`
234. **Sir 21:4** *inremediābile* → *irremediābile*.
    **Apply:** `Sir.21.4` la: `inremediābile` → `irremediābile`

**Word:** *submoneō* (now *summ-*)

235. **2Tim 1:6** *summoneō* → *submoneō*.
    **Apply:** `2Tim.1.6` la: `summoneō` → `submoneō`
236. **Gen 16:2** *summonuit* → *submonuit*.
    **Apply:** `Gen.16.2` la: `summonuit` → `submonuit`
237. **Luke 3:7** *summonuit* → *submonuit*.
    **Apply:** `Luke.3.7` la: `summonuit` → `submonuit`
238. **Matt 3:7** *summonuit* → *submonuit*.
    **Apply:** `Matt.3.7` la: `summonuit` → `submonuit`

## D. A mistake: *allēgoria*

**Decision:** accept (Nathan, 2026-12-28: "Accept all four")

A Greek word (ἀλληγορία), not a compound of *ad-*: the stem rule `alleg → adleg`, meant for *adlēgō*, caught it.

| Proposed | Now | Classical, now : proposed | Cicero | Gaffiot heads | Words | Items |
|---|---|---|---|---|---|---|
| *allēgoria* | *adl-* | – | – | *allēgoria* | 1 | 239 |

**Word:** *allēgoria* (now *adl-*)

239. **Ezek 24:3** *adlēgoriā* → *allēgoriā*.
    **Apply:** `Ezek.24.3` la: `adlēgoriā` → `allēgoriā`

## E. Two strays from decision 89 (2 words)

**Decision:** accept (Nathan, 2026-12-28: "Fix all three", after being told that only these two would change)

Found when the rules were run over the settled text. The third, *illūsiōnēs* in the note at Isa 66:4, is quoted from the
Vulgate and keeps its spelling.

240. **Sir 1:1** *collocant* → *conlocant*.
    **Apply:** `Sir.1.1` la: `collocant` → `conlocant`
241. **2 Chr 32:26**, in the footnote: *submīsit* → *summīsit*.
    **Apply:** `2Chr.32.26` la: `submīsit` → `summīsit`

## Rule rows and the written rule, on acceptance

`data/rules/orthography.tsv`: the rows in `assimilation-gaffiot/rules-changes.tsv`, by section. `brief.md`'s "Prefixes by
the classical evidence" gets the new rule and loses nothing else. Then `python -m pipeline gold` for the books changed.

Done 2026-12-28, with three rows more than first listed (`collocut` kept from `colloc → conloc`; `summerg → submerg`, `summers → submers`, since 1738 prints
*summerg-* three times).
