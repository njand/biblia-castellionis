# 2 Maccabees: fixes to the edited draft (2026-12-17)

Fixes to the edited draft (`text/draft/2MA.usfm`) where 1738's printed text (decision 58; `text/orig/2MA.usfm`, not touched) keeps
something the edited text should not: a misprint, a word the read lines split at a line end, a verse number the margin left out.
Each checked by Claude in the read lines (`data/witnesses/read-1738/2Macc1-15.tsv`) and in 1750 (`sources/archive/1750/text.txt`,
line numbers given), which prints 2 Maccabees line for line with the same margin numbers.

**Decision:** applied to the draft by Claude (not settled; the edition summary lists them for Nathan).

## Numbering

1. **7:7** numbered at *Hoc pacto quum primus occubuisset*: 1738's margin has no 7 (reader 06, leaf 1139), so its 7:6 runs on to
   7:8; 1750 prints **7** beside *pitiabitur. Hoc pacto quum pri-* (149178), where the Vulgate's 7:7 (*Mortuo itaque illo primo*)
   and the Greek's begin. As 4 Esdras 8:3–4 (decision 132), the edited text numbers it; `text/orig/` keeps 1738's skip. Done by
   hand in the draft before `propose` (a new `\v` is not an Apply line), so the readers see the edition's numbering.

29. **13:1–2** verse 2 begins at *et cum eo Lysiam*, not inside *Judae|am*: the read line (1916) is `#2 am, et cum eo Lysiam`,
   the 2 beside a line that opens with the end of *Iudæ-/am*; reader 11 puts the verse at *et cum eo*; 1750 prints *Iudae-/am;
   et cum eo* with its 2 at the end of that line (150524–5). The edited 13:1 ends *in Judaeam,*.
30. **14:13–14** verse 14 begins at *Tum extranei*, not before *templi.*: read lines 2076–7, reader 12; 1750 *14templi. Tum
   extranei* (150742). The edited 14:13 ends *summi templi.*
   Neither is an Apply line (the new 13:2 and 14:14 are suffixes of the old, which `review check` reads as applied): to move by
   hand with the other fixes, with r4's layout rows for 13:1–2 and 14:13–14 moved with them. The printed text has the same
   misplacement: `2macc-orig-fixes.md`.

## Misprints, chapters 1–4 (r1; each checked by Claude in the draft and 1750)

To apply once all the readers' rows are merged (their layout rows carry the draft's words), as 4 Esdras's were.

2. **1:24** *Dcus* → *Deus*: 1750 *Domine Deus, omnium creator* (148023).
    **Apply:** `2Macc.1.24` la: `Domine Dcus,` → `Domine Deus,`
3. **2:18** *promiscrat* → *promiserat*: 1750 *promiserat* (148662).
    **Apply:** `2Macc.2.18` la: `disciplina promiscrat,)` → `disciplina promiserat,)`
4. **3:39** *noeendi* → *nocendi*: 1750 *qui eo nocendi* (148465).
    **Apply:** `2Macc.3.39` la: `qui eo noeendi caussa` → `qui eo nocendi caussa`
5. **4:11** *reipublicoe* → *reipublicae*: 1750 *legitima reipublicae* (148555).
    **Apply:** `2Macc.4.11` la: `legitima reipublicoe instituta` → `legitima reipublicae instituta`
6. **4:12** *erexi* → *erexit*: 1750 *gymnasium / erexit* (148557–8); Jason is the subject.
    **Apply:** `2Macc.4.12` la: `gymnasium erexi, et` → `gymnasium erexit, et`
7. **4:17** *leveest* → *leve est*: 1750 *non leue / est* (148592).
    **Apply:** `2Macc.4.17` la: `non leveest:` → `non leve est:`
8. **4:37** *misericordlam* → *misericordiam* (a tall *i* read as *l*): 1750 *[mise]ricordiam commotus* (148713).
    **Apply:** `2Macc.4.37` la: `ad misericordlam commotus` → `ad misericordiam commotus`

## Misprints, chapters 5–8 (r2; each checked by Claude in the draft, 1750's lines from r2's table spot-checked)

Most are a tall *i* read as *l* where no dot shows (decision 58 keeps them in the printed text); 8:8 and 8:33 *In* are not.

9. **6:13** *beneficli* → *beneficii* (1750 149030).
    **Apply:** `2Macc.6.13` la: `esse magni beneficli argumentum.` → `esse magni beneficii argumentum.`
10. **6:14** *patlenter* → *patienter* (1750 149033).
    **Apply:** `2Macc.6.14` la: `aliis gentibus patlenter exspectat` → `aliis gentibus patienter exspectat`
11. **6:17** *venlendum* → *veniendum* (1750 149046).
    **Apply:** `2Macc.6.17` la: `ad narrationem venlendum est.` → `ad narrationem veniendum est.`
12. **6:18** *scribls* → *scribis* (1750 149048).
    **Apply:** `2Macc.6.18` la: `ex primariis scribls, vir` → `ex primariis scribis, vir`
13. **7:12** *mlrarentur* → *mirarentur* (1750 149202).
    **Apply:** `2Macc.7.12` la: `eo erant, mlrarentur animum` → `eo erant, mirarentur animum`
14. **7:17** *potentlam, qul* → *potentiam, qui* (1750 149227–8).
    **Apply:** `2Macc.7.17` la: `singularem ejus potentlam, qul te,` → `singularem ejus potentiam, qui te,`
