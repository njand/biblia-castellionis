# Psalms 1–41 on the KJV's numbering (aligner 1, 2026-12-02)

76 rows appended to `data/versification/Ps.draft.edits.tsv` (all `approved`, decision 30's standing rule), in book
order, the file saved after each psalm or group. Tested on fresh copies of `text/draft/PSA.usfm` and
`text/orig/draft/PSA.usfm` in `%TEMP%\claude\ps-align-1\` with `python -m pipeline versify Ps --draft --to …`: both
copies give the same report (76 edits, 76 boundaries moved, 338 verses renumbered) and no count problem in Ps 1–41
(the first failure is Ps 42, for the next aligner). In both renumbered copies every psalm's verse 0 is its title
alone and verse 1 is the KJV's verse 1, and every verse of 1–41 was then read against its KJV verse.

## The edits, by op

- **title** (36): a title numbered 1 alone (Hebrew numbering): 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 16, 18, 19, 20, 22,
  30, 31, 34, 36, 38, 39, 40, 41; a title numbered 1 with the psalm's opening, after a `split` at the drop-capital
  word: 14, 21, 23, 24, 25, 26, 27, 28, 29, 32, 33, 35, 37.
- **split** (27): those 13 openings, and inside psalms 3:6 (KJV 5|6), 5:2 (1|2), 6:3 (2|3), 7:2 (1|2), 7:4 (4|5),
  13:6 (5|6), 15:3 (the broken word, below), 16:10 (9|10), 18:23 (22|23), 22:8 (7|8), 22:12 (12|13), 28:5 (KJV 4's end
  | 5), 29:7 (7|8), 30:9 (KJV 7's end | 8).
- **merge** (13): 15:3 and 28:5 and 30:9 (each a fragment rejoining the verse it ends, after its split), 15:6, 17:14,
  18:31, 18:37, 19:11, 27:5, 31:13, 31:20, 37:29, 40:5 (two of 1738's verses making one KJV verse).
- No `absent`, `range`, `chapter` or `opens`.

## The psalms that now match

All of 1–41 have the KJV's count, with titles as verse 0. Untouched: 1 (title unnumbered, `\v 0` already), 2 and 10
(no title); 15 and 17 keep their unnumbered titles and needed only the merges/splits above.

## Judgment calls

- **6:3**: 1738's *sana me, Jova, et membris et animo valde perturbatum: tu vero, Jova, quid cunctaris?* joins the
  bones (KJV 2) and the soul (KJV 3) in one phrase; split at *tu vero, Jova*, so the soul's vexation stays in verse 2.
- **8:1–2**: KJV 1's *who hast set thy glory above the heavens* is *qui quum tuam majestatem in caelis collocaveris,*,
  which ends 1738's 2 and runs on into its 3 (KJV 2); Castellio's division kept, as it already matches.
- **15:2–3**: the draft (and the printed draft) open 1738's verse 3 inside the word *ani-mo* (*ex ani | mo
  loquitur.*): split at *Qui lingua sua* and the fragment merged back, so the word's halves are in one verse again;
  they still stand as two words (*ani mo*) for phase 2 to join. Likewise **22:21** keeps *leo nis* (one verse already).
- **18:43–45**: Castellio's sentences cross the Hebrew lines (KJV 43b *a people whom I have not known shall serve
  me* is in 1738's 44, KJV 44b *the strangers shall submit* in its 45); the verse starts already fall where the KJV's
  do by the first words, so Castellio's division is kept.
- **22:29–30**: KJV 29's end *none can keep alive his own soul* is read by Castellio into the next verse (*eorumque
  progenies, quorum vita non perdurat*); his division kept.
- **30:6–8**: one sentence (*Equidem quum in tanta felicitate fuissem, … deinde, te vultum tuum abscondente, perturbatus
  essem.*) runs over KJV 6 and 7; 1738's 7 = KJV 6 and its 8 = KJV 7 are kept, and only *perturbatus essem.* (set
  under 1738's 9) is moved back to KJV 7.
- **31:19–20**: merged as KJV 17 (reader 05's table puts 14–27 = KJV 12–24, one short of 1738's count: this merge
  is the third reduction ALIGN.md's 27/24 needs).
- **37:29**: *G. Improbi vero dabunt poenas, H. et semen impiorum exscindetur.* is KJV 28's last clause and joins 28.
- **22:1**: reader 03 found the title's numeral lost in the gutter and assumed 1; the count bears it out (title + 30 =
  KJV 31 after two splits).

## Seen in passing (not changed; for phase 2)

Drop capitals left in capitals in the draft (modern spelling) at 25:1 *AD te*, 26:1 *PAtrocinare*, 28:1 *TE*,
35:1 *COntende* (the draft elsewhere has *Pastor*, *Cogitant*); the draft's 1:0 *carmen.H.* (printed draft *carmen.
H.*); the printed draft's 17:1 *Audi, ioua* (lower-case i).
