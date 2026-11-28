# Fixes to settled books, found while making 2 Chronicles

Found 2026-11-26 by 2 Chronicles' phase 2 readers (`2chr1-36-phase2/r2.md`, `r3.md`, `r4.md`, `r5.md`), each checked by
Claude in `text/*.usfm` and against `python -m pipeline latin macron`. Settled chapters are never rewritten by code
except to apply accepted proposals: these wait for Nathan's **Decision**, then `python -m pipeline review apply` and
`python -m pipeline gold` for the books touched. (`review check` passes on every Apply line below.)

## 1. *sōlum* "ground" → *solum* (Num 22:5, 22:10, 32:1)

*terræ sōlum*, "the face (ground) of the earth": the noun *sŏlum*, short *o* (Gaffiot's first headword *sŏlum, ī*;
Whitaker's *solum* noun "ground, soil"); *sōlum* is the adverb "only" and *sōlus*. The edition writes the noun unmarked:
2 Chronicles 7:3 (reader r2) and Genesis 6:7 *dē terræ solō*. Reader r2.

**Decision:** accept (Nathan, 2026-11-28: "None, go ahead", after Claude's walk-through of the questions and its revision after the pull of the other workstation's 2026-11-28 work)

1. **Num 22:5**
    **Apply:** `Num.22.5` la: `terræ sōlum operīrent` → `terræ solum operīrent`
2. **Num 22:10**
    **Apply:** `Num.22.10` la: `terræ sōlum operiat` → `terræ solum operiat`
3. **Num 32:1**
    **Apply:** `Num.32.1` la: `terræ sōlum esse` → `terræ solum esse`

## 2. *arōmatis* → *arōmatīs* (Mark 16:1)

*ēmptīs arōmatis*, "having bought spices": an ablative plural with *ēmptīs* (the *-īs* of *arōma*'s second-declension
plural, as 2 Chronicles 9:9 *arōmatīs* and 16:14 *arōmatīs et unguentīs*); the settled text's *arōmatis* reads as the
genitive singular. Reader r3.

**Decision:** accept (Nathan, 2026-11-28: "None, go ahead", after Claude's walk-through of the questions and its revision after the pull of the other workstation's 2026-11-28 work)

1. **Mark 16:1**
    **Apply:** `Mark.16.1` la: `ēmptīs arōmatis, ut` → `ēmptīs arōmatīs, ut`

## 3. *manēs* → *mānēs* (2 Kgs 14:29)

*ad manēs majōrum suōrum … concessit*, "went to the shades of his fathers": *mānēs*, the spirits of the dead (Gaffiot
*Mānēs, ium*; Whitaker *mānēs*); *manēs* is the verb *maneō*. Reader r4.

**Decision:** accept (Nathan, 2026-11-28: "None, go ahead", after Claude's walk-through of the questions and its revision after the pull of the other workstation's 2026-11-28 work)

1. **2 Kgs 14:29**
    **Apply:** `2Kgs.14.29` la: `ad manēs majōrum` → `ad mānēs majōrum`

## 4. *utī* "to use" → *ūtī* (1 Kgs 22:4, 2 Sam 1:14, Gen 24:14)

Each is the infinitive of *ūtor* (long *u*; Whitaker *ūtī* ← *ūtor*), not the conjunction *utī* "as, that", which the
edition writes short (Lev 4:20 … ). 2 Chronicles 18:3, the same words as 1 Kgs 22:4, has *ūtī* (reader r5).

**Decision:** accept (Nathan, 2026-11-28: "None, go ahead", after Claude's walk-through of the questions and its revision after the pull of the other workstation's 2026-11-28 work)

1. **1 Kgs 22:4** *perinde ac tuīs, utī*: "use me and mine as your own".
    **Apply:** `1Kgs.22.4` la: `perinde ac tuīs, utī.` → `perinde ac tuīs, ūtī.`
2. **2 Sam 1:14** *istā manū utī ad Jōvæ ūnctum perdendum*: "to use that hand to destroy the LORD's anointed".
    **Apply:** `2Sam.1.14` la: `istā manū utī ad` → `istā manū ūtī ad`
3. **Gen 24:14** *tē in erum meum benignitāte utī*: "that you have shown (used) kindness to my master".
    **Apply:** `Gen.24.14` la: `benignitāte utī.` → `benignitāte ūtī.`

## 5. *Obœdī* → *Obedī*, the name (Judg 9:26, 9:28, 9:31)

Gaal son of Ebed (עֶבֶד): 1738 prints *Obedi* (`text/orig/JDG.usfm`), and the approved stem rule *obedi → oboedi*
(decision 42, meant for *obœdiō*) respelled the name *Obœdī*. Ebed's two segols give no long vowel, so *Obedī*.
2 Chronicles meets the same rule at 15:1, 15:8 (Oded) and 23:1 (Obed); how to keep the rule off the name is
`2chr1-36-edition.md`'s question (names reader, `2chr1-36-phase2/names.md` hard call 1).

**Decision:** accept (Nathan, 2026-11-28: "None, go ahead", after Claude's walk-through of the questions and its revision after the pull of the other workstation's 2026-11-28 work)

1. **Judg 9:26, 9:28, 9:31**
    **Apply:** `Judg.9.26` la: `Gaale Obœdī fīliō` → `Gaale Obedī fīliō`
    **Apply:** `Judg.9.28` la: `Gaal Obœdī fīlius` → `Gaal Obedī fīlius`
    **Apply:** `Judg.9.31` la: `Gaalem Obœdī fīlium` → `Gaalem Obedī fīlium`

## 6. *Michāēl* → *Michaēl* (Jude 9, Rev 12:7); *Corānāque* → *Cōranāque* (Jude 11)

Gaffiot *Michăēl, ēlis*; the settled *Michaēlis* (Num 13:13) and 2 Chronicles' *Michaēlem* (21:2) have the short *a*.
Korah (קֹרַח, holem) is *Cōr-* in the Old Testament (*Cōra, Cōram, Cōranæ* Exod 6:24, 2 Chronicles' *Cōranīs* 20:19);
Jude's adjective has the *o* unmarked and the *a* long. Low priority (names reader, `names.md` § Noticed).

**Decision:** withdrawn (Claude, 2026-11-28): decision 88's name unification, pulled 2026-11-28, made *Michāēl* (long *ā*, with 1 Chronicles) and *Cōrānāque* (the *-ānus* rule) the edition's forms in Jude and Revelation.

1. **Jude 9, Rev 12:7**
    **Apply:** `Jude.1.9` la: `Michāēl` → `Michaēl`
    **Apply:** `Rev.12.7` la: `prælium, Michāēl et` → `prælium, Michaēl et`
2. **Jude 11**
    **Apply:** `Jude.1.11` la: `prōflīgātī sunt, Corānāque` → `prōflīgātī sunt, Cōranāque`

## 7. *ēducat* "lead out" → *ēdūcat* (1 Kgs 22:34, Num 27:17)

*ēdūcō* (third conjugation, "lead out"), not *ēducō* "bring up, rear" (Whitaker gives both); 2 Chronicles 18:33, the same
words as 1 Kgs 22:34, is *ēdūcat* (proofreader p2), and Num 27:17 pairs it with *redūcat*.

**Decision:** accept (Nathan, 2026-11-28: "None, go ahead", after Claude's walk-through of the questions and its revision after the pull of the other workstation's 2026-11-28 work)

1. **1 Kgs 22:34** *sēque vulnere affectum ex aciē ēducat*: "carry me out of the battle".
    **Apply:** `1Kgs.22.34` la: `ex aciē ēducat.` → `ex aciē ēdūcat.`
2. **Num 27:17** *quī et ēducat et redūcat*: "who may lead them out and bring them in".
    **Apply:** `Num.27.17` la: `quī et ēducat et redūcat` → `quī et ēdūcat et redūcat`

## 8. The ablative *hoc* → *hōc* (10 places)

The edition marks the ablative *hōc* (forms rows in 17 books; the settled *hōc modō* 5 times, *hōc pactō* twice); these
ten were left unmarked, each an ablative with its noun (proofreader p4; each checked by Claude in `text/`). p4 also named
1 Sam 17:30 and 2 Sam 18:14, where Claude found no *hoc*: not proposed.

**Decision:** accept (Nathan, 2026-11-28: "None, go ahead", after Claude's walk-through of the questions and its revision after the pull of the other workstation's 2026-11-28 work)

1. **Gen.20.11**
    **Apply:** `Gen.20.11` la: `forte nūlla hoc in locō` → `forte nūlla hōc in locō`
2. **Deut.28.58**
    **Apply:** `Deut.28.58` la: `in hoc librō scrīptīs` → `in hōc librō scrīptīs`
3. **Deut.29.2**
    **Apply:** `Deut.29.2` la: `verba fēcit hoc modō` → `verba fēcit hōc modō`
4. **Deut.29.27**
    **Apply:** `Deut.29.27` la: `scrīptās in hoc librō` → `scrīptās in hōc librō`
5. **Josh.22.3**
    **Apply:** `Josh.22.3` la: `vestrōs hoc tantō tempore` → `vestrōs hōc tantō tempore`
6. **1Sam.9.6**
    **Apply:** `1Sam.9.6` la: `Est in hoc oppidō` → `Est in hōc oppidō`
7. **1Sam.12.8**
    **Apply:** `1Sam.12.8` la: `in hoc locō collocārunt` → `in hōc locō collocārunt`
8. **2Kgs.3.16**
    **Apply:** `2Kgs.3.16` la: `in hoc alveō frequentēs` → `in hōc alveō frequentēs`
9. **2Kgs.9.26**
    **Apply:** `2Kgs.9.26` la: `in Achābum hoc ipsō` → `in Achābum hōc ipsō`
10. **Acts.26.26**
    **Apply:** `Acts.26.26` la: `Nec enim hoc in angulō` → `Nec enim hōc in angulō`

## 9. *negligētis* → *neglegētis* (Josh 18:3)

Decision 42's *neglegō* (the rules *negligere → neglegere* and the rest); Joshua's one *neglig-* left (proofreader p4).

**Decision:** accept (Nathan, 2026-11-28: "None, go ahead", after Claude's walk-through of the questions and its revision after the pull of the other workstation's 2026-11-28 work)

1. **Josh 18:3**
    **Apply:** `Josh.18.3` la: `Quō usque negligētis` → `Quō usque neglegētis`

## 10. *platēa* → *platea* (Matt 6:5, 12:19; Luke 13:26)

Gaffiot *plătĕa*, with a short *e*; 2 Chronicles' 29:4 *plateā* and 32:6 *plateam* follow it (`2chr1-36-edition.md`
point 9). The Gospels' three words marked the *e* long.

**Decision:** accept (Nathan, 2026-11-28, "None, go ahead": `2chr1-36-edition.md` point 9)

1. **Matt 6:5**
    **Apply:** `Matt.6.5` la: `et platēārum angiportīs` → `et plateārum angiportīs`
2. **Matt 12:19**
    **Apply:** `Matt.12.19` la: `per platēās audiet` → `per plateās audiet`
3. **Luke 13:26**
    **Apply:** `Luke.13.26` la: `nostrīs platēīs docuistī` → `nostrīs plateīs docuistī`

## 11. *vāllō*, *circumvāllō* → *vallō*, *circumvallō* (2 Kgs 11:8, 25:1; Luke 19:43)

Gaffiot *vallum*, *vallō*, *circumvallō*, the *a* short by nature (long only by position); 2 Chr 23:7 *circumvallābunt*
follows it (`2chr1-36-edition.md` point 9).

**Decision:** accept (Nathan, 2026-11-28: 2 Kgs 11:8 and Luke 19:43 by "None, go ahead", `2chr1-36-edition.md` point 9; 2 Kgs 25:1, which the walk-through had not named and Claude applied with them, confirmed afterwards: "Gaffiot says that the a in vallum is short")

1. **2 Kgs 11:8**
    **Apply:** `2Kgs.11.8` la: `undique circumvāllābitis` → `undique circumvallābitis`
2. **2 Kgs 25:1**
    **Apply:** `2Kgs.25.1` la: `positīs, vāllō cīnxit` → `positīs, vallō cīnxit`
3. **Luke 19:43**
    **Apply:** `Luke.19.43` la: `hostēs vāllō circumdabunt` → `hostēs vallō circumdabunt`
