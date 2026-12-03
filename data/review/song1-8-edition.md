# Song of Songs 1–8, phase 2: the edition and its notes

*2026-12-03. Decision 85's phase 2 (PLAN.md §4), begun on Nathan's "Continue with phase 2 of the Song of Songs." after
the printed text was approved for now (`song1-8-transcription.md`, gate 1). This is gate 2: the book settled with its
notes → `text/SNG.usfm`. Modelled on Ecclesiastes (`eccl1-12-edition.md`). The work: `song1-8-phase2/` (`STATUS.md`,
the briefs `BRIEF.md`, `notes-brief.md`, `PROOF.md`, the verse readers' reports `r1.md` (1–4) and `r2.md` (5–8),
`notes.md`, the proofreader's `p1.md`, `merge.py`), and two readings of the printed text corrected after its approval,
`song-orig-fixes.md`.*

**Decision:** all seven points as recommended (Nathan, 2026-12-03: "Yes, as recommended"): the Song settled with the notes at 7:9 and 7:5 (8:6 left out); point 3 **A**, Castellio's 1554 speaker labels printed as `\sp` lines (30, set by `song1-8-phase2/speakers.py`; the build taught `\sp`, and a sentence on them added to the front matter's *Ratiō* under a new `\zsong` condition); `song-orig-fixes.md` applied; 3:3 quoted; the title *Canticum canticōrum*; 1738's footnotes not printed.

## For you (7 points)

1. **Approve the Song for now and settle it, with its notes?** The preview is `text/draft/SNG.preview.usfm`: the draft
   with the approved spelling rules and the merged calls (`data/decisions/Song.layout.tsv`, 117 rows, one per verse;
   `Song.forms.tsv`, 80 rows). The 117 items in `song1-8-ch01.md` … `-ch08.md` all check `ok`, and so do both notes'
   Apply lines against the preview. The whole Song is **verse** on the BSB's lines, broken only where Castellio's own
   clauses end, as Job, Proverbs and Ecclesiastes; the BSB's stanza breaks kept except where his sentence runs on
   across them (1:17, 2:10, 5:1, 7:9, 8:3). 1:1 is the book's heading. The BSB's section and speaker headings are left
   out (but see point 3). One proofreader read every verse against 1738, the BSB, the Vulgate and the Hebrew: two
   layout rows and eight forms changed (the refrain 2:17 set as 8:14; 5:1 without a stanza break inside it; *mālus*
   the apple tree at 2:3, *mālæ* cheeks at 4:3, *solum* the floor at 3:10, *vīllīs* at 7:11, the ablatives of comparison
   *Tirsā*, *Hierosolymā*, *lūnā*, and *dextrā* at 2:6 as at 8:3).
2. **Two notes proposed** (`song1-8-phase2/notes.md` §A–B; the NRSVue's footnotes read at Bible Gateway; 1554 and 1573
   checked), both recommended:
   - **7:9** *dormītantibus labellīs balbūtientī*, kind A: the BSB and the NRSVue follow the Septuagint, the Syriac and
     the Vulgate, "gliding over lips and teeth"; Castellio keeps the Hebrew's "lips of sleepers" (1554's margin shows it
     deliberate: the lover stammering in his sleep). Note: *Versiōnēs antīquæ habent ‘labiīs et dentibus’.*
   - **7:5** *rēgiæ purpuræ fistulīs vīnctæ*, kind B: with the Vulgate (*purpura regis vincta canalibus*), where the
     Hebrew, the Septuagint, the KJV and both moderns have a king held captive in her tresses: a reader with a modern
     Bible would be puzzled, as at Eccl 10:17. Note: *Hebraicē … ‘rēx crīnibus vīnctus tenētur’; Castelliō ‘rēgiæ
     purpuræ’ intellegit, ut Vulgāta ‘purpura rēgis vīncta canālibus’.*

   **Near the bar, recommended left out** (Apply line ready, `notes.md` §D): **8:6** *jōvānō īnflammāta ignī*, Castellio
   reading the Hebrew's ending *-yah* as God's name (the BSB "the fiercest blaze", the NRSVue "a raging flame"): the
   Hebrew has the ending and scholars divide over it. **A note?** No note at 5:10, 6:12, 6:13, 1:7, the adjurations, and
   the others in §C.
