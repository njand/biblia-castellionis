# Job 25–35: 1738's verses moved to the KJV's numbering (aligner 3)

Claude, 2026-11-29, following `ALIGN.md`. Edits: rows 45–70 of `data/versification/Job.draft.edits.tsv` (26 rows),
appended after aligners 1–2's 43 rows, all `approved` under decision 30's standing rule.

## Edits by op (26)

- **split** (12): 26:1 *quemnam tu*, 30:7 *homines et insani*, 30:18 *illo me in lutum*, 30:19 *mihi crudelis*, 33:9
  *eum occasiones*, 33:10 *tuosque pedes*, 33:12 *cur cum eo*, 33:27 *qui suam animam*, 34:5 *sibi in suo jure*
  (printed *iure*), 34:19 *qui nullam habet*, 34:27 *propterea quod*, 35:6 *sive sis* (printed *siue sis*).
- **merge** (14): 26:2, 30:18, 30:23, 30:25, 33:10, 33:12, 33:27, 33:32, 34:6, 34:18, 34:20, 34:28, 34:31, 35:7.
- **range / chapter / opens / absent**: none.

Most are split-and-merge pairs that move a verse start without changing the count (26:1–2, 30:18, 33:10, 33:12,
33:27, 34:5–6, 34:19–20, 34:27–28, 35:6–7); in 30 and 33 two splits balance two merges; ch. 34 loses two verses
(merges 34:18 and 34:31), 39 → 37. On one verse the split comes first, then the merge (versify needs the old start
still there).

## Test

`python -m pipeline versify Job --draft --to <scratch copy>` on both `text/draft/JOB.usfm` and
`text/orig/draft/JOB.usfm`: the same report for both (69 edits, 68 boundaries moved, 107 verses renumbered), no word
changed, and every verse of 25–35 has the same number of words in the two renumbered copies. **Chapters 25–35 all
have the KJV's verse counts** (34 newly: 37). The problems left are 36 and 38–41 (aligner 4). Every verse of 25–35 in
the renumbered draft was read beside the KJV.

## By chapter

- **25, 27, 28, 29, 31, 32**: unchanged, in step verse by verse.
- **26**: 1738's 1 *Cui Jobus, quemnam tu adjuvas? inquit:* = KJV 1 + 2a; split at *quemnam tu*, its 2 merged (reader
  06).
- **30**: as reader 07 found, with one difference of placement: KJV 8 split off at *homines et insani* (1738's 7 = KJV
  7–8); 1738's 8–16 = KJV 9–17; KJV 18 = 1738's 17 + *ut mea vestis tentetur,*; KJV 19 begins *illo me in lutum
  redigente*; 1738's 19 = KJV 20–21 (split at *mihi crudelis*); 20–21 = KJV 22–23; 22+23 = KJV 24; 24+25 = KJV 25; in
  step from 26.
- **33**: 1738's 9–12 regrouped as KJV 9 (*licet … purus mundusque sis,*), 10 (*eum occasiones … pro hoste habere,*),
  11 (*tuosque pedes … vias omnes.*), 12 (*Injuste tu quidem … Nam si major est homine Deus;*), 13 (*cur cum eo
  contendis …*); 1738's 13–25 = KJV 14–26; KJV 27 = 1738's 26 + *se improbe fecisse, illum non sibi par retulisse,*;
  KJV 28 begins *qui suam animam*; 1738's 28–30 = KJV 29–31; 31+32 = KJV 32; 33 = 33.
- **34**: KJV 6 begins at *sibi in suo jure injuriam fieri* (1738's 5), its 6 merged; 17+18 = KJV 17; 1738's 19 = KJV 18
  + 19a (split at *qui nullam habet*), 20 merged; 21–26 = KJV 20–25; 1738's 27 = KJV 26 + 27a (split at *propterea
  quod*), 28 merged; 29 = KJV 28; 30+31 = KJV 29; 32–39 = KJV 30–37 (reader 08's table, plus the 5/6 split it did not
  list).
- **35**: KJV 7 begins at the second limb of 1738's 6, *sive sis justus, quid illi conferes?*; its 7 merged.

## Judgment calls

1. **26:1, speaker before the speech, *inquit* inside it**: split where the speech begins, as aligner 2 did at 12:1,
   16:1, 23:1 (v. 1 = *Cui Jobus,*). Alternative: `range Job.26.1 2` with no merge.
2. **33:26–28 differs from reader 08's table.** Reader 08 counts 1738's 26 = KJV 27 and 27 = KJV 28; but 27's opening
   *se improbe fecisse, illum non sibi par retulisse* is KJV 27's 'perverted that which was right, and it profited me
   not'. KJV 28 begins at the relative clause *qui suam animam, ne iret in interitum, vindicaverit, ita ut vitae lumen
   adspiciat*, still inside the man's confession grammatically but matching KJV 28 word for word; split there.
   Alternative: leave Castellio's 27 whole as KJV 28 (`merge`/`split` on 33.27 dropped), which puts 'perverted … profited
   me not' in v. 28.
3. **34:5–6 split inside the reported speech** at *sibi in suo jure injuriam fieri* ('Should I lie against my right?'),
   a clause that stands clear; reader 08's table had 1738's 5–6 in step.
4. **30:11–12 left as Castellio divides.** KJV 11 ends 'they have also let loose the bridle before me', which is
   1738's 12 (renumbered) *adolescentes, abjecto erga me freno,*; but *adolescentes* is the subject of *labefaciunt*
   (KJV 12 'rise the youth … push away my feet') and the ablative absolute sits inside that sentence: no clean break,
   so the margin's verse stands (KJV 11 = *Quoniam Deus, laxato nervo, me adflixit:*).
5. **30:18–19 and 33:12–13 split inside one sentence**, at pieces that stand clear: *illo me in lutum redigente* (an
   ablative absolute within the result clause) and *cur cum eo contendis* (the main question after the *si* clause).
   34:19 and 34:27 likewise split at the third relative clause and at the *propterea quod* clause.
6. **32:21–22 left as Castellio divides.** KJV 22 opens 'For I know not to give flattering titles', which is the end of
   1738's 21 *quippe indulgendi nescius:*; Castellio makes it the reason for *nec ulli homini indulgebo* (KJV 21), so
   the margin's 22 at *alioqui* stands (as aligner 2 kept 20:2–3).
7. **Lead-ins left with the verse before**: 32:5 *indignatus sic contra verba fecit.* (KJV 6 'answered and said' is
   folded into it; 1738's 6 begins with the speech, as the KJV's 6 does after its formula) and 35:9 *sed non dicunt:*
   (KJV 10 'But none saith').
