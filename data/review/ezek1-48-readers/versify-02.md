# Ezekiel 13–24: versification (versifier 02)

*Claude, 2026-12-08.* 82 rows in `versify-02.tsv`, all `approved` (decision 30's standing rule). Every draft verse of
chapters 13–24 was compared with the KJV's verse of that number (Vulgate and the readers' notes beside it:
`reader-04.md`–`reader-09.md`). Anchors carry 1738's printed spelling after `|` where it differs from the draft's (from
`data/witnesses/read-1738/Ezek1-48.tsv`, `ocrdraft.verses_of`).

**Check:** `vcheck.py versify-02.tsv SCRATCH/EZK.usfm` passes (no word changed, no anchor missing), and chapters 13–24
then have the KJV's verse counts (23, 23, 8, 63, 24, 32, 14, 49, 32, 31, 49, 27; chapter 20 takes 45–49 from 1738's 21:1–3).
The problems it still reports (chapters 1, 4, 6, 11, 28, 47) belong to other blocks. Each moved boundary was read in
the scratch copy beside the KJV.

**Edge with the next block:** none: chapter 24 ends the block, and chapter 25 is untouched by these rows. The chapter
break between 1738's 20 and 21 is moved here (both chapters are in this block).

## Per chapter

- **13** (23): 1738's 13:8 ends with *in-* and 13:9 opens with *quit* (the catchword at the foot of leaf 955); KJV 13:9
  begins at *et ita manum* (split) and the *quit* is merged back into 13:8. The same for 13:18 *vo-* / 13:19 *bis
  conservatis,* (split at *meque profanatis*, merge). Margins 9–19 seen (reader 04). All other starts are the KJV's.
- **14** (23) and **18** (32), **23** (49): every verse checked against the KJV, no edits; the starts agree throughout
  (1738's margins 14:7–13 and 23:28–31 were placed by sense and 1750's, reader 05 and 09).
- **15** (8): 1738's 2 holds KJV 15:2 and the first question of 15:3; split at *An scilicet sumetur* and 1738's 3 merged.
  **Kept against the KJV:** 1738's 15:7 ends *scietisque, me esse Jovam, quum eis infensus eorum terram vastam reddidero:*
  and 15:8 is *quoniam in me crimen commiserint*. KJV 15:8 'And I will make the land desolate, because they have
  committed a trespass' would begin at *eorum terram vastam*, which cuts *quum eis infensus … reddidero* in two, so
  1738's boundary at *quoniam* stays (the verse count is the KJV's).
