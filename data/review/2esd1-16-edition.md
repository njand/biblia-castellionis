# 4 Esdras, phase 2: the edition

*2026-12-16. Decision 85's phase 2 (PLAN.md §4), after phase 1's approval (`2esd1-16-transcription.md`, decision 119). Gate 2:
the book settled → `text/2ES.usfm`. The work: `2esd1-16-phase2/` (`STATUS.md` every call; `MAPS-BRIEF.md`, `maps.md`;
`BRIEF.md`, `r1.md`–`r5.md`; `notes-brief.md`, `notes.md`; `PROOF.md`, `p1.md`, `p2.md`; `merge.py`, `claude-layout.tsv`,
`names-forms.tsv`), `2esd1-16-draft-fixes.md` (fixes 1–33, applied), `2esd-orig-fixes.md`.*

## State

- **The edition** (`text/draft/2ES.preview.usfm` until settled; `data/decisions/2Esd.layout.tsv` 872 rows, `2Esd.forms.tsv` 248):
  1738's own numbering (decision 90; 872 verses; chapter 7 without the WEB's 7:36–105, 1738's 7:36–70 being the WEB's 7:106–140;
  8:3–4 skipped by 1738's margin, below). **Prose** throughout, as 1738 and the WEB set it; 180 paragraphs.
  - **Quoted**: the dialogues of the seven visions, framed by *inquit*, *Et ego:*, *Et ille:*; Ezra's prayers (3:4–36; 8:20's
    rubric *Sequitur ōrātiō Esdræ …* outside the marks, the prayer 8:20–36 quoted; 9:29–37); the angel's interpretations; the
    lion's speech to the eagle (11:38–46) as one quotation, not nested as the WEB has it (no frame in the Latin); speech inside
    speech ‘…’ (4:14–15, 4:35–36, 10:12–13). 4:52 is left open, the angel's answer going on in 5:1, which reopens.
  - **Unquoted**: the Lord's oracles of 1–2 and 15–16 (*sīc dīcit Dominus*, as the settled Jeremiah and Ezekiel; 2:34–41 quoted,
    framed by *vōbīs dīcō*); reported speech in the accusative and infinitive (9:30–31, 10:14), where the WEB quotes.
  - **Paragraphs**: mostly the WEB's; 1:37 (1738's indent); paragraphs inside a verse where the speaker changes (8:2, 12:3, 12:45,
    13:13, 13:20, 4:41); added inside the long speeches at a turn of the text, to keep them under about 250 words (7:26, 8:6,
    8:26, 10:50, 12:22, 12:31, 13:25, 13:39, 15:52, and eleven in 16).
  - Exclamations at 16:1 and 16:17. 14:22 *sānctō spīritū* lower case, as the settled Old Testament has it every time.
    *Dominātor* (God) capitalised throughout (4:38's lower case brought into line).
- **Castellio's 34 footnotes** (1738's *a)*, *b)* …) are all his own margins (each in 1573's margin at the same place; several in 1554's
  too; `notes.md` §H), kept in the read lines and the printed text's sources, not in the edited text, as the other books; four
  of them become notes (below).
- **Numbering map** (`maps.md`): the WEB mapped to 1738's ids (`web.map.tsv`, 863 of 872 verses with text; the nine others are
  inside the verse before). The Vulgate and Brenton have no 4 Esdras.
- **Proofread** (p1 chapters 1–8, p2 9–16): every word difference from 1738 an approved rule or a listed fix; each chapter's first
  word checked; 51 forms rows and 3 layout rows.
- **Title** (to set on settling): `\mt1 Esdræ` / `\mt2 Liber Quārtus`, as 3 Esdras (`\h Esdræ IV`, `\toc1 Esdræ Liber Quārtus`,
  `\toc2 Esdræ IV`; the preview has `Esdrae liber 4`). 1554, 1573 and 1738 head it *ESDRAE LIBER IIII*.

## Calls made (for Nathan's later reading)

1. **Draft fixes** (`2esd1-16-draft-fixes.md`, 33, each checked against 1750 and the read lines, applied to `text/draft/2ES.usfm`):
   misprints (*He is*, *incubili*, *re liquorum*, *inve nietur*, *in quam*, *jussissti* ×2, *perlculorum*, *ereverit*,
   *merccdem*, *mnndum*, *Ardath.mansi*, *mini*, *construebatnr*, *aedfiicium*, *lasisti*, *ca po*, *ibi* for *tibi*,
   *visiones* for *visionis*, *teram*, *tem|poribus* split by the numeral at 14:14–15, and full stops at 14:17 and 15:48); u for v
   the draft left (*interuallo* ×2, *vuluae*, *interualla*, *alueique*); the draft's own u/v and i/j slips (*adparvisti*,
   *adparvi*, *Esajam* for printed *Esaiam*, *iniucundis*); 6:56 *Compares*.
