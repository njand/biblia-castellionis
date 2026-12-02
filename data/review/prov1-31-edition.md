# Proverbs 1–31, phase 2: the edition and its notes

*2026-12-02. Decision 85's phase 2 (PLAN.md §4), begun on Nathan's "Commit and push, then start phase 2" after the
printed text was approved for now (`prov1-31-transcription.md`, gate 1, 2026-12-02). This is gate 2: the book settled
with its notes → `text/PRO.usfm`. Modelled on Job (`job1-42-edition.md`). The work: `prov1-31-phase2/` (`STATUS.md`,
the briefs, eight verse readers' reports `r1.md`–`r8.md`, `notes-a.md`, `notes-b.md`, `p1.md`, `p2.md`, `merge.py`),
the draft fixes `prov1-31-draft-fixes.md`, and corrections to the approved printed text `prov-orig-fixes.md`.*

**Decision:** all ten points as recommended, the book settled with its 17 notes (Nathan, 2026-12-02, "Accept all, settle").
Done the same day: draft fixes §5 applied (9:18 *in*, 25:7 *tuīs*, 3:20 *æthra*, with a forms row for its nominative),
`propose` rerun (915 items `ok`), `text/PRO.usfm` from them with the 17 notes (`notes-a.md`, `notes-b.md`), titled
*Solomōnis Prōverbia*; `prov-orig-fixes.md` applied to `text/orig/PRO.usfm`; `settled-fixes-prov.md` applied (Esther
1:19, 8:8, Job 24:2, Num 10:32); 24:16 *in diē* and 9:7–12 left as recommended; gold rebuilt, ledger settled, the draft
and its preview removed; the site builds.

## For you (10 points)

1. **Approve Proverbs for now and settle it, with its notes?** The preview is `text/draft/PRO.preview.usfm`: the draft
   with the approved spelling rules and the merged calls (`data/decisions/Prov.layout.tsv`, 915 rows, one per verse;
   `Prov.forms.tsv`, 262 rows). The 915 items in `prov1-31-ch01.md` … `-ch31.md` all check `ok`, and so do the notes'
   17 Apply lines against the preview. Proverbs is set as **verse on the BSB's lines** throughout (`\q1`/`\q2`, the
   BSB's stanza breaks, which in 10–29 set each proverb apart), broken only where Castellio's own clauses end, as Job:
   where his sentence has fewer members than the Hebrew's lines, it has fewer lines. The headings (1:1, 10:1, 24:23,
   25:1, 30:1, 31:1) are prose lines (`\m`), as the BSB. **Castellio's sixteen Greek additions** are set as verse inside
   the KJV verse each follows, his *G.*, *L.*, *H.* marks dropped (`prov1-31-draft-fixes.md` §2, as Esther).
