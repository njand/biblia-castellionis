# Ezekiel 1–48, phase 1: the transcription

*2026-12-08. Decision 85's phase 1 (PLAN.md §4), begun on Nathan's "Start Ezekiel". Gate: the printed text →
`text/orig/EZK.usfm`. **Approved for now by Nathan 2026-12-08, moved to `text/orig/EZK.usfm`.** All reads and audits are in; the open items below are for the approval pass. Readers' notes, briefs and audits: `ezek1-48-readers/`.*

## For you

1. **What was read.** 1738 leaves **945–999** (Ezekiel begins at leaf 945 col. 1 after the end of Baruch 5, and ends on
   leaf 999 col. 0 above *DANIEL*; the first range of 945–998 was a leaf short, found by reader 18, and reader 19 read
   999). `pipeline lines Ezek 1-48 --leaves 945-998` (5,090 voted rows; the 1738 OCR and 1750 only, no Wikisource or 1726
   for Ezekiel, so `Ezek1-48.doubts.tsv` is empty); 19 readers (18 of three leaves, one of leaf 999), each line on the page.
   Merged by `ezek1-48-readers/merge.py` into `data/witnesses/read-1738/Ezek1-48.tsv`: 5,235 rows (4,039 changed from the vote,
   227 added, 82 removed: Baruch 5's end on 945 (rows 2–32), running heads, summaries, a few stray marks), `\c 1`–`\c 48`.
   The vote found `\c` for only 41 chapters; 4, 14, 24, 31, 34, 42 and 47 were added from the page.
2. **Draft and printed text.** `draft --from-ocr` → `text/draft/EZK.usfm`; `orig --read-lines` →
   `text/orig/draft/EZK.usfm` and `data/orig/Ezek.pages.tsv`. Both are in 1738's numbering. **Versification**: four versifiers
   wrote 203 rows (`data/versification/Ezek.draft.edits.tsv`, chapters 1–12, 13–24, 25–36, 37–48; `vcheck.py` passes, no word
   changes, every chapter the KJV's verse count). 1738's numbering differs from the KJV's in chapters 1, 4, 6, 11, 19, 20 (44
   verses for 49), 21 (36 for 32), 28, 35 and 47 and in shorter runs in many others; the versifiers' calls are in
   `versify-01.md`–`04.md`.
3. **Paragraphs.** No indent inside a chapter anywhere (every reader and auditor); each chapter opens with a drop capital.
   One paragraph indent in the printed text: 974 col. 1 `#20 Item me adlocutus est Io-` (28:20, reader 10; audit 10 saw it too).
4. **Footnotes.** Lettered notes on most leaves (a–z, restarting), set as `%` rows after col. 1 with the catchwords; the calls
   are taken out of the text and each is named in the readers' notes. Footnote d) on 956 and f)/g) at the foot of 956/957: the
   page image ends at 956's foot (the last line is the image's edge, not lost text), and note g) begins there.
5. **Asterisks with no footnote** (taken out of the text per the brief, listed so you can decide whether any is a mark of
   Castellio's to keep): 945 col. 1 (1:5 before *forma*), 946 col. 1 (1:9 before *Erant*), 947 col. 0 (3:3 before *istisque*),
   960 col. 0 (after *rum,*), 960 col. 1 (after *exortum*), 961 col. 0 (after *manum*), 972 col. 1 (18 before *Nunc pauent*,
   21 before *ita te*), 970 col. 0 (after the 7), 975 (after *fractus,*), 977 (before *vt habeat inter*, before *ego eum deo*),
   978 (*ima \* depri-*), 980 (*sed \* faciunt*), 984 (after *ossibus:*), 985 (before *compone*), 988 (six: col. 0 lines 54, 56,
   59, 62; col. 1 lines 89, 93), 996 col. 1 (*\* Erant*), and 31:3, 31:10. **Your call**: keep them as `*` in `text/orig/`, or
   leave them out.
6. **Verse starts placed by sense.** Many leaves lose their margin numerals (the scan's right edge on 950, 954, 956, 958, 960,
   962, 966, 968, 970, 974, 976, 988, 998 col. 1; the gutter on the left of 945, 947, 949, 951, 953, 955, 957, 961, 963, 965,
   967, 969, 971, 973, 977, 979 col. 0). The readers placed these by the visible fragments, the sense and 1750's margin;
   every case is in the reader notes. 1738's own boundaries are kept in `text/orig/`; the KJV's are moved to by the
   versification rows. Where the versifiers followed the KJV's start rather than 1738's margin: 43:7 (at *qui me sic*, the
   margin at *tus:*), 46:7 (split at *facietque fertum*, the margin at *et ephi*), 11:22/23, 30:4, 36:34.
7. **Book-final.** Ezekiel ends at 48:35 on 999 col. 0 (*Iouæ statio.*), below it an ornament and Daniel's head.

## Settled by Claude after the reading

Fixes applied through `merge.py`'s `FIXES` (each checked on the page unless noted; the first four are recorded there):

- **35:1** (982 col. 0 line 20): the verse mark `#1` was missing (reader 13); versifier 03 found chapter 35 one verse short.
- **11:6** (954 col. 0 line 4): `#6` before *vt multos* (audit 04); versifier 01 had supplied it by a split, now removed.
- **29:21** (976 col. 0 lines 4–5, 2x): *pti terram* (the *p* had been lost) and *rint,inquit* tight (audit 11, seen).
- **953 col. 1:** *consilum* (the page prints *conſilum*) and `esset;` (a semicolon, not a colon) (re-audit 03b, 3x and 6x).
- **29:5 / 30:5 / 30:11:** *aeriisque* (no diaeresis), *Libyes,Lydii* (a tailed comma), *vnaque sui* (long s, no right
  crossbar) (audit 11 at 4x, page check 03 at 10x and 14x).
- **Audits 16 and 08b** (zoomed, 3x–8x): 990 col. 1 line 60 *tium,* and 991 col. 1 line 97 *est,* (commas, not full stops); 991 *eduxit me*; 967 col. 0 line 33 *sunt;* and 968 col. 0 line 50 *adamasset;* (semicolons); 968 col. 1 line 87 *sininos* (reader had dropped the *in*; with *a-* ending the line above, *asininos*). Not applied: 991 footnote n) *profana,* (audit read a full stop; unchecked).

