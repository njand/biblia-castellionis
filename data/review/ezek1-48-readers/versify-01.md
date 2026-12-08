# Ezekiel 1–12: versification notes (versifier 01)

Rows: `versify-01.tsv` (42 rows, all `approved`, in chapter order). `vcheck.py` passes ("checks passed"): no word
changes, no anchor missing, and **chapters 1–12 each have the KJV's verse count** (28, 10, 27, 17, 17, 14, 27, 18, 11, 22,
25, 28). The chapters it still lists (19, 20, 21, 28, 35, 47) belong to other blocks. Every moved boundary was read in the
scratch copy beside the KJV. Anchors are in the draft's spelling, with the printed form (`draft|printed`) where it differs
(1:8 *alæ*, 1:24 *æthere*, 4:16 *vt*, 9:4 *Ioua clamauit*, 11:5 *vt*, 11:21 *Iouæ*); every printed form was found in
`data/witnesses/read-1738/Ezek1-48.tsv`. Chapters 5, 8 (and 3's first eight verses, 12's first twenty-five) needed nothing:
every verse already begins where the KJV's does. The margin numerals are cited from reader 01–04's notes (I did not
re-read the page images).

## Chapter 1 (draft 27, KJV 28)

- **1:4** split at *animadverti* + merge: *Illic igitur Jovae manu instinctus,* is the KJV's 1:3 end ("the hand of the LORD
  was there upon him"). 1738's margins 1–4 are lost in the gutter (reader 01 placed *Illic* by a wide space and sense).
- **1:5** split at *et indidem forma* + merge: *ex cujus ignis medio … species electri,* is the KJV's 1:4 end. The margin's 5
  stood a line above *ex cujus*, beside *splendore* (reader 01 asks for a look); the boundary moves either way.
- **1:8** split at *ut alae essent*: 1738's 8 holds KJV 8–9. 1738's 9–27 are then the KJV's 10–26 and 1:24, 1:26 follow.
- **1:24** split at *exsistebat ex aethere* + merge: *Quum vero stantia remitterent alas;* is the KJV's 24 end.
- **1:26** split at *qui circumjectus splendor*: 1738's 26 holds KJV 27–28a. Mid-sentence (the relative clause begins the
  KJV's "As the appearance of the bow"); the nearest start of the KJV's clause.
- **1:27** merge: 1738's 27 is the KJV's 28 end ("the glory of the LORD").
- Unsure: 1:4–5 (margins lost or offset); 1:26 (a relative clause begins the verse).

## Chapter 2 (10, KJV 10), with the chapter edge 1/2

- **2:1** `chapter` at *et ita mihi dicentis* + merge: the KJV's 1:28 ends "and I heard a voice of one that spake", Castellio's
  *Eo viso quum ego pronus cecidissem, audivi loquentis vocem,*, which stands under 1738's *CAPVT II.*; KJV 2:1 begins "And he
  said unto me". The break moves mid-sentence (so the output should be `\nb`, no new paragraph; in the scratch copy a `\p`
  follows `\c 2`, which I left to your relay). *et ita* is the nearest word to the KJV's "And he said".
- **2:7** split at *sed eis mea dicta* + merge: *natio:* (1738's 7 begins with it, a word divided across the marker:
  *contumax sit | natio:*) is the KJV's 2:6 end. Margin 7 seen (reader 01).
- Unsure: the chapter move mid-sentence (the other option is to keep 1738's break and leave chapters 1 and 2 at 27 and 11
  verses, which fails the KJV count).

## Chapter 3 (27, KJV 27)

- **3:9** split at *qualis est saxo* + merge: *tem:* completes *fron-tem*, the word divided across the verse marker; it is
  the KJV's 3:8 end. The gutter hides 3:1–8's margins; 3:8's numeral stood one line low (reader 01). **Note for the build:**
  the draft's word division *fron | tem* stays a division after the merge (as it did across the marker); the other draft
  places of this kind (5:1 *truti na*) are also the draft's.
- Everything else matches the KJV (3:1–8, 3:10–27) clause for clause.

## Chapter 4 (draft 16, KJV 17)

- **4:10** split at *ita comparata* + merge: *quo pane … vescare,* is the KJV's 9 end (reader 02 already saw 1738's 10 begin a
  clause early). **4:16** split at *ut pane aquaque*: 1738's 16 holds KJV 16–17. Margins of col. 1 are cut to a first digit
  (reader 02), their sequence fixes them.

## Chapter 5 (17, KJV 17)

