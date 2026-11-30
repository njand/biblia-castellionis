# Job 12–24: 1738's verses moved to the KJV's numbering (aligner 2)

Claude, 2026-11-29, following `ALIGN.md`. Edits: rows 23–46 of `data/versification/Job.draft.edits.tsv`, appended after
aligner 1's 21 rows, all `approved` under decision 30's standing rule.

## Edits by op (24)

- **split** (12): 12:1 *nae vos viri* (printed *næ*), 12:25 *et, palpantes*, 14:2 *qui ceu*, 14:15 *quum quidem*, 16:1
  *istiusmodi*, 16:4 *vos hoc ore*, 20:12 *cui indulget*, 21:32 *quum sint eis*, 22:13 *et negas*, 22:14 *et, quum sit*,
  23:1 *etiamnum*, 24:17 *nam eis*. (Every anchor is spelled the same in the draft and the printed text but 12:1's.)
- **merge** (12): 12:3, 12:25, 14:2, 14:15, 16:4, 16:5, 20:29, 21:33, 22:13, 22:14, 23:2, 24:17.
- **range / chapter / opens / absent**: none.

(12:25, 14:2, 14:15, 16:4, 22:13, 22:14 and 24:17 each have a split and a merge on the same verse, which moves its
start to the KJV's without changing the count.)

## Test

`python -m pipeline versify Job --draft --to <scratch copy>` on both `text/draft/JOB.usfm` and
`text/orig/draft/JOB.usfm`: the same report for both (45 edits, 44 boundaries moved, 55 verses renumbered), no word
changed, and every verse of 12–24 has the same number of words in the two renumbered copies. **Chapters 12–24 all
have the KJV's verse counts** (they had them before too; the edits fix divisions the counts hid). The problems left
are 34, 36 and 38–41 (later aligners). Every verse of 12–24 in the renumbered draft was read beside the KJV.

## By chapter

- **12**: 1738's 1 = KJV 1–2 (*Hic Jobus, | nae vos viri estis, inquit, …*), its 2–3 = KJV 3 (merged). KJV 25 begins at
  *et, palpantes*: the draft had put the verse at the line start *solitudines*, the last word of KJV 24's 'wilderness'
  (reader 03 places the margin's *25* at *et,palpantes*).
- **13, 15, 17, 18, 19**: unchanged, in step verse by verse.
- **14**: two verse starts the draft set at line starts, moved to where readers 04 placed the margin numerals and the KJV
  begins: 2 at *qui ceu* (the draft's 2 began inside *mise-riae*), 15 at *quum quidem* (*mei mutatio veniat* ends KJV
  14 'till my change come').
- **16**: 1738's 1 = KJV 1–2 (split at *istiusmodi multa audivi*); its 2 = KJV 3; KJV 4 = its 3 + *communicarem …
  caput quassarem,*; KJV 5 = *vos hoc ore confirmans,* + its 5 *et oratione mea sublevans.*; from 6 in step. This
  answers reader 04's question (how 16:18–22 come back to the KJV): 1738 catches up within 16:3–5.
- **20**: 1738's 12 = KJV 12–13 (split at *cui indulget*), 13–27 = KJV 14–28, 28–29 = KJV 29 (merged), as reader 05
  found.
- **21**: KJV 33 begins at the third *quum* clause of 1738's 32, *quum sint eis suaves scrobium glebae* (split, and
  1738's 33 merged into it).
- **22**: 1738's 12–14 regrouped as KJV 12 (*Nonne Deus … quam sint alta,*), 13 (*et negas … per caliginem judicet,*),
  14 (*et, quum sit in nubium latebra …*), as reader 05 found; in step from 15.
- **23**: 1738's 1 = KJV 1 + 2a (split at *etiamnum tristis est oratio mea*), its 2 (*ingravescit*, no numeral printed)
  joins KJV 2.
- **24**: KJV 17 begins at *nam eis et matutinum*; *nesciunt lucem,* (the margin's 17) is KJV 16's end 'they know not
  the light'.

## Judgment calls

1. **12:1, 16:1, 23:1: the speaker set before the speech, *inquit* inside it.** In each, Castellio names the speaker
   (*Hic Jobus,* / *At Jobus contra,* / *Et Jobus,*) and runs straight into the speech, with *inquit* after its first
   words. The KJV gives the speaker formula its own verse, so I split where the speech begins, leaving v. 1 as the
   speaker's name alone and *inquit* in v. 2 with the words it interrupts. ALIGN.md's rule that lead-ins stay with the
   verse before covers a lead-in that ends before the speech; here the speech starts before *inquit*. Alternative, as
   aligner 1 did for 3:1: `range Job.12.1 2` (and likewise 16:1, 23:1), numbering the verse 1-2 and keeping the
   speaker and the first words together; each would then need its follow-on merge or split changed.
2. **20:2–3 left as Castellio divides.** KJV 2 ends 'and for this I make haste', which is the opening of 1738's 3 *et
   quia festino,*; but in the Latin that clause gives the reason for *audiam* (KJV 3), as aligner 1 kept 9:15–16 when
   the clause was the protasis of the next verse. Alternative: `split Job.20.3 ignominiosam` + `merge Job.20.3`.
3. **17:11–12 left as Castellio divides.** KJV 11 ends 'even the thoughts of my heart'; Castellio makes *animi mei
   sollicitudines* the subject of 12's *ex nocte diem faciunt* (KJV 12), so the margin's break before it stands.
4. **21:19–20 left as Castellio divides.** KJV 19 ends 'he rewardeth him, and he shall know it', which is 1738's 20
   *remuneretur ipsum, ita ut exitium suum sentiat*; but *exitium suum* is also the object of *suisque cernat oculis*
   (KJV 20 'His eyes shall see his destruction'), so there is no clean break; the margin's 20 stands.
5. **20:12 and 22:14 split inside one sentence**, at clauses that stand clear: 20:13 at the third clause of the
   protasis (*cui indulget, nec id deserit*), 22:14 at the second limb of *perinde ac si* (*et, quum sit in nubium
   latebra, non cernat*).
6. **The draft's line-start verse markers.** 12:25, 14:2 and 14:15 were set by the draft at the start of the line
   beside the margin numeral, not at the word where readers 03–04 placed the verse; the splits and merges move them.
   At 14:1–2 this leaves *mise riae* (the word *miseriae* divided at the line end) in one verse but still as two
   pieces, as the draft has it: a fault of the draft's builder (it does not rejoin a hyphenated word across a verse
   marker), not of the numbering. It should be joined when the draft is rebuilt or settled.
