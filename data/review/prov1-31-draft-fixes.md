# Proverbs 1–31: 1738's slips and Castellio's marks taken out of the draft

*2026-12-02, phase 2, as `job1-42-draft-fixes.md` and `esth1-10-draft-fixes.md`. The draft (`text/draft/PRO.usfm`) was
built from the lines read on the page, so 1738's printing slips and Castellio's *G.*, *L.*, *H.* came through into the
edition's starting text. The printed text (`text/orig/PRO.usfm`) keeps them all (decision 58); the edition reads the
words Castellio meant and drops the marks. Each slip was read on the page in phase 1 (`prov1-31-transcription.md`, § For
phase 2) and is checked here against **1573** (Basel, Perna; MDZ bsb10141277, Proverbs on canvases 425–439, their hOCR
fetched to `sources/mdz-1573/`, and page crops where the hOCR was unclear) and 1750's OCR. Neither Wikisource nor
`TXT/1` has Proverbs. A word-by-word collation of the printed text against 1573's hOCR (Claude's script) proved too
noisy to read whole (the hOCR runs the columns and the margins together); every place it showed as a short word
difference was read, with every misprint, doubt and 1750 difference of phase 1.*

**Applied to the draft** (§1–3) under decision 30's standing rule; §5 waits on Nathan.

## 1. Printing slips, two misreadings and a lost line (10 items)

**Decision:** accept (Claude, under the standing rule of decision 30, 2026-12-02)

1. **7:26** *multornm* → *multorum*: a turned *u* (reader 02, row 465; seen by Claude); 1573 *multorum* (canvas 428).
    **Apply:** `Prov.7.26` la: `tam multornm ab ea` → `tam multorum ab ea`
2. **10:4** *re missa* → *remissa*: a space printed inside the word (reader 03, row 608); 1573 *remiſſa* (canvas 429,
   seen on the page image), 1750 *remissa*.
    **Apply:** `Prov.10.4` la: `parit re missa manus` → `parit remissa manus`
3. **12:27** *serinam* → *ferinam*: 1738 prints a long *ſ* with no crossbar (reader 03, row 774; seen by Claude at 8×),
   a misprint for *f*; 1573 *ferinam* (canvas 431); KJV "that which he took in hunting".
    **Apply:** `Prov.12.27` la: `ignavia serinam suam` → `ignavia ferinam suam`
4. **26:8** *sundae* → *fundae*: the same misprint, a long *ſ* for *f* (reader 07, row 1619; seen by Claude); 1573
   *fundæ* (canvas 437); KJV "a sling".
    **Apply:** `Prov.26.8` la: `Quale sundae lapidem` → `Quale fundae lapidem`
5. **27:11** *mi filii* → *mi fili*: the vocative (reader 07, row 1683); 1573 *Sapias mi fili* (canvas 437), 1750 *mi
   fili*.
    **Apply:** `Prov.27.11` la: `Sapias, mi filii, et` → `Sapias, mi fili, et`
6. **27:14** *surrrexit* → *surrexit* (reader 07, row 1693); 1573 *surrexit* (canvas 437).
    **Apply:** `Prov.27.14` la: `mane surrrexit, id` → `mane surrexit, id`
7. **22:12** *ocu lis* → *oculis*: 1738 breaks the word at the end of leaf 733, column 1, line 61 with no hyphen printed
   (reader 06, rows 1332–1333). Claude searched every line end of the read lines for another such break (a last word
   with no hyphen or stop whose join with the next line's first word is a known word, or whose pieces are both
   unknown): none but this. The printed text's join is proposed to Nathan in `prov-orig-fixes.md`.
    **Apply:** `Prov.22.12` la: `suis ocu lis scientiam` → `suis oculis scientiam`
