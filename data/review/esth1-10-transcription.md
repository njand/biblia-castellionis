# Esther 1–10, phase 1: the transcription (read; on the KJV's numbering; the printed text approved for now)

*2026-11-27. Decision 85's phase 1 (PLAN.md §4), begun after Nehemiah reached the end of phase 2, on Nathan's "Keep
working until the weekly quota has been exhausted". Every line of 1738's Esther has been read on the page; the
versification has **not** been made, because Castellio's Esther holds the Greek additions inside his chapters, and
where they go is your call. The readers' notes: `esth1-10-transcription-readers.md`; their rows, the brief, `STATUS.md`
and the merge script: `esth1-10-readers/`.*

**Decision:** (Nathan, 2026-11-28: "None, go ahead", after Claude's walk-through of the questions and its revision after the pull of the other workstation's 2026-11-28 work) Point 1: **(a)**, the Greek additions kept where Castellio set them, inside the KJV verse each follows, with their marks in the printed text; the same as the Prayer of Manasses. Point 2: Castellio's note and the colophon printed as an unnumbered paragraph after the last verse; *ESTERAE FINIS* a `%` row. Point 3: the aligner next (after the weekly reset of 2026-12-03).

## For you

1. **Where do the Greek additions go?** Castellio translated the Greek Esther's additions and set them inside his
   book, marked from the Greek (*G. … H.*) except the last (an asterisk and a note):
   - **B, the king's first letter**: 3:13–18 in 1738's numbering (*G. Est autem hoc epistolæ exemplum. REX MAGNVS
     ARTAXERXES … tranquillasque præstent. H.*), after the Hebrew's 3:13 and before *Hac perscripta* (KJV 3:14–15).
   - **A phrase in 4:1**: *G. insontem nationem deleri vociferans, H.*
   - **C, the prayers of Mordecai and Esther**: 4:17–38 (*G. Deumque tot eius opera recordans … meque hoc metu libera.
     H.*), at the end of chapter 4.
   - **D, Esther before the king**: 5:1–9, Greek and Hebrew interleaved (*G.*, *L.*, *H.* marks), ending *Cui Estera: G.
     hodiernus mihi dies, inquit, insignis est, quod, H. si tibi rex …*.
   - **E, the king's second letter**: 8:13–27 (*G. Est autem eius epistolæ exemplum …*, with an *L.* at 8:17 and a *G.* at
     8:18), before *H. Igitur veredarii* (KJV 8:14).
   - **A and F, Mordecai's dream and its interpretation**: 10:4–18, after the Hebrew's 10:3, flagged by an asterisk and
     Castellio's footnote (*Quod sequitur, id in Græca lingua partim principium est totius libri, partim finis. In
     Hebræa non exstat, … huc adiecimus.*); then *ESTERAE FINIS.*, Castellio's small-type note (*Quod sequitur, ab
     auctore scriptum non est, sed ab his, qui libros in Ptolomæi Bibliothecam inferebant …*) and the colophon (*Anno
     quarto regni Ptolemæi et Cleopatræ … Lysimachum Ptolemæi filium, hierosolymitanum.*), unnumbered. 1750 and
     Wikisource lack the note and the colophon.

   1738's chapters therefore run 21, 22, 19, 38, 18, 14, 11, 30, 29, 18 verses, against the KJV's 22, 23, 15, 17, 14,
   14, 10, 17, 32, 3. The options, as for the Prayer of Manasses (`2chr1-36-transcription.md` point 2, still open):
   - **(a) Keep Castellio's book whole**, each addition inside the KJV verse it follows (B in 3:13, C in 4:17, D in
     5:1–2, E in 8:13, A and F in 10:3, the note and colophon after 10:3), its marks printed; the edited text sets each
     apart (paragraphs, a note saying it is from the Greek). Faithful to Castellio; makes some KJV verses very long
     (10:3 would hold fifteen of 1738's verses).
   - **(b) The Hebrew Esther in its place, the additions in the Apocrypha** (decision 55's section, in Castellio's
     order), with pointers where he set them. Matches most modern Bibles; breaks up the book Castellio made.
   - **(c) The additions numbered as the Vulgate's Esther 10:4–16:24** (the Clementine's chapters), as a continuous
     appendix to Esther here. Gives them verse ids of their own; departs from Castellio's placement.
   Recommended: **(a)**, as recommended for Manasses, if you take (a) there; the choice should be the same for both.
