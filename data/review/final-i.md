# Final -i: is the short-final list complete? (2026-12-17)

Nathan, 2026-12-17: "Add uti to the short-final list, and determine (based on reputable sources) if our list is comprehensive."
The rule now (`brief.md`, Macrons): "Final -i short in *mihi, tibi, sibi, ubi, ibi*." This file collects what three standard
grammars say, sets the settled text beside them, and asks for a decision before anything changes. Nothing has been changed yet.

## What the grammars say (each seen)

- **Allen and Greenough**, *New Latin Grammar* §604 f (dcc.dickinson.edu/grammar/latin/quantity-final-syllables): final i is
  long; "common in **mihi**, **tibi**, **sibi**, **ibi**, **ubi**; and short in **nisĭ**, **quasĭ**, **sīcutĭ**, **cuĭ** (when
  making two syllables)". It does not mention *uti*.
- **Bennett**, *New Latin Grammar* §363 A.3 (Gutenberg 15665, plain text, which loses the marks): final i "short in nisi and
  quasi. Mihi, tibi, sibi, ibi, ubi, have regularly [short] i, but sometimes [long]; yet always [long] ibidem, ibique, ubique."
  The bracketed lengths are inferred from the sense; the HTML copy is cut off before §363, so the marks themselves were not seen.
- **Gildersleeve and Lodge**, *Latin Grammar* (3rd ed., 1895) §707 VI A.4, read on the page image (archive.org
  `gildersleeveslat00gild`, leaf n467): exceptions short: *quasĭ, nisĭ, cŭĭ* (when a dissyllable); "i is common in *mihī̆, tibī̆,
  sibī̆, ibī̆, ubī̆*. Observe the compounds: *ibīdem, ibīque, ubīque, ubĭnam, ubĭvīs, ubĭcunque, nēcubĭ, utĭnam, utĭque,
  sīcutĭ*; (but *utī*)."
- **The project's own sources** (`pipeline latin macron`): Gaffiot *ŭtī* (the conjunction), *ĭbīdem*, *ŭbīquĕ*, *ŭtĭquĕ*,
  *ŭtĭnam*; Wiktionary and Macronizer *sīcutī*, *velutī*, *ibīdem*, *ubīque*; no source knows *ibique*.

## Against the settled text (`text/*.usfm`, counted 2026-12-17)

| Word | Settled | The grammars | Recommendation |
|---|---|---|---|
| *mihi, tibi, sibi, ibi, ubi* | short throughout (5,500+), *mihique, tibique, sibique* too | common (A&G, G&L), regularly short (Bennett) | keep: the rule as it is |
| *nisi, quasi* | short (263, 288 and capitals) | short (all three) | add to the list's wording; no change |
| *cui* | unmarked (646) | short when two syllables | add to the wording; no change |
| ***uti*** (= *ut*) | ***utī*** 24× in 11 books | **long: G&L "(but *utī*)"**, set against the short *sīcutĭ*; Gaffiot *ŭtī* | **keep *utī***: the grammar asked for says the opposite of *mihi* here |
| *sicuti* | ***sīcutī*** 55× in 27 books | **short: A&G *sīcutĭ*, G&L *sīcutĭ*** (Wiktionary and Macronizer long) | change to *sīcuti* (the grammars; no verse against them) |
| *veluti* | ***velutī*** 12× in 9 books | not named; long in Vergil, Ovid, Horace, Lucretius (below) | keep *velutī* |
| *ibique* | ***ibique*** 56× in 22 books | **long: G&L *ibīque*, Bennett "always" with *ibidem, ubique*** | change to *ibīque*, if Nathan agrees |
| *ibidem, ubique* | *ibīdem* 19, *ubīque* 24 | long (G&L, Bennett, Gaffiot) | keep |
| *utinam, utique, ubinam, ubivis, ubicumque, alicubi, sicubi, necubi* | short | short (G&L) | keep |
| *mihimet, sibimet* | short | not named | keep |

Deuteronomy 14:16–17's *ībī* is the bird *ībis*, correct. In 2 Maccabees's preview the one *utī* (2:8) is the conjunction.

## Further: Wiktionary's split and the verse itself (Nathan's questions, 2026-12-17)

**Wiktionary** (`uti`, raw wikitext read 2026-12-17) puts the conjunction and the adverb under one etymology. The conjunction's
head is written *utī*; the adverb's is the template `la-adv|uti|-|-`, with no macron filled in. No source is cited for a
difference, and the adverb's senses (how, as, as for example) are the same word as the conjunction. The bare *uti* reads as an
unfilled template, not a reasoned short vowel. Its *sīcutī* and *velutī* are long.

