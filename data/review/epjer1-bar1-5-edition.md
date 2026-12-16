# The Letter of Jeremiah and Baruch, phase 2: the edition

*2026-12-14. Decision 85's phase 2 (PLAN.md §4), after phase 1's approval (`epjer1-bar1-5-transcription.md`, decision 113). The
Letter is a book of its own before Baruch (decision 112). Gate 2: both books settled → `text/LJE.usfm`, `text/BAR.usfm`. The work:
`epjer-bar-phase2/` (`STATUS.md` every call; `MAPS-BRIEF.md`, `maps.md`; `BRIEF.md`, `r1.md`, `r2.md`; `notes-brief.md`,
`notes.md`; `PROOF.md`, `p1.md`; `merge.py`), `epjer-bar-draft-fixes.md` (§1–2), `epjer-orig-fixes.md`.*

## State

- **The edition** (`text/draft/LJE.preview.usfm`, `BAR.preview.usfm` until settled; `data/decisions/EpJer.layout.tsv`,
  `Bar.layout.tsv` 194 rows, `EpJer.forms.tsv`, `Bar.forms.tsv` 70): 1738's own numbering (decision 90). **Prose**, as 1738 and
  the WEB set them.
  - **The Letter** (58 verses): 13 paragraphs, one per section of the sermon, each closed by its refrain (*nōn esse deōs …, nē
    eōs timēte*); three open inside a verse (15, 20, 54), where Castellio puts the refrain's *nē timēte* at the head of the
    next verse, as the Greek divides its sections; 58 the conclusion, a paragraph of its own. Quoted: only 6 (*“Tē convenit
    adōrāre, Domine.”*).
  - **Baruch** (136 verses): 21 paragraphs (mostly the WEB's; 2:27's moved to 2:24, inside Castellio's sentence 2:25–28, one
    added at 3:30). Quoted: the letter from Babylon (1:10–14, closed at *dīcētis:”*), the prayer it prescribes (1:15–3:8,
    reopened at each paragraph and chapter), the Lord's words inside it nested ‘…’ (2:21–23, 2:29–35), Jerusalem's speech to
    her children (4:9b–29; 4:19–20 are hers, feminine). 4:30–5:9 unquoted (no frame in the Latin; the prophet speaking for God).
    3:24's two *quam* questions exclamations.
- **Castellio's *L.* … *G.*** in the Letter (one pair, 33) dropped, the words kept (decision 92); the printed text keeps it and
  the *G. L.* above the title.
- **Numbering maps** (`maps.md`): the Vulgate, Brenton's Greek and the WEB mapped to 1738's ids. The Vulgate and the WEB number
  the Letter as Baruch 6, Brenton as its own book; `parallel.aligned` reads either (`parallel.CHAPTER_OF`). Left out: the
  Greek's and the WEB's Letter 1, the heading 1738 prints as the title.
- **Proofread** (p1, both books): every word difference from 1738 an approved rule or a listed fix; no mark left; 14 forms rows.
- **Titles** (to set on settling): the Letter `\mt1 Jēremīæ Epistola` (`\h`, `\toc1`, `\toc2` the same; 1738's running head
  *IEREMIAE EPISTOLA*; its long title *Exemplum Epistolæ, quam Ieremias …* stays in the printed text); Baruch `\mt1 Bārūchus`.

## Calls made (for Nathan's later reading)

1. **Draft fixes** (`epjer-bar-draft-fixes.md`): Bar 1:4 *audientibus* (1738's turned *u*); 5:1 *Exue* (the draft's u/v step
   read the drop capital *EXue* as *Exve*; none such found in the settled books); EpJer 52 *praestantiores* (below); EpJer 43
   a stray point.
