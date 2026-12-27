# Speech tags in parentheses: quotation marks instead

**Amended 2026-12-27** (decision 161, `oracle-quotes.md`): a tag inside God's own message now closes and reopens the
quotation, instead of standing between commas; done in all the prophets (decision 162).

Proposed 2026-12-09, from Nathan's spot check of Ezekiel 37:4 (*“Vāticināre, (inquit mihi,) ad hæc ossa…”*). 1738
sets a speech tag inside a quotation in parentheses (`text/orig/EZK.usfm`: *vaticinare,(inquit mihi,) ad hæc ossa*),
and the edited text kept them, though its quotation marks now do that work. Where 1738 has no parentheses the edited
text already closes and reopens the quotation (Ezekiel 37:3, 37:9). The printed text (`text/orig/`) keeps its
parentheses.

`text/*.usfm` has 83 parentheses holding *inquit*, *inquam*, *ait* or *inquiunt*: 79 are proposed below and 4 kept.
How each is changed depends on who is speaking:

- a narrator's tag inside quoted words: the quotation closes before the tag and reopens after it;
- the speaker's own words (Jesus's *inquam vōbīs*, or *inquit Jōva* inside God's message): commas, the quotation
  running on, as modern Bibles keep "declares the LORD" inside the quotation marks;
- unquoted prophecy: commas.

Each item is one tag in one verse (two items reopen a quotation in the next verse too); every word stays as it is,
only the parentheses and quotation marks move. `python -m pipeline review check` passes on all. Ezekiel 37:4's
message to the bones (*ō ārida ossa, audīte dicta Jōvæ*) stays unquoted, like 37:9 and 37:12's: how the
messages inside God's speech are marked belongs to the punctuation plan, not to this file.

## A narrator's tag inside the quotation: close and reopen it (31)

The narrator names the speaker in the middle of the quoted words, so the quotation closes before the tag and reopens after it, as the edition already does where 1738 prints no parentheses (Ezekiel 37:3 *“Domine Jōva,” inquam, “tū id scīs?”*, 37:9). The tag keeps its words and order; a lowercase word stays lowercase after the reopened mark, since the sentence goes on.

**Decision:** accept all (Nathan, 2026-12-09: "Apply both")

1. *(inquit mihi,)*
   **Apply:** `Amos.8.2` la: `meīs, (inquit mihi,) quem` → `meīs,” inquit mihi, “quem`
2. *(inquit cōntiōnātor,)*
   **Apply:** `Eccl.7.27` la: `invēnerim, (inquit cōntiōnātor,) per` → `invēnerim,” inquit cōntiōnātor, “per`
3. *(inquit cōntiōnātor)*
   **Apply:** `Eccl.12.8` la: `“Vāna vānitās (inquit cōntiōnātor) \q2 omnia` → `“Vāna vānitās,” inquit cōntiōnātor, \q2 “omnia`
4. *(inquit Āmānī,)*
   **Apply:** `Esth.6.10` la: `“Cape, (inquit Āmānī,) properē` → `“Cape,” inquit Āmānī, “properē`
5. *(inquit Estēra,)*
   **Apply:** `Esth.7.6` la: `est, (inquit Estēra,) cōnscelerātus` → `est,” inquit Estēra, “cōnscelerātus`
6. *(inquit ille, mē adloquēns,)*
   **Apply:** `Ezek.3.10` la: `Homō, (inquit ille, mē adloquēns,) quidquid` → `Homō,” inquit ille, mē adloquēns, “quidquid`
7. *(inquit,)*
   **Apply:** `Ezek.8.12` la: `homō, (inquit,) quid` → `homō,” inquit, “quid`
8. *(inquit iīs,)*
   **Apply:** `Ezek.9.7` la: `ædem, (inquit iīs,) et` → `ædem,” inquit iīs, “et`
9. *(inquit ille, mē adloquēns,)*
   **Apply:** `Ezek.11.5` la: `“Dīc: (inquit ille, mē adloquēns,) sīc dīcit Jōva”:` → `“Dīc,” inquit ille, mē adloquēns, “sīc dīcit Jōva”:`
