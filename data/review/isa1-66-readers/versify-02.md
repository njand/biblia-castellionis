# Isaiah 17–33: versification (versifier 2)

*Claude, 2026-12-04.* 69 rows appended to `data/versification/Isa.draft.edits.tsv` after versifier 1's 121 (rows
123–191), all `approved` under decision 30's standing rule. Each draft verse was compared with the KJV's verse of that
number (first and last words side by side, then read closely where they disagreed), using the readers' notes
(`reader-07.md`–`reader-11.md`, "Against the KJV"). Anchors carry 1738's printed spelling after `|` where it differs
(u/v, i/j, æ), taken from `data/witnesses/read-1738/Isa1-66.tsv`.

**Check:** `python -m pipeline versify Isa --draft --to SCRATCH\ISA.usfm` (on a fresh copy of the draft) runs with no
word changed and no anchor missing. Chapters 17–33 then have the KJV's verse counts (14, 7, 25, 6, 17, 25, 18, 23, 12,
21, 13, 29, 24, 33, 9, 20, 24); the only problem left is 41 (27/29), in a later block. Every chapter of the copy was
read verse by verse beside the KJV, every moved boundary included.

## Per chapter

- **17**: 4 split at *et accidet perinde* and 5 merged (1738's 4 = KJV 4–5a). 11 split at *posteaquam curaveris*
  (mid-sentence) and merged: *propterea quum … conseveris* is KJV 10b. 15 merged (= KJV 14b).
- **18**: 1 split at *quae dimittis* (KJV 2 'That sendeth ambassadors') and 2 merged.
- **19**: 5 split at *et destitutis fluviis*, 6 split at *virentes secundum* and merged; 8 merged (1738's 7–8 = KJV 8);
  9 split at *laceris illius* (mid-sentence); 11 merged (1738's 10–11 = KJV 11); 24 split at *quam eis conciliabit*
  (mid-sentence; 1738 has no 25). Margins 2–16 rest on gutter fragments and 1750 (reader 07).
- **20**: 2 split at *sic dixit Jova* and 3 merged; 5 split at *atque ita tum dicent* and 6 merged. Margins seen; 1738's
  numerals stand beside the lines and differ from the KJV by a clause.
- **21**: 7 split at *clamat leo* (mid-sentence) and 8 merged; 15 split at *qui arma, qui strictos* (mid-sentence) and
  merged. Margins 9–17 by 1750 and sense.
- **22**: 1738's 22 verses spread over the KJV's 25. 1 split at *turbarum plena* (mid-sentence, the vocatives) and 2
  merged; 4 merged; 8 split at *estque vallium* and merged; 9 split at *videntesque tot*; 10 split at *et
  conceptaculum* and 11 merged; 12 split at *erit voluptas* (mid-sentence) and 13 merged; 17 split at *convolutumque
  tamquam*; 18 split at *eumque tuo et vestitu* and *adsciscam meum* (mid-sentence, after the ablative absolute
  *tum te … everso*); 20 split at *atque in eo suspendent* and 21 merged. 22:12–13 is not in reader 08's list: 1738's
  12 ends *erit voluptas et laetitia:*, the KJV's 13 'And behold joy and gladness'.
- **23**: 5 merged (1738's 4–5 = KJV 4); 12 split at *atque ita pronuntians* (mid-sentence) and 13 merged.
- **24**: equal counts, different boundaries. 2 split at *adeo exhaurietur* (mid-sentence); 4 split at *ideo terram
  conficit* (Castellio's *quia … ideo*, mid-sentence) and 5 merged; 11 split at *superest in urbe* and merged; 16
  merged (1738's 15–16 = KJV 16).
- **25**: 12 split at *arduamque murorum* (mid-sentence) and merged (1738's 12 opens with KJV 11b).
- **26**: 2 merged (the superscription and *Urbem habemus potentem* = KJV 1); 6 split at *ita ut eam pes*
  (mid-sentence); 15 merged; 16 split at *Jova, in adversis*; 20 merged.
- **27**: 2 split at *quam ego Jova tuens* (mid-sentence, the relative clause); 9 split at *et arefactos*
  (mid-sentence) and 10 merged.
- **28**: 9 split at *ita ut ad praecipe* (mid-sentence); 10 split at *qui ab eo moniti* (mid-sentence); 12 split at
  *qui dicitis* (mid-sentence) and 13 merged; 19 merged (1738's 18–19 = KJV 20); 24 split at *suo eum Deo*
  (mid-sentence, the ablative absolute).
- **29**: no edit. 1738 = KJV (margins 8–20 placed by sense, reader 10).
- **30**: 24 split at *bovesque et asini* (mid-sentence) and merged: *Tum pingue opimumque vestrum pecus amplo
  pascetur in pascuo* is KJV 23b. Reader 10's doubts at 30:6 (*In jumenta australia oraculum.* or *Per difficilem*) and
  30:16 (*atque* or *immo*) need no edit; the draft's starts are the KJV's either way.
- **31**: no edit (1738 = KJV; 31:6's numeral printed 5, reader 11).
- **32**: 12 split at *in terra mei populi* (mid-sentence); 13 split at *quippe arce deserta* (mid-sentence) and
  merged; 14 merged.
- **33**: 24 merged (1738's 23–24 = KJV 23; margins 21–25 placed by 1750, reader 11).

## Doubts

1. **17:9–10**: 1738's 10 opens *Quae quidem vastitas ideo continget, quoniam …*. The phrase *Quae quidem vastitas*
   answers KJV 9's last clause, 'and there shall be desolation', but it begins the sentence that holds KJV 10's
   'Because thou hast forgotten'. I kept 1738's boundary (margin seen) and made no edit.
2. **32:11–12**: KJV 12's first words, 'They shall lament for the teats', are Castellio's *lugubresque mammas* at the
   end of 1738's 11. 1738's 12 keeps *In eleganti agro, in fructuosa vinea* ('for the pleasant fields, for the fruitful
   vine'), and I left that boundary unmoved.
3. **Mid-sentence breaks**: 17:11, 19:10, 19:25, 21:8, 21:15, 22:2, 22:13, 22:18, 22:20, 23:12, 24:3, 24:6, 25:12,
   26:6, 27:3, 27:11, 28:10, 28:12, 28:15, 28:26, 30:24, 32:13, 32:14. Each is at the word that opens the KJV's clause.
4. **Margins placed by sense or by 1750** (the readers' numbers, not the edits): 19:2–16, 21:9–17, 22:2–4, 28:1–10,
   29:8–20, 30:1–6, 30:30–33, 32:1–11, 33:21–25. The edits follow the KJV's sense in any case.
