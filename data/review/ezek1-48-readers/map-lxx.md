# Ezekiel: Brenton's Septuagint against the KJV (lxx.map.tsv), 2026-12-08

Procedure as for Jeremiah and Lamentations (PLAN.md §4): verse counts, the differing chapters read beside the KJV,
then every verse's length (Greek characters over English characters, by verse id, outliers read).

## Verse counts (sources/parallel/lxx/Ezek.tsv against sources/parallel/kjv/Ezek.tsv; the KJV counts equal data/versification/kjv.tsv)

48 chapters in both. Brenton has 1265 verses, the KJV 1273. The nine chapters whose counts differ:

| ch | Brenton | KJV | what |
|---|---|---|---|
| 1 | 27 | 28 | no KJV 1:14 |
| 10 | 21 | 22 | no KJV 10:14 |
| 11 | 23 | 25 | no KJV 11:11, 11:12 |
| 20 | 44 | 49 | ends at KJV 20:44; KJV 20:45-49 are Brenton 21:1-5 |
| 21 | 37 | 32 | Brenton 21:1-5 = KJV 20:45-49, 21:6-37 = KJV 21:1-32 |
| 27 | 35 | 36 | no KJV 27:31 |
| 32 | 31 | 32 | no KJV 32:19 |
| 33 | 32 | 33 | no KJV 33:26 |
| 40 | 48 | 49 | no KJV 40:30 |

All other chapters have equal counts. The Greek source ids run 1..n with no letters in this book.

## Shift rows added (all in lxx.map.tsv, after the Jer rows)

- `Ezek.21.1-5 -> Ezek.20.45` and `Ezek.21.6-37 -> Ezek.21.1`: the Hebrew's numbering (the KJV's 20:45-49 is 21:1-5 in
  the Hebrew and Septuagint). Read: Brenton 21:2 (face toward Theman, drop thy word to the south) = KJV 20:46; 21:3
  (forest of Negeb) = 20:47; 21:4 = 20:48; 21:5 (Ah Lord, they say of me, parables) = 20:49; 21:7 (face toward
  Jerusalem) = KJV 21:2, and so on to 21:37 = KJV 21:32. Every verse's length from 21:6 to 21:37 against KJV 21:1-32
  agrees (ratios 0.5-1.7, no drift); Brenton 20 ends with the Hebrew's 20:44 (the "for my name's sake" verse).
- `Ezek.7.3-4 -> 7.6`, `7.5-6 -> 7.8`, `7.7-8 -> 7.3`, `7.9 -> 7.5`: Brenton's chapter 7 gives the first oracle in
  another order. The counts are equal (27) but the content of 7:3-9 is not in the KJV's order. Read: Brenton 7:3
  ("the end comes", 13 characters) and 7:4 ("upon thee that dwellest in the land; the time comes, the day has
  drawn near, not with tumults") are KJV 7:6-7 (an end is come; the morning is come unto thee that dwellest in the
  land; the time is come); 7:5-6 ("now from near I will pour out my wrath ... my eye shall not spare ... ye shall
  know that I am the LORD that smiteth") are KJV 7:8-9 (the Greek adds "that smiteth" only here, as the KJV's 7:9
  does); 7:7-8 ("now the end is upon thee, and I will send ... and avenge ... my eye shall not spare ... that I am
  the LORD") are KJV 7:3-4 (no "smiteth"); 7:9 ("thus saith the Lord: behold, the end comes") is KJV 7:5. From
  Brenton 7:10 on (the day of the Lord; the rod has blossomed) the order is the KJV's (7:10 onward, equal numbering,
  lengths agree).

## Verses Brenton lacks (no shift; the KJV verse is simply not shown)

KJV 1:14, 10:14, 11:11-12, 27:31, 32:19, 33:26, 40:30. Confirmed by `parallel.aligned('lxx','Ezek')`: with the map the
aligned text covers every KJV verse except these eight. The Septuagint's Ezekiel is shorter than the Hebrew; the
absent verses are recorded in the `Ezek = checked` row. In each case the numbering before and after the gap is the
KJV's (checked by reading the verse before and after in each chapter, and by lengths by id: no drift).

## Left as is

- KJV 1:28's second half (the appearance of the likeness of the glory of the LORD; I fell upon my face; I heard a voice)
  begins Brenton's 2:1 (the "this was the vision of the likeness ..." clause), so Brenton 1:28 is shorter (0.3) and
  2:1 longer (2.2) than the KJV's. As with Ecclesiastes 7:29 and Isaiah 64:1, it stays inside Brenton's 2:1.
- KJV 2:4's first half ("for they are impudent children and stiffhearted") is in Brenton's 2:3; his 2:4 is short (0.3).
  Same kind of boundary difference; no shift possible.
- Smaller boundary differences inside chapters where the Greek divides a sentence otherwise (e.g. 32:22-25, with
  32:22 at 2.0, 32:23 at 0.2, 32:25 at 0.1; 11:13; 20:10; 27:23) and the Greek's own condensing (chapters 36 and 38-39,
  with several verses at 0.3-0.5) are not renumbered.

## Unsure

- The chapter 7 reordering is read from the Greek and English only (no Hebrew or Vulgate was consulted here): the
  matching of 7:3-4 / 7:5-6 / 7:7-8 depends on the Greek's near-doublet of the Hebrew's 7:3-4 and 7:8-9, where the
  two pairs are nearly the same words in both languages. "That smiteth" (Brenton 7:6) is what links his 7:5-6 to
  KJV 7:8-9 and his 7:7-8 to 7:3-4. If Nathan prefers the unshifted numbering for chapter 7 he can delete the four
  `Ezek.7.*` rows; nothing else depends on them.
- Where Brenton's 7:3 holds only "Ἥκει τὸ πέρας", I put it with 7:4 as KJV 7:6; the KJV's 7:6 "an end is come, the
  end is come" could also be taken as Brenton 7:9's end, but both then show in KJV 7:5-7.
- The Vulgate map (another agent) is not touched.

Files changed: data/versification/lxx.map.tsv only (one `Ezek = checked` row after `Lam`, six shift rows at the end).