3. **Castellio's own speaker labels** (`notes.md` §E–F): **1554 prints who speaks in the margin** at every change of
   speaker (*Sulamitha*, *Solomo*, *Amica*, *Fœminæ* …) and begins a paragraph at each; 1573 keeps them in chapter 1
   only, 1738 has none. His assignments differ from the BSB's in places (2:7 and 8:4 to Solomon; 7:9 wholly the man's;
   8:8–9 to Solomon where the BSB has the brothers; 8:11–12 to the bride); two are uncertain on the page (7:10, 8:8).
   **A**: print them as `\sp` lines at his places, with a line in the book's history that they are his of 1554, dropped
   after; **B**: leave them out as 1738 does, and record them here and in `docs/editions.md` only (done). Claude's
   recommendation: **A is worth your look** (without them the dialogue reads as one voice, and a reader comparing the
   BSB would see the differences are Castellio's), but it departs from the base edition's layout. If A, Claude would set
   them in a separate pass before settling. **A or B?**
4. **Two readings of the printed text corrected** (`song-orig-fixes.md`, not yet applied to `text/orig/SNG.usfm`): long
   *ſ* read as *f* in phase 1, each seen by Claude on the page: **1:13** *Myrrheum ſertum* (a garland; the phase-1
   reading *fertum*, a sacrificial cake) and **8:7** *tamen deſpectui ſit* (the subjunctive after *adeo vt*; the
   proofreader had leaned to *fit*). A sweep of every other *f*-word found no more. The read lines and the draft are
   corrected already. **Accept?**
5. **Layout calls** (the readers' conventions, checked by the proofreader):
   - **Quoted** only where the Latin frames the words: 2:10–13 the beloved's call around *(inquit adloquens me meus
     amicus)*, one quotation with *Surge* capitalized; 5:2's knocking voice *“Aperī mihi …”* (*vōx audītur pulsantis*);
     **3:3** *“Quem meus amat animus vīdistisne?”*, her question to the watchmen with no speech verb (1573 prints *Quem*
     with a capital; as Prov 23:35 and Eccl 4:8). The speakers' turns themselves are not quoted. **3:3 quoted: accept?**
   - **Adjectives from names capitalized** (*Hierosolymītānæ*, *Cēdariāna*, *Pharaōniās*, *Sarōnius*, *Hesebōnia*,
     *Libaniæ*, *Jōvānō* …), as 1573 and the settled text write them; 1738 prints them in lower case. *Cypria* (1:14,
     4:13) is capitalized as "of Cyprus"; if Castellio means the henna plant it would be lower case.
   - **7:5** *vīnctæ.* a full stop for 1738's comma, from 1573's page (7:6 opens *Quam* with a capital); *cupīdō* and
     *orcus* (8:6) lower case as 1738 (1573 capitalizes both).
6. **The title**: `\h Canticum canticōrum`, `\toc1`/`\toc2` the same, `\mt1 Canticum canticōrum`, as the page's
   *CANTICVM CANTICORVM.* **Accept?**
7. **1738's eight footnotes not printed**: they are Castellio's margins of 1554, word for word but for spelling
   (`notes.md` §F), as Ecclesiastes'; 1554 has no annotations on the Song. 1738's chapter summaries (*Christus lilium,
   ecclesia rosa …*) come from 1573, not 1554: not Castellio's own as far as can be told, and not printed (decision 67).

## Done on the way (no decision needed)

- **The draft's u/v**: Wikisource's Song keeps *u* for *v*, and words found there skipped `ocrdraft.modern`'s rules for
  a consonantal *u* and *i*: seven `vj` words (*suavjo*) and twelve *u* for *v* (*ceruino*, *aceruus*, *vvis* …). The
  rules now run on found words too (`ocrdraft._consonant_u`); the draft rebuilt, each time changing only those words.
- **One spelling rule** added under decision 89: *adspirat → aspirat* (4:6), as the approved *adspirante*, *adspiravi*,
  *adspirabo*. No other gap.
- `docs/editions.md`: a section "The Song of Songs in 1738, 1554 and 1573" (the notes reader).
