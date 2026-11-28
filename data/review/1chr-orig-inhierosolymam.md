# 1 Chronicles 21:16: *in Hierosolymam*, two words (printed text)

*2026-11-27.* Found in 1 Chronicles' phase 2 by verse reader r8. 1738 prints *et in-* at the end of leaf 481, column 1,
line 103, and *Hierosolymam porrectum gladi-* on the next line (`data/witnesses/read-1738/1Chr1-29.tsv` lines
2048–2049). The phase 1 reader saw the hyphen after *in* and noted that *in* and *Hierosolymam* are separate words.
`orig --read-lines` joined the hyphenated line end as it joins a divided word, and made *inHierosolymam*. The printed
text approved on 2026-11-25 has that join.

The page divides two words, not one word. The printed text gives the words as the page divides them (decision 58), and
it normalizes spacing (2 Kings' *Illi, iniectis*, 1 Chronicles' 2:31 *Sesanem. Sesan*). The draft has the same fix
(`1chr1-29-draft-fixes.md` §3.8, applied). The read lines stay as read: they record the hyphen the page prints.

1. **21:16, printed text** (`text/orig/1CH.usfm`): *inHierosolymam* → *in Hierosolymam*.
    **Apply:** `1Chr.21.16` la: `et inHierosolymam porrectum` → `et in Hierosolymam porrectum`
    **Decision:** accept (Nathan, 2026-11-27, edition summary point 5)

To apply once accepted: `python -m pipeline review apply data/review/1chr-orig-inhierosolymam.md --to
text/orig/1CH.usfm --write`.
