# Esther 1–10: aligner 1 (Claude in the session, 2026-11-30)

`data/versification/Esth1-10.draft.edits.tsv`: 132 edits, all applied (decision 30; the additions by Nathan's decisions of
2026-11-28 and 2026-11-30): 38 split, 93 merge, 1 range; no `chapter`, `opens` or `absent`. Tested on scratch copies of
`text/draft/EST.usfm` and `text/orig/draft/EST.usfm` before `--apply`: both *132 edits, 131 boundaries moved, 51 verses
renumbered; checks passed (same words, KJV verse counts)*; the two divide their 165 verses at the same word (9:4's *fierî*
the only spelling a fold does not match). The printed draft was then rebuilt from the read lines (`orig --read-lines`,
which takes the same edits). Each verse's opening and closing words were read beside its KJV verse. The calls are in
`../esth1-10-transcription.md`, point 12. Where one 1738 verse is split more than once, the later anchor comes first in
the file, and a verse's splits come before its merge, since `versify` finds only its original marker.
