# Jeremiah 40–52: versification (versifier 4)

*Claude, 2026-12-05.* I appended 59 rows to `data/versification/Jer.draft.edits.tsv` after the 114 rows already there,
leaving those untouched (versifiers 1–3's rows, then Claude's `range` and `merge` at 39:1–2). All 59 are `approved`
under decision 30's standing rule. I compared every draft verse of chapters 40–52 with the KJV's verse of that number,
using the readers' notes `reader-15.md`–`reader-20.md` ("Against the KJV", "Uncertain"). Where the draft spells an
anchor differently from 1738 (u/v, i/j, æ), the anchor gives 1738's printed form after `|`, taken from
`data/witnesses/read-1738/Jer1-52.tsv` (`ocrdraft.verses_of`). The other anchors are spelt the same in both.

**Check:** `python -m pipeline versify Jer --draft --to SCRATCH/JER.usfm` reports 173 edits and 171 boundaries moved,
then *checks passed (same words, KJV verse counts)*. No word changed, no anchor is missing, and every chapter of the
book now has the KJV's count. Chapters 40–52 now have 16, 18, 22, 13, 30, 5, 28, 7, 47, 39, 46, 64 and 34 verses. I
read every moved boundary in the copy beside the KJV.

## Per chapter

- **40** (16): 40:1 split at *atque ita adlocutus esset:* (KJV 2 'and said unto him'; see doubt 1). 40:2 split at
  *et, vt prædixerat, intulit* (KJV 3 'Now the LORD hath brought it, and done according as he hath said'). Then 2 and
  3 merged, so 2 is *atque ita adlocutus esset: Ioua Deus tuus … et prædixerat,* and 3 runs from *et, vt prædixerat*
  to *ista res accidit.* 40:13 split at *eumque certiorem fecerunt* (KJV 14 'And said unto him, Dost thou certainly
  know'). 40:14 split at *Iohannes Careæ filius eum … sic est adloutus:* (KJV 15 'Then Johanan … spake to Gedaliah …
  secretly'). Then 14 and 15 merged, so *Quibus non credente Godolia,* ('But Gedaliah … believed them not') ends 14.
- **41** (17 → 18): 4 split at *aduenerunt homines a Sichema* (KJV 5 'That there came certain from Shechem') and 5
  merged; 4 is now the time phrase alone (doubt 2). 13 is a **`range` 13-14** (doubt 3). 16 split at *venerunt in
  Geruthchamaam* (KJV 17 'And they departed, and dwelt in the habitation of Chimham') and merged, so the apposition
  *videlicet viros milites … spadones,* ends 16 as the KJV's 'even mighty men of war … eunuchs'. 17 split at
  *Chaldæorum metu* (KJV 18 'Because of the Chaldeans') and merged, so *ibique commorati sunt, vt Aegyptum peterent,*
  ends 17 ('to go to enter into Egypt'; doubt 4).
- **42** (22): 8 split at *et sic adfatur:* (KJV 9 'And said unto them, Thus saith') and 9 merged. 14 split at *audite
  vero Iouæ dicta, reliqui Iudæi,* (KJV 15 'And now therefore hear the word of the LORD, ye remnant of Judah') and 15
  merged (doubt 5). 21 split at *quum ego id vobis hodie renuntiauerim* (KJV 21 'And now I have this day declared
  it') and merged, so *ac, quidquid … vos enim facturos:* ends 20 as the KJV's 'so declare unto us, and we will do
  it'. Reader 16's 42:9 (*sic dicit*, the KJV's start being *et sic adfatur*) is resolved by the first edit.
- **43** (13): from 6 to 13 the boundaries move. 6 split at *et in Aegyptum iuerunt* (KJV 7 'So they came into the
  land of Egypt'). 7 split at *Ioua Taphnis Ieremiam sic adlocutus est:* (KJV 8) and 7 merged, so 7 is *et in Aegyptum
  iuerunt … Postquam ad Taphnim peruenerunt,* ('thus came they even to Tahpanhes'). 8 split at *eisque dicito:* (KJV
  10 'And say unto them'), and 9 and 10 merged into it (KJV 10 runs to 'spread his royal pavilion over them'). 11
  split at *incensasque* (KJV 12 'And I will kindle a fire') and 12 merged. 13 split at *fractis statuis* (KJV 13 'He
  shall break also the images') and merged, so *exibit inde incolumis,* ends 12 ('he shall go forth from thence in
  peace'; doubt 6).
- **44** (30): 8 split at *dum me vestris factis irritatis* (KJV 8 'In that ye provoke me') and merged, so *nec ex vobis
  quidquam reliquum fiat;* ends 7 ('to leave you none to remain'). 9 split at *indomiti ad hunc diem* (KJV 10 'They
  are not humbled even unto this day') and 10 merged. 18 split at *Equidem ex quo* (KJV 18 'But since we left off')
  and merged, so *quum per ceteras vrbes Iudææ … nihilque mali patiamur.* ends 17 as the KJV's 'in the cities of
  Judah … and saw no evil'. 21 split at *vt vestrorum morum prauitatem* (KJV 22 'So that the LORD could no longer
  bear'). 22 split at *quoniam suffiuistis* (KJV 23 'Because ye have burned incense'). Then 22 and 23 merged, so 23 is
  *quoniam suffiuistis … quam ob caussam vobis accidit istud mali, vt res indicat.* These settle reader 16's
  uncertain 44:8, 10, 18, 22 and 23.
- **45** (5): 4 split at *et tu tibi tam magna petes?* (KJV 5 'And seekest thou great things for thyself?') and 5
  merged.
- **46** (28): no edit. Every start matches the KJV's. 46:16–28 were placed by sense (the margin is cut off, reader
  17), and 23 is at *eius siluam* (KJV 'They shall cut down her forest').
- **47** (7): 3 split at *vt præ sonitu* (KJV 3 'At the noise of the stamping') and merged, so *Adeoque clamabunt homines,
  adeo eiulabunt incolæ,* ends 2 ('then the men shall cry … shall howl'). 5 merged (*Perdet enim Ioua Palæstinos …
  Cappadocum.* is KJV 4b). 6 split at *Heu Iouæ ensis* (KJV 6). 7 split at *Poterisne cessare* (KJV 7) and 7 merged,
  so 6 is *Heu Iouæ ensis … Condere vagina tua, et tacitus quiesce.* The margin is hidden in the gutter here (1738's
  47 is numbered by 1750's lines, reader 17), and the edits follow the KJV's sense either way.
- **48** (48 → 47): 1 keeps the heading *De Moabitis.* with *Sic dicit armipotens Ioua* (KJV 1 'Against Moab thus
  saith'). 3 split at *fracta Moabitis est* (KJV 4 'Moab is destroyed'). 5 merged (1738's 4 *Nempe per Luhithæ* and 5
  *Nempe per Horonaimæ* are together KJV 5). 33 merged (*In æstatem vindemiamque tuam irruit vastator,* is KJV 32b).
  1738's 34–48 are then the KJV's 33–47, and I checked each one against the KJV. Its 34–43 were placed one ahead by
  sense (924 col. 1's margin is cut, reader 17), and the result matches the KJV's starts.
- **49** (40 → 39): 1 keeps the heading *De Ammonitis.* with *Sic dicit soua* (KJV 1 'Concerning the Ammonites, thus
  saith'). 6 split at the unnumbered heading *De Idumæis.* and 7 merged, so 7 opens with the heading as KJV 7
  'Concerning Edom, thus saith' does. 22 split at *De Damasco.* and 23 merged in the same way (KJV 23 'Concerning
  Damascus. Hamath is confounded'). 29 merged into 1738's heading verse 28 *De Cedare hasorianisque regnis …* (KJV 28
  'Concerning Kedar … thus saith the LORD; Arise ye, go up to Kedar'). 1738's 30–40 are then the KJV's 29–39. Each
  heading now opens the verse of the oracle it names, as 1738 itself numbers 48:1 and 49:1.
- **50** (46): no edit. 50:1–17 and 45–46 were placed by 1750 and sense (the margins are cut or hidden, readers 18–19),
  and they match the KJV's starts.
- **51** (64): 61 split at *atque ita dicas:* (KJV 62 'Then shalt thou say') and 62 merged, so the speech goes with its
  introducer. 51:55 at *quoniam* (reader 19's doubt) is the KJV's 'Because', so no edit. 51:1–9 and 18–19 were placed by
  sense and are at the KJV's starts.
- **52** (34): no edit. 52:9 at *comprehenderunt* (reader 20's doubt) is the KJV's 'Then they took the king'. 52:7
  *irruptum*, 52:13 *ædemque*, 52:25 *ac ex vrbe eunuchum* and 52:33–34 (no numeral printed; placed at *Mutatis* and *et
  quotidiano*) all match the KJV's starts. **52:15**: the page and 1750 lack the KJV's 'certain of the poor of the
  people' (*Reliquias hominum, qui in vrbe supererant …* begins with 'the residue of the people'). This is a difference
  in the text, not in the numbering, so it gets no edit.

## Doubts

1. **40:1–2 at *atque ita adlocutus esset:*** (no reader listed it). The KJV's 2 'And the captain of the guard took
   Jeremiah, and said unto him' repeats the taking that its 1 already has ('when he had taken him being bound in
   chains'). Castellio's one *prehendisset* sits in 1. His 1 ends with the second verb of the *quum* clause, *atque ita
   adlocutus esset:*, and his 2 opens with the speech (*Ioua Deus tuus*, numeral seen, reader 15). I moved the
   introducer to 2, as the earlier blocks did with speech openings (7:28, 19:3, 27:16). Verse 1 then ends on
   *prehendisset,*. The alternative is to keep 1738's 2 at *Ioua Deus tuus* (the speech without its 'said unto him').
2. **41:4 is the time phrase alone** (*Secundo die post interfectum, nemine sciente, Godoliam,*), with no verb of its
   own. The KJV's 4 is the same ('And it came to pass the second day after he had slain Gedaliah, and no man knew
   it,'), and *aduenerunt* is the KJV's 5 'That there came'. The split cuts no clause from its verb (the phrase
   modifies *aduenerunt*). 1738's own 5 stood at *videlicet octoginta* (reader 15's uncertain 3), which separated
   *aduenerunt homines a Sichema …* from its apposition.
3. **41:13 numbered `13-14` (`range`)**. *Ac Iohannem et omnes eius comites militiæ duces conspicati, quicumque ab
   Ismaele a Maspha abducebantur, læti ad Iohannem reuerterunt.* is one clause. Its subject *quicumque … abducebantur*
   is the KJV's 14 ('all the people that Ishmael had carried away captive from Mizpah'), and *læti … reuerterunt*
   gives 'were glad' (KJV 13) and 'returned' (KJV 14) in one verb. No marker can divide it, so the verse is numbered
   13-14, as Claude did at 39:1-2 and earlier books did (Job 3:1, Josh 4:15). `absent` would not do: it renumbers
   nothing, and the KJV's 14 is mid-chapter.
4. **41:17–18 split mid-sentence**. *venerunt in Geruthchamaam, qui locus est apud Bethlehemam, ibique commorati sunt,
   vt Aegyptum peterent, | Chaldæorum metu, quod Godoliam … occidisset Ismael.* Verse 18 opens with the ablative of
   cause and its *quod* clause, so no verb is cut, but the sentence's verbs stay in 17. The alternative is 1738's
   division with the range moved: 17 at *videlicet viros*, 18 at *ibique*. That leaves 'dwelt … to go into Egypt' in
   the KJV's 18 and 'even mighty men of war …' in its 17. The subject *Iohannes omnesque …* (16) is separated from
   *venerunt* (17) in either case, as it was already in 1738 (15 | 16).
5. **42:14–15 and 43:7–8: subordinate clauses that end a verse** (each part keeps its own verb, as versifier 2's
   26:9–10). At 42:14, verse 14 ends on the protasis *Quod si … negatis … venturos, … esuriatis:* (begun in 13), and
   15 begins with the command *audite vero …*. This is exactly the KJV's division ('But if ye say …' | 'And now
   therefore hear'). At 43:7, verse 7 ends on *Postquam ad Taphnim peruenerunt,* and 8 begins at *Ioua Taphnis
   Ieremiam sic adlocutus est:*. The alternatives are 1738's boundaries (42:15 at *sic dicit armipotens*; 43:7 at
   *Postquam*, with KJV 7a in 6).
6. **43:13 opens with an ablative absolute** (*fractis statuis templi solis … templis igni crematis.*) on *exibit*,
   now the last words of 12. This is the same kind of break as versifier 2's 19:5 *exstructis Baali*. The KJV's 13 'He
   shall break also the images of Beth-shemesh … shall he burn with fire' is exactly that phrase. The alternative is
   no split, with 1738's 13 *exibit inde incolumis, fractis …* (KJV 12c–13).
7. **Mid-sentence breaks**, each at the word that opens the KJV's clause: 40:2 *atque ita adlocutus*, 40:3 *et, vt
   prædixerat* (the second member of *et … et*), 40:14 *eumque certiorem*, 41:5 *aduenerunt*, 41:17 *venerunt*, 41:18
   *Chaldæorum metu*, 42:9 *et sic adfatur*, 42:21 *quum ego*, 43:7 *et in Aegyptum*, 43:10 *eisque dicito*, 43:12
   *incensasque*, 44:8 *dum me*, 44:10 *indomiti*, 44:22 *vt vestrorum*, 44:23 *quoniam suffiuistis*, 47:3 *vt præ
   sonitu*. At 44:10 the predicates *indomiti … neque veriti, nec … obsequentes* belong to *illi … fecerunt* (9), as
   1738's own 10 at *neque veriti* already had them.
8. **Speech openings moved with their introducer**: 40:2 *atque ita adlocutus esset:*, 42:9 *et sic adfatur:*, 43:10
   *eisque dicito:*, 51:62 *atque ita dicas:*. Introducers that 1738 already sets with their speech are kept (40:15's
   *sic est adloutus:* by the new split at *Iohannes*).
9. **Shifts the readers did not list**: 40:1–2 (doubt 1) and 47:2–3 (reader 17 did note the KJV's 3 at *vt præ
   sonitu*).
10. **Headings** (VERSIFY.md): 48:1 *De Moabitis.* and 49:1 *De Ammonitis.* are already in verse 1. 49:7 *De Idumæis.*
    and 49:23 *De Damasco.* move from the end of the verse before. 49:28 *De Cedare …* takes 1738's 29. 46:1, 46:13 and
    47:1 are the KJV's verses as they stand.
11. **Margins lost**, so 1738's own numbers there rest on fragments, 1750 or sense: 40:8–10, 42:5–12, 44:9–18,
    46:16–28, 47:1–7, 48:1, 48:34–46, 49:1–7, 49:35–40, 50:1–17, 50:45–46, 51:1–9, 51:18–19, 51:55, 52:33–34. The edits
    follow the KJV's sense in any case.