2. **The end of the book**: *ESTERAE FINIS.* is kept as a `%` row (not printed, as the other books' running matter);
   Castellio's note and the colophon are text in the printed draft (run into 10:18 for now). Print them as an unnumbered
   paragraph after 10:18 (or, under (a), after 10:3)?
3. After your call: one aligner moves 1738's verses to the KJV's (or to the scheme chosen), and this summary is finished
   with the usual points (the printed text for approval, the title *Estera*, the paragraphs checked on the page).

## How the lines were read

- **Leaves**: 1738 (archive.org `bibliasacraexseb01cast`) leaves **606–618** (pp. 534–546). 1738 prints Esther after
  Judith (its Apocrypha follow Nehemiah: *Esdrae III*, Tobit, Judith); the book begins on leaf 606 under *ESTERA* and
  *CAPVT I.* (drop capital *ASSVERVS*) and ends on leaf 618 col. 1 line 25, above Job (*IOBVS*).
- **Voted** with `python -m pipeline lines Esth 1-10 --leaves 606-618`: 1,194 lines; 380 words the OCR's alone, 251 from
  1750, 83 from Wikisource; 83 doubts, every one read on the page by the readers. The vote found no `\c 4` (it read
  *CAPVT IIII.* as text).
- **Read** on the page by four readers (606–608, 609–611, 612–614, 615–618), two at a time, the quota checked before
  each (2026-11-27).
- **Result**: `data/witnesses/read-1738/Esth1-10.tsv`, 1,189 rows: 10 chapter rows, six footnotes (1:1 *c)* on
  *ASSVERVS*: *Hic Græcis vocatur Artaxerxes, Xerxis filius, auctore Iosepho.*; 3:12 *b)* on *decimo tertio*: *In Græco
  est decimo quarto, sed mendum esse ostendit tota historia.*; 5's *e)* on *quiesco*: *domi maneo.*; 8:16 *f)*: *aperta,
  et præsentia.*; 8:18 *g)* on *vere Macedo*: *apud Iosephum est Amalechita*; 10:3's asterisk note), signatures and
  catchwords as `%` rows. `Esth1-10.corrections.tsv`: 877 changed lines, 11 added, 16 removed (titles, summaries,
  running heads). The vote's verse numbers were placed again from 1738's margins throughout. Words the vote lost,
  restored: *intenta* (1:6; the vote *interna*), *quo* (2:20), *Itaque* (3:12), *ageret* (6:5), *concedatur* (7:3),
  *adferri* (7:4), *decretum* (8:30), *ac*, *regia*, *magnumque*, *experrectus* (ch. 10).
- **Margins lost in the gutter**: 1:20–21, 2:2–8, 8:15–16, 9:21–29: placed by slivers, the sequence, the sense, 1750 and
  Wikisource.
- **Accents printed** (kept): 1:21 *Mamuchán*, 7's *régi*, 8's *soliî*, 9's *fierî*.

## For phase 2 (found in phase 1, not decided here)

- **Wording**: 1:5 *rex idem* (1750 and Wikisource without *rex*); 8:10 (KJV 8:9) *decimo tertio die mensis tertii*,
  the 13th of Sivan, where the Hebrew and the Vulgate have the 23rd (1750 and Wikisource the same as 1738); 10:10 *idque
  regi indicauit* (1750 *regi idque*); 9:7 *Phoratam* (1750's OCR *Phoratim*). Wikisource differs from the page in many
  places (4:1, 4:4, 4:14, 4:20, 4:22, 4:33, 4:36, 9:14, 9:17 …); the page is kept every time.
- **3:6, the draft** has *intellexerat,)quotquot* without a space (the read line's, row 241, leaf 608; the printed text has
  the space): for the draft fixes (seen 2026-11-30).
- **The footnote at 3:12** says Castellio corrected the Greek's "fourteenth" to "thirteenth" from the whole story.