**The verse.** In a dactylic line every foot opens on a long syllable, so a *-ti* that opens a foot before a consonant is long by
nature. Texts from The Latin Library (Lucretius 1–6, *Aeneid* 1–12, *Georgics* 1–4, *Metamorphoses* 1–15, Horace's *Satires*,
*Odes* 1, Catullus), scanned by Claude:
- ***uti*, long, every line checked.** Lucretius uses it about 90 times. Among them: *cērnĕr(e) ŭ | tī vĭdĕ|ā…* (book 1,
  "cernere uti videamur"), *Hūc āc | cēdĭt ŭ | tī sĭnĕ…* ("Huc accedit uti sine"), *nōn ĭt(a) ŭ | tī cōr…*, *fīĕt ŭ | tī cĭbŭs…*,
  *Dēnĭqu(e) ŭ | tī pōs…*. Horace *Sat.* 1: *cēdăt ŭ | tī cōn…*, *fērtŭr ŭ | tī pūl…*, *pāstō|rēm sāl|tārĕt ŭ | tī Cȳ…*. *Odes* 1.23
  "cervus uti" in the Asclepiad's sixth, long, place. Catullus *cārmĭn(a) ŭ | tī pōs…*. No line was found where it scans short.
- ***veluti*, long:** *Āc vĕlŭ | tī māg…* (*Aen.* 1.148), *Īndūm | sānguĭnĕ|ō vĕlŭ | tī vĭŏ…*, *mūgī|tūs vĕlŭ | tī…*; Ovid *vīsā vĕlŭ |
  tī prǣ…*, *nymphē vĕlŭ | tī pēr…*; Horace *hōc vĕlŭ | tī vīr…*. Lucretius's *vel uti* the same: *sēd vĕl ŭ | tī pŭĕ…*.
- ***sicuti***: no dactylic poet in these texts uses it, nor Lucan, Manilius, Juvenal, Martial, Statius's *Thebaid*, Juvencus,
  Sedulius or Prudentius (searched 2026-12-17). The one line found is Plautus, *Rudens* (*quibuscum periit parva Athenis, sicuti
  dixi prius*), a trochaic line with resolutions, which cannot settle a final syllable. So nothing in verse contradicts the
  grammars' *sīcutĭ*; nothing confirms it either in these texts. (The whole corpus does: Ennius, Lucilius and Cicero, below.)
- ***ibique*, long:** Lucretius *cōniēcĭt ĭ | bīquĕ* (line end), *Aen.* *dēfēssŭs ĭ | bīquĕ mĕ…*. ***ubique***, ***ibidem***, long:
  *ātĕr ŭ | bīquĕ crŭ…*, *flūctŭs ĭ | bīdĕm*.
- ***nisi, quasi*, short:** Ovid *nēc quīc|quām nĭsĭ | pōndŭs*, *vērī | quăsĭ | nēscĭă*.

So the verse agrees with Gildersleeve on *utī* and *ibīque*, and goes against both grammars on *veluti* (they do not name it) and
gives nothing on *sicuti*. Allen and Greenough and Gildersleeve mark *sīcutĭ* short with no example; beside the verse's *velutī* and *utī*
it looks odd, but no line contradicts it, and two standard grammars outweigh an analogy.

**Not consulted:** the *Oxford Latin Dictionary* (not online), Lewis and Short (Perseus refused the fetch), the Pedecerto metrical
database (its search is a form, not tried), and Plautus and Terence, whose iambic shortening makes them no witness for a final
syllable.

## Further: newer dictionaries, the whole verse corpus, and confidence (2026-12-17)

**Dictionaries** (Logeion, read 2026-12-17). For *sicuti*: Gaffiot 2016 *sīcŭt et sīcŭtī*, Georges *sīc-ut u. sīc-utī*, Lewis's
Elementary *sīc-ut or sīc-utī*, Pinkster's LaNe *sīc-ut en sīc-utī*; Lewis and Short *sīcŭti* (final syllable unmarked). For
*veluti*: Gaffiot 2016 *vĕlŭt ou vĕlŭtī*, Georges *vel-utī*, Lewis *vel-utī*, LaNe *vel-ut(ī)*. For *uti*: Gaffiot 2016 *ŭtī*,
Georges *utī*, LaNe *utī*. But the dictionaries mark etymological length where usage differs: Gaffiot 2016 and LaNe give *nĭsī* /
*ni-sī* (from *nē sī*), while the verse and all three grammars have *nisĭ*, and the edition writes *nisi*. So a dictionary's
long final *-ī* does not decide a word on its own.

