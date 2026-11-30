# Job 36–42: 1738's verses moved to the KJV's numbering (aligner 4)

Claude, 2026-11-29, following `ALIGN.md`. Edits: rows 70–86 of `data/versification/Job.draft.edits.tsv` (17 rows),
appended after aligners 1–3's 69 rows, all `approved` under decision 30's standing rule.

## Edits by op (17)

- **split** (7): 36:22 *quam ut ab eo* (printed *quam vt ab eo*), 36:29 *in quas quidem*, 36:31 *cui dum nuntiat*,
  37:6 *concludit omnes*, 37:22 *veniente a septemtrionibus*, 39:34 *an, qui cum*, 39:36 *tam vilis ego*.
- **merge** (7): 36:29, 36:32, 37:7, 37:22, 39:4, 39:35, 39:37.
- **chapter** (1): 39:4, anchor *An tempus nosti* (with the merge of 39:4, see below).
- **opens** (2): 39:34, 40:20.
- **range / absent**: none.

Where a split and a merge fall on the same verse (36:29, 37:22) the split row comes first, as aligner 3 found.

## Test

`python -m pipeline versify Job --draft --to <scratch copy>` on both `text/draft/JOB.usfm` and
`text/orig/draft/JOB.usfm`: the same report for both, **"86 edits, 83 boundaries moved, 203 verses renumbered;
checks passed (same words, KJV verse counts)"**. Every chapter of Job, 1–42, now has the KJV's count (3:1 is the
range `\v 1-2`, so the files carry 1069 verse markers for the KJV's 1070). Every verse of the book has the same
number of words in the two renumbered copies. Every verse of 36–42 in the renumbered draft was read beside the KJV.

## By chapter

- **36** (32 → 33): 1738's 22 = KJV 22–23, split at *quam ut ab eo quisquam facti rationem exigat* (KJV 23 'Who hath
  enjoined him his way? or who can say, Thou hast wrought iniquity?'); 23–28 = KJV 24–29 (n+1). Reader 09's table
  runs 23–32 = KJV 24–33 straight; read closer, two boundaries move: KJV 29 = 1738's 28 + *Quae sunt ejus umbraculi
  elationes,* ('the noise of his tabernacle'), KJV 30 begins *in quas quidem suum lumen explicans maris radices
  tegit* ('he spreadeth his light upon it, and covereth the bottom of the sea'); 30 = KJV 31; KJV 32 = *Lucem palmis
  tegit, curatque, ut ei occurratur,*, KJV 33 = *cui dum nuntiat alteram: accedit adversus adscendentem ira.* (the
  Hebrew's 'declareth concerning it … concerning him that goeth up').
- **37** (24, divided otherwise): KJV 7 begins at *concludit omnes homines* ('He sealeth up the hand of every man'),
  1738's 7 *ut intelligaet …* merged into it; KJV 22 begins at *veniente a septemtrionibus auro* ('Fair weather
  cometh out of the north'), 1738's 22 merged so that *quem praeteriens ventus expurgavit,* ends KJV 21 ('the wind
  passeth, and cleanseth them'). The rest in step (reader 09's table).
- **38** (38 → 41): 1738's 38:1–38 in step; 1738's 39:1–3 (*Num tu leaenae* … *dum sine pastu vagantur?*) end it as
  KJV 38:39–41.
- **39** (38 → 30): 1738's 39:4–33 = KJV 39:1–30 (n−3), read verse by verse: goats, wild ass, unicorn, ostrich,
  horse, hawk, eagle all in step.
- **40** (28 → 24): KJV 40:1 *Tum Jobum adloquens Jova:*, 2 *an, qui cum omnipotente contendit, inquit, eum coarguet?
  Qui contra Deum argumentatur, ei contradicet?*, 3 *At Jobus Jovae respondens,*, 4 *tam vilis ego, inquit, quid tibi
  respondeam? meam manum meo ori admoveo;*, 5 *semel locutus …* (1738's 39:34–38, readers 09–10); 1738's 40:1–19 =
  KJV 40:6–24.
- **41** (25 → 34): 1738's 40:20–28 (*An tu balaenam hamo trahes* … *ut vel ad ejus conspectum consternere*) = KJV
  41:1–9; 1738's 41:1–25 (*Nemo tam ferox est* … *Altissima quaeque despicit*) = KJV 41:10–34.
- **42**: unchanged, in step (17).

## The chapter breaks (38–41)

The three markers keep their numbers; only their places move:

1. `chapter Job.39.4` anchor *An tempus nosti* moves 1738's `\c 39` from before its 39:1 into 39:4 at its first
   words, so 39:1–3 fall into ch. 38. Because the anchor is the verse's first words, the op leaves 39:4's own marker
   empty before the new `\c 39`; `merge Job.39.4` removes it. (`chapter` is the only op that moves a break forward;
   versify writes `\nb` after the new `\c` when the words before the anchor are empty, but `--draft` relays the
   BSB's paragraphs afterwards and the renumbered copy has `\c 39` `\p`, as it should. On the settled text, without
   the relay, that `\nb` would want to be `\p`.)
2. `opens Job.39.34` moves 1738's `\c 40` back before its 39:34, which opens ch. 40 as KJV 40:1.
3. `opens Job.40.20` moves 1738's `\c 41` back before its 40:20 (*An tu balaenam*), which opens ch. 41; 1738's own
   ch. 41 thus has no marker of its own and its 25 verses follow as KJV 41:10–34. Nothing is removed: the marker the
   brief says "goes" is the one moved.

## Judgment calls

1. **36:22–23 split inside one comparison**, *major est viribus, quam ut ab eo quisquam facti rationem exigat*: the
   *quam ut* clause holds the whole of KJV 23 (no one can call him to account or say he has done wrong) and stands
   clear as a clause. Alternative: leave 1738's 22 whole and record `absent Job.36.23`.
2. **36:29–30 and 36:32–33 split at relative clauses** (*in quas quidem …*, *cui dum nuntiat alteram*), as aligner 3
   split at 34:19; reader 09's simple n+1 table would put 'the noise of his tabernacle' in v. 30 and 'sheweth
   concerning it' in v. 32. Alternative: drop the four rows (36:29 split/merge, 36:31 split, 36:32 merge); the count
   is the same.
3. **37:6–7 split between the instrument and its verb**: *et nimbosa pluvia suae potentiae ‖ concludit omnes
   homines*. The ablative is grammatically the means of *concludit*, but the words fall exactly on the KJV's verses
   ('to the great rain of his strength' | 'He sealeth up the hand of every man'). Alternative: leave Castellio's
   division (drop the 37:6 split and 37:7 merge), which leaves 'sealeth up the hand of every man' in v. 6 and only
   the purpose clause in v. 7.
4. **37:21–22 split at the ablative absolute** *veniente a septemtrionibus auro*, as aligner 3 split at 30:18.
5. **40:1–4 (1738's 39:34, 39:36): the speaker before the speech, *inquit* inside it**, split where the speech
   begins, as at 12:1, 16:1, 23:1 and 26:1. 1738's 40:1 *Et Jova Jobum ex turbine adloquens:* is already its own verse
   (KJV 40:6), as is 42:1.
