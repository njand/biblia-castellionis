# Ecclesiastes 1–12, phase 2: the edition and its notes

*2026-12-03. Decision 85's phase 2 (PLAN.md §4), begun on Nathan's "Continue" after the printed text was approved for
now (`eccl1-12-transcription.md`, gate 1, 2026-12-03), and continued on his "use it up all the way" before the weekly
reset and "Try again" after it. This is gate 2: the book settled with its notes → `text/ECC.usfm`. Modelled on
Proverbs (`prov1-31-edition.md`). The work: `eccl1-12-phase2/` (`STATUS.md`, the briefs `BRIEF.md`, `notes-brief.md`,
`PROOF.md`, the verse readers' reports `r1.md` (1–6) and `r2.md` (7–12), `notes.md`, the proofreader's `p1.md`,
`merge.py`), the draft fixes `eccl1-12-draft-fixes.md`, and a settled slip `settled-fixes-eccl.md`.*

**Decision:** all eight points as recommended, and 10:17's note added beside 2:25's: the book settled with two notes (Nathan, 2026-12-03: "Add 10:17's note too", answering "Settle Ecclesiastes with the summary's recommendations?").

## For you (8 points)

1. **Approve Ecclesiastes for now and settle it, with its note?** The preview is `text/draft/ECC.preview.usfm`: the
   draft with the approved spelling rules and the merged calls (`data/decisions/Eccl.layout.tsv`, 222 rows, one per
   verse; `Eccl.forms.tsv`, 84 rows). The 222 items in `eccl1-12-ch01.md` … `-ch12.md` all check `ok`, and so does the
   note's Apply line against the preview. The layout follows the BSB's: **prose** paragraphs where the BSB has prose,
   begun where one of Castellio's sentences begins; **verse** on the BSB's lines where it sets verse (1:2–11, 1:15,
   1:18, 3:1–8, much of 7, 10:1–11:10, 12:1–8 …), broken only where his own clauses end, as Job and Proverbs. 1:1 is
   the book's heading (`\m`). One proofreader read every verse against 1738, the BSB, the Vulgate and the Hebrew: two
   layout rows changed (point 4), no form; no misreading, omission or u/v slip left.
2. **One note proposed** (`eccl1-12-phase2/notes.md` §A; the NRSVue's footnotes read at Bible Gateway for all twelve
   chapters; 1554 and 1573 checked), recommended:
   - **2:25** *(quis enim plūs quam ego comedat aut ligūriat?)*, kind A: the BSB and the NRSVue follow the Greek and
     the Syriac, "for apart from Him, who can eat …?", so a reader with either meets God in the verse; Castellio keeps
     the Hebrew "more than I" with the KJV and the Vulgate (1554 the same). Note, in Job's form (7:20, 30:18):
     *Septuāgintā habent ‘quis enim præter eum comedet aut bibet?’, id est præter Deum.*

   **Near the bar, recommended left out** (Apply lines ready in `notes.md` §C and §E): **10:17 *rēx cānōs habet*** ("a
   grey-haired king" for the Hebrew's "a son of nobles"; every version and both moderns read "nobles"; his own in 1554
   and 1573; no plot or doctrine: the closest call after 2:25: **a note?**); **12:6** his own margin *Hæc quatuor ego
   non intelligo* ("these four I do not understand", 1554 and 1573; recommended none, as your Proverbs 9:1 "none
   printed": **or keep his admission?**); **3:11** *vītam* for עוֹלָם (a disputed word; his 1554 annotation explains
   it); 9:2, 4:13, 8:10 (no Apply line; `notes.md` §E–F).
3. **One word of the draft** (`eccl1-12-draft-fixes.md` §5, not yet applied), where 1738 prints otherwise than
   Castellio's own printings: **5:12** *sīve parvum sīve multum comēderit* → ***parum***: 1554 *siue parũ* (seen by the
   notes reader, canvas 382), 1573 *ſiue parum* (seen by Claude, canvas 442) and 1750 *parum*; 1738 alone *paruum*.
   The standing recommendation covers it (1573 where 1750 agrees; here 1554 too). The printed text keeps 1738's word.
   **Accept?**
