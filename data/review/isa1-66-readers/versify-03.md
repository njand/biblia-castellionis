# Isaiah 34–49: versification (versifier 3)

*Claude, 2026-12-04.* 48 rows appended to `data/versification/Isa.draft.edits.tsv` after versifiers 1–2's 190 (rows
192–239), all `approved` under decision 30's standing rule. Each draft verse was compared with the KJV's verse of that
number (first and last words side by side, then the full text where they disagreed or where the readers' notes,
`reader-11.md`–`reader-16.md`, "Against the KJV", named a difference). Anchors carry 1738's printed spelling after `|`
where it differs (u/v, i/j, æ), from `data/witnesses/read-1738/Isa1-66.tsv`; where the anchor runs over a printed
line break (*neue vos E-/zechias*, *digres-/sus*, *quum fu-/turum*) the joined word is given.

**Check:** `python -m pipeline versify Isa --draft --to SCRATCH\ISA.usfm` (on a fresh copy of the draft): 238 edits,
"checks passed (same words, KJV verse counts)". Chapters 34–49 then have the KJV's counts (17, 10, 22, 38, 22, 8, 31,
29, 25, 28, 28, 25, 13, 15, 22, 26). Every moved boundary was read in the copy beside the KJV.

## Per chapter

- **34**: no edit (1738 = KJV; margins 1–17 in the gutter, placed by sense, reader 11).
- **35**: 5 split at *tunc cervi ritu* and 6 merged (KJV 6 'Then shall the lame man leap'); 9 split at *Jovaeque
  clientes* (mid-sentence) and 10 merged (KJV 10 'And the ransomed of the LORD shall return'). Margins seen.
- **36**: equal counts, four boundaries moved. 2 split at *misit Lachi* (mid-sentence; *eisque captis* = KJV 1 'and
  took them') and merged; 4 split at *verba orationis* and 5 merged; 15 split at *Nolite Ezechiae* and 16 merged; 17
  split at *neve vos Ezechias* (mid-sentence) and 18 merged.
- **37**: the most moved. 5 split at *Esajas illis respondit*, 6 merged; 14 split at *apud eum precatur*
  (mid-sentence); 15 split at *praebe Jova aurem* (mid-sentence), 16 merged; 17 split at *deosque flammis*
  (mid-sentence), 18 merged; 21 merged (1738's 20–21 = KJV 21); 34 split at *me eam meo praesidio* (mid-sentence,
  the ablative absolute); 36 split at *digressus illinc* (mid-sentence) and merged (*Mane ubi surrectum est, conspecta
  tanta strage* = KJV 36b); 37 split at *eum, in aede Nesrochi* (mid-sentence) and merged; 38 merged.
- **38**: 6 split at *teque et urbem* (mid-sentence) and merged: *en ego aetati tuae annos addo quindecim* is KJV 5b.
- **39, 40**: no edit.
- **41**: 23 split at *significate futura* (mid-sentence) and merged: *aut ventura eloquimini nobis* is KJV 22b 'or
  declare us things for to come'. 27 split at *adeo et omnes* (KJV 29) and *Nam istorum quidem* (KJV 28): 1738 prints
  no 28 or 29 (reader 13).
- **42**: 12 split at *adficiatur Jova gloria* and merged (*ovent Petrae incolae, ex montium vertice vociferantes* = KJV
  11b); 17 split at *cedent retro* (mid-sentence) and merged (*quas me res illis faciente, nec eos deserente* = KJV 16
  'These things will I do unto them, and not forsake them').
- **43**: no edit (margins 1–23 placed by sense, reader 14; they agree with the KJV).
- **44**: 10 split at *quum futurum sit* (mid-sentence) and 11 merged; 18 split at *Non revocat in mentem* and 19
  merged; 22 split at *qui delicta peccataque* (mid-sentence) and merged (*O Israelita, ne obliviscere mei* = KJV 21b).
- **45**: no edit.
- **46**: 10 split at *qui secutura praesignifico* (mid-sentence) and merged (*Deum, cujus nullus sit similis* = KJV 9
  'there is none like me').
- **47**: no edit (see doubt 3).
- **48**: 21 split at *neque sitiunt* (mid-sentence) and merged (*redemit suos Jova Jacobidas* = KJV 20 'The LORD hath
  redeemed his servant Jacob').
- **49**: 5 split at *dicit, inquam* and 6 merged (KJV 6 'And he said, It is a light thing').

## Doubts

1. **37:37–38**: 1738's 37 *ubi postquam consedit, eum, in aede Nesrochi dei sui adorantem, …* Reader 12 takes it
   all as KJV 38a. I read *ubi postquam consedit* ('where, after he had settled') as KJV 37's last clause 'and dwelt
   at Nineveh', after *Ninivem repetiit*, and began KJV 38 at *eum, in aede Nesrochi* ('as he was worshipping in the
   house of Nisroch'). That splits a *postquam* clause from its main clause; the other choice is a split at *ubi
   postquam* (KJV 37 ending at *repetiit,*).
2. **37:18–19**: *earumque terras deosque flammis incenderunt*: *terras* and *deos* share one verb, so the KJV's 18
   ('and their countries') ends without its verb and 19 opens at *deosque flammis incenderunt*.
3. **47:12–13**: no edit. KJV 13 opens 'Thou art wearied in the multitude of thy counsels', Castellio's *et, prae
   multitudine tuorum consiliorum fatigata, corroborari.* at the end of 1738's 12; but *corroborari* is KJV 12's 'if
   so be thou mayest prevail' and the participle hangs on it, so a split at *prae multitudine* would carry KJV 12's
   verb into 13. 1738's boundary kept (margin lost at 858 col. 1's cut edge; placed by 1750 and sense, reader 15).
4. **41:22–23, 44:10–11, 49:5–6**: boundaries moved against the readers' seen margins, by the rule. 41:23: 1738's 23
   *aut ventura eloquimini nobis* is KJV 22's 'or declare us things for to come' (reader 13 took 1738's start as the
   KJV's). 44:11: reader 14 put the KJV's start at *ut omnes ejus socios*; the clause begins at *quum futurum sit*.
   49:6: *dicit, inquam:* (Castellio's resumptive 'saith he, I say') moved into 6 as KJV 6's 'And he said'.
5. **Mid-sentence breaks**: 35:10, 36:2, 36:18, 37:15, 37:17, 37:19, 37:35, 37:37, 37:38, 38:6, 41:23, 41:29, 42:17,
   44:11, 44:22, 46:10, 48:21. Each is at the word that opens the KJV's clause.
6. **Margins placed by sense or by 1750** (the readers' numbers, not the edits): 34:1–17, 35:1–3, 37:1–6, 38:3–16,
   40:27–31, 41:1–22, 43:1–23, 44:20–28, 47:3–15, 48:2–12. The edits follow the KJV's sense in any case. 48:21's
   numeral (*redemit* or *dicite*, reader 15) does not matter: the KJV's 21 begins at *neque sitiunt* either way.