**The whole verse corpus.** Musisque Deoque (mqdq.it, the archive behind Pedecerto, all Latin verse to the Renaissance), searched
for *sicuti* 2026-12-17: ten lines. Every dactylic one has *sicuti* as a dactyl, which needs a short final *-i*:
- Ennius, *Annales* 522 *Sīcŭtĭ | fōrtĭs ĕ|quōs spătĭ|ō…* and 549 *Sīcŭtĭ | sī quĭs fĕ|rāt…*;
- Lucilius 198 *Sīcŭtĭ | cūm prī|mōs fī|cōs…*, 1029 *Sīcŭtĭ | tē quī…*, 1298 *Sīcŭtĭ | mēchănĭ|cī…*;
- Cicero, *Aratea* 131 *Sīcŭtĭ, | cūm coēp|tānt…*;
- *Carmina litteraria* 68 *…cārmĭnă | sīcŭtĭ | sīmplēx* (fifth foot).
Plautus (*Mil.* 727, *Rud.* 1111) cannot decide it; Venantius Fortunatus (*carm. app.* 9, 19) is late and irregular. This is where
the grammars' *sīcutĭ* comes from: the poets who used the word scanned it short. *veluti*, by contrast, is long wherever it was
checked (Vergil, Ovid, Horace, Lucretius's *vel uti*). The two are handled differently because the poets handled them differently:
Ennius, Lucilius and Cicero use *sīcutĭ* only as a dactyl, and the Augustans use *velutī* as an anapaest.

**Confidence.**
- *utī* long: high (Lucretius about 90 times, Horace, Catullus; Gildersleeve "(but *utī*)"; Gaffiot, Georges, LaNe).
- *velutī* long: high (every line checked in four poets; all four dictionaries; no grammar against it).
- *sīcuti* short: high (every classical dactylic line in the corpus; Allen and Greenough, Gildersleeve). Against it only the
  dictionaries' etymological *-ī*, which the *nisī* case shows is not usage.
- *ibīque* long: good (Lucretius, the *Aeneid*, Gildersleeve, Bennett); no dictionary has a separate entry.
- Not seen: the *Oxford Latin Dictionary* (not online), Weiss's and Leumann's historical grammars, de Vaan's etymological
  dictionary.

## Decision

**Decision:** accepted as recommended (Nathan, 2026-12-17: "Yes, as recommended"; decision 141): 1 *utī* kept long; 2 *sīcuti* short, *velutī* kept long; 3 *ibīque* long; 4 the rule rewritten in `brief.md`. Applied below.


1. *uti*: keep *utī* (recommended: Lucretius, Horace and Catullus scan it long, and Gildersleeve §707 says so), or make it short: 
2. *sicuti* short (*sīcuti*, 55 places), as Allen and Greenough and Gildersleeve mark it, with no verse against them; *veluti*
   kept long (*velutī*), which the grammars do not name and the verse scans long (recommended, revised 2026-12-17: Claude had first
   carried *velutī* over to *sicuti* by analogy; Ennius, Lucilius and Cicero scan *sīcutĭ* short, above): 
3. *ibique* long (*ibīque*; 56 places), as Lucretius, Vergil, G&L and Bennett: 
4. The rule's wording in `brief.md` to become: "Final -i short in *mihi, tibi, sibi, ubi, ibi* (and *mihique, tibique, sibique,
   mihimet, sibimet*), *nisi, quasi, cui, sīcuti*, and the compounds *utinam, utique, ubinam, ubivīs, ubicumque, alicubi, sīcubi, nēcubi*;
   long in *utī, velutī, ibīdem, ibīque, ubīque* (Allen and Greenough §604 f, Gildersleeve and Lodge §707, and the verse:
   `data/review/final-i.md`)", adjusted to 1–3: 

Once decided, each change to the settled text gets its own Apply line here, checked by `review check` before it is applied.

## Apply lines (Nathan, 2026-12-17: "Yes, as recommended")

### *sīcutī* → *sīcuti* (decision 2)

**Decision:** accept (Nathan, 2026-12-17: "Yes, as recommended")

