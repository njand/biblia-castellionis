# Psalms 107–150 on the KJV's numbering (aligner 4, 2026-12-02)

67 rows appended to `data/versification/Ps.draft.edits.tsv` after aligners 1–3's 175 (all `approved`, decision 30's
standing rule), in book order, the file saved in three groups (107–115, 120–135, 137–149). Tested on fresh copies of
`text/draft/PSA.usfm` and `text/orig/draft/PSA.usfm` in `%TEMP%\claude\ps-align-4\` with
`python -m pipeline versify Ps --draft --to …`: both copies give the same report (242 edits, 240 boundaries moved,
1127 verses renumbered; **checks passed (same words, KJV verse counts)** for the whole book, Psalms 1–150) and the same
`\c`/`\v` sequence. In both renumbered copies every psalm of 107–150 has its title alone as verse 0 (115 has no title)
and the KJV's verse 1 as verse 1, and every verse of 107–150 (119's 176 included) was read against its KJV verse.

## The edits, by op

- **title** (29): a title numbered 1 alone (Hebrew numbering): 108, 124, 140, 142; a title numbered 1 with the psalm's
  opening, after a `split` at the drop-capital word: 109 (*O Deus, mea laus*), 110 (*Ait Jova*), 111 (*Celebrabo*),
  112 (*Beatus homo*), 113 (*Laudate, o*), 120 (*Quum Jovam*), 121 (*ATtollo*), 122 (*Delector*), 123 (*AD te*), 125
  (*Qui Jovae confidunt*), 126 (*Quum revocaret*), 127 (*Nisi Jova domum*), 128 (*Beatus est*), 131 (*Jova, neque*),
  133 (*O Quam*), 134 (*O Collaudate*), 135 (*Laudate Jovae nomen*), 138 (*TE tota*), 139 (*Jova, tu me*), 141 (*Jova,
  te invoco*), 143 (*Jova, audi*), 144 (*Gratias ago*), 145 (*EXtollam*), 148 (*Laudate Jovam*), 149 (*Canite*). The
  draft keeps the drop capital's two capitals in 121, 123, 138, 145 (*ATtollo*, *AD*, *TE*, *EXtollam*), so those
  anchors are the same in both texts; the others give `draft|printed`.
- **split** (31): those 25 openings, and inside psalms 107:5 (KJV 5|6, at *si in ea angustia*), 108:10 (8|9,
  *Moabus*), 110:8 (6|7, *ita ut ex torrente*), 115:2 (2|3, *quum sit Deus noster*), 124:2 (1|2, the second *nisi
  Jova*), 144:7 (7|8, *qui et os falsiloquum*). 1738's numbers in each case.
- **merge** (7): 108:10 (its *Judas meum est imperium:* before the split, into 9 = KJV 8), 110:4 (into 3), 110:8
  (*caput obtruncabit, quod amplae terrae praeest,* before the split, into 7 = KJV 6), 126:3 (into 2), 131:2 (into 1),
  132:12 (into 11), 137:4 (into 3): in each, one KJV verse that 1738 numbers as two.
- No `range`, `absent`, `chapter` or `opens`.

## Halleluja titles

Taken as 1738 sets them, never moved into verse 1 (the KJV's 'Praise ye the LORD' inside verse 1 is, in these
psalms, 1738's title):

- **numbered 1 together with the opening** (split at the drop capital, then `title`): 111, 112, 113, 135, 148
  (*Halleluja G. Aggaei et Zachariae. H.*), 149.
- **unnumbered, verse 0 already** (nothing to do): 107, 114, 116, 117, 118, 119, 136, 147 (*G. Halleluja. H.*), 146
  (*Halleluja, G. Aggaei et Zachariae. H.*), 150 (*Halleluja.*).
- *Halleluja* closing a psalm (113:9, 115:18, 116:19, 117:2, 135:21, 146:10, 147:20, 150:6) stays with its last verse,
  as the KJV's.

## The psalms that now match

All of 107–150 have the KJV's count, with titles as verse 0. Untouched: 114, 116, 117, 118, 119, 129, 130, 136, 146,
147, 150 (title unnumbered or none, in step; 119 numbered continuously 1–176). Only a title row: 140, 142; only the
opening split and title: 109, 111, 112, 113, 120, 121, 122, 123, 125, 127, 128, 133, 134, 135, 138, 139, 141, 143, 145,
148, 149. 150:6 still holds the notice and the Greek Psalm 151 after *Halleluja* (left as ALIGN.md says).

## Judgment calls

- **Sentences split across verses** (the second verse's words standing clear):
  - 107:5–6: *famelici et sitibundi, animoque anxii:* | *si in ea angustia Jovam invocant, ille eos liberat ex
    periculis:* (the conditional clause with which 1738 itself opens its 12 and 18, KJV 13 and 19; 1738's 27 *Quod si
    in ea angustia* = KJV 28 already).
  - 110:6–7: *Ulciscetur gentes cum vasta strage corporum: caput obtruncabit, quod amplae terrae praeest,* | *ita ut
    ex torrente bibat in via, atque ideo caput attollat.* (result clause; 1738 numbered 7 at *Ulciscetur* and 8 at
    *caput*, reader 19).
  - 115:2–3: *Ne quaerant gentiles, ubinam sit Deus noster:* | *quum sit Deus noster in caelis, quidquid ei libet,
    faciens.*
  - 144:7–8: *… ex manu generis alienorum:* | *qui et os falsiloquum, et dextram habent fallacem.* (relative clause;
    the same words in 1738's 10 stay inside KJV 11, as the KJV's 11 has them).
  - 124:1–2: *Nisi Jova nobis adfuisset,(dicant Israelitae,)* | *nisi Jova nobis adfuisset, qnum in nos …* (1738's
    *qnum*, a misprint, untouched).
- **108:8–9**: 1738 sets its 10 at *Judas meum est imperium* (the numeral beside *capitis firmamentum. Judas me-*,
  reader 18), where the KJV's 9 begins a clause later at *Moabus meae lebes lotionis*; moved to the KJV's place (split
  + merge). The words are untouched.
- **Merged halves** (1738 numbering the second half of a KJV verse): 110:3 (*ex utero aurorae …*), 126:2 (*tunc
  dictitabatur inter gentes …*), 131:1 (*neque majora …*), 132:11 (*ex ventris tui fetu imponam tuo solio.*), 137:3
  (*canite nobis carmen aliquod sionium.*).
- 142's title is numbered 1 alone and 1738's 4 begins at *animo meo sese in me cruciante* (KJV 3 'When my spirit was
  overwhelmed'): in step after the title, no split needed.
- No `range` and no `absent` were needed in 107–150.
