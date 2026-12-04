# Isaiah 1–16: versification (versifier 1)

*Claude, 2026-12-04.* 121 rows in `data/versification/Isa.draft.edits.tsv` (the file created with this block), all
`approved` under decision 30's standing rule. Each draft verse was compared with the KJV's verse of that number,
using the readers' notes (`reader-01.md`–`reader-07.md`, "Against the KJV"). Anchors carry 1738's printed spelling after
`|` where it differs (u/v, i/j, æ), taken from `data/witnesses/read-1738/Isa1-66.tsv`.

**Check:** `python -m pipeline versify Isa --draft --to SCRATCH\ISA.usfm` runs with no word changed and no anchor
missing. Chapters 1–16 then have the KJV's verse counts (31, 22, 26, 6, 30, 13, 25, 22, 21, 34, 16, 6, 22, 32, 9, 14), and
every moved boundary was read in the copy beside the KJV. The problems the check still reports are all in chapters 17
and later, which belong to other blocks.

Row order matters for the tool: when several splits fall in one verse, the later anchor comes first; a split comes
before a merge at the same `at`; 3:2's split, which follows the chapter row, is written `Isa.3.2+chapter`.

## Per chapter

- **1**: 15 starts at *vobisque manus* (*defessus sum ferendo,* goes to 14, KJV 'I am weary to bear them'); 25 starts
  at *et, conversa in te* (*Heu ut … ulciscar,* goes to 24, KJV 24b).
- **2**: 1738 has 20 verses. Its 8 is split at *sic etiam plena divis*, and its 9 is merged. 13 is split at *in omnes proceras*. 1738's 14 is
  merged and divided into the KJV's 14–16 (*et in omnes arduos*, *in omnes excelsas*, *in omnes cilicas*); its 15 is merged and
  split at *atque ita dejicietur*. 16 is merged and split at *deastrosque*. 17–18 are merged. 1738's 3:1 (*Desinite hominem*) is
  made the KJV's 2:22 by moving the chapter break to *Etenim Dominus* (`chapter` + `merge` of the empty 3:2, as in
  2 Kings and Ezra). Margins of 2:4–17 were lost to the scan (reader 01, by sense and 1750).
- **3**: 2 is split at *milites et bellatores*, 3 at *eisque pueros*. 6, 10, 14 and 17 are merged; 19 is split at
  *glabrabit Dominus* (mid-sentence). 23 is split at *dolentibusque*. 24–25 open chapter 4 (`opens` + merge) as KJV 4:1.