## Open for the approval pass (not changed)

- **Stops** one zoomed look found and another did not: 3:9 *contumax* (full stop kept; audit 01 reads a tailed comma); 16:61
  *pudebit,admissis* (check 02: a round point, 60%); 985/0/27 *manu.* (audit 14, 7x: a comma); 994/0/41 *os quid* (audit 17: a
  faint comma; check 04: a speck); 997 col. 1 *Hemathæ.*, *orientale.*, *latus.* (audit 18, 8x: commas); 24:20 *facio. non*
  (kept); 40:4 *adlocutus:* (colon or semicolon); 33:33 after *aduentat* (a burn).
- **Letters:** 36:19 *dissipati* (audit 13 at 8x reads *dissipani*, no crossbar; page check 03 kept it as worn; kept);
  997 col. 0 *aqna* (audit 18: a misprint for *aqua*, not in the lines: the reader wrote *aqua*); 996 *latus*/*latns*; 947 col. 0
  *obfirmata* (f or long s).
- **Verse-start placements** one checker moved against the readers: 29:18 (`#18` before *homo,*, check 03); 956 col. 0 line 49
  (`#19`, audit 04: before *meque profana-*); 965 col. 0 lines 6, 15, 21 (`#36`, `#39`, `#40`, audit 07: later in the line, in a
  gutter that hides the numerals).
- **Spacing** (tight commas): 975 (*rex,cete*, *squamas,ex me-*), 977 (*barathrum,demittens,*), 956 note d) (*tuentur,falsa*),
  970 *para,et*: the page sets these with no space after the comma; the readers wrote the space. Also 948 col. 1 line 80
  (*comedent Israelitæ, (inquit Ioua,)*: closed up on the page, re-audit 02b) and 950 col. 1 line 92 (*ris arma*: a small
  gap on the page, merged as *risarma*).
- **Not checkable** on the scans (kept as placed): 958 col. 1, 950 col. 1, 956 col. 1, 960 col. 1, 962 col. 1, 970 col. 1, 974
  col. 1, 998 col. 1 (edge cut); 945/947/949/951/953/955/957/961/963/965/967/969/971/973/977/979 col. 0 (gutter).
- **Quality of the second reading.** Audits 02, 03, 06, 08 and 09 read at about 1x; two of them were re-run zoomed (the
  re-read of 952–953 found three real misreadings the first pass missed; the re-read of 948–950 found only two spacing
  questions), and 966–968 was re-read (three corrections above). The
  audits of 04, 05, 07, 10, 11 and 12 read before the zoom instruction; 13–18 zoomed at 3x or more. A zoomed second reading
  of the rest (leaves 954–965, 969–980) has not been done.

## Maps for phase 2

`data/versification/vulgate.map.tsv`: Ezekiel checked, numbered as the KJV except that the Vulgate's 2:9 holds KJV 2:9–10
(the map cannot split a verse; 2:10 is empty) (`map-vulgate.md`). `lxx.map.tsv`: Brenton's 21:1–5 are KJV 20:45–49 and his
21:6–37 KJV 21:1–32; his 7:3–9 run in another order (four shift rows; the reordering rests on the Greek and English alone:
delete the four `Ezek.7.*` rows if it looks wrong); verses he lacks: KJV 1:14, 10:14, 11:11–12, 27:31, 32:19, 33:26, 40:30
(`map-lxx.md`).
- **Title**: `\mt1 EZECHIEL.` as the page prints it (large capitals, leaf 945 col. 1; reader 1), set on approval. Claude 2026-12-08