10. *(inquit, adloquēns mē, Jōva,)* The quotation ran on into the next verse inside the parentheses, so it reopens there.
   **Apply:** `Ezek.21.18` la: `homō, (inquit, adloquēns mē, Jōva,)` → `homō,” inquit, adloquēns mē, Jōva,`
   **Apply:** `Ezek.21.19` la: `\v 19 pōne` → `\v 19 “pōne`
11. *(inquit mihi,)*
   **Apply:** `Ezek.37.4` la: `“Vāticināre, (inquit mihi,) ad` → `“Vāticināre,” inquit mihi, “ad`
12. *(inquit,)*
   **Apply:** `Jer.1.7` la: `dīxerīs, (inquit,) \q2 tē` → `dīxerīs,” inquit, \q2 “tē`
13. *(inquit Jōva mihi,)*
   **Apply:** `Jer.3.11` la: `vērō, (inquit Jōva mihi,) jūstiōrem` → `vērō,” inquit Jōva mihi, “jūstiōrem`
14. *(inquam,)*
   **Apply:** `Jer.4.10` la: `Jōva, (inquam,) ergō` → `Jōva,” inquam, “ergō`
15. *(inquit mē adloquēns,)*
   **Apply:** `Jer.11.6` la: `“Prōnūntiā, (inquit mē adloquēns,) hæc` → `“Prōnūntiā,” inquit mē adloquēns, “hæc`
16. *(inquit adloquēns mē Jōva,)*
   **Apply:** `Jer.11.9` la: `est, (inquit adloquēns mē Jōva,) in` → `est,” inquit adloquēns mē Jōva, “in`
17. *(inquit,)*
   **Apply:** `Jer.13.9` la: `Jōva, (inquit,) sīc` → `Jōva,” inquit, “sīc`
18. *(inquit mihi,)*
   **Apply:** `Jer.14.14` la: `vātēs, (inquit mihi,) nōn` → `vātēs,” inquit mihi, “nōn`
19. *(inquiunt omnēs, quī mihi pācātī sunt, \q2 meam aucupantēs ruīnam,)*
   **Apply:** `Jer.20.10` la: `accūsēmus, \q1 (inquiunt omnēs, quī mihi pācātī sunt, \q2 meam aucupantēs ruīnam,) \q1 sī forte` → `accūsēmus,” \q1 inquiunt omnēs, quī mihi pācātī sunt, \q2 meam aucupantēs ruīnam, \q1 “sī forte`
20. *(inquam ego,)*
   **Apply:** `Jer.24.3` la: `“Fīcūs, (inquam ego,) quārum` → `“Fīcūs,” inquam ego, “quārum`
21. *(inquit Jēremīās,)*
   **Apply:** `Jer.32.6` la: `“Igitur, (inquit Jēremīās,) Jōva` → `“Igitur,” inquit Jēremīās, “Jōva`
22. *(inquiunt, Jēremīam adloquentēs,)*
   **Apply:** `Jer.42.5` la: `estō, (inquiunt, Jēremīam adloquentēs,) nōs,` → `estō,” inquiunt, Jēremīam adloquentēs, “nōs,`
23. *(inquit, omnem populum omnēsque fēminās adloquēns Jēremīās,)*
   **Apply:** `Jer.44.24` la: `dictum, (inquit, omnem populum omnēsque fēminās adloquēns Jēremīās,) quīcumque` → `dictum,” inquit, omnem populum omnēsque fēminās adloquēns Jēremīās, “quīcumque`
24. *(inquit Satanī,)*
   **Apply:** `Job.1.8` la: `animadvertistī, (inquit Satanī,) Jōbum` → `animadvertistī,” inquit Satanī, “Jōbum`
25. *(inquit Jōnæ,)*
   **Apply:** `Jonah.4.9` la: `rēctē, (inquit Jōnæ,) propter` → `rēctē,” inquit Jōnæ, “propter`
26. *(inquit ille,)*
   **Apply:** `Jonah.4.9` la: `“Rēctē, (inquit ille,) īrāscor,` → `“Rēctē,” inquit ille, “īrāscor,`
