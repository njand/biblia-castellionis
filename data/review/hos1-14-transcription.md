# Hosea 1–14, phase 1: the transcription

*2026-12-09. Decision 85's phase 1 (PLAN.md §4), begun on Nathan's "Start Hosea". Gate: the printed text →
`text/orig/HOS.usfm`. Readers' notes, brief and merge: `hos1-14-readers/`. **Approved for now by Nathan 2026-12-09, moved to `text/orig/HOS.usfm`** (title `\mt1 OSEA.` as the page prints it).*

## For you

1. **What was read.** 1738 leaves **1021–1029** (Hosea begins on 1021 col. 0 under the head *OSEA.*, below the end
   of Bel; 1029 ends *et fontes offendunt.* with the catchword *IOEL.*; Joel begins on 1030). `pipeline lines Hos
   1-14 --leaves 1021-1030` (727 voted rows; 2 doubts, both resolved to the other witnesses: 1021 *duc*, 1022 *nec*).
   Five readers in parallel (Nathan's burn window), two leaves each and one of leaf 1029, every line on the page.
   Merged by `hos1-14-readers/merge.py` into `data/witnesses/read-1738/Hos1-14.tsv`: 768 rows, `\c 1`–`\c 14`
   (the vote lacked `\c 3` and `\c 5`, and had `\c 1` for 3); 14 voted rows removed (running heads, the summaries of
   chapters 5, 7 and 11, a duplicate `\c 8` that was the catchword *CAPVT*, OCR noise); 670 corrections listed.
2. **Draft and printed text.** `draft --from-ocr` → `text/draft/HOS.usfm`; `orig --read-lines` →
   `text/orig/draft/HOS.usfm` (1738's numbering) and `data/orig/Hos.pages.tsv`. The `\mt1` is still `Osea`: set it
   to the page's `OSEA.` on approval, as Daniel's.
3. **Versification** (`data/versification/Hos.draft.edits.tsv`, 16 rows, applied; checks pass: same words, every
   chapter the KJV's count). 1738 follows the Hebrew at both chapter seams: its 12:1 (*Circumvenerunt me mendacio*)
   is the KJV's 11:12 and its 14:1 (*Crimen commisit Samaria*) the KJV's 13:16; both move back. Its 6:1 *Abibo …* is
   the KJV's 5:15, the break moving to *agite, redeamus ad Jovam* (mid-sentence, `\nb`). Shorter shifts: 4:8/9
   (*et est qualis plebeius, talis sacerdos*), 4:13/14 (*Hanc ob caussam … adulterabunt*), 6:1/2 (*nam idem … curabit*),
   8:4/5 (*principes fecerunt*), 8:5/6 (*Nam Israeliticus est*), 8:13/14 (*Ipsi repetent Aegyptum*), 12:7/8 (no
   numeral at *dicitque Ephraimita*). Chapters 1 (11 verses, *not* the Hebrew's 2:1–2), 2, 3, 7, 9, 10 agree with
   the KJV as printed.
4. **Paragraphs.** No indents inside chapters on any leaf; drop capitals open each chapter.
5. **Footnotes.** Lettered notes b–e (1022), f–i (1023), k–r (1024), s–z, a–f, *ff* (1025), g–t (1026), u–f (1027),
   g–o (1028), p–s (1029), set as `%` rows. No note *a)* before *b)* on 1022. 1027's *u)* letter is restored from its
   call (only the `)` shows). Catchwords and signatures kept as `%` rows.
6. **Asterisks with no footnote** (taken out of the text, 19): 5:9; 6:11, 7:8, 8:12, 8:13, 9:4, 9:5, 9:8; 9:13, 10:9,
   10:11, 12:1, 12:2, 12:5, 12:6, 12:10 (1738's numbering); 13:2, 13:13, 14:3. Your call whether to keep any.
   No *G.*/*L.*/*H.* marks, no Greek or Hebrew.
7. **Verse starts placed by sense** (gutter or cut edge hides the margin): 2:6–18 (1022 col. 1 is cut on archive.org's
   scan; 2:6, 2:7 and 2:12 least sure), 2:19–23 and 3:1–5 and 4:1 (from 1750, set line for line as 1738), 6:2, 6:3,
   6:6, 6:8–11, 7:2–5, 9:11–17, 13:1–9 (13:5 *qui te in* least sure). Reader 2 fetched 1750 pages 935–937 into the cache.
8. **Cut edges and misprints kept as printed**: 1022 col. 1 line ends restored from the visible letters, 1750 and the
   sense (reader-01.md); col. 0 gutter letters on the odd leaves (listed in each reader's notes); *na os.* (2:4, row 62,
   probably *natos* uninked), *aussa* (5:1, the *c* missing), *commitat* (4:15), *eorumque-* (4:8), *Ptu:* (9:12, a
   capital P).
9. **Stops and letters to look at**: 2:5 *proficiscentur;* (or colon; 1750 colon); 4:1 *Israelitæ* (blotted i);
   5:1 *Maspham.*, 5:4 *redeant;*, 5:7 *eos.*, 5:10 *litas.*, 5:13 *poterit,*; 8:10 *fato* (f/ſ broken); 8:12 *meæ*
   (1750 *meáe*); notes *i)* (1023, *oracula,*), *i)* (1026, *vt cet.*), *t)* (1026), *n) actionibus,* (1028);
   14:6 *Libani.* (or a weak comma). 14:5 *eorum* is clear in 1738 where 1750 has *enim*.

## Open for approval

The printed text moves to `text/orig/HOS.usfm` on your approval (title `\mt1 OSEA.`); phase 2 follows: the Vulgate's
and Septuagint's numbering checked for Hosea, then `propose` and the notes search.
