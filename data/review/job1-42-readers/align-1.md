# Job 1–11: 1738's verses moved to the KJV's numbering (aligner 1)

Claude, 2026-11-29, following `ALIGN.md`. Edits: rows 2–22 of `data/versification/Job.draft.edits.tsv` (created
here, with its header), all `approved` under decision 30's standing rule.

## Edits by op (21)

- **split** (13): 1:13 *venit ad Jobum*, 1:14 *irruerunt Sabaei*, 3:13 *cum orbis regibus*, 3:14 *aut cum
  principibus*, 4:19 *qui a mane*, 6:15 *glacie infuscatus*, 6:16 *qui, quandocumque*, 6:28 *an sit in lingua*, 7:14
  *adeo ut meus animus*, 7:16 *eumque quotidie*, 9:25 *Mea quidem aetas*, 11:5 *ac tibi patefaciat*, 11:19 *quum
  interea impii*. (Anchors give the printed form after `|` wherever it differs: *Iobum*, *Sabæi*, *vt*, *ætas*.)
- **merge** (7): 1:14, 1:18, 3:5, 3:14, 6:16, 9:25, 11:6.
- **range** (1): 3:1 numbered 1-2.
- **chapter / opens / absent**: none.

## Test

`python -m pipeline versify Job --draft --to <scratch copy>` on both `text/draft/JOB.usfm` and
`text/orig/draft/JOB.usfm`: the same report for both (21 edits, 20 boundaries moved, 36 verses renumbered), no word
changed, and every verse has the same number of words in the two renumbered copies. **Chapters 1–11 all now have the
KJV's verse counts** (1: 22, 2: 13, 3: 26, 4: 21, 5: 27, 6: 30, 7: 21, 8: 22, 9: 35, 10: 22, 11: 20); the problems left
are in 34, 36 and 38–41 (later aligners). Every verse of 1–11 in the renumbered draft was read beside the KJV.

## By chapter

- **1**: KJV 14 begins inside 1738's 13 (*venit ad Jobum nuntius*) and KJV 15 inside its 14 (*irruerunt Sabaei*); 1738's
  17 (*Quum adhuc … qui sic ait:*) and 18 (*filii filiaeque tuae … epulabantur*) are one KJV verse, 18 (reader 01).
- **2**: unchanged. KJV 2 'And the LORD said unto Satan' is the end of 1738's 1, *Jova satanem sic interrogavit:*; a
  lead-in, so it stays with the verse before, and 2 begins at *undenam ades?* as 1738 numbers it.
- **3**: 1738's 1 = KJV 1–2 (range); 1738's 4 and 5 (*Eum foedent tenebrae* | *Ei nubes incubet*) are the two halves of
  KJV 5 (merged); KJV 14 begins at *cum orbis regibus* (end of 1738's 13) and KJV 15 at *aut cum principibus* (inside
  1738's 14). So 1738 runs one behind only from its 15, not "throughout" as reader 01 put it: his 2–3 are the KJV's 3–4,
  4–5 the KJV's 5, 6–13 the KJV's own numbers.
- **4**: 1738's 19 runs on into KJV 20 (*qui a mane ad vesperum contusi*), split there.
- **5, 8, 10**: unchanged.
- **6**: KJV 16 begins at *glacie infuscatus* (end of 1738's 15) and KJV 17 at *qui, quandocumque calescit* (inside his
  16); his 28 is KJV 29–30, split at *an sit in lingua mea iniquitas*.
- **7**: 1738's 14 = KJV 14–15 (split at *adeo ut*), 16 = KJV 17–18 (split at *eumque quotidie*).
- **9**: 1738's 25 opens with *Quod si non ita est, ubinam est ipse?*, KJV 24's end: split at *Mea quidem aetas* and the
  clause joined to 24 (count unchanged).
- **11**: KJV 6 begins at *ac tibi patefaciat arcana sapientiae* (end of 1738's 5); 1738's 19 = KJV 19–20, split at
  *quum interea impii*.

## Judgment calls

1. **3:1 as a range (1-2), not a split.** *Deinde Jobus aperto ore diem suam hujusmodi verbis loquens exsecratus est:*
   puts KJV 2's 'And Job spake, and said' (*hujusmodi verbis loquens*) between the object of KJV 1's 'cursed his day'
   (*diem suam*) and its verb (*exsecratus est*): no clean break. `absent` would leave the following verses numbered one
   short (it moves nothing), so a range, as Josh 4:15. Alternative, if Nathan prefers a split: `split Job.3.1
   hujusmodi verbis|huiusmodi verbis`, which divides *diem suam | … exsecratus est*.
2. **3:4–5 merged**: two short Latin sentences for one KJV verse; neither is a separate KJV verse.
3. **9:15–16 left as Castellio divides.** KJV 15 ends 'but I would make supplication to my judge', which is the opening
   of 1738's 16 *sin judici meo supplicarem,*; but in the Latin that clause is the protasis of *non crederem* (KJV 16),
   so the margin's break before *sin* stands.
4. **Lead-ins kept with the verse before**: 1:14 *qui sic ei retulit:*, 1:18 *qui sic ait:*, 2:1 *sic interrogavit:*,
   10:1 *sic Deum adloquar:* (KJV 10:2 'I will say unto God').
5. **9:33**: the margin's misprinted *25* (reader 03) is already 33 in the draft; nothing to do.
