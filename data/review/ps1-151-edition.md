# Psalms 1–151, phase 2: the edition and its notes

*2026-12-03. Decision 85's phase 2 (PLAN.md §4), begun on Nathan's "Push, then start phase 2 of the Psalms" after the
printed text was approved for now (`ps1-150-transcription.md`, gate 1, 2026-12-02). This is gate 2: the book settled
with its notes → `text/PSA.usfm`. Modelled on Job (`job1-42-edition.md`). The work: `ps1-151-phase2/` (`STATUS.md`,
`BRIEF.md`, `PROOF.md`, 22 verse readers' reports `r1.md`–`r22.md`, `names.md`, `notes-a.md`, `notes-b.md`, three ſ/f
sweeps `fsweep-*.md`, four proofreaders `p1.md`–`p4.md`, `merge.py`), the draft fixes `ps1-151-draft-fixes.md`, and
corrections to the approved printed text `ps-orig-fixes.md`.*

**Decision:** (Nathan, 2026-12-03, walking through the points) 1: settle; 2: **option A** (marks dropped, 39 notes);
3: all 21 notes; 4: all eight words (§5); 5: **all eight names**, 53:0 *Mahalath* too (§4); 6: all twelve corrections
to the printed text, and **77:8 *Desieruntne* too**; 7: the capital rule, *Satan*, **the cherubim lower** (18:10, 99:1);
8: keep all nine readings; 9: ***Psalmī***, *Liber I.*–*V.* as `\ms`; 10: all five conventions; 11: **fix the settled
slips now** (Job 30:9, Gen 17:16, 17:20, Exod 21:18: `settled-slips-ps.md`).

## For you (11 points)

1. **Approve the Psalms for now and settle them, with their notes?** The preview is `text/draft/PSA.preview.usfm`: the
   draft with the approved spelling rules and the merged calls (`data/decisions/Ps.layout.tsv`, 2,474 rows;
   `Ps.forms.tsv`, 912 rows). The 2,612 items in `ps1-151-ch01.md` … `-ch151.md` all check `ok`; 15 words are unknown
   to every source. Every psalm is **verse on the BSB's lines** (`\q1`/`\q2`, its stanza breaks), broken only where
   Castellio's clauses end, as Job; *Sela* ends its line as 1738 prints it. On settling: the titles (verse 0) become `\d`,
   *Liber II.*–*V.* go in as `\ms` before Psalms 42, 73, 90, 107, and Psalm 151 stays `\c 151` with Castellio's notice
   as its `\d`.
2. **The *G. … H.* marks** (39: all in titles but 37:28's half verse; Castellio's sign for words the Greek has and the
   Hebrew lacks; `ps1-151-draft-fixes.md` §2). **Option A** (recommended, both notes readers): drop the marks from the
   text and give each a note, *‘…’ Castelliō ex Græcō addit; Hebraicē nōn est.*, as Esther's Greek additions were
   handled (you accepted that 2026-11-30); eight are the same *G. Hallēlūia. H.* note (107, 114, 116–119, 136, 147).
   **Option B**: keep the marks and explain them once in the front matter's table of signs; the 39 notes go. 37:28's
   mark falls mid-line in the verse, which reads badly (p1): a reason for A. **A or B?**