2. **Seventeen notes proposed** (`notes-a.md` 1–15, `notes-b.md` 16–31; the NRSVue's footnotes read at Bible Gateway;
   1554 and 1573 checked), all recommended:
   - **One for each Greek addition** (15; kind C, as Esther's, which you accepted), in the settled wording
     *‘…’ Castelliō ex Græcō addit; Hebraicē nōn est.*, with *, ut Vulgāta* where his *L.* marks a Vulgate reading
     too (as the settled 1 Samuel note): 3:28, 4:10, 4:27, 6:8, 6:11, 9:6, 9:12 (its first sentence is the
     Septuagint's 10:4), 9:18, 17:16, 22:9, 23:30 (with *et sē probē gerentibus*, moved from the Hebrew's 23:31: his own
     1554 margin says so), 24:22, 25:10, 25:22 (the Septuagint's and Vulgate's 25:20: he set it two verses later),
     27:21. All stand in 1554 and 1573 with the same marks: his own.
   - **14:33** *īnsānōrum pectoribus ignōrātur*: the negation from the Greek (his 1554 margin: *negationẽ ex Gręco
     adieci*); the NRSVue reads as he does, the BSB keeps the Hebrew ("is made known").
   - **14:34** *populōrumque benignitās est piāculum* (kind B): "kindness is an expiation" where the Hebrew, the
     Septuagint, the Vulgate, the KJV, the BSB and the NRSVue read "sin is a reproach to any people".

   **Near the bar, recommended left out** (Apply lines ready in the reports): **24:16 *in diē*** (two words marked
   *G. L.*; 1554 lacks them, neither Brenton nor the Clementine Vulgate has them; no change of sense: **a note
   too?**), 9:10 *scientia sānctōrum* (the moderns "the Holy One"), 22:20 (no "thirty"; the NRSVue's is a
   conjecture), 21:12, 19:19, 8:22, 8:30, and the others listed.
3. **Three words of the draft** (`prov1-31-draft-fixes.md` §5, not yet applied), where 1738 prints otherwise than
   Castellio's own printings:
   - **9:18** *Sīc enim trānsībis ut aliēnam aquam* → ***in*** *aliēnam*: 1554 (seen), 1573 (seen) and 1750 *in*; 1738
     alone *vt*. The standing recommendation covers it (1573 where 1750 agrees).
   - **25:7** *cernās ipse oculīs* → *ipse* ***tuīs*** *oculīs*: 1554 (seen) and 1573 print *tuis*; 1738 and 1750 lack
     it. Recommended (both of his own printings).
   - **3:20** *et rōre fluit æthera* → ***æthra***: 1554 and 1573 the nominative *æthra*, the clear sky, as subject;
     1738 and 1750 the accusative, which leaves the clause without one. Recommended.
   The printed text keeps 1738's words either way. **Accept?**
4. **Three readings of the approved printed text to correct** (`prov-orig-fixes.md`; read lines and draft already
   corrected): **2:7 *reſeruat***, a long *ſ* phase 1 read as *f* (seen at 6×; 1573 the same; every *f*-word of the
   read lines then checked with *u*/*v* folded: no other); **22:12 *oculis***, a line end with no hyphen printed (*ocu*
   / *lis*), joined as Job 26:3 (every line end searched: no other); **10:1 *Solomonis sententiæ.***, Castellio's
   10:1a ("The proverbs of Solomon"), which 1738 sets in italic where its chapter summaries stand, so phase 1 took it
   for one and left it out; 1554, which has no summaries, and 1573 print it as text (found by notes reader A; seen
   on leaf 724). **Accept?** (`python -m pipeline review apply data/review/prov-orig-fixes.md --to text/orig/PRO.usfm
   --write`.)
5. **The title**: `\h Prōverbia`, `\toc1 Solomōnis Prōverbia`, `\toc2 Prōverbia`, `\mt1 Solomōnis Prōverbia`, as the
   page's *SOLOMONIS PRO-/VERBIA* with the settled books' macrons; the printed text has *SOLOMONIS PROVERBIA*.
   **Accept?**
6. **1738's 206 footnotes not printed**: they are the lettered margins of 1554's text (63 of 66 in 1–15 found there,
   none different; the rest in 16–31 likewise); 1554 has **no annotations on Proverbs** (*IN PSALMOS* is followed by *IN
   ECCLESIASTEN*). 1738's one asterisk without a note (24:16 *Nam*) marks 1573's only *Annotatio* on Proverbs (the just
   "fall" into dangers, not into sin): later than 1554, commentary, and the printed text has none. The chapter
   summaries (1–9) came after 1554; they are not printed (decision 50). Facts in `docs/editions.md`, "Proverbs in 1738,
   1554 and 1573". **Accept?**
7. **Names**: few. 1:1 *Solomōnis, Dāvīdis, Isrāēlītārum* as settled; **25:1 *Hezechiæ* → *Ezechiæ*** under decision
   88 (the settled form, *Ezechi-* 82× in the settled books; 1573 also *Hezechiæ*: applied, §4.1; the printed text keeps
   it); 30:1 ***Āgūris Jācæ***, ***Īthīēlī*** (as the settled *Īthīēlis*, Neh 11:7), ***Uchālī***, 31:1, 31:4
   ***Lamūēlis, Lamūēl*** (as the settled *Ragūēlis*): marked on the Hebrew (אָגוּר, יָקֶה, אִיתִיאֵל, אֻכָל,
   לְמוּאֵל), unknown to every source (reader r8). **Accept?**
8. **Layout calls** (the conventions in `r1.md`, the same through the book, checked by both proofreaders):
   - **Quoted**: the sinners 1:11–14, Wisdom 1:22–33, 8:4–36, 9:4–6, the father's words 4:4–9, the penitent 5:12–14,
     the adulteress 7:14–20, Folly 9:16–17 (two pieces round *et āmentem sīc adloquēns:*), the sluggard 22:13, 26:13,
     the drunkard 23:35, 25:7 *“Hūc adscende”*, Agur 30:2–33 (after the heading verse's *Ait vir Īthīēlī …:*), the
     husband 31:29. **Unquoted** where the BSB quotes but the Latin is reported speech or his own sentence: 6:10 and
     24:33 (*Paulīsper dormiendō …* runs into his next clause), 7:4, 9:7–12 (9:11 *per mē* is Wisdom's: quote 9:7–12
     too?), 23:7, 24:12, 24:24, 24:29, 26:19, 28:24; and Lemuel's mother 31:2–9 (no verb of saying; the heading calls
     them Lamuel's *dicta*), as the BSB. **Which?**
   - **Stops changed** where the KJV verse ends inside one of Castellio's sentences but the next verse is a new
     proverb with a capital 1738 prints: full stops at 3:34, 4:27, 9:18, 11:21, 19:25, 21:19, 23:33, 25:3, 25:11,
     27:22, 30:31 (1573's page has the full stop at 9:18, 21:19, 23:33, 25:3, 27:22, 30:31; at 11:21, 19:25 and 25:11
     its stop is 1738's, the change rests on the capital; 3:34 and 4:27 rest on the capital, 1573 not compared), and 1:6
     (none printed); 13:4 *adpetītus?* → *appetītus:* (1573 and 1750 a colon);
     23:14 *tū* lowered after 23:13's colon (1573 *tu*).
   - **6:16–19, 30:15–31**: the numerical sayings' heads as prose (`\m`), the lists as verse, one item a line (the BSB's
     `\li`; no settled book uses it).
9. **Spelling**: rules added under decisions 30, 37, 42 and 89 (`data/rules/orthography.tsv`, *Proverbs (Claude,
   2026-12-02)*): nine *ad-* words by decision 89's keys (*accumbes, annuit, apparent, appetentia, appetit,
   appetitioni, appetitus, aspernati, aspersione*), *summove*, *inridet*, five *intelleg-*/*negleg-*, *contemptus,
   emptor, redemptio*, *quattuorve*; *colloque* (*collō* + *-que*) excepted at 1:9, 3:22 (`exceptions.tsv`). **My two
   Esther rules *irrevocabili/-e → inrevocabil-* rejected**: decision 89 decided that key itself, assimilated (classical
   19 : 56); the pattern I cited applies only where no key decides. Three **settled** words follow; settled text is
   changed only on your word:
   - Esther 1:19 *inrevocābilī*, 8:8 *inrevocābile* → *irrevocābil-* (as Job 9:13, Rom 11:29);
   - Job 24:2 *Submoventur* → *Summoventur* (the stem rule *submou → summou* is written with *u* and missed it);
   - Num 10:32 *ā Jōva* → *ā Jōvā* (198 settled *ā Jōvā*; found by proofreader p2).
   **Accept all three?**
10. **Found in phase 2 and already done** (for the record): the draft fixes §1–4 (`prov1-31-draft-fixes.md`): 1738's
    slips *multornm, re missa, serinam, sundæ, mi filii, surrrexit, inposterum* (1573's *in posterum*), *ocu lis*, the
    misread *referuat*, the lost 10:1 heading; 41 marks dropped; *u* for *v* in *proterua, vulua, corui, voluit*
    (*volvit*, "rolleth"). Wording against 1750 or 1573 kept as 1738: 13:22 *relinquit* (1554, 1573 *relinquet*; 1750
    as 1738, same sense), 13:23 *quæ*, 24:22 *eī*, 28:8 *benefico*, 31:5 *potus*; 1:18 *īnsidentēs* and 1:23 *quæ vōs
    adflābō* are in 1554 and 1573 (his own). 25:8 is a wording revised after 1554 (`docs/editions.md`).