2. **Rules** (decision 30 under decisions 37, 42, 51, 52, 89): 19 rows, all siblings of approved ones: *intellegendī*,
   *intellegitur*, *neglegitur*, *appāreātque*, *apparēbatque*, *appāruistī*, *appāruī*, *appellandus*, *approbāveris*,
   *aspectusque*, *aspexitque*, *eundemque*, *eandemque*, *prōmptuāria*, *absūmptīs*, *mē ipsam*, *temet ipsam*, *temet ipsō*,
   and 9:38 *disscissis* → *discissīs* (the printer's doubled s; settled Genesis 37:34 *discissīs*).
3. **Forms** (readers and proofreaders): mostly first-declension ablatives the preview missed; perfects it took for presents
   (*vēnit*, *vēnī*, *comēdit*, *supervēnit*); the adverb *hīc*; *āeris* (air) at 6:4 and 6:41, not *æris* (bronze); *regiō* not
   *rēgiō* (13:31, 14:31); *Liber* (the book) at 1:1. Unknown to every source: 10:22 *ōrāculārem* (marked from *ōrāculum*); names
   with no source left unmarked (*Arsareth*, *Carmonii*, the five scribes of 14:24, *Saræī*'s stem).
4. **Kept as printed** (1738 and 1750 agree, or 1738 makes the better sense): 5:37 *produc*, 6:42 *aquīs*, 9:7 *credideritis*,
   9:32 *compāruit* (1750 *comparauit*), 11:29 *quod*, 11:31 *adsectābant* (active), 12:32 *ventus*, 14:44 *ducentī* (notes 5, 7).
5. **Edition history** (`docs/editions.md`, "4 Esdras in 1554, 1573 and 1738"): 1554 and 1573 print 4 Esdras with the prophets,
   after Malachi, with Castellio's *Admonitio ad Lectorem*, which 1738 leaves out; 1573 also an *Argumentum* and annotations
   (9:20) 1738 drops; 1573 numbers 8:3–4; 1738's footnotes are Castellio's margins. The 2026-11-13 canvas list corrected
   (1573's 645–661 are 4 Esdras alone). From the MDZ hOCR; no page image of 1554 or 1573 seen.

## For Nathan

1. **Eight notes** (`2esd1-16-phase2/notes.md`, 8 Apply lines ok against the preview):
   (1) a head note at 1:1: his *Admonitio* (the book survives only in Latin; he suspects Hebrew → Greek → Latin; he made it more
   Latin; he placed it after Malachi on purpose; *quartus* by custom, the author calling it the second), and that the WEB's
   7:36–105 is missing between 7:35 and 7:36; (2) 5:16 *Salathiēl* (the WEB Phaltiel; its 3:1 makes Salathiel Ezra himself,
   Castellio's 3:1 does not); (3) 9:20, his own annotation on the broken sentence (*Tunc omnia parebant … ab Hebræo Chol*);
   (4) 12:13–15, his margins *imperium Romanum*, *duodecim Cæsares*, *Octauius Augustus* (1738's footnotes c–e); (5) 12:32
   *ventus* (the WEB "the anointed one", from the Syriac); (6) 13:3, his margin on *cum millibus cæli* (1738's footnote g), and
   why *illum hominem* comes before any man is named; (7) 14:44, 204 books (the WEB 94); (8) 16:51, his margin *Christus*.
   **Recommended: accept all eight; 8 is the weakest (accept, short, or leave out).**
2. **8:3–4** (`notes.md` §C): 1573, Castellio's last revision, numbers them (8:3 *multīs quidem creātīs*, 8:4 *At ego*), as the WEB;
   1738's margin skips them; 1554 has no numbers. Number them in the edited text (`\v 3`, `\v 4` inside 1738's 8:2) and keep
   1738's skip in `text/orig/`? It departs from decision 90 at one place, on 1573's authority; `web.map.tsv`'s two rows and
   `data/orig/2Esd.pages.tsv` follow. **Recommended: number them.**
3. **7:40 *Sennacheribi*** → ***Senacheribī***, the settled single n (2 Kings, 2 Chronicles, Isaiah, Tobit, and Sirach 48:19 on your
   approval of 2026-12-13). A forms row cannot change letters, so on settling:
   **Apply:** `2Esd.7.40` la: `tempore Sennacheribi;` → `tempore Senacheribī;`
   **Recommended: accept.**
4. **The printed text** (`2esd-orig-fixes.md` item 1): a stray `\p` between 12:1 and 12:2; on leaf 1087 (seen) the line after the
   drop capital is flush and 12:2 goes on with 12:1's sentence. No Apply line can express it; delete the line by hand.
   **Recommended: accept.**
5. ***temet ipsam*, *temet ipsō***: your decision 51 (extended 2026-11-15) writes *temetipsum* as *temet ipsum*; 4 Esdras's
   *temetipsam* (10:15) and *temetipso* (4:20) now follow it by two new rows, but settled Ezekiel kept *temetipsam* (22:3) and
   *temetipso* (29:3). **Recommended: keep the rows, and propose the two Ezekiel words in the audit**, so the edition writes one way.
6. **The *Admonitio***: the head note gives its substance; print it whole in the front matter? **Recommended: no, as 1573's other
   prefaces; the head note and `docs/editions.md` carry it.**
7. **Settle** (notes applied, 7:40 and the title as above, 8:3–4 as decided; gold rebuilt; the draft and preview removed; ledger
   `settled`; a site build)? **Recommended.**

**Decision:** Nathan, 2026-12-16: "Yes, as recommended". All eight notes accepted; 8:3–4 numbered in the edited text (`text/orig/` keeps 1738's skip; `web.map.tsv`'s two rows removed, `data/orig/2Esd.pages.tsv` given 8:3–4 on leaf 1080); 7:40 *Senacheribī* applied; `2esd-orig-fixes.md` item 1 applied by hand; the temet rows kept, Ezekiel 22:3 and 29:3 left to the audit; the *Admonitio* not printed; the book settled → `text/2ES.usfm` (decision 132).