1. **Apply:** `1Chr.14.11` la: `sīcutī` → `sīcuti`
2. **Apply:** `1Chr.17.9` la: `sīcutī` → `sīcuti`
3. **Apply:** `1Cor.10.7` la: `sīcutī` → `sīcuti`
4. **Apply:** `1Kgs.8.20` la: `sīcutī` → `sīcuti`
5. **Apply:** `1Kgs.8.56` la: `sīcutī` → `sīcuti`
6. **Apply:** `1Kgs.11.33` la: `sīcutī` → `sīcuti`
7. **Apply:** `1Kgs.13.5` la: `sīcutī` → `sīcuti`
8. **Apply:** `1Kgs.17.13` la: `sīcutī` → `sīcuti`
9. **Apply:** `1Sam.20.13` la: `sīcutī` → `sīcuti`
10. **Apply:** `1Sam.20.25` la: `sīcutī` → `sīcuti`
11. **Apply:** `1Thess.2.11` la: `sīcutī` → `sīcuti`
12. **Apply:** `2Chr.6.10` la: `sīcutī` → `sīcuti`
13. **Apply:** `2Cor.13.2` la: `sīcutī` → `sīcuti`
14. **Apply:** `2Esd.8.48` la: `sīcutī` → `sīcuti`
15. **Apply:** `2Esd.12.50` la: `sīcutī` → `sīcuti`
16. **Apply:** `2Kgs.7.16` la: `sīcutī` → `sīcuti`
17. **Apply:** `2Kgs.11.14` la: `sīcutī` → `sīcuti`
18. **Apply:** `2Kgs.23.21` la: `sīcutī` → `sīcuti`
19. **Apply:** `2Sam.5.20` la: `sīcutī` → `sīcuti`
20. **Apply:** `2Sam.7.10` la: `sīcutī` → `sīcuti`
21. **Apply:** `2Sam.7.15` la: `sīcutī` → `sīcuti`
22. **Apply:** `2Sam.23.6` la: `sīcutī` → `sīcuti`
23. **Apply:** `Acts.7.44` la: `sīcutī` → `sīcuti`
24. **Apply:** `Deut.4.20` la: `sīcutī` → `sīcuti`
25. **Apply:** `Deut.23.23` la: `sīcutī` → `sīcuti`
26. **Apply:** `Deut.26.15` la: `sīcutī` → `sīcuti`
27. **Apply:** `Exod.12.28` la: `sīcutī` → `sīcuti`
28. **Apply:** `Gen.24.51` la: `sīcutī` → `sīcuti`
29. **Apply:** `Heb.7.27` la: `sīcutī` → `sīcuti`
30. **Apply:** `Judg.6.37` la: `sīcutī` → `sīcuti`
31. **Apply:** `Judg.20.39` la: `sīcutī` → `sīcuti`
32. **Apply:** `Jdt.13.2` la: `sīcutī` → `sīcuti`
33. **Apply:** `Jer.31.10` la: `sīcutī` → `sīcuti`
34. **Apply:** `Job.33.6` la: `sīcutī` → `sīcuti`
35. **Apply:** `Joel.1.15` la: `sīcutī` → `sīcuti`
36. **Apply:** `Josh.7.1` la: `sīcutī` → `sīcuti`
37. **Apply:** `Josh.11.12` la: `sīcutī` → `sīcuti`
38. **Apply:** `Josh.14.10` la: `sīcutī` → `sīcuti`
39. **Apply:** `Josh.21.8` la: `sīcutī` → `sīcuti`
40. **Apply:** `Lev.10.18` la: `sīcutī` → `sīcuti`
41. **Apply:** `Mic.7.14` la: `sīcutī` → `sīcuti`
42. **Apply:** `Num.3.16` la: `sīcutī` → `sīcuti`
43. **Apply:** `Num.5.4` la: `sīcutī` → `sīcuti`
44. **Apply:** `Num.8.3` la: `sīcutī` → `sīcuti`
45. **Apply:** `Num.8.22` la: `sīcutī` → `sīcuti`
46. **Apply:** `Num.10.13` la: `sīcutī` → `sīcuti`
47. **Apply:** `Num.14.28` la: `sīcutī` → `sīcuti`
48. **Apply:** `Num.15.14` la: `sīcutī` → `sīcuti`
49. **Apply:** `Num.15.36` la: `sīcutī` → `sīcuti`
50. **Apply:** `Num.20.27` la: `sīcutī` → `sīcuti`
51. **Apply:** `Rom.15.5` la: `sīcutī` → `sīcuti`
52. **Apply:** `Rom.16.2` la: `sīcutī` → `sīcuti`
53. **Apply:** `Rom.11.8` la: `Sīcutī` → `Sīcuti`
54. **Apply:** `Sir.50.7` la: `sīcutī` → `sīcuti`
55. **Apply:** `Zech.14.3` la: `sīcutī` → `sīcuti`

### *ibique* → *ibīque* (decision 3)

**Decision:** accept (Nathan, 2026-12-17: "Yes, as recommended")

