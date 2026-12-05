# Jeremiah 27–39: versification (versifier 3)

*Claude, 2026-12-05.* 33 rows appended to `data/versification/Jer.draft.edits.tsv` after versifiers 1–2's 79 (left
untouched), all `approved` under decision 30's standing rule. Every draft verse of chapters 27–39 was compared with the
KJV's verse of that number (the BSB and Vulgate beside it at 32:18–19 and 38:28–39:3), using the readers' notes
`reader-10.md`–`reader-15.md` ("Against the KJV"). Anchors carry 1738's printed spelling after `|` where it differs
(u/v, i/j, æ, a missing space), taken from `data/witnesses/read-1738/Jer1-52.tsv` (`ocrdraft.verses_of`); the other
anchors are spelt the same in both.

**Check:** `python -m pipeline versify Jer --draft --to SCRATCH/JER.usfm` (112 edits, 112 boundaries moved) runs with no
word changed and no anchor missing. Chapters 27–39 then have the KJV's verse counts, numbered 1…n (22, 17, 32, 24, 40,
44, 26, 22, 19, 32, 21, 28, 18), and every moved boundary was read in the copy beside the KJV. The problems the check
still reports (chapters 41, 48, 49) belong to later blocks.

## Per chapter

- **27** (22): 15 split at *Item sacerdotes* (KJV 16 'Also I spake to the priests … saying') and 16 merged. 1738's 16
  stands at *Sic dicit Ioua: nolite*, the speech; 1750 puts its 16 at *Item sacerdo-*, the KJV's start (reader 10).
- **28** (18 → 17): 10 split at *et, cuncto spectante populo, dixit* (KJV 11 'And Hananiah spake in the presence of all
  the people, saying') and 11 merged; 12 split at *et eum Ioua post abruptum* (KJV 12 'Then the word of the LORD came
  unto Jeremiah … after that Hananiah … had broken the yoke') and merged, so *Tum Ieremias vates inde digressus est:*
  ends 11 as the KJV's 'And the prophet Jeremiah went his way'; 15–16 merged (KJV 15: *Igitur Ieremias … locutus est in
  hanc sententiam.* + *Audi sane Anania …*). 1738's 17–18 = KJV 16–17.
