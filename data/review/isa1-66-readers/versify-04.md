# Isaiah 50–66: versification (versifier 4)

*Claude, 2026-12-04.* 18 rows appended to `data/versification/Isa.draft.edits.tsv` after versifiers 1–3's 238 (rows
240–257), all `approved` under decision 30's standing rule. Each draft verse was
compared with the KJV's verse of that number (first and last words side by side, then the full text where they
disagreed or where the readers' notes, `reader-16.md`–`reader-20.md`, "Against the KJV", named a difference). Anchors
carry 1738's printed spelling after `|` where it differs (u/v, i/j), from `data/witnesses/read-1738/Isa1-66.tsv`.

**Check:** `python -m pipeline versify Isa --draft --to SCRATCH\ISA.usfm` (on a fresh copy of the draft): 256 edits,
255 boundaries moved, "checks passed (same words, KJV verse counts)". Every chapter 1–66 of the copy has the KJV's
count; 50–66: 11, 23, 15, 12, 17, 13, 12, 21, 14, 21, 22, 11, 12, 19, 12, 25, 24. Every moved boundary was read in the
copy beside the KJV.

## Per chapter

- **50**: no edit (margins 1–8 in the gutter, placed by sense and 1750, reader 16; they agree with the KJV).
- **51**: 14 split at *ultro citroque* (mid-sentence) and merged: *Ubi vero est tyranni furor,* is KJV 13's 'and
  where is the fury of the oppressor?' (reader 16).
- **52, 53, 54, 55**: no edit. 52:14–15 already divides Castellio's *Quam … tam* as the KJV's 'As … So'.
- **56**: 9 split at *bestias omnes agrestes* (mid-sentence) and merged: *item praeter eos colligam ad eorum
  collectitios* is KJV 8's 'Yet will I gather others to him' (reader 17).
- **57**: 18 split at *hanc creans orationem* (mid-sentence) and 19 merged: KJV 19 opens 'I create the fruit of the
  lips' (reader 18).
- **58**: 6 split at *Enimvero hoc est* and merged: *Hoccine vocandum est jejunium, et favorabilis Jovae dies?* is KJV
  5's 'wilt thou call this a fast' (reader 18).
- **59**: 16 split at *neminemque animadvertens* (mid-sentence) and merged: *Quo viso, Jova dolet, non esse jus* is
  KJV 15's 'and the LORD saw it, and it displeased him' (reader 18).
- **60, 61**: no edit.
- **62**: 10 split at *Ecce Jova nuntiat* and 11 merged (KJV 11 'Behold, the LORD hath proclaimed unto the end of the
  world'; reader 19). 6–7 kept: see doubt 1.
- **63**: 8 split at *ut in tot periculis* (mid-sentence) and 9 merged: KJV 9's 'the angel of his presence saved them'
  is *ejus adparitore angelo eos conservante* (reader 19).
- **64**: no edit (margins 1–11 in the gutter, placed by sense, reader 19; they agree with the KJV).
- **65**: 15 split at *ita ut, qui sibi placebit* (mid-sentence) and 16 merged: KJV 16 'That he who blesseth himself in
  the earth'. No reader named it.
- **66**: 4 split at *tam ego eorum* (mid-sentence) and merged: *Quam ipsi suos mores deligunt, suisque flagitiis
  animo delectantur* is KJV 3's 'Yea, they have chosen their own ways' (reader 20).

## Doubts

1. **62:6–7, no edit.** 1738's 7 opens *Qui Jovam memoratis, nolite vel vobis ipsis, vel ei intermissionem dare*:
   *Qui Jovam memoratis* and *vel vobis ipsis* answer KJV 6's last clause 'ye that make mention of the LORD, keep not
   silence', *vel ei* KJV 7's 'And give him no rest'. Both halves hang on one *nolite … dare*, so any split cuts the
   clause from its verb: 1738's boundary kept (reader 19 noted the difference; margin seen).
2. **57:12–13, no edit.** *neque te quiritantem juvabunt defendentve tui cateruarii* answers both KJV 12's end 'for they
   shall not profit thee' and KJV 13's 'When thou criest, let thy companies deliver thee' in one clause; 1738's
   boundary kept.
3. **63:8–9 and 66:3–4** split a dependent clause from its main clause: *ita praebuit, | ut in tot periculis …* and
   *Quam ipsi … delectantur, | tam ego … deligam*. Each part keeps its own verb, so the rule was applied; the
   alternative is to keep 1738's boundaries (KJV 9a in 63:8, KJV 3b in 66:4).
4. **57:19**: *hanc creans orationem* is a participle phrase on *reddam*'s subject, moved into 19 by the KJV's 'I create
   the fruit of the lips'. **65:16**: *ita ut* begun with *ita*, the KJV's 'That'.
5. **Mid-sentence breaks**: 51:14, 56:9, 57:19, 59:16, 63:9, 65:16, 66:4. Each is at the word that opens the KJV's
   clause.
6. **Margins placed by sense** (the readers' numbers, not the edits): 50:1–8, 51:19–23, 52:1–15, 53:1–3, 54:13–17,
   55:1–13, 56:1–3, 58:8–14, 59:1–2, 60:6–17, 63:19, 64:1–11, 65:23–25, 66:15, 66:20. The edits follow the KJV's
   sense in any case; reader 17's weak calls (54:12 *et*, 55:4 *quem populorum*) and reader 19's (64:2 *et quasi
   incendio*) agree with the KJV's starts.