15. **7:18** *dixlt* → *dixit* (1750 149231).
    **Apply:** `2Macc.7.18` la: `jamjam moriturus dixlt: ne` → `jamjam moriturus dixit: ne`
16. **7:18** *qul* → *qui* (1750 149232).
    **Apply:** `2Macc.7.18` la: `nos ipsos, qul in` → `nos ipsos, qui in`
17. **7:19** *noll* → *noli* (1750 149235).
    **Apply:** `2Macc.7.19` la: `sed noll tu` → `sed noli tu`
18. **7:27** *mel* → *mei* (1750 149285).
    **Apply:** `2Macc.7.27` la: `fili, miserere mel, quae` → `fili, miserere mei, quae`
19. **7:28** *ln* → *in* (1750 149290).
    **Apply:** `2Macc.7.28` la: `omnia, quae ln eis` → `omnia, quae in eis`
20. **8:8** *hominum* → *hominem*: 1750 *Philippus hominem paullatim proficere* (149393); the Greek *τὸν ἄνδρα*; the accusative is
    needed (*animadvertens Philippus hominem … proficere*). Not in the phase 1 notes: to read on leaf 1141 when next at the page.
    **Apply:** `2Macc.8.8` la: `animadvertens Philippus hominum paullatim` → `animadvertens Philippus hominem paullatim`
21. **8:18** *armls* → *armis* (1750 149454).
    **Apply:** `2Macc.8.18` la: `quidem et armls, inquit,` → `quidem et armis, inquit,`
22. **8:27** *misericordlae* → *misericordiae* (1750 149505).
    **Apply:** `2Macc.8.27` la: `et suae misericordlae specimen` → `et suae misericordiae specimen`
23. **8:29** *Domlnum* → *Dominum* (1750 149511).
    **Apply:** `2Macc.8.29` la: `misericordem orantes Domlnum, ut` → `misericordem orantes Dominum, ut`
24. **8:33** *In* → *in* mid-sentence: 1750 *in quoddam tugurium* (149572).
    **Apply:** `2Macc.8.33` la: `cremaverunt, quum In quoddam` → `cremaverunt, quum in quoddam`
25. **8:33** *impietatls* → *impietatis*: 1750 *impietatis* (149573).
    **Apply:** `2Macc.8.33` la: `dignam tulit impietatls mercedem.` → `dignam tulit impietatis mercedem.`
26. **9:2** *concltato* → *concitato*: 1750 *armorum praesidium concitato* (149618); the page's i undotted (phase 1 reader 07).
    **Apply:** `2Macc.9.2` la: `praesidium concltato, accidit` → `praesidium concitato, accidit`
27. **9:29** *Antiochl* → *Antiochi*: 1750 *An-/tiochi filium* (149808–10); the Greek *Ἀντιόχου*.
    **Apply:** `2Macc.9.29` la: `veritus Antiochl filium` → `veritus Antiochi filium`
28. **11:34** *TitusManlius* → *Titus Manlius*: 1750 *Titus Manlius* (150211); 1738 prints no space (phase 1 reader 09).
    **Apply:** `2Macc.11.34` la: `Memmius et TitusManlius Romanorum` → `Memmius et Titus Manlius Romanorum`

## Misprints, chapters 13–15 (r4; each checked by Claude in the draft and 1750)

31. **13:23** *quasuis* → *quasvis*: a consonant u the draft's u/v pass missed; 1750 *quasuis* (150630, its u for v).
    **Apply:** `2Macc.13.23` la: `quasuis` → `quasvis`
32. **14:30** *uldens* → *videns*: 1750 *vi-/dens* (150821–2).
    **Apply:** `2Macc.14.30` la: `uldens` → `videns`
33. **14:36** *omnls* → *omnis*: 1750 *omnis fanctitatis* (150848).
    **Apply:** `2Macc.14.36` la: `omnls` → `omnis`
34. **14:39** *IgiturNicanor* → *Igitur Nicanor*: 1750 *Igitur / Nicanor* (150862–3).
    **Apply:** `2Macc.14.39` la: `IgiturNicanor` → `Igitur Nicanor`
35. **15:1** *dle* → *die*: 1750 *die quietis* (150915).
    **Apply:** `2Macc.15.1` la: `eos dle quietis` → `eos die quietis`
36. **15:3** *agl* → *agi*: 1750 *diem agi* (150932).
    **Apply:** `2Macc.15.3` la: `diem agl` → `diem agi`
37. **15:32** *capiteNicanoris* → *capite Nicanoris*: 1750 *capite Nicanoris* (151093).
    **Apply:** `2Macc.15.32` la: `capiteNicanoris` → `capite Nicanoris`

## Slips found by proofreader p1 (chapters 1–8; checked by Claude in the draft)

38. **7:10** *exservit* → *exseruit*: the draft's u/v pass made the perfect's vowel a consonant; 1738 prints *exseruit*, 1750 *ex-/ferüit* (149195–6, its diaeresis marking the vowel).
    **Apply:** `2Macc.7.10` la: `illico exservit` → `illico exseruit`
39. **3:13** *adiudicabat* → *adjudicabat*: an i/j slip; the settled books always print *adj-*.
    **Apply:** `2Macc.3.13` la: `regi adiudicabat` → `regi adjudicabat`
40. **12:11** *adiuturos* → *adjuturos*: an i/j slip found by proofreader p2; the settled books print *adj-*.
    **Apply:** `2Macc.12.11` la: `in aliis adiuturos` → `in aliis adjuturos`