4. **Layout calls** (the conventions in `r1.md`, the same through the book, checked by the proofreader):
   - **Quoted**: 1:2 *“Vāna vānitās,” inquit cōntiōnātor: “vāna vānitās, omnia sunt vānitās.”* (the tag set off by his
     comma and colon); 12:8 and 7:27–29 as one quotation each with the tag inside it, since he prints it as a
     parenthesis: *“Vāna vānitās (inquit cōntiōnātor) omnia sunt vānitās.”*, as the settled Job 1:8 and Esther 6:10,
     7:6 (r2; the alternative, 1:2's shape, is in `p1.md`); 2:1 *“Age …”* and 2:15 (his thoughts in his own words, after
     *mēcum cōgitārem*, *ratiōcinābar*); **4:8** the lonely man's *“Cui labōrō ego, meum dēfraudāns genium?”*,
     quoted by the proofreader (no verb of saying in the Latin or the Hebrew, but the first person is the man's, not
     the Teacher's; the BSB quotes it, the Vulgate has *dicens*; as the settled Prov 23:35). **Unquoted** where the BSB
     quotes but the Latin reports the words or has no speech verb: 1:10, 1:16, 2:2, 3:17–18, 5:6, 6:3, 7:10, 7:23, 8:4,
     9:16 (*dīcō ego, sapientiam … esse*), 12:1. **4:8 quoted, 12:8 as one quotation: accept?**
   - **Stops from 1573's page images** where 1738's break Castellio's sentence: 1:13 *grātiā)* (1738's full stop inside
     the parenthesis dropped) and 1:14 *cōnsīderandīs* lowered; 2:23 *cum* lowered (continuing 2:22's question); 6:7
     *inexplēbilis.* (1738's comma; *Nam* capital as both print it). **7:19** runs on in lower case from 7:18's comma as
     1738 prints it; 1573 has *omnia , Sapientem* (a full stop and the BSB's stanza break would match it): left as 1738.
   - **11:2** *in terrīs* (1738's tall capital *In*, a slip; 1573 *in terris*). 1:11 in three lines (the proofreader).
5. **The title**: `\h Ecclēsiastēs`, `\toc1 Ecclēsiastēs, hoc est, Cōntiōnātor`, `\toc2 Ecclēsiastēs`, `\mt1
   Ecclēsiastēs`, `\mt2 hoc est, Cōntiōnātor`, as the page's *ECCLESIASTES, / HOC EST, / CONCIONATOR.* with Gaffiot's
   *Ecclēsiastēs* and the settled spelling *cōntiōnātor* (the approved rule *concionator → contionator*), set as
   Revelation's *Apocalypsis / Jōhannis Theologī, hoc est, Patefactiō*. **Accept?**
6. **1738's 65 footnotes not printed**: they are Castellio's lettered margins of 1554 (about fifty found there by the
   notes reader, none different but in spelling; *famet* at 4:5 is 1554's too). 1554 has **four annotations** on
   Ecclesiastes (canvas 842: on the whole book, 3:1, 3:11 and 8:10), which 1573 prints after chapters 3 and 8; 1738's
   three asterisks with no note (3:1, 3:11, 8:10) stand at exactly those lemmas. 1738's note *f) Hierosolyma.* at 8:10
   is the margin whose call it dropped. The book's argument and the chapter summaries are 1573's (1554 has neither);
   not printed (decision 50). Facts in `docs/editions.md`, "Ecclesiastes in 1738, 1554 and 1573". **Accept?**
7. **Spelling**: word rules added under decisions 37 and 89 (`data/rules/orthography.tsv`, *Ecclesiastes (Claude,
   2026-12-03)*): five *ad-* words by decision 89's keys, found by a scan of the whole preview (*adpellabam,
   adplicuissem, adplicare, adpulissem, adspectio*), *tentavi → temptavi*, *contemta → contempta*. *adficitur*,
   *adgreditur* and *adfixi* stay *ad-*, as decided keys. No other gap (the proofreader).
8. **A settled slip** (`settled-fixes-eccl.md`, found by the proofreader; settled text changes only on your word):
   **Matthew 6:27 *sōlicitūdine* → *sollicitūdine*** (1573's single *l* kept, with a long *ō*; Gaffiot *sollicitūdō*; the
   settled books' *sollicitūdinem*, *sollicitūdinēs*). **Accept?**

## Found in phase 2 and already done (for the record)

- **Draft fixes** (`eccl1-12-draft-fixes.md` §1): 1738's slips 6:12 *transsigit* → *transigit* and 10:8 *angui* →
  *anguis* (both 1573's), and the draft's u/v slip 9:11 *interuenire* → *intervenire*. Readings against 1750 kept as
  1738, since 1573 prints them so: 1:6 *abit*, 1:9 *nec est quidquam*, 2:21 *scientia*, 7:2 *īnsinuat*, 8:17
  *inveniat*; 10:8 *sæpem* is Gaffiot's *sæpēs*.
- **Forms** decided in context by the readers (84 rows), among them 1:5 *occidit* (the sun sets), 1:15 *dēfectūs*, 4:6
  *vola*, 2:19 *ne* (the particle), 5:3 *intervenit*, 7:7 *injūria* (subject), 8:11 *ēditur* (*ēdō*), 9:9
  *cōnsequeris*, 10:18 *Pigritiā, inertiā*, 11:6 *sēminā* (imperative), 12:6 *catēna, urna, currus*, 7:9
  *inrītābilitās*, and the ablatives *sapientiā*, *grātiā*, *vītā* the preview missed.
- **Names**: only *Dāvīdis* (1:1), *Hierosolyma* (1:1, 1:12, 1:16, 2:7, 2:9) and *Isrāēlītārum* (1:12), as settled.
- **Paragraphs**: the printed text's are each chapter's start and 1:2; the edition's are the BSB's, adjusted to the
  Latin (r1, r2).