3. **21 other notes** (`notes-a.md` 1–23, `notes-b.md` 24–60, without the marks), all recommended:
   - **Kind A** (the BSB and the NRSVue leave the Hebrew, Castellio keeps it): 19:4, 24:6, 38:19, 49:11, 68:28, 97:11
     *Lūx seritur*, 105:22, 105:28 (the note says *Septuāgintā*: the Vulgate keeps the negative), 144:2, 145:13 (the
     acrostic's missing *Nun* line).
   - **His reading against the Hebrew**: 2:9 *regēns*, 17:15 *tua experrēcta … imāgō*, 68:18 *dōnīs fungeris* (with
     Ephesians 4:8).
   - **The Hebrew text itself**: 100:3 (written "not we", read "we are his": the settled 2 Kgs 16:6 formula); 109:6
     *Satan* where both modern Bibles have "an accuser".
   - **Decision 88**: 60:0 (Joab and 12,000, against 2 Sam 8:13 and 1 Chr 18:12), 71:22 and 78:41 *augustus* for God,
     74:14 and 104:26 *bālæna* for Leviathan (as Job 41:1), 120:5 Meshech dropped.
   Left out near the bar (Apply lines in the reports): 87:4, 89:10 Rahab as *Ægyptum* (as Job left Rahab), 84:6,
   80:15–17, 78:25, 82:6. Open for the build: how a note in a `\d` title is labelled (`\fr 27:0`). **Accept?**
4. **Eight words of the draft** (`ps1-151-draft-fixes.md` §5, not applied): 1738's word against 1573 (hOCR) and 1750:
   8:2 *est* (*et*; 1738 prints *eſt* plainly, p1), 30:7 *tuo* (*tuto*; 1738's own footnote supports *tūtō*), 59:5
   *vindicantes* (*vindicandas*), 65:3 *Me* (*Nos*; closer: the Hebrew has "me"), 83:16 *et* (*ut*), 96:12 *tuum*
   (*tum*; the settled 1 Chr 16:33 *tum*), 119:77 *tua* added; and 89:18 *Jova* (*Jovæ*), where 1750 sides with 1738
   (closer, as Job 15:23). Recommended: all eight, as Job's ten; the printed text keeps 1738's words. **Accept?**
5. **Eight names** (`ps1-151-draft-fixes.md` §4 items 4, 6–12; items 1–3 and 5, 1738's slips and the consonantal *J*,
   applied): 83:11 *Salmanam* (Judg 8), 8:0 *Gittith* (as 81:0, 84:0), 88:0, 89:0 *Ezraitae* (1 Kgs 4:31), 138:0,
   146:0, 148:0 *Haggaei* (Ezra 5:1), 106:28 *Baalphegore* (Num 25:3), 110:4 *Melchisedechi* (Heb 5:6), 151:0
   *Goliatho*, 53:0 *Mahalath* (optional). Castellio's own spellings (1573 the same), brought to the settled form.
   Recommended: all but 53:0. **Accept?**
6. **Twelve corrections to the approved printed text** (`ps-orig-fixes.md`; read lines and draft already corrected):
   **seven long *ſ* that phase 1 read as *f*** (22:21, 26:11 *adſere*, 34:22 *Adſeret*, 78:45 *inſecta*, 119:88
   *conſerua*, 142:5 *ſortem*, 144:10 *adſeras*), each seen on the page against a barred *f* nearby, after every *f*-word
   of the book was checked against 1573; two other misreadings (72:14 *eorum*, 114:1 *iacobea* lower case); 32:8's comma;
   and 133:1 *O quam*, 134:1 *O collaudate* (a drop capital's next letter, as *Memento* 132:1). **Accept?** And **77:8**
   *Defieruntne*: the page cannot tell *f* from *ſ*; 1573 *deſierúntne* and the sense ("doth his promise fail") say ſ.
   Correct it too? (Recommended: yes.)
7. **The capital rule** (`names.md`; applied in the preview): names and the adjectives made from them capitalized, as
   1573 and the settled books (34 words 1738 prints lower: *Basanici*, *Israelitica*, *Sionius* …), with *orcus*,
   *tartara*, *eurus*, *auster*, *phrygiis* lower as settled; **109:6 *Satan*** (as Job). The cherubim: `names.md` call 3 recommends lower case
   (*cherub-* settled lower 27 to 6); the preview keeps 1738's capitals at 18:10 and 99:1, the formula the settled books capitalize four times (1 Sam 4:4 …; p3). **Accept, and which for the cherubim?**
8. **Readings kept as 1738 prints them** (the readers' calls; each reads, and 1750 agrees with 1738 unless said):
   35:17 colon after *adspicies* (1573 *?*), 38:11 *abstant* (1573 *astant*), 66:16 *quī* "how" (1573 *quid*), 77:8
   (point 6), 98:5 one *cithara* (1573 and the Hebrew twice), 111:2 *studenda* (1573 and 1750 *stupenda*; the KJV's
   "sought out" fits *studenda*), 132:10 *āversāre* (1573 *adversare*; the KJV "turn not away" fits 1738), 135:4
   *Jacobeus* singular (1573 *Iacobeos*), 137:6 *simus* (1573 *sumus*). Recommended: keep all. **Agree?**
9. **The title**: the page prints *PSALMORVM LIBER I.* and the draft has *Psalterium*. Castellio's preface (1573) keeps
   both names, *Psalmi* or *Psalterium*. Recommended: `\h`, `\toc1`, `\toc2`, `\mt1` *Psalmī* (the page's word, as
   *Jōbus*), and *Liber I.* as an `\ms` before Psalm 1, like II–V. **Accept, or *Psalterium*?**
10. **Conventions to confirm**: (a) **short *narr-*** (*narrāre*, *ēnarrant*) as the settled books (46 to 2, 1 Chr 16:24
    *narrāte* the same verse as 96:3), as Gaffiot (*narrō*, unmarked; the tool's *nārrō* is M's): set short in the
    preview (`claude-forms.tsv`, p1's rows). *Corrected 2026-12-03 on Nathan's check: this point first said Gaffiot
    gives *nārrō*; it does not.* (b) **Quotation marks only for direct words**: 87:5–7 (*dicetur, alium atque alium
    … natum*, indirect) unquoted; 105:15, 118:15–16, 132:14–18 (direct) quoted. (c) Psalm 136's refrain its own `q2`
    line (the BSB's `qr` refrain marker is not used in the edition). (d) 1738's two stress accents (24:7, 55:22)
    dropped, as everywhere. (e) 16:0, 56:0–60:0 *segmentum*, 68:30 *segmentīs*, short as Gaffiot (the tool's
    *sēgmentum* is W's; first proposed long, corrected on Nathan's check). **Agree?**
11. **Slips in settled books** found on the way, for proposals of their own: Job 30:9 *dīctēriō* (elsewhere *dict-*),
    Genesis 17:16, 17:20 *fecundābō* (*fēcund-*), Exodus 21:18 *lēctum* (the bed, *lectum*). Shall I write them up?

## What was done (2026-12-02/03)

- **22 verse readers** (`BRIEF.md`) set every verse on the BSB's lines with its quotation marks, capitals, stops and
  forms; **a names reader**; **two notes readers**; **three sweeps** of every *f*-word against 1573's hOCR (Psalms
  1–33, 34–89, 90–151: 1,298 words; found 119:88 and confirmed the other six); **four proofreaders** (every verse of
  the preview against 1738, the BSB and the Hebrew: 99 forms rows, 3 layout rows).
- **Draft fixes** (`ps1-151-draft-fixes.md`): §1 39 slips and misreadings, line ends and word divisions (1738's
  printing slips against 1573 and 1750, under decision 30's standing rule); §3 the draft's u/v, i/j and two accents;
  §4 four names; §6 63:0's cross-reference *1 Reg. 23, 14.* dropped. All applied.
- **Rules**: 23 word rules added under decision 30's standing rule (decision 89's assimilated *ascend-*, *ascrib-*,
  *aspec-*, *aspern-*, *appell-*, *applic-*, *appar-*; *-mpt-*; *tempt-*; *ocius*; *sæptis*); `exceptions.tsv`
  119:63 *mē cum* (as Job 6:4). 26:2 *tenta* → *tempta* a draft fix (a rule would catch *tendo*'s *tenta*).
  94:19 *solicitudinibus* left (the settled books mix the spellings).
- **Merge** (`ps1-151-phase2/merge.py`): the readers' rows, the fixes carried into them, Castellio's ranges
  (`Ps.102.27-28`, `Ps.104.7-8`) one row each, the capital rule, the proofreaders' and Claude's rows; 17 forms rows
  whose `#2` meant "my second row" (the pipeline reads the second copy of the word) recovered.
- **Edition history**: `docs/editions.md` § *The Psalms in 1573 and 1738* (Castellio's preface, the 39 marks, the
  margins and annotations 1738 kept and dropped, Psalm 151 in both, 1738's slips).
- Nothing committed.
- **Settled 2026-12-03** on the decisions above: `text/PSA.usfm` (2,612 items with the 146 titles), 60 notes;
  `text/orig/PSA.usfm` corrected in 13 verses; `settled-slips-ps.md` applied. The build sets a `\d` title's footnotes
  (`publish.Chapter.heading`, the site, the PDF's `\Titulus`, the reading text), and the gold's parser reads a `\d` as
  verse 0. Gold rebuilt, ledger settled, draft and preview removed.