## Second round: what (a) left open (Claude, 2026-11-30, on Nathan's "Let's settle the open questions for Esther now")

The evidence from 1554 and 1573 is in `docs/editions.md`, "Esther in 1554 and 1573". It supports points 1 and 2: both
editions print the additions, the notice and the colophon where 1738 does.

**Decision (second round):** (Nathan, 2026-11-30: "Accept all seven", on the seven questions and recommendations below as
presented in the session) **4 (a)**, which replaces point 1's "E in 8:13": the letter closes 8:12, and 8:13 is *Atque horum
… aduersarios*. **5** as recommended: 5:1 to *accede.*, 5:2 from *Tum H. sublatam*, 5:3 from *H. quid vis*. **6 (a)**, a
paragraph of the edited text before *Anno secundo*; the printed text keeps 1738's footnote arrangement. **7 (a)**, five
notes with the Vulgate's chapters (4:1: none given in the evidence for point 7; to be checked in phase 2). **8 (a)**, kept, with a note. **9** *Hadassæ* and *Ptolemæī* restored in the edited text
only; *rex idem*, *Phoratam* and *idque regi* kept. **10** *Estēra*, printed *Estera*. Nothing applied yet: 4 and 5 go to
the aligner (point 3), the edited-text half of 6, with 7–10, to phase 2, whose notes' wording still comes to Nathan with
the edition summary.

4. **E, the king's second letter: in 8:12 or 8:13?** Point 1 says 8:13. But 1738's 8:27 (*Atque horum exempla palam
   proponantur … sintque Iudæi omnes ad eum diem parati, suos vlcisci aduersarios*) is the KJV's 8:13 clause for clause,
   although Castellio's *H.* comes only after it. (a) the letter (1738's 8:13–26) closes 8:12, the verse it follows, and
   8:13 is *Atque horum … aduersarios*; (b) the whole letter in 8:13. Recommended: (a), the rule B, C and D follow.
5. **D, at 5:1–3.** Recommended: 5:1 = 1738's 1–5 (to *accede.*), since the Hebrew's 5:1 (*Rex vt in solio sedebat …
   contra ingressum domus*) runs into the Greek in one sentence; 5:2 from *Tum H. sublatam auream virgam*; 5:3 from
   *H. quid vis*. The alternative starts 5:2 at *G. magnifice ornatus*, inside the sentence.
6. **The notice before the dream** (*Quod sequitur, id in Græca lingua …*): in 1554 and 1573 part of the text, in 1738
   a footnote. (a) a paragraph of the edited text before *Anno secundo*, the pair of point 2's notice; (b) quoted in an
   editorial note at 10:3; (c) left out with 1738's other footnotes. Recommended: (a); the printed text keeps 1738's.
7. **Notes saying the additions are from the Greek.** (a) one at each (3:13, 4:1, 4:17, 5:1, 8:12) on 2 Chr 33:13's
   pattern, *… Castelliō ex Græcō addit; Hebraicē nōn est*, those at 5:1 and 8:12 naming the *L.* words as the Vulgate's,
   each with the Vulgate's chapter; none at 10:3 under 6(a); (b) without the Vulgate's chapters; (c) none. Recommended: (a).
8. **8:9 (1738's 8:10) *decimo tertio***: Castellio's own (1554, 1573), the Hebrew and Vulgate the 23rd. (a) kept, with a
   note; (b) emended. Recommended: (a).
9. **Two spellings where 1738 stands alone against 1554 and 1573**, in the edited text only: 2:7 *Hadassæ* (1738
   *Hadasæ*; Hebrew הֲדַסָּה), and *Ptolemæi* in the end notice (1738 *Ptolomæi*). Recommended: restore both. Kept as 1738:
   1:5 *rex idem* (so 1554), 9:8 *Phoratam* (so 1573), 10:10 *idque regi* (so 1554).
10. **Title**: the edited text *Estēra* (the Hebrew's tsere, the Greek's η; Gaffiot and Wiktionary *Esthēr*; no source knows
    *Estera*), the printed text *Estera*. Recommended so.

## The versification, and the printed text for approval (Claude, 2026-11-30, on Nathan's "Run it now")

**Decision (printed text):** approved for now (Nathan, 2026-11-30: "Approve the printed text"); `text/orig/draft/EST.usfm`
moved unchanged to `text/orig/EST.usfm`, with points 11–13 as presented. Its title line, *Estera* as approved, was then set
to *ESTERA.* as 1738 prints it (leaf 606; "Yes, set it", 2026-11-30, `esth-orig-title.md`). The readers' small asks (below, "Not done") stay open: any
change from them comes as a proposal against `text/orig/EST.usfm`.

11. **Approve the printed text for now?** `text/orig/draft/EST.usfm`: every word from the lines read on the page, on the
    KJV's numbering, 165 verse ids (the KJV's 167: 1:9–11 is one), 5,426 words, the same words in the same order as before
    the aligner (checked against the committed file), the draft's verse for verse. 12 paragraphs: the ten chapters, the
    end notice and the colophon. Castellio's marks as 1738 has them; the footnotes not printed. Title *Estera* (point 10).