- **3:18–23, the ornaments** (doubt): Castellio's two-verse list does not match the KJV item for item. The KJV's starts
  are placed at the nearest item: 19 *pastillos*, 20 *mitras* (1738's 21), 21 *annulos*, 22 *ricas*, 23 *specula*.
- **4**: 2 is merged and split at *ac, qui in Sione*, 3 merged and split at *quum abluerit Dominus*, and 5 merged.
- **5**: 1738 divides the song differently (reader 02). The edits are 2 split at *quam sepivit* and merged, 3–4 merged, 5 split at
  *quid amplius*, 6, 8 and 10 merged, 15 split at *qui convivia*, 18 at *extolletur* (mid-sentence), 20 at *atque ita
  dicunt*, 23 at *qui sontes*, 26 at *ita ut nullus sit eorum*, and 27 merged. Margins 10–30 were placed by sense and 1750.
- **6**: 2 is split at *et alius ad alium* and 3 merged; 4 is split at *ego ita dixi* and 5 merged. Both breaks fall mid-sentence
  before the clause that introduces the speech. 6 is split at *quem admovit ori* and 7 merged, 11 is split at *adeo
  remotis*, and 13 merged.
- **7**: 3 is split at *et ei sic dicito* and 4 merged; 5 is split at *quod tibi Syri* and merged. 21 is split at *is prae copia*
  (mid-sentence), and 24 is split at *ut montes omnes* (mid-sentence) and merged. Here reader 02 wrote "23 = 24, 24 = 25", but 1738's 24 opens with
  KJV 24b, 'because all the land shall become briers and thorns'.
- **7:9–11** (doubt): *Quod si non creditis, (ut estis increduli,) pete tibi signum, (inquit Jova, Achazum porro
  adloquens,) a Jova Deo tuo, idque rei …* is one sentence, and KJV 7:10 ('the LORD spake again unto Ahaz') is its
  parenthesis. I put 10 at *pete tibi signum*, so the parenthesis stays whole in 10 and 1738's 11 stays 11. The cost is
  that KJV 11's first clause ('Ask thee a sign of the LORD thy God') sits in 10.
- **8**: 2 is split at *accessi ad vatem* and 3 merged. 8 is split at *redundabit in Judaeam* (mid-sentence: *qui, superatis …
  supergressus,* is KJV 7's end; 8's margin was placed by 1750 at *qui*) and merged. 22 is split at *et terram
  despicientes* (between paired participles) and merged.
- **9**: 2 is split at *ita ut versantes* and merged; 8 is split at *quam sciet universus*. 10 is split at *ut a fronte Syri* and 11
  merged; 12 is split at *abscindet*. 14 is split at *propterea ejus neque*, and 15 and 16 are merged (margins 15–20 by sense).
- **10**: 4 is split at *ne vinculis succumbant* (mid-sentence; margin by 1750) and merged. 25 is merged, 26 split at *uteturque*,
  and 27 split at *atque ita illius* and merged. 29 is split at *ede ululatum*: the draft has the vote's 30 at *attenpe*, while reader 05 read
  the margin's 30 on the *ede ululatum* line; this edit gives the KJV's start either way. 30 is merged and split at *migrat
  Mademena*, and 32 merged. Reader 05's doubt about 10:11–12 (1750's margin one line lower) needs no edit, since the
  draft's 11 and 12 already begin where the KJV's do.
- **11**: 12 is split at *Ac facesset*; 13 is split at *quin statim in* (mid-sentence) and merged. 14 is merged, and 16 is split at *quo via sit*
  (mid-sentence) and merged. Margins 12–16 were placed by 1750.
- **12**: 3 is split at *atque ita tum dicetis* and 4 merged (reader 05's doubt about *agite* / *hu-ius* does not matter after this edit).
- **13**: 5 is merged; 13 is split at *efficiens, ut viri* (mid-sentence) and merged. 19 is split at *eritque Babylon*, 20 at *sed et
  cubabunt*, and 21 merged. Margins 1–7 were placed by 1750, and 8–17 come from fragments.
- **14**: 3 is split at *uteris in babylonium* and 4 merged; 9 is split at *qui te omnes sic* and 10 merged. 14 is merged, 16 split
  at *ubi qui te videbunt*, and 17 split at *orbem redegit* (mid-sentence) and merged. 21 is merged. 1738's 22–33 are
  then the KJV's 21–32 (margins 29–33 placed by sense only, reader 06).
- **15**: no edit (1738 = KJV).
- **16**: 10 is split at *sublatumque est gaudium* and merged; 13 is split at *et nunc ita pronuntiat* and 14 merged.

## Doubts

1. 7:10–11, where Castellio's parenthesis carries the KJV's 7:10 (see above).
2. 3:18–23, the ornaments, which are placed item by item without a one-to-one match.
3. The mid-sentence breaks: 3:17, 5:16, 6:3, 6:5, 7:22, 7:25, 8:8, 8:22, 10:4, 11:14, 11:16, 13:12, 14:10, 14:17.
   Each is placed at the word that opens the KJV's clause.
4. Margins lost in the gutter or to the scan, so 1738's own numbers there rest on 1750 or on sense: 1:2–9, 2:4–17,
   5:10–30, 7:14–24, 8:1–12, 9:15–20, 10:2–18, 11:12–16, 12, 13:1–17 and 14:24–33. The edits follow the KJV's sense
   in any case.
