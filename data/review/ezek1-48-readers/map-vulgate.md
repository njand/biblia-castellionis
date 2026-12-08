# Ezekiel: the Vulgate's numbering against the KJV (2026-12-08)

Result: `Ezek = checked …` row added to `data/versification/vulgate.map.tsv` (after `Lam`); no shift rows.

## Verse counts
48 chapters in both `sources/parallel/vulgate/Ezek.tsv` (1272 verses) and `sources/parallel/kjv/Ezek.tsv` (1273), agreeing with `data/versification/kjv.tsv`. Every chapter has the same count except **chapter 2: Vulgate 9, KJV 10**.

## Chapter 2 (read beside the KJV)
- Vulgate 2:1 = "Haec visio similitudinis gloriae Domini. Et vidi, et cecidi in faciem meam, et audivi vocem loquentis, et dixit ad me: Fili hominis, sta super pedes tuos …": the first sentences are KJV 1:28b ("This was the appearance of the likeness of the glory of the LORD. And when I saw it, I fell upon my face, and I heard a voice"), then KJV 2:1. The Vulgate's 1:28 ends at "per gyrum". Left as is (the Vulgate's 2:1 stays at KJV 2:1; the shift mechanism cannot split a verse).
- Vulgate 2:2-8 = KJV 2:2-8 (sense matches verse by verse).
- Vulgate 2:9 = KJV 2:9-10 ("manus missa ... involutus liber" + "expandit illum ... lamentationes, et carmen, et vae"). It stays at KJV 2:9; KJV 2:10 stays empty (as the Song's KJV 1:1).
- Vulgate 3:1 onward = KJV 3:1 onward (3:1 "comede volumen istud" = KJV 3:1), so no later chapter shifts.

## Every verse's length
Compared each Vulgate verse with its KJV verse (Vulgate 2:9 with KJV 2:9+2:10). Chapter totals run 0.78-1.0 of the KJV (the Latin is shorter throughout, uniformly); single verses outside 0.55-1.8: 1:28, 2:1, 2:9 (explained above), and
- 22:16 (64 v 117 chars): same content, terse Latin; no shift.
- 40:7 (93 v 189): the KJV's last clause (threshold of the gate by the porch within, one reed) is the Vulgate's 40:8 first half; 40:8 and 40:9 each match their KJV verse in sense. Boundary difference of a clause only; left.
- 41:21 (67 v 126): same sense as KJV 41:21 ("limen quadrangulum, et facies sanctuarii, aspectus contra aspectum"); terse.
- 47:4 (68 v 178): the KJV's 47:4 holds two measurings (ankles... loins); the Vulgate's 47:4 gives knees, and its 47:5 gives loins ("usque ad renes") plus the river; so the KJV's second measuring sits in the Vulgate's 47:5 against KJV 47:5's start. A clause-level difference; left as is (verse ids agree).

## Unsure
Only that the clause-level boundary differences above (1:28/2:1, 40:7/8, 47:4/5) were judged by reading the Latin and English, not against Hebrew. No shift row was added for 2:9 because a one-to-two split is not expressible; KJV 2:10 therefore shows no Vulgate text. Checked by `parallel.aligned('vulgate','Ezek')`.