27. *(inquit animus meus,)*
   **Apply:** `Lam.3.24` la: `est, (inquit animus meus,) \q2 ideōque` → `est,” inquit animus meus, \q2 “ideōque`
28. *(inquit iīs.)* The quotation ran on into the next verse inside the parentheses, so it reopens there.
   **Apply:** `Prov.9.4` la: `āmentēs adeste (inquit iīs.)` → `āmentēs adeste,” inquit iīs.`
   **Apply:** `Prov.9.5` la: `\v 5 Vēsciminī` → `\v 5 “Vēsciminī`
29. *(inquiunt multī)*
   **Apply:** `Ps.4.6` la: `bona?” (inquiunt multī) \q2 Conlūstrā` → `bona?” inquiunt multī. \q2 Conlūstrā`
30. *(inquit)*
   **Apply:** `Ps.68.22` la: `“Dominum (inquit) ex` → `“Dominum,” inquit, “ex`
31. *(inquit adloquēns mē meus amīcus)*
   **Apply:** `Song.2.10` la: `mea, (inquit adloquēns mē meus amīcus) \q2 fōrmōsa` → `mea,” inquit adloquēns mē meus amīcus, \q2 “fōrmōsa`

## The speaker's own *inquam*: commas (3)

Jesus's *inquam vōbīs* (“I tell you”) is part of what he says, not the narrator's tag, so the quotation does not break: the parentheses become commas.

**Decision:** accept all (Nathan, 2026-12-09: "Apply both")

32. *(inquam vōbīs)*
   **Apply:** `Luke.12.51` la: `Nēquāquam (inquam vōbīs) sed` → `Nēquāquam, inquam vōbīs, sed`
33. *(inquam ego tibi)*
   **Apply:** `Matt.5.26` la: `Profectō (inquam ego tibi) nōn` → `Profectō, inquam ego tibi, nōn`
34. *(inquam ego vōbīs)*
   **Apply:** `Matt.6.25` la: `rem (inquam ego vōbīs) nē` → `rem, inquam ego vōbīs, nē`

## *inquit Jōva* inside God's own words: commas (19)

