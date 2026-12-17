# 1 Maccabees, phase 2: map the Vulgate's, the Greek's and the WEB's numbering to 1738's (brief)

Repo: `/home/njanders/Documents/code/biblia-castellionis` (Linux; bash, `python`; scratch files in
`/tmp/claude-1000/s/822277085479/scratchpad/maps/`, never in the repo). **Models: `data/review/sir1-51-phase2/MAPS-BRIEF.md` and
`maps.md` (three maps for one book), `data/review/2esd1-16-phase2/MAPS-BRIEF.md` and `maps.md`, and the `Sir` rows of
`data/versification/vulgate.map.tsv`, `lxx.map.tsv` and `web.map.tsv`: do the same for `1Macc`.** Read `pipeline/parallel.py`
(`aligned`, `realign`, `verse_map`).

- Decision 90: 1738's own numbering; targets are 1738's ids in `text/orig/1MA.usfm` (approved, decision 133; 928 verses: 64, 70,
  60, 61, 69, 63, 50, 32, 73, 89, 75, 54, 54, 49, 41, 24). The edited draft `text/draft/1MA.usfm` has the same verses.
- Sources: the Clementine Vulgate `sources/parallel/vulgate/1Macc.tsv` (929 verses: 67 in 1, 68 in 5, 74 in 11), Brenton's Greek
  `sources/parallel/lxx/1Macc.tsv` and the WEB `sources/parallel/web/1Macc.tsv` (924: 53 in 12 and 13). **`web.map.tsv` already has
  a stub `1Macc = numbered as the KJV (assumed …)` row (line ~606): replace it** with the checked header and rows. `vulgate.map.tsv`
  and `lxx.map.tsv` have no `1Macc` rows: add them after the `Sir` rows (or where the books' order puts them).
- Leads (read every chapter side by side; do not trust them): the summary's table in `data/review/1macc1-16-transcription.md` ("The
  text as printed") and the phase 1 readers' numbering notes (`data/review/1macc1-16-readers/reader-NN.md`). Chapter 1 follows the
  Greek's numbering from 1:23 (its 1:20–22 join the Vulgate's 21–22; one more division in the Greek's 30–31; the Greek's 1:64 is
  not printed); chapters 5 and 11 have one verse more than the Vulgate; many verses divide a clause off.
- Rule: each source verse goes to the 1738 verse where its content begins; where only a few opening words fall at the end of the
  1738 verse before, to the next; a source verse with no counterpart is `-` (say so). Keep every map monotonic.
- Write the `1Macc` rows (an `=` header row dated 2026-12-16, then only the rows needed, in contiguous runs, each with a note giving
  the first words of source and target) in each of the three map files. Check with a short script that every source verse resolves
  through `parallel.aligned(key, "1Macc")` to a 1738 id that exists or is dropped, that every 1738 verse gets text (list those that
  get none, held in the verse before), and that each map is monotonic. **Save as you go** (one map file at a time).
- Report: `data/review/1macc1-16-phase2/maps.md` (method, calls, unaligned verses, counts per map, and "For the notes search": where
  Castellio's text has something the Vulgate or the Greek lacks, or lacks what they have, e.g. 8:8 *Lycaoniam, Myliada, Lydiam*
  for India and Media, the Greek's 1:64). Edit no other repo file. Final message: a few lines.