- **16** (63): 2 split at *dicens:* (the KJV's 'And say', as Isaiah 7:3 was done), 3 merged; 9 split at *aqua perlui*
  (1738's 9 opens with *factamque meam*, KJV 8's end 'and thou becamest mine'; margin seen); 11 split at *faciei
  frontale* (1738's 11 = KJV 11–12) and 13 merged (1738's 12–13 = KJV 13); 21 split at *nisi meos mactares* (*quasi parum
  esset impudicitia tua,* is KJV 20's end); 23 split at *tu tibi lupanaria* (KJV 24 begins in 1738's 23); 24 split at
  *quibus sacellis* (KJV 25 begins in 1738's 24) and 24, 25 merged; 28 merged (KJV 27's end) and 29 split at *impudicitiam
  tuam per* (KJV 29); 32 split at *aut mulieris adulterae* and merged (KJV 31's end); 46 and 47 split at *tuaque soror
  major* and *Quamquam tu propemodum* and merged (1738's 46 = KJV 45b–46a, 47 = 46b–47); 51 split at *Samaria quidem*
  and merged. Margins 11–24 were lost to the scan (placed from 1750's, reader 05): the KJV's starts are given either way;
  1738's 24, 25 and 32 are one clause behind the KJV, the numerals 25 seen at *et tuos*.
- **17** (24): 2 split at *atque ita dicito* (KJV 17:3 'And say'), 3 merged; 11 split at *dic, age* (KJV 12 'Say now to
  the rebellious house'; reader 06 had 1750's 12 at *an ignoratis*, the sense gives *dic, age*), 12 merged; 23 split at
  *idque, per me in altissimo* (KJV 22's end *plantaboque in edito atque eminenti monte,* stands in 1738's 23, reader
  06 noticed it) and 23 merged into 22. Margins 1–21 lost (1750's, reader 06).
- **19** (14): 1 split at *et dicito* (KJV 19:2 'And say'), 2 merged; 15 merged (KJV 14's end, *Haec naenia, et quidem
  lamentabilis est.*, the Hebrew's 19:14b; margin seen).
- **20** (44 → 49): 1 split at *Jova me his verbis* (KJV 2); 3 merged (KJV 3 = 1738's 2–3); 4 split at *et ita dicito*
  and 5 merged (KJV 5 'And say unto them, Thus saith'); 9 merged (KJV 8's end); 12 split at *Mea quoque sabbata* (KJV 12);
  36 split at *Ut egi cum majoribus* with *agam.* merged back into 35; 39 split at *Vobis vero* and *me esse Jovam.*
  merged into 38; 40 split at *Nam in meo* and *stercoreisque divis.* merged into 39. 13–35 and 41–44 are the KJV's.
  The chapter then takes 1738's 21:1–3 as 45–49 (below).
- **21** (36 → 32 plus the KJV's 20:45–49): the Hebrew's chapter 21 begins at KJV 20:45, so 1738's 21:1–3 become
  20:45–49: 21:1 split at *homo, compone* (KJV 20:46) and *et meridianae silvae dicito* (KJV 20:47); 21:2 split at
  *videbuntque mortales omnes* (KJV 20:48) and merged into 20:47; **the chapter break moves to the head of 1738's 21:4**
  (`chapter` at *Et Jova me adloquens*, the marker merged away, as in Isaiah 3; the later splits are `Ezek.21.4+chapter`):
  4 split at *homo, inquit, compone* (KJV 21:2) and *et israeliticae terrae dicito* (KJV 21:3), 5 merged; 10 merged (KJV
  7); 11 split at *homo, vaticinare* (KJV 9) and 12 split at *acutus, ut caedem* (KJV 10) and merged, 13 merged; 15
  merged (KJV 11); 22 split at *pone duas vias*; 28 split at *detrahe cidarim* (KJV 26, mid-sentence, the parenthesis
  *sic dicit Dominus Jova* inside it) and 29 merged; 32 split at *dum tibi vana* (KJV 29) and merged into 31, 33 merged; 35
  split at *igni consumendam* (KJV 32) and *meaque saevitia perfundam* (KJV 31) and merged into 34, 36 merged. Margins:
  1738's 1–12 seen (reader 07), 13–25 seen, 26–36 by sequence and 1750's (reader 08).
  **Doubt:** 1738's 21:22 *Tu vero, homo, (inquit, adloquens me, Jova,) pone duas vias* folds KJV 21:18 'The word of the
  LORD came unto me again' into a parenthesis; to keep the later verses at the KJV's numbers I put 21:18 = *Tu vero,
  homo, (inquit, adloquens me, Jova,)* and 21:19 = *pone duas vias …*, which cuts the vocative and parenthesis from
  their verb. The alternative, `absent` for KJV 21:18, would shift 21:19–32 by one; tell me which you prefer.
- **22** (31): 2 split at *et dicito* (KJV 22:3 'Then say thou'), 3 merged; 15 split at *teque per gentes* (KJV 15) with
  *Ego Jova et dixi, et faciam,* merged into 14. The rest agree.
- **24** (27): 4 split at *congere ejus ossas* with *eam infunde:* merged into 3 (it completes *aquam in eam*); 19 split
  at *ita* (KJV 20 opens *ita dixi:*, whose *ita* 1738 prints at the end of 19) and 20 merged. Margins 1–13 seen; 14–27
  by sense and 1750's (reader 09).

## For Claude to look at

1. **Word halves**: the merges at 13:9 and 13:19 and 24:4 bring *in* + *quit*, *vo* + *bis* and *in* + *eam* together
   with a line break between them in the output USFM (the draft carries them as two verse parts). The check passes
   (the same words); the join may need a rejoin pass before the draft is settled.
2. **15:7/8** kept at 1738's boundary against the KJV (above).
3. **21:22** (above) and the chapter 20/21 break (`chapter` row at 21:4, 1738's chapter 21 reads as KJV 20:45–21:32).
4. **Introductory *dicens:* / *dicito:* / *et dicito:*** at 16:2, 17:2, 19:1, 20:4 and 22:2 are cut off as the opening of
   the next verse, as Isaiah 7:3's *et ei sic dicito* was; if you would rather keep Castellio's verse ends there, drop
   those five split rows and their merges (the counts do not change).
5. Paragraph breaks (`\p`) were not touched: after the splits some stand in odd places (e.g. before 20:9/10); the
   `relay_paragraphs` pass in `vcheck` places them, so I left them.