The formula (Hebrew *nəʾum YHWH*, “declares the LORD”) belongs to the oracle God is speaking: modern Bibles keep it inside the quotation marks. The parentheses become commas and the quotation, if any, runs on (Jeremiah 16:11–16 is a message the edition leaves unquoted inside God's speech).

**Decision:** accept all (Nathan, 2026-12-09: "Apply both")

35. *(inquit Jōva,)*
   **Apply:** `Ezek.4.13` la: `Isrāēlītæ, (inquit Jōva,) pānem` → `Isrāēlītæ, inquit Jōva, pānem`
36. *(inquit Jōva,)*
   **Apply:** `Jer.1.19` la: `adsum, (inquit Jōva,) tuī` → `adsum, inquit Jōva, tuī`
37. *(inquit Jōva,)*
   **Apply:** `Jer.13.11` la: `domum, (inquit Jōva,) ut` → `domum, inquit Jōva, ut`
38. *(inquit Jōva,)*
   **Apply:** `Jer.13.14` la: `līberōs, (inquit Jōva,) nihil` → `līberōs, inquit Jōva, nihil`
39. *(inquit Jōva,)*
   **Apply:** `Jer.16.5` la: `hominibus, (inquit Jōva,) clēmentiam` → `hominibus, inquit Jōva, clēmentiam`
40. *(inquit Jōva,)*
   **Apply:** `Jer.16.11` la: `mē (inquit Jōva,) deōs` → `mē, inquit Jōva, deōs`
41. *(inquit Jōva,)*
   **Apply:** `Jer.16.14` la: `est, (inquit Jōva,) ut` → `est, inquit Jōva, ut`
42. *(inquit Jōva,)*
   **Apply:** `Jer.16.16` la: `piscātōribus, (inquit Jōva,) ut` → `piscātōribus, inquit Jōva, ut`
43. *(inquit Jōva,)*
   **Apply:** `Jer.21.7` la: `Deinde, (inquit Jōva,) Sedecīam` → `Deinde, inquit Jōva, Sedecīam`
44. *(inquit Jōva,)*
   **Apply:** `Jer.24.8` la: `reddam, (inquit Jōva,) Sedecīam` → `reddam, inquit Jōva, Sedecīam`
45. *(inquit Jōva,)*
   **Apply:** `Jer.25.12` la: `illam, (inquit Jōva,) eōrum` → `illam, inquit Jōva, eōrum`
46. *(inquit Jōva,)*
   **Apply:** `Jer.27.15` la: `mīsī, (inquit Jōva,) sed` → `mīsī, inquit Jōva, sed`
47. *(inquit Jōva,)*
   **Apply:** `Jer.27.22` la: `ea, (inquit Jōva,) in` → `ea, inquit Jōva, in`
48. *(inquit Jōva,)*
   **Apply:** `Jer.29.10` la: `septuāgintā, (inquit Jōva,) ego` → `septuāgintā, inquit Jōva, ego`
49. *(inquit Jōva,)*
   **Apply:** `Jer.29.11` la: `cōgitātiōnēs, (inquit Jōva,) amīcās` → `cōgitātiōnēs, inquit Jōva, amīcās`
50. *(inquit Jōva,)*
   **Apply:** `Jer.29.14` la: `vōbīs, (inquit Jōva,) revocābō` → `vōbīs, inquit Jōva, revocābō`
51. *(inquit Jōva,)*
   **Apply:** `Jer.29.14` la: `colligam, (inquit Jōva,) et` → `colligam, inquit Jōva, et`
52. *(inquit Jōva,)*
   **Apply:** `Jer.44.26` la: `jūrō, (inquit Jōva,) nōn` → `jūrō, inquit Jōva, nōn`
53. *(inquit Jōva)*
   **Apply:** `Num.14.28` la: `vīvam (inquit Jōva) ut` → `vīvam, inquit Jōva, ut`

## Tags in prophecy printed without quotation marks: commas (26)

These oracles have no quotation marks around them, so there is nothing to close: the parentheses become commas.

**Decision:** accept all (Nathan, 2026-12-09: "Apply both")

54. *(inquit Jōva,)*
   **Apply:** `Amos.9.13` la: `est, (inquit Jōva,) \q2 ut` → `est, inquit Jōva, \q2 ut`
55. *(inquit Dominus Jōva,)*
   **Apply:** `Ezek.25.13` la: `causam, (inquit Dominus Jōva,) ego` → `causam, inquit Dominus Jōva, ego`
56. *(inquit Dominus Jōva,)*
   **Apply:** `Ezek.38.10` la: `tempore, (inquit Dominus Jōva,) tū` → `tempore, inquit Dominus Jōva, tū`
57. *(inquit Jōva,)*
   **Apply:** `Hos.2.16` la: `tempore, (inquit Jōva,) \q2 tū` → `tempore, inquit Jōva, \q2 tū`
58. *(inquit armipotēns Jōva,)*
   **Apply:** `Isa.14.22` la: `cōnsurgam, \q2 (inquit armipotēns Jōva,) \q1 Babylōnisque` → `cōnsurgam, \q2 inquit armipotēns Jōva, \q1 Babylōnisque`
59. *(inquit Jōva,)*
   **Apply:** `Isa.14.22` la: `exscindam, \q2 (inquit Jōva,)` → `exscindam, \q2 inquit Jōva,`
60. *(inquit armipotēns Jōva,)*
   **Apply:** `Isa.22.25` la: `Tunc, (inquit armipotēns Jōva,) refīxus` → `Tunc, inquit armipotēns Jōva, refīxus`
61. *(inquit Jōva,)*
   **Apply:** `Isa.30.1` la: `dēgenerēs, \q2 (inquit Jōva,) \q1 quī` → `dēgenerēs, \q2 inquit Jōva, \q1 quī`
62. *(ait Jōva,)*
   **Apply:** `Isa.59.21` la: `nepōtum, (ait Jōva,) hinc` → `nepōtum, ait Jōva, hinc`
63. *(inquit Jōva,)*
   **Apply:** `Isa.66.20` la: `Hierosolymam, (inquit Jōva,) quemadmodum` → `Hierosolymam, inquit Jōva, quemadmodum`
64. *(inquit Jōva,)*
   **Apply:** `Jer.2.9` la: `vōbīscum, \q2 (inquit Jōva,) \q1 et` → `vōbīscum, \q2 inquit Jōva, \q1 et`
65. *(inquit Jōva,)*
   **Apply:** `Jer.3.12` la: `clēmēns, (inquit Jōva,) \q2 nōn` → `clēmēns, inquit Jōva, \q2 nōn`
66. *(inquit Jōva,)*
   **Apply:** `Jer.3.16` la: `terrā, (inquit Jōva,) nōn` → `terrā, inquit Jōva, nōn`
67. *(inquit Jōva,)*
   **Apply:** `Jer.4.1` la: `Isrāēlīta, (inquit Jōva,) \q2 ad` → `Isrāēlīta, inquit Jōva, \q2 ad`
68. *(inquit Jōva,)*
   **Apply:** `Jer.4.9` la: `tempore, (inquit Jōva,) \q2 et` → `tempore, inquit Jōva, \q2 et`
69. *(inquit Jōva,)*
   **Apply:** `Jer.5.18` la: `vōs, (inquit Jōva,) ad` → `vōs, inquit Jōva, ad`
70. *(inquit Jōva,)*
   **Apply:** `Jer.7.19` la: `inrītent, (inquit Jōva,) ac` → `inrītent, inquit Jōva, ac`
71. *(inquit Jōva,)*
   **Apply:** `Jer.8.1` la: `tempore, (inquit Jōva,) extrahentur` → `tempore, inquit Jōva, extrahentur`
72. *(inquit Jōva,)*
   **Apply:** `Jer.15.6` la: `mē, (inquit Jōva,) \q2 retrō` → `mē, inquit Jōva, \q2 retrō`
73. *(inquit Jōva,)*
   **Apply:** `Jer.17.24` la: `obœdīveritis, (inquit Jōva,) ut` → `obœdīveritis, inquit Jōva, ut`
74. *(inquit Jōva,)*
   **Apply:** `Jer.21.14` la: `animadvertam, \q2 (inquit Jōva,) \q1 et` → `animadvertam, \q2 inquit Jōva, \q1 et`
75. *(inquit Jōva,)*
   **Apply:** `Jer.23.30` la: `vātibus, (inquit Jōva,) quī` → `vātibus, inquit Jōva, quī`
76. *(inquit Jōva,)*
   **Apply:** `Jer.48.30` la: `nōvī, (inquit Jōva,) tam` → `nōvī, inquit Jōva, tam`
77. *(inquit Jōva,)*
   **Apply:** `Jer.48.35` la: `Mōabītīs, (inquit Jōva,) \q1 immolantēs` → `Mōabītīs, inquit Jōva, \q1 immolantēs`
78. *(inquit Jōva,)*
   **Apply:** `Jer.49.31` la: `dēgentem, \q2 (inquit Jōva,) \q1 seorsum` → `dēgentem, \q2 inquit Jōva, \q1 seorsum`
79. *(inquit Jōva,)*
   **Apply:** `Jer.50.20` la: `tempore, \q2 (inquit Jōva,) \q1 quæsīta` → `tempore, \q2 inquit Jōva, \q1 quæsīta`

## Kept: parentheses that hold more than a tag (4)

No change proposed; listed so the count adds up.

- `Ezek.16.23`: *(hei, hei tibi, inquit Dominus Jōva,)*: an exclamation set into the sentence, not a speech tag; the parentheses show it (the Hebrew is a parenthesis too: "woe, woe to you, declares the Lord GOD").
- `Ezek.43.19`: *(quī, Sadōcī sēmine prōgnātī, accēdunt ad mē, inquit Dominus Jōva, ut mihi ministrent,)*: a whole relative clause with the formula inside it; without the parentheses the sentence loses its thread.
- `Jer.9.22`: *(sīc, inquit Jōva, loquere,)*: a command to the prophet set into the oracle, not a tag; it stays an aside.
- `Mark.5.41`: *(quæ verba sīc sonant: “Puella, inquam tibi, surge.”)*: Mark's translation of *Talitha cumī*, an aside; *inquam* here is Jesus's own word.