2. **Rules** (decision 30 under decisions 37, 42): *intellegī*, *appellāmus*, *adēmptus*, *sūmptam*.
3. **Forms** (r1, r2, p1): first-declension ablatives, *liber* (book, 4:1), *invēnit* (3:15, 3:30), *Īdem* (4:18), the perfect
   subjunctive *-erī-* (1:16 *peccāverīmus* beside *fuerīmus*, 2:10, 3:7), as Sirach. Settled Daniel 9:8 has the same prayer
   with *peccāverimus*; the settled books are mixed. **EpJer 33 *pudefīent*** (as *fīent*) is known to no source.
4. **Names** (Castellio's spellings kept, macrons only, as 3 Esdras): 3:23 *Agārēnī* (the settled books *Hagārēnī*), 1:11–12
   *Balthasaris* (settled Daniel *Baltasar*), 1:1 *Maasiæ* (settled Jeremiah 32:12 *Maaseiæ*) and *Asadiæ* unmarked as *Neriæ*,
   *Salōmī* (the Greek ω), *Sībān* (as settled *Sīvān*), *Bēlus*.
5. **Edition history** (`docs/editions.md`, "The Letter of Jeremiah and Baruch in 1554 and 1573"): both print the Letter, then
   Baruch, after Lamentations and before Ezekiel, beside Jeremiah; the Letter with no chapter number, 1573 numbering it 1–58 as
   1738 (1554 no verse numbers); *G. L.* on the Letter's title and at Baruch 1:1 in both (1738 omits the latter); 1738's
   footnotes are Castellio's margins; 1554 reads *genius* in the Letter 7 where 1573 and 1738 have *angelus*.

## For Nathan

1. **Five notes** (`epjer-bar-phase2/notes.md`): (1) the Letter 1:1, the head note on his *G. L.* (in Greek and Latin, not in
   Hebrew: his *Ad lectores admonitio* lists *epistola Ieremiæ, Barucho* among the books he turned from the Greek) and the pair
   at 33; (2) Baruch 1:1, that he marked the book *G. L.* too, which 1738 omits; (3) the Letter 1:2 *septem sæcula*, his margin
   *sæculum vocat decem annos* (seventy years, not seven hundred); (4) Baruch 3:3 *precēs ēnectōrum*, his margin
   (*calamitosorum, et pæne exstinctorum*) where the Greek and the Vulgate say "the dead"; (5) Baruch 3:36, his *quæ …
   compāruit* (the way of knowledge appeared on earth; the Vulgate *vīsus est*, God). **Recommended: accept 1, 3, 4, 5; 2 is the
   weakest (no mark in either text to explain): accept, or leave out.**
2. **The printed text** (`epjer-orig-fixes.md` item 1): EpJer 52 *præstatiores* → *præstantiores*; the photograph cuts the line
   after *præſta*, phase 1 restored *præsta-*; 1750 *præstantiores*. **Recommended: accept.**
3. **Prose for Baruch 3:9–5:9?** Modern Bibles (the NRSV) set the poem on wisdom (3:9–4:4) and the consolation (4:5–5:9) as verse;
   the WEB and 1738 set prose, and no line model is at hand. **Recommended: prose for now.**
4. **The perfect subjunctive in the prayer** (1:16, 2:10): *peccāverīmus* (as Sirach and Gaffiot) or *peccāverimus* (as settled
   Daniel 9:8, the same prayer)? **Recommended: *-īmus*, as set.**
5. **The order in the edition**: 1554 and 1573 print the Letter and Baruch beside Jeremiah; the edition gathers the Apocrypha
   between the Testaments in Castellio's order (decisions 55, 93), the Letter before Baruch as all three print it.
   **Recommended: as decided, after Sirach.** 1573's *Argumentum* for Baruch: leave it to the front matter, as the others.
6. **Settle both** (notes applied, titles as above; gold rebuilt; the drafts and previews removed; ledger `settled`; a site build)?
   **Recommended.**

**Decision:** approved as recommended, items 1–6 (Nathan, 2026-12-14, "Yes, as recommended"; decision 114): the five notes, the printed-text fix, prose, *peccāverīmus*, the order after Sirach; both books settled.
