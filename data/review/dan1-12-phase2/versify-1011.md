# Daniel 10:21–11:45: versification rows (`versify-1011.tsv`, 22 rows)

Checked with a scratch copy of Ezekiel's `vcheck.py` (Dan) on a scratch copy of `text/draft/DAN.usfm`, with these 22 rows
alone: *22 edits, 22 boundaries moved; checks passed* (words unchanged); chapters 10, 11 and 12 have 21, 45 and 13 verses, the
KJV's. (The repo's earlier 69 rows, which the draft already carries, must not be added to the scratch run: their ids are
no longer in the draft, so the tool refuses on `Dan.3.31`. In the final `Dan.draft.edits.tsv` they stay first, mine follow.)
Compared against the KJV, the Vulgate, the BSB and (for the half-verses) the Hebrew's clause order; all `at` ids are the draft's
current numbering; split rows come before the merge at the same `at`, and the 10:21 split before the break row.

The draft ran one verse behind from 10:21 (KJV 11:1 and the first clause of 11:2 are inside it); merges and splits then bring it
back. Every verse not listed below only changes number (the shift is +1 after 10:21, then 0 once the merges and splits balance).

- **10:21** split at *et nunc tibi verum indicabo* (KJV 11:2a), then the break (`opens`) at *a quo ego quoque* (KJV 11:1). Chapter 10
  ends *excepto Michaele duce vestro,* with a comma: the sentence runs on across the break, so the new chapter 11 opens with `\nb`
  (not `\p`) and begins in lower case (*a quo*). The quotation (the angel's) stays open across the break as in the layout file.
- **11:1** merge (KJV 11:2b, the three kings): it follows *et nunc tibi verum indicabo.* in KJV 11:2.
- **11:6** merge (KJV 6b; 6 is one verse). **11:9** split at *seque in regnum regis australis* (KJV 9) and merge (the first half is KJV 8b).
- **11:11** split at *victor animo superbiet* (KJV 12). **Unsure**: the cut falls between *ac potitus exercitu* and *victor*; *potitus
  exercitu* may render 12's "taken away the multitude" (Hebrew 12 opens *wenasa' hehamon*) rather than 11's "given into his hand". Kept
  with 11 (BSB 12 "When the army is carried off, ... proud in heart" = *victor animo superbiet*).
- **11:14** split at *quo minus eos adgressus* (KJV 16, "he that cometh against him shall do according to his own will"). **Unsure** (small):
  r3 had not marked this cut (it put only 16b in 14); the Vulgate's 16 opens *Et faciet veniens super eum juxta placitum suum*, which is
  Castellio's *quo minus eos adgressus, suo utatur arbitrio*, so 16a belongs with 16.
- **11:20** split at *cum quo per speciem* (KJV 23, "after the league made with him"); **11:21** split at *ac regionis opulentissima*
  (KJV 24) and merge (its first clause is KJV 23b); **11:22** merge (rest of 24).
- **11:24** merge (KJV 25a+b in 11:23 and 11:24), **11:25** split at *et, a suismet* (KJV 26, "they that feed of the portion of his meat")
  and merge (*quoniam insidiis petetur,* is 25c). **Unsure**: the KJV's 26 begins with "Yea, they that feed ..."; Castellio's *et, a suismet
  convictoribus* is the clause, but the comma after *et* is his punctuation, so the new verse starts with *et,*.
- **11:30** split at *foedifragos autem* (KJV 32a, "such as do wickedly against the covenant shall he corrupt by flatteries": the end of
  1738's 30 is the KJV's 32, not 31; r3 had it in 31), and **11:31** merge (32b). The anchor is `foedifragos autem|fœdifragos autem` (the printed form).
- **11:36** merge (11:35 and 11:36 are KJV 36). The draft's `\p` before 11:36 falls inside this verse (and 1738 has no indent inside the
  chapter): the tool puts it before the new `\v 36`; Claude decides whether it stays.
- **11:40** merge (39 whole). **11:41** split at *invadetque terram nobilem* (KJV 41; the printed form is *inuadetque*, so
  the anchor gives both) and **11:42** merge (41b, Edom and Moab). **11:43** split at *thesaurisque potietur* (KJV 43).
- 11:44 and 11:45 are KJV 44 and 45; 12 matches the KJV from 12:1 unchanged (13 verses).

## Places unsure of

The half-verse boundaries at 11:12, 11:16, 11:26 are placed by sense (Castellio paraphrases; no margin number is involved since the draft's
verse numbers in this stretch were already by 1738's own numbering that runs a verse behind). Where a split was kept after a comma
(*et, a suismet*; 11:12's *victor*) the new verse begins in lower case, as the draft has it. The layout file's quotation marks (the
angel's speech, open from 10:21 to 11:45; the reopening “ at 11:1 per r3 convention 5) are tied to the draft's old verse ids: the opening
“ at the old 11:1 now falls at the start of the KJV's 11:2b (after *et nunc tibi verum indicabo.*), and `\nb` replaces the `\p` there.