56. **Apply:** `1Chr.4.43` la: `ibique` → `ibīque`
57. **Apply:** `1Chr.21.26` la: `ibique` → `ibīque`
58. **Apply:** `1Kgs.7.51` la: `ibique` → `ibīque`
59. **Apply:** `1Kgs.12.32` la: `ibique` → `ibīque`
60. **Apply:** `1Kgs.13.25` la: `ibique` → `ibīque`
61. **Apply:** `1Kgs.17.8` la: `ibique` → `ibīque`
62. **Apply:** `1Kgs.18.40` la: `ibique` → `ibīque`
63. **Apply:** `1Kgs.20.38` la: `ibique` → `ibīque`
64. **Apply:** `1Kgs.22.37` la: `ibique` → `ibīque`
65. **Apply:** `1Kgs.19.3` la: `Ibique` → `Ibīque`
66. **Apply:** `1Sam.6.14` la: `ibique` → `ibīque`
67. **Apply:** `1Sam.14.34` la: `ibique` → `ibīque`
68. **Apply:** `2Chr.28.18` la: `ibique` → `ibīque`
69. **Apply:** `2Esd.14.37` la: `ibique` → `ibīque`
70. **Apply:** `2Esd.13.58` la: `Ibique` → `Ibīque`
71. **Apply:** `2Kgs.4.10` la: `ibique` → `ibīque`
72. **Apply:** `2Kgs.8.2` la: `ibique` → `ibīque`
73. **Apply:** `2Kgs.9.27` la: `ibique` → `ibīque`
74. **Apply:** `2Kgs.11.16` la: `ibique` → `ibīque`
75. **Apply:** `2Sam.13.38` la: `ibique` → `ibīque`
76. **Apply:** `2Sam.15.29` la: `ibique` → `ibīque`
77. **Apply:** `Deut.28.64` la: `ibique` → `ibīque`
78. **Apply:** `Ezra.8.32` la: `ibique` → `ibīque`
79. **Apply:** `Gen.2.15` la: `ibique` → `ibīque`
80. **Apply:** `Gen.4.8` la: `ibique` → `ibīque`
81. **Apply:** `Gen.11.31` la: `ibique` → `ibīque`
82. **Apply:** `Gen.12.8` la: `ibique` → `ibīque`
83. **Apply:** `Gen.13.4` la: `ibique` → `ibīque`
84. **Apply:** `Gen.13.18` la: `ibique` → `ibīque`
85. **Apply:** `Gen.21.14` la: `ibique` → `ibīque`
86. **Apply:** `Gen.22.19` la: `ibique` → `ibīque`
87. **Apply:** `Gen.38.11` la: `ibique` → `ibīque`
88. **Apply:** `Gen.35.7` la: `Ibique` → `Ibīque`
89. **Apply:** `Judg.1.16` la: `ibique` → `ibīque`
90. **Apply:** `Judg.14.1` la: `ibique` → `ibīque`
91. **Apply:** `Judg.15.8` la: `ibique` → `ibīque`
92. **Apply:** `Jer.20.6` la: `ibique` → `ibīque`
93. **Apply:** `Jer.27.22` la: `ibique` → `ibīque`
94. **Apply:** `Jer.41.17` la: `ibique` → `ibīque`
95. **Apply:** `John.10.40` la: `ibique` → `ibīque`
96. **Apply:** `Josh.2.16` la: `ibique` → `ibīque`
97. **Apply:** `Josh.3.1` la: `ibique` → `ibīque`
98. **Apply:** `Lev.4.12` la: `ibique` → `ibīque`
99. **Apply:** `Matt.2.15` la: `ibique` → `ibīque`
100. **Apply:** `Matt.21.17` la: `ibique` → `ibīque`
101. **Apply:** `Mark.1.13` la: `ibique` → `ibīque`
102. **Apply:** `Num.20.1` la: `ibique` → `ibīque`
103. **Apply:** `Num.20.15` la: `ibique` → `ibīque`
104. **Apply:** `Num.33.9` la: `ibique` → `ibīque`
105. **Apply:** `Num.33.38` la: `ibique` → `ibīque`
106. **Apply:** `Ps.107.36` la: `ibique` → `ibīque`
107. **Apply:** `Ruth.1.2` la: `ibique` → `ibīque`
108. **Apply:** `Ruth.1.17` la: `ibique` → `ibīque`
109. **Apply:** `Ruth.4.1` la: `ibique` → `ibīque`
110. **Apply:** `Sir.0.8` la: `ibique` → `ibīque`
111. **Apply:** `Tob.7.19` la: `ibique` → `ibīque`