8. **2:7** *referuat* → *reservat*: not a slip of 1738's but a misreading in phase 1: the page prints *reſeruat*, a long
   *ſ* with no crossbar to the right (leaf 719, column 0, line 36; seen by Claude at 6×), as 1573 (canvas 426, seen);
   KJV "he layeth up". Found by Claude's sweep of every *f*-word of the read lines whose *s*-form is a known word, with
   *u*/*v* folded (the first sweep, without the folding, missed it; of the eight others found, *fui*, *fumus*, *fit*,
   *falsus* are right and four are line-end fragments). The read lines are corrected (`prov1-31-readers/merge.py`
   `FIXES` 94) and the printed text's correction proposed in `prov-orig-fixes.md`.
    **Apply:** `Prov.2.7` la: `profectum referuat, protegens` → `profectum reservat, protegens`
9. **29:11** *inposterum* → *in posterum*: 1738 prints the phrase as one word, with no space (leaf 739, column 1, line
   53; seen by Claude at 4×); 1573 *in posterum* (canvas 438, hOCR). The printed text keeps 1738's word division
   (decision 58). Found 2026-12-02 when the decision-89 check took *inpos-* for a prefix.
    **Apply:** `Prov.29.11` la: `sapiens inposterum reprimit` → `sapiens in posterum reprimit`
10. **10:1** *Solomonis sententiae.* restored: Castellio's 10:1a (Hebrew מִשְׁלֵי שְׁלֹמֹה, KJV "The proverbs of Solomon"),
   which 1738 sets in italic under *CAPVT X.* (leaf 724, column 1, line 67; seen by Claude at 2.5×), where its chapter
   summaries stand; reader 03 took it for one, and summaries are not printed (decision 50), so it was left out of the
   read lines, the draft and the printed text. 1554 (which has no chapter summaries) and 1573 print it under *CAPVT X.*
   as text (found by notes reader A, `prov1-31-phase2/notes-a.md` §D). The read lines are corrected
   (`prov1-31-readers/merge.py` `INSERT`), the printed text's line proposed in `prov-orig-fixes.md`.
    **Apply:** `Prov.10.1` la: `\v 1 Filius sapiens` → `\v 1 Solomonis sententiae. Filius sapiens`

## 2. Castellio's marks dropped, their words kept (41 marks in 24 verses)

**Decision:** accept (Claude, under the standing rule of decision 30, 2026-12-02, as Esther's §2)

The marks stand round the Greek additions (`prov1-31-transcription.md`, the table of additions) and the one phrase
24:16 *in die*. 25:11's *H,* is printed with a comma, dropped with it.

    **Apply:** `Prov.3.28` la: `G. nescis enim, quid` → `nescis enim, quid`
    **Apply:** `Prov.3.29` la: `H. Ne machinare alteri` → `Ne machinare alteri`
    **Apply:** `Prov.4.10` la: `G. ut multas habeas` → `ut multas habeas`
    **Apply:** `Prov.4.11` la: `H. per sapientiae viam` → `per sapientiae viam`
    **Apply:** `Prov.4.27` la: `G. L. Dextras enim vias` → `Dextras enim vias`
    **Apply:** `Prov.4.27` la: `gressus feliciter promovebit. H.` → `gressus feliciter promovebit.`
    **Apply:** `Prov.6.8` la: `G. Aut apem adi,` → `Aut apem adi,`
    **Apply:** `Prov.6.9` la: `H. Quousque piger cubabis?` → `Quousque piger cubabis?`
    **Apply:** `Prov.6.11` la: `G. L. Sin autem impiger` → `Sin autem impiger`
    **Apply:** `Prov.6.12` la: `H. Homo improbus, vir` → `Homo improbus, vir`
    **Apply:** `Prov.9.6` la: `G. aeternumque regnabitis, et` → `aeternumque regnabitis, et`
    **Apply:** `Prov.9.6` la: `H. et per prudentiae` → `et per prudentiae`
    **Apply:** `Prov.9.12` la: `G. Filius eruditus sapiens` → `Filius eruditus sapiens`
    **Apply:** `Prov.9.13` la: `H. Mulier vesana, garrula,` → `Mulier vesana, garrula,`
    **Apply:** `Prov.9.18` la: `G. Verum resili, neve` → `Verum resili, neve`
    **Apply:** `Prov.9.18` la: `annorum vitam consequare. H.` → `annorum vitam consequare.`
    **Apply:** `Prov.17.16` la: `G. L. Qui altam facit` → `Qui altam facit`
    **Apply:** `Prov.17.17` la: `H. Semper diligit amicus,` → `Semper diligit amicus,`
    **Apply:** `Prov.22.9` la: `G. L. Victoriam honoremque parit,` → `Victoriam honoremque parit,`
    **Apply:** `Prov.22.9` la: `animam aufert accipientium. H.` → `animam aufert accipientium.`
    **Apply:** `Prov.23.30` la: `G. Nolite vino inebriari,` → `Nolite vino inebriari,`
    **Apply:** `Prov.23.30` la: `H. et se probe` → `et se probe`
    **Apply:** `Prov.23.30` la: `G. consuetudinem habete ac` → `consuetudinem habete ac`
    **Apply:** `Prov.23.30` la: `habete ac versamini. H.` → `habete ac versamini.`
    **Apply:** `Prov.24.16` la: `septies G. L. in die H. cadat` → `septies in die cadat`
    **Apply:** `Prov.24.22` la: `G. Praecepta servans filius` → `Praecepta servans filius`
    **Apply:** `Prov.24.22` la: `admissis mores corrige. H.` → `admissis mores corrige.`
    **Apply:** `Prov.25.10` la: `G. L. Gratia et amicitia` → `Gratia et amicitia`
    **Apply:** `Prov.25.11` la: `H, Aurea mala in` → `Aurea mala in`
    **Apply:** `Prov.25.22` la: `G. L. Ut tinea pannum` → `Ut tinea pannum`
    **Apply:** `Prov.27.21` la: `G. L. Improbi mens sceleribus,` → `Improbi mens sceleribus,`
    **Apply:** `Prov.27.22` la: `H. Stultum etiam si` → `Stultum etiam si`

## 3. The draft's u/v (3 words)

**Decision:** accept (Claude, under the standing rule of decision 30, 2026-12-02): the draft's words with a *u* before
a vowel that no settled book has were listed and read (*adnuit* … *vulua*); three keep 1738's *u* for *v*. The draft has
no ligatures *æ*, *œ* left.

1. **27:6** *proterua* → *proterva*, 2. **30:16** *vulua* → *vulva*, 3. **30:17** *corui* → *corvi*.
    **Apply:** `Prov.27.6` la: `oscula proterua sunt` → `oscula proterva sunt`
    **Apply:** `Prov.30.16` la: `contracta vulua, terra` → `contracta vulva, terra`
    **Apply:** `Prov.30.17` la: `fluviales corui, et` → `fluviales corvi, et`
4. **26:27** *voluit* → *volvit*: 1738 *voluit* is *u* for *v* here, not the perfect of *volō*: "whoso rolleth a stone,
   it will return upon him" (KJV; Hebrew גֹּלֵל); found by verse reader r7 (2026-12-02); 1750 *voluit* the same.
    **Apply:** `Prov.26.27` la: `qui saxum voluit, id` → `qui saxum volvit, id`

## 4. Names brought to one form (decision 88)

**Decision:** accept (Claude, 2026-12-02, under decision 88: names unified, the settled form winning)

1. **25:1** *Hezechiae* → *Ezechiae*: King Hezekiah (חִזְקִיָּה), spelled *Ezechiās* in every settled book (43×, and
   *Ezechiæ* 18×, *Ezechiam* 12×, *Ezechiā* 9×: 2 Kings, 2 Chronicles). Castellio's *Hezechiæ* here is his own (1573 the
   same, canvas 436; 1750 the same); the printed text keeps it. Found by verse reader r7.
    **Apply:** `Prov.25.1` la: `quas Hezechiae Judaeae` → `quas Ezechiae Judaeae`

## 5. Three words 1738 prints otherwise than 1573 (for Nathan: `prov1-31-edition.md`)

Each is 1738's word as read on the page (phase 1), against 1573 and 1750; the printed text keeps 1738's word either way.
Recommended: the draft follows 1573 where 1750 agrees with it, as the edition did for Job, Ezra and Nehemiah.

**Decision:** accept all (Nathan, 2026-12-02, "Accept all, settle", `prov1-31-edition.md` point 3)

1. **9:18** (the Greek addition, 1738's 9:19) *Sic enim transibis vt alienam aquam* → *in alienam aquam*: 1738's *vt*
   is clear (reader 03, row 594); 1573 *Sic enim transibis in alienam aquam* (canvas 429, seen on the page image), 1750
   *in*. The Septuagint's 9:18b οὕτως γὰρ διαβήσῃ ὕδωρ ἀλλότριον ("so shalt thou pass through strange water").
    **Apply:** `Prov.9.18` la: `transibis ut alienam aquam` → `transibis in alienam aquam`

2. **25:7** *ut te apud principem dejici cernas ipse oculis* → *ipse tuis oculis*: 1554 (canvas 377, seen by notes
   reader B) and 1573 (canvas 436, hOCR *cernas ipſe tuis oculis*) print *tuis*, Castellio's own printings; 1738 and
   1750 lack it (1750 *ipse oculis*, `sources/archive/1750/text.txt`). Hebrew "whom thine eyes have seen". Not the rule
   above, since 1750 sides with 1738: for Nathan. Recommended: restore *tuis* (both of Castellio's own printings have
   it; its loss in 1738 and 1750 looks like their shared line's).
    **Apply:** `Prov.25.7` la: `cernas ipse oculis.` → `cernas ipse tuis oculis.`

3. **3:20** *et rore fluit aethera* → *aethra*: 1554 *& ore fluit æthra* (canvas 367, seen by notes reader A; *ore* its
   own slip for *rore*) and 1573 *& rore fluit … æthra* (canvas 426, hOCR) give the nominative *æthra*, the clear sky, as
   the subject of *fluit*; 1738 and 1750 print the accusative *æthera*, which leaves the clause without one (KJV "the
   clouds drop down the dew"). 1750 sides with 1738, so for Nathan. Recommended: *aethra*, Castellio's own word.
    **Apply:** `Prov.3.20` la: `rore fluit aethera.` → `rore fluit aethra.`

**Looked at and kept** (1738's word stands): 13:22 *relinquit* (1573 *relinquet*, but 1750 *relinquit*: both good Latin);
13:23 *sed sunt, quæ* (1573 the same, with a note on *sunt*); 24:22 *ei quisquis* (1573 *ei*); 28:8 *benefico* (1573
*benefico*); 31:5 *potus* (1573 *potus*); 31:22 *purpureumque* (1573 *purpureumq;*); 11:8 *eique* (1573 *eiq;*); 1:18
*insidentes* and 1:23 *quæ vos adflabo* (1573 the same: Castellio's own, for the notes reader).