- **29** (32): 12 split at *meque vestigantes* (KJV 13 'And ye shall seek me'); 13–14 merged (KJV 14 'And I will be found
  of you … and I will gather you …'); 22 split at *vt ab eis præbeatur* (KJV 22 'And of them shall be taken up a curse',
  mid-sentence) and merged (*Ego eos Nabuchodonosori … ita occidat,* is KJV 21b); 23 split at *quoniam flagitium* (KJV
  23 'Because they have committed villany') and merged (the curse *adficiat te Ioua … igne torruit,* is KJV 22's end).
- **30** (24): no edit.
- **31** (40): no edit. 1738's 31:19–23 and 35–40 rest on sense, fragments and 1750 (readers 11, 12); every start
  matches the KJV's.
- **32** (44): 9 kept (doubt 1); 16–17 merged (KJV 16 '… I prayed unto the LORD, saying'); 18 split at *qui
  benignitate* (KJV 18 'Thou shewest lovingkindness'); 19 split at *ingens consilio* (KJV 19 'Great in counsel') and
  merged, so *Deus magne, potens, cuius armipotens Ioua nomen est,* ends 18, as the KJV's and the Vulgate's 'the
  Great, the Mighty God, the LORD of hosts, is his name' (see doubt 4). 1738's 12 at *eamque Barucho* is the KJV's
  start already (reader 12 asked).
- **33** (26): no edit.
- **34** (22): no edit; 34:5 and 34:16 kept (doubts 2 and 3).
- **35** (19): 12 split at *sic dicit armipotens Ioua* (KJV 13 'Thus saith the LORD of hosts, the God of Israel; Go and
  tell') and 13 merged; 12 is now *Tum Ioua Ieremiam adloquitur:* ('Then came the word of the LORD unto Jeremiah,
  saying').
- **36** (32): 12 kept (doubt 3); 15 split at *et hortantibus, vt sederet* (KJV 15 'And they said unto him, Sit down')
  and merged (*Baruchus Neriæ filius, volumen secum ferens, eos adit,* is KJV 14b 'So Baruch … took the roll … and came
  unto them'); 26 split at *et Ieremiam post combustum* (KJV 27 'Then the word of the LORD came to Jeremiah, after that
  the king had burned the roll') and 27 merged; 28 split at *atque ipsi Ioacimo Iudææ regi dicito* (KJV 29 'And thou
  shalt say to Jehoiakim') and 29 merged.
- **37** (21): 8 split at *reuersique Chaldæi* (KJV 8 'And the Chaldeans shall come again') and merged (*Exercitus
  Pharaonis … suam terram,* is KJV 7b); 16 split at *Quum Ieremias in barathrum* (KJV 16 'When Jeremiah was entered into
  the dungeon') and merged (*nam ex eis fecerant carcerem.* is KJV 15's end).
- **38** (28): 12 split at *illi, eum funibus extrahentes* (KJV 13 'So they drew up Jeremiah with cords') and 13 merged:
  1738's own boundary cut the subject *illi* and its participle from *subduxerunt*; now *quod quum fecisset Ieremias,*
  ('And Jeremiah did so') ends 12 and the main clause is whole in 13. 38:7–8: the KJV's 7 ends 'the king then sitting
  in the gate of Benjamin', which Castellio puts in 8 (*regem, qui sedebat in porta beniamitica*), inside the clause
  of *egreditur … adloquitur*: his order, no edit. 38:28/39:1: no edit (doubt 5).
- **39** (18): 1–2 kept in Castellio's order (doubt 6); 6 split at *et,eo spectante* (KJV 6 'Then the king of Babylon
  slew the sons of Zedekiah … before his eyes') and merged (*Is Babyloniæ rex Reblathæ de Sedeciæ supplicio egit,* is
  KJV 5's end 'where he gave judgment upon him'). 39:13–14: the KJV's 13 ends with the officers ('… and all the king
  of Babylon's princes;'), its 14 'Even they sent, and took Jeremiah out of the court of the prison'; Castellio's one
  clause *curauit … arcessendum ex atrio custodiæ Ieremiam,* can't be divided, and 1738's 14 *eumque Godoliæ …
  tradiderunt* (KJV 14b) is kept.

## Doubts

1. **32:9 kept at *Tum ego Iouæ mandatum esse intelligens*.** The KJV's 8 ends 'Then I knew that this was the word of
   the LORD', its 9 begins 'And I bought' (*emi*). Castellio makes the knowing a participle on *emi* (*Tum ego … intelligens,
   emi ex Hananeele …*): a split at *emi* would leave verse 8 ending on a subject and participle with no verb. 1738's
   boundary kept (reader 12: the numeral half a line low, as the column's others).
2. **34:5 kept at *ac quemadmodum*.** The KJV's 5 begins 'But thou shalt die in peace', Castellio's *sed placide
   moriturum*, the second half of *non te armis, sed placide moriturum* (one infinitive clause on *promittit*). A split
   would leave verse 4 ending *non te armis,* with no verb. 1738's boundary kept (numeral clear, reader 13).
3. **34:16 and 36:12 kept**, both a subject cut from its verb by the KJV's start:
   - 34:15–16: *Rursum vos hodie, quum … fecissetis, vocantes …, facta coram me pactione …, rursum meum profanastis
     nomen, | et suos quisque servos …*. The KJV's 16 'But ye turned and polluted my name' is *rursum meum profanastis
     nomen*, the main verb of *vos*; a split there would leave 15 as *Rursum vos hodie, quum …* with no main verb. 1738's
     16 at *et suos quisque* (numeral clear; 1750 the same, reader 13) kept. The alternative is a split at *rursum meum
     profanastis* + merge of 16 (verse 15 then ends on the *quum* clause and the ablative absolute, as versifier 2's 26:9–10).
   - 36:11–12: *Tum Michæas …, auditis ex libro omnibus Iouæ dictis, descendit in regiam in scribæ cœnaculum, | et ibi
     nactus omnes proceres …*. The KJV's 12 'Then he went down into the king's house' is *descendit*, the verb of
     *Michæas*; 1738's 12 at *et ibi nactus* (numeral clear, a wide space; 1750 the same, reader 13) kept. Alternative:
     split at *descendit in regiam* + merge of 12.
4. **32:18–19 split inside the vocatives** (*Deus magne, potens, cuius armipotens Ioua nomen est, | ingens consilio,
   natura magnus, qui …*): no verb is cut, but the string is one address to God. Reader 12 had 1738 back in step at 19;
   the edit follows the KJV and the Vulgate (*Dominus exercituum nomen tibi. | Magnus consilio*). The alternative is no
   edit (KJV 18's last clause in 19).
5. **38:28b / 39:1, no `chapter` or `opens` edit.** The KJV's 38:28b 'and he was there when Jerusalem was taken' has no
   words of its own in 1738's 38, which ends *… ad eum diem, quo capta Hierosolyma est.* Castellio's 39:1 opens *Qua
   quidem capta,* (the page prints *QVa*, the drop capital, not *Quæ*: read line 916/0/4), an ablative absolute whose main verb is in
   39:3 (*ingressi … proceres, manserunt in porta media*), with the two dates in a parenthesis between. He reads the Hebrew's
   *וְהָיָה כַּאֲשֶׁר נִלְכְּדָה יְרוּשָׁלִָם* (the WLC's 38:28b, after a *setumah*) as the opening of the next sentence ('When it was taken … the princes came in'), as the
   BSB does (its 38:28 ends 'until the day Jerusalem was captured', with no 28b). Moving *Qua quidem capta,* to the end
   of chapter 38 would cut it from its verb and leave 39:1 opening on *(irruptum est*. 1738's chapter break kept.
6. **39:1–2: the order is Castellio's.** 1738's 1 (*Qua quidem capta, (irruptum est autem in vrbem anno Sedeciæ vndecimo,
   quarti mensis die nono,*) holds the KJV's 2 (the breach); its 2 (*quum quidem … anno nono, mense decimo, Nabuchodonosor
   … obsedisset,)*) holds the KJV's 1 (the siege). The KJV's 1 comes second in Castellio's sentence, so no placing of the
   markers can give it the number 1: I kept 1738's 1 and 2 where they stand (margin legible, reader 15; 1750 the same).
   A reader looking up 39:1 finds the breach and the siege a verse later. If that is not wanted, `versify.py`'s `range`
   op (made for Castellio's Num 7:12–30, text whose order cannot follow the KJV's) could number the two as one `\v 1-2`
   (merge 2, `range Jer.39.1 2`). I did not use it, since the brief lists only split, merge, opens, chapter and absent.
7. **Speech openings moved with their introducer** (as versifiers 1–2's 7:28, 11:22, 17:20, 19:3, 22:2): 27:16 *Item
   sacerdotes … adlocutus sum ita.*, 28:11 *et, cuncto spectante populo, dixit:*, 36:29 *atque ipsi Ioacimo Iudææ regi
   dicito:*. 35:13 is the opposite case: *sic dicit armipotens Ioua …* moves to 13, leaving the narrative *Tum Ioua
   Ieremiam adloquitur:* as 12.
8. **Coordinate clauses split where they share a subject**, each with its own verb: 36:14–15 (*eos adit, | et hortantibus
   … legit*), 36:26–27 (*Sed eos abdidit Ioua, | et Ieremiam … sic adlocutus est*), 39:5–6 (*supplicio egit, | et,eo
   spectante … trucidauit*). Each matches the KJV clause by clause.
9. **Other mid-sentence breaks**, each at the word that opens the KJV's clause: 28:12 *et eum Ioua*, 29:13 *meque
   vestigantes*, 29:22 *vt ab eis* (the result clause of *ita occidat*), 29:23 *quoniam flagitium*, 32:18 *qui
   benignitate*, 37:8 *reuersique Chaldæi*, 38:13 *illi, eum funibus*.
10. **Shifts the readers did not list**: 28:11–12 (*Tum Ieremias … digressus est:*), 32:18–19 (*Deus magne …*), 39:5–6
    (*Is Babyloniæ rex … egit,*). The readers' 29:22–23 note is followed, with 29:23 at *quoniam flagitium* (KJV 22 ends
    with the curse).
11. **Margins lost**, so 1738's own numbers there rest on fragments, 1750 or sense: 27:21–22, 28:2–18, 30:9–19,
    31:19–32, 31:35–40, 32:27–39, 33:1–6, 36:17–26, 37:17–21, 38:2–5, 39:14–18. The edits follow the KJV's sense in any
    case.