12. **The versification** (132 edits, `data/versification/Esth1-10.draft.edits.tsv`: 38 split, 93 merge, 1 range; 62 of
    the merges only keep the additions and 10:4–18 inside their verses; applied to the draft and the printed text;
    decision 30's standing rule). Made here, without a subagent; tested on copies of both texts; the checks pass; every
    verse's first and last words read beside its KJV verse. Points 1, 4 and 5 as decided. No chapter break moves. Calls
    you may want to see:
    - **1:9–11 one verse** (a range, as 2 Sam 15:9–11): Vashti's feast (KJV 1:9) is in Castellio a parenthesis inside KJV
      1:11, *(quæ et ipsa muliebre conuiuium in Assueri regia habebat,)*. The alternative, `absent`, would leave 1:9 out
      but renumber the verses after it.
    - **Split inside a sentence** because the KJV verse's words stand clear: 1:3, 1:4, 1:8, 1:22, 2:11, 2:17, 3:3, 3:4, 3:6, 3:13,
      3:15, 4:5, 4:16, 5:3, 5:8, 5:10, 5:11, 6:4, 6:6, 6:7, 6:8, 6:9, 6:13, 7:2, 7:4, 7:7, 8:10, 8:12, 8:16, 9:2, 9:3, 9:22, 9:24, 9:26,
      9:27, 9:31. The ones to look at: **3:3** (only *atque a regiis … mandatum faceret,*), **8:10** (at *nomine regis Assueri*, which
      Castellio joins to the words before it without a stop), **9:27** (at *statuerunt sanxeruntque*, its subject *adducti
      Iudæi* left in 26).
    - **Left as Castellio divides**: 1:12/13 (*Quare vehementi incensus ira rex*, KJV 12's end, opens 13), and speech
      introductions at their verse's end (3:7, 4:12, 8:4, 9:11). 7:2 alone is split before its introduction, which holds
      the KJV's "on the second day at the banquet of wine".
13. **The end notice and the colophon are two paragraphs**, not the one of point 2: 1738 prints the notice in small type
    after *ESTERAE FINIS.* and indents *Anno quarto* in the text's own type (leaf 618, page image). The printed text follows
    the page.

**Paragraphs checked on the page (2026-11-30, `data/decisions/Esth.orig.tsv`)**: the hOCR's two indents were not
paragraphs: 3:13 *REX MAGNVS ARTAXERXES* is flush (leaf 609), and 10:3 *est, sed ab his* continues the notice (leaf 618).
The readers list no other indent but the colophon's.

**Not done**: the readers' small asks (accents *Mamuchán*, *régi*, *soliî*, *fierî*; 2:15 *spatio,*; footnote letters)
have not been looked at again on the page, but for 1:14 *Mamuchán* (leaf 606, seen 2026-11-30 at 2.4×: a dark mark over the
*a*, accent or speck not decided; 1:16 *Mamuchan* has none, and the text keeps the reader's *Mamuchán*). Also 1:1
*prouincias*, the second *i* with a slanting mark over it, lying on a brown stain: taken as the stain, the text unchanged. The draft's paragraphs are still the BSB's, for phase 2 (one, 2:17, falls
mid-sentence).