No edits: 5:1–17 each begin at the KJV's start (margins 5–12 lost in the gutter and placed by sense, reader 02; 5:13 *ac me*
the numeral beside the line, the start where the KJV's "Thus shall mine anger be accomplished" is).

## Chapter 6 (draft 15, KJV 14)

- **6:2** split at *o israelitici montes* + merge of **6:3**: 1738's 2 holds KJV 2 and the first clause of 3 ("And say, Ye
  mountains of Israel, hear the word"); 1738's 3 is the rest of KJV 3. **6:14** merge: *per quae loca … odores;* is the KJV's
  13 end. 1738's 6:15 is the KJV's 14. Margins of 6:1–6 lost in the gutter (reader 02).

## Chapter 7 (27, KJV 27)

- **7:20** split at *qui nobili* + merge: *Est enim eorum culpae infortunium,* is the KJV's 19 end. **7:21** split at
  *hostibusque diripiendum* + merge: *Quamobrem id ego illis efficiam, ut vexetur,* ends KJV 20. The cut at 7:21 falls at a comma
  between Castellio's *efficiam, ut vexetur,* and *… dedam*: the KJV's clauses ("therefore have I set it far from them" / "I will
  give it into the hands of the strangers") are joined in one Latin sentence. The numerals of 7:4–18 are cut at the scan's
  right edge (reader 02): every 7:x start was placed by sense, so 7:20 and 7:21 are by sense, not by margin.
- Unsure: 7:21's boundary (one sentence in Castellio).

## Chapter 8 (18, KJV 18)

No edits: every verse begins at the KJV's start (margins seen or placed by sense, reader 03).

## Chapter 9 (11, KJV 11)

- **9:3** split at *et Dei Israelitarum* + merge: *Hi venerunt … constiterunt,* is the KJV's 2 end. **9:4** split at *sic Jova
  clamavit* + merge: *Tum ad virum linigerum … in latere,* is the KJV's 3 end. Reader 03 saw it too (1738's 3 = KJV 2b–3a, 4 =
  3b–4).

## Chapter 10 (22, KJV 22)

- **10:20** split at *habentes singulos*; **10:21** split at *eadem facierum* + merge of **10:21** and **10:22**: 1738's 20
  holds KJV 20 and the start of 21 (*habentes singulos quaternas facies*), 1738's 21 holds KJV 21's end and 22's start, 22 is
  KJV 22's end. 10:10–16's margins are only scraps (reader 03); 10:20 is by sequence and sense.

## Chapter 11 (draft 20, KJV 25)

- **11:5** split at *ut multos in ista*: **the draft has no verse 6** (the draft's ids go 5, 7, 8, …). 1738's 6 stood on the
  leaf break (reader 03 ended at *co-*, reader 04 began mid-verse with the 6 beside *gitata noui,)*), so the marker was lost
  between readers. The split supplies it; the draft's 7 is then the KJV's 7 (renumbered by sequence).
- **11:14** split at *homo, inquit, sunt fratres* + merge of **11:15**: KJV 14 is only *At Jova me adloquens:*, KJV 15 begins
  at *homo, inquit* and ends with 1738's 15 (*discedite a Jova …*), as reader 04 says.
- **11:21** split four times (anchors in this order, later first): *exsulibus exposui* (KJV 25), *Et spiritus sublatum* (24),
  *et Jovae Dei Israelitarum splendor* (23), *Tum cherubi* (22). 1738's 21 holds KJV 21–25 and has no margin numbers inside it.
  **Unsure: 11:22/23.** Castellio writes *Tum cherubi … alas sustulerunt, et Jovae Dei Israelitarum splendor illis desuper
  incumbens, sese ex media urbe sustulit*: the KJV's 22 ends "and the glory of the God of Israel was over them above" and 23
  begins "And the glory of the LORD went up from the midst of the city". I start 23 at *et Jovae Dei … splendor*, the subject,
  rather than at *sese ex media urbe*, so that the subject is not cut from its verb; the cost is that "over them above"
  (*illis desuper incumbens*) falls in 23. If you prefer the KJV's clause, change the anchor to *sese ex media urbe*.

## Chapter 12 (28, KJV 28)

- **12:26** split at *homo, ecce dictitat* + merge of **12:27**: 1738's 26 holds KJV 26 and the start of 27, 1738's 27
  (*quod ille effatur oraculum …*) is the rest of KJV 27, 1738's 28 is KJV 28 (reader 04: 26 beside *Item me*, 27 beside
  *quod*). 12:2–23's margins are lost (placed by sense, reader 04); 12:24–28 seen.
- Chapter edge 12/13: no edit.
