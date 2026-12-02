# Proverbs 1–15: light notes (Old Testament search), reader A

Built 2026-12-02 in phase 2 of decision 85 (PLAN.md §4), beside `propose`, by the process in `../ot-notes-process.md`
(decisions 1A–4A) with decision 88's bar, on the model of `../job1-42-phase2/notes-a.md` and
`../esth1-10-phase2/notes.md` (the Greek additions), under `notes-brief.md`. Kind A when the NRSVue and the BSB both leave
the Hebrew for an ancient version and Castellio keeps it; kinds B and C where his reading or his text departs from the
Hebrew against the NRSVue, the BSB and the Hebrew agreeing, and nobody calls the passage uncertain; and, under Nathan's
rule for Esther, a note for each of Castellio's Greek additions, whose marks the draft drops. One reader for chapters
1–15 in the KJV's numbering (reader B does 16–31). Latin quoted from `text/draft/PRO.preview.usfm` (rebuilt after the
verse readers' merge); the Apply lines are checked against it (`python -m pipeline review check
data/review/prov1-31-phase2/notes-a.md --to text/draft/PRO.preview.usfm`; the result is at the end of the next
paragraph). Note wording checked with `pipeline latin macron-check` (no word to correct; *Castelliō*, *Græcō*,
*sententiæ* unknown to the tool, as always).

**Sources read:**
- `../prov-notes-candidates.md` (`python -m pipeline notes Prov`): in 1–15 the BSB *against MT* 7:22, 9:11; *with MT*
  9:1, 14:33; *other* 3:11, 3:12, 3:34, 4:26, 8:16, 11:31; no number (the tool's nine are all in 17–30); no short
  verse; Castellio's marks 3:29 (the *H.* closing 3:28), 4:10, 4:27, 6:8, 6:11, 9:6, 9:12, 9:18.
- **Every BSB footnote** of 1–15 (`sources/parallel/bsb/files/21-PROengbsb.usfm`), not only those naming a version.
- **The NRSVue** (Bible Gateway, read 2026-12-02, not stored), all footnotes of chapters 1–15, in three passes (1–4
  and 5 whole; 6–12 a chapter at a time, every page complete; 13–15 whole), and 1:19, 8:16, 8:22, 14:33, 14:34 verse by
  verse. Those that bear on the text: 1:19 ("Gk: Heb *are the ways*"), 2:16, 2:18 (Cn: Heb *house*), 3:24 (Gk *sit
  down*), 3:27, 4:1, 5:3, 5:7 ("Gk Vg: Heb *children*"), 5:20, 6:1, 6:2 (Cn), 6:3, 6:5 (Cn), 6:22, 6:24 ("Gk: MT *the
  evil woman*"), 6:26 (Cn), 7:2, 7:5, 7:22 ("Cn Compare Gk: Meaning of Heb uncertain"), 8:22 ("Or *me as the
  beginning*"; "Heb *way*"), 8:26 (uncertain), 8:30 ("Or *little child*"; "Gk: Heb lacks *his*"), 9:9, 9:18, 10:10
  (Gk), 11:14, 11:16 (two, Gk), 11:28 (Cn), 12:9 (Cn), 12:12, 12:23, 12:26 (Syr: uncertain), 12:27 (two, uncertain),
  13:1 (Cn), 13:9, 13:11 ("Gk Vg: Heb *from vanity*"), 13:15 (Cn), 14:1, 14:3 (Cn), 14:9 (uncertain), 14:12, 14:14
  (Cn), 14:18, 14:24 (Cn), 14:32 (Gk Syr), **14:33 ("Gk Syr: Heb lacks *not*")**; chapter 15 none. 9:10 and 10:1 were
  read only in the fetch tool's summary of a cut-off page (9:10 "the knowledge of the Holy One", no footnote; 10:1 with
  the superscription "The proverbs of Solomon").
- Every verse of 1–15 read in the preview against the BSB and the KJV, and the verses below against the WLC, the
  Clementine Vulgate and Brenton's LXX (`sources/parallel/`). The NET was not read.
- The verse readers' "for the notes reader" lists (`r1.md`–`r4.md`), `../prov1-31-draft-fixes.md`,
  `../prov-orig-fixes.md`, `../prov1-31-transcription.md` (§ For phase 2, the table of additions) and the readers' notes
  on each footnote's place (`../prov1-31-transcription-readers.md`).
- 1738's 66 footnotes in 1–15 (`%` rows of `data/witnesses/read-1738/Prov1-31.tsv`, leaves 718–728); 1738 has no
  asterisk in these chapters.
- **1554** (Basel, Oporinus; MDZ bsb10196330): the hOCR of canvases 366–373 (Proverbs 1–17) and 836–846 (the
  annotations), cached in `sources/mdz-1554/`, the search API, and four crops read (`z369-prov10_1.jpg`,
  `z372-prov14_33.jpg`, `z367-prov3_20.jpg`, `z369-prov9_18.jpg`). **1573** (Basel, Perna): the hOCR of canvases 424–440
  (`sources/mdz-1573/`); no page image looked at.

The yield is **10 notes proposed in 15 chapters**: the eight Greek additions (§A, as Nathan's rule for Esther; two of
them, 3:28 and 4:10, are a clause each and the closest calls), one reading Castellio's own margin says he took from the
Greek (§B, 14:33), and one reading of the Hebrew against both modern Bibles (§C, 14:34). Without the additions, two in
fifteen chapters (0.13 a chapter): Proverbs' Hebrew is mostly plain, and where the NRSVue leaves it, the BSB does not.
§D has one finding that changes the text, not the notes: **10:1's heading *Solomonis sententiæ.*** (1554, 1573, 1738)
was taken in phase 1 for the chapter's summary and left out. Check result: `10 ok` for the proposed notes; the two
"only if" lines (§D 10:1, §E 9:10), which the tool does not parse in that form, checked on a scratch copy as plain
Apply lines: `2 ok`.

## A. Castellio's Greek additions (eight)

**Decision:** accept (Nathan, 2026-12-02, "Accept all, settle", `prov1-31-edition.md` point 2)

Each stands in 1554 (printed in Castellio's lifetime, *totum opus recognovit ipse*) with the marks 1738 prints, so each
is his own; 1573 has the same marks (hOCR); the draft drops them (`../prov1-31-draft-fixes.md` §2), so a reader of the
edition cannot tell these sentences from the Hebrew's. The form is Esther's (Nathan, 2026-11-30): the first and last
words quoted, *Castelliō ex Græcō addit*, *ex Græcō et Vulgātā* where his *G. L.* marks a reading the Vulgate has too;
the note after the addition's last word. The Septuagint is Brenton's (`sources/parallel/lxx/Prov.tsv`), the Vulgate the
Clementine.

1. **3:28** *nē alterī dīcitō, ut abeat, deinde redeat, tē eī crās datūrum esse, cum sit penes tē: **nescīs enim, quid
   crāstina pariet.*** 1738 *G. nescis enim, quid crastina pariet.*, *H.* opening 3:29; 1554 *G. neſcis enim quid
   craſtina pariet. H.* (canvas 367, hOCR); 1573 *G. neſcis enim quid cra-* … *H.* (canvas 426, hOCR). Brenton's 3:28
   ends οὐ γὰρ οἶδας τί τέξεται ἡ ἐπιοῦσα; the Vulgate lacks it; the Hebrew, the KJV and the BSB end *when thou hast it
   by thee*. The thought is the Hebrew's own at 27:1 (*for thou knowest not what a day may bring forth*).
   **Why it passes**: a clause of Scripture the Hebrew does not have, in a book where Castellio's marks are the only
   way to know it. **Against it**: a clause, harmless, and a thought the book has at 27:1. **Recommendation (Claude):
   accept**, with 4:10 the closest call of the eight; if Nathan wants the additions noted only where a sentence or
   more is added, these two go (folding them into one note would set 9:6's words in a note on 3:28: not proposed).
   **Apply:** `Prov.3.28` la: `quid crāstina pariet.` → `quid crāstina pariet\f + \fr 3:28 \ft ‘nescīs … pariet’ Castelliō ex Græcō addit; Hebraicē nōn est.\f*.`

2. **4:10** *Audī, mī fīlī, et admitte mea dicta, et tibi vītæ prōrogābuntur annī, **ut multās habeās vīvendī viās.***
   1738 *G. vt multas habeas viuendi vias.*, *H.* inside 4:11 (*Nam H. per*); 1554 *G. ut multas habeas uiuendi uias.
   Nam H. per* (canvas 367, hOCR); 1573 the same (canvas 427, hOCR). Brenton's 4:10 ends ἵνα σοι γένωνται πολλαὶ ὁδοὶ
   βίου; the Vulgate lacks it. **Recommendation (Claude): accept** (as 3:28).
   **Apply:** `Prov.4.10` la: `ut multās habeās vīvendī viās.` → `ut multās habeās vīvendī viās\f + \fr 4:10 \ft ‘ut multās … viās’ Castelliō ex Græcō addit; Hebraicē nōn est.\f*.`

3. **4:27** *… abstinē pedēs tuōs ā maleficiō. **Dextrās enim viās nōvit Deus, sinistræ vērō sunt perversæ. Ipse vērō
   dīriget tuās sēmitās, tuōsque gressūs fēlīciter prōmovēbit.*** Two sentences, 1738's 4:28–29: *G. L. Dextras … H.*;
   1554 *G.L.Dexteras enim uias …* (canvas 367) to *… promouebit. H.* (368); 1573 *G. L. Dexteras … promouebit.H.*
   (canvas 427). Brenton's 4:27 has them after the Hebrew's verse (ὁδοὺς γὰρ τὰς ἐκ δεξιῶν οἶδεν ὁ Θεὸς … ἐν εἰρήνῃ
   προάξει), the Clementine Vulgate too (*vias enim quæ a dextris sunt novit Dominus … itinera autem tua in pace
   producet*). Castellio's margin on the verse, 1738's footnote a) *Gr. mala via.* (1554 *c. Gr. mala uia.*), gives the
   Greek's reading of *maleficio* as well. **Why it passes**: two sentences about God not in the Hebrew. **Recommendation
   (Claude): accept.**
   **Apply:** `Prov.4.27` la: `tuōsque gressūs fēlīciter prōmovēbit.` → `tuōsque gressūs fēlīciter prōmovēbit\f + \fr 4:27 \ft ‘Dextrās … prōmovēbit’ Castelliō ex Græcō addit, ut Vulgāta; Hebraicē nōn est.\f*.`

4. **6:8** *condit æstāte vīctum suum, congerit in messe alimentum. **Aut apem adī … sīc tamen sapientiæ studiō
   prōmōvit.*** The bee, three sentences (1738's 6:9–12, *G. Aut apem adi*, *H.* opening 6:9); 1554 *G. Aut apem adi, &
   diſce quam operoſa ſit* (canvas 368, hOCR); 1573 *G.Aut apem adi* … *H. Quouſque* (canvas 428). Brenton's 6:8 (ἢ
   πορεύθητι πρὸς τὴν μέλισσαν … τὴν σοφίαν τιμήσασα προήχθη); the Vulgate lacks it. **Recommendation (Claude):
   accept.**
   **Apply:** `Prov.6.8` la: `sīc tamen sapientiæ studiō prōmōvit.` → `sīc tamen sapientiæ studiō prōmōvit\f + \fr 6:8 \ft ‘Aut apem … prōmōvit’ Castelliō ex Græcō addit; Hebraicē nōn est.\f*.`

5. **6:11** *veniet tibi mōre viātōris aut hominis scūtātī indigentia ac egestās. **Sīn autem impiger fueris, veniet ut
   fōns, messis tua, egestās autem procul aufugiet, ut cursor.*** 1738's 6:16, *G. L.*, *H.* opening 6:12; 1554 *G. L.
   Sin autem impiger fueris* (canvas 368); 1573 the same (canvas 428). Brenton's 6:11 (ἐὰν δὲ ἄοκνος ᾖς, ἥξει ὥσπερ πηγὴ
   ὁ ἀμητός σου …), the Clementine Vulgate too (*Si vero impiger fueris, veniet ut fons messis tua, et egestas longe
   fugiet a te*). Castellio's margin *e) copiosa* (1738; 1573 a call before *vt fons*, hOCR) glosses *ut fōns*. **Recommendation (Claude):
   accept.**
   **Apply:** `Prov.6.11` la: `egestās autem procul aufugiet, ut cursor.` → `egestās autem procul aufugiet, ut cursor\f + \fr 6:11 \ft ‘Sīn autem … cursor’ Castelliō ex Græcō addit, ut Vulgāta; Hebraicē nōn est.\f*.`

6. **9:6** *Dēsinite incautī esse, et vīvētis, **æternumque rēgnābitis, et quærite prūdentiam, ut vīvātis,** et per
   prūdentiæ viam ambulāte.* Inside Wisdom's speech, between the Hebrew's two halves: 1738 *G. æternumque … vt viuatis,
   H.*; 1554 *G, æternũq; regnabitis, & quærite prudentia ut uiuatis, H.* (canvas 369, search API); 1573 the same
   (canvas 429). Brenton's 9:6 Ἀπολείπετε ἀφροσύνην, ἵνα εἰς τὸν αἰῶνα βασιλεύσητε· καὶ ζητήσατε φρόνησιν; the Vulgate
   has only the Hebrew (*Relinquite infantiam, et vivite, et ambulate per vias prudentiæ*). **Why it passes**: a
   promise of an eternal reign put in Wisdom's mouth, which the Hebrew does not make. **Recommendation (Claude):
   accept.**
   **Apply:** `Prov.9.6` la: `et quærite prūdentiam, ut vīvātis,` → `et quærite prūdentiam, ut vīvātis\f + \fr 9:6 \ft ‘æternumque … vīvātis’ Castelliō ex Græcō addit; Hebraicē nōn est.\f*,`

7. **9:12** *Sī sapiēs, sapiēs tibi: sīn scurrāberis, ipse sōlus luēs. **Fīlius ērudītus sapiēns erit … et manibus
   congerit sterilitātem.*** Four sentences (1738's 9:12–14, *G.*, *H.* opening 9:13); 1554 *G. Filius eruditus ſapiens
   erit* (canvas 369, hOCR); 1573 *lues. G. Filius eruditus* … *15 H. Mulier* (canvas 429). The first sentence is
   Brenton's 10:4 (υἱὸς πεπαιδευμένος σοφὸς ἔσται, τῷ δὲ ἄφρονι διακόνῳ χρήσεται), the rest Brenton's 9:12 after the
   Hebrew's verse (ὃς ἐρείδεται ἐπὶ ψεύδεσιν, οὗτος ποιμαίνει ἀνέμους … συνάγει δὲ χερσὶν ἀκαρπίαν); the Clementine
   Vulgate has *Qui nititur mendaciis, hic pascit ventos; idem autem ipse sequitur aves volantes* at 10:4, but
   Castellio marks no *L.* here. His margin *o) vesanus homo seruiet sapienti* (1738; 1573 *b vesanus*, hOCR) glosses
   the first sentence. **Recommendation (Claude): accept**; the note names the Greek's two places, since the first
   sentence is not at 9:12 in a Septuagint.
   **Apply:** `Prov.9.12` la: `et manibus congerit sterilitātem.` → `et manibus congerit sterilitātem\f + \fr 9:12 \ft ‘Fīlius … sterilitātem’ Castelliō ex Græcō addit (Septuāgintā 10:4 et 9:12); Hebraicē nōn est.\f*.`

8. **9:18** *Ille vērō nescit, ibi mānēs esse, et ejus invītātōs in īmō orcō. **Vērum resilī … multōrumque annōrum vītam
   cōnsequāre.*** Four sentences (1738's 9:18–20, *G.* … *H.*); 1554 *co. G. Verùm reſili … cõſequare. H.* (canvas 369,
   seen for its middle, `z369-prov9_18.jpg`); 1573 *Orco. G. Verùm reſili … conſequare.H.* (canvas 429). Brenton's 9:18
   after the Hebrew's verse (ἀλλὰ ἀποπήδησον, μὴ χρονίσῃς ἐν τῷ τόπῳ … προστεθῇ δέ σοι ἔτη ζωῆς); the Vulgate lacks it.
   The note's quotation does not touch *ut aliēnam aquam* (draft fixes §5: 1554, 1573 and 1750 *in*), so it stands
   either way. **Recommendation (Claude): accept.**
   **Apply:** `Prov.9.18` la: `multōrumque annōrum vītam cōnsequāre.` → `multōrumque annōrum vītam cōnsequāre\f + \fr 9:18 \ft ‘Vērum … cōnsequāre’ Castelliō ex Græcō addit; Hebraicē nōn est.\f*.`

## B. A reading Castellio says he took from the Greek

**Decision:** accept (Nathan, 2026-12-02, "Accept all, settle", `prov1-31-edition.md` point 2)

9. **14:33** *In mente prūdentis residet sapientia: īnsānōrum pectoribus ignōrātur.* "Wisdom … is unknown in the
   breasts of fools." The Hebrew וּבְקֶרֶב כְּסִילִים תִּוָּדֵעַ, "and in the midst of fools it is made known" (the KJV
   "that which is in the midst of fools is made known"; the BSB "even among fools she is known", note "Hebrew; LXX and
   Syriac *but among fools she is not known*"; the Vulgate otherwise, *et indoctos quosque erudiet*). Brenton's LXX ἐν δὲ
   καρδίᾳ ἀφρόνων οὐ διαγινώσκεται; the NRSVue follows it ("but it is not known in the heart of fools", "Gk Syr: Heb
   lacks *not*"). **Castellio says so himself**: his margin on *ignoratur* is *c. negationẽ ex Gręco adieci* in 1554
   (canvas 372, seen, `z372-prov14_33.jpg`), *negatione ex Græco adieci* in 1573 (canvas 431, hOCR), *d) negationem
   ex Græco adieci* in 1738 (leaf 728; the call before *ignoratur*). The edition prints none of his margins, so the
   reader loses the one place in these chapters where he says he left the Hebrew.
   **Why it passes**: as the additions: a reading of the Greek in place of the Hebrew, which Castellio himself marked,
   and the mark is dropped. **Against it**: the modern Bibles are divided (the NRSVue reads as he does), so by §3 alone it
   would not pass, and the sense, wisdom unknown to fools, is the book's commonplace. **Recommendation (Claude):
   accept** (the closest call outside §A).
   **Apply:** `Prov.14.33` la: `īnsānōrum pectoribus ignōrātur.` → `īnsānōrum pectoribus ignōrātur\f + \fr 14:33 \ft Hebraicē תִּוָּדֵעַ, ‘nōscitur’; Castelliō negātiōnem ex Græcō addit.\f*.`

## C. Castellio's reading against the Hebrew (kind B)

**Decision:** accept (Nathan, 2026-12-02, "Accept all, settle", `prov1-31-edition.md` point 2)

10. **14:34** *Gentem extollit līberālitās, populōrumque benignitās est piāculum.* "Liberality exalts a nation, and the
    kindness of peoples is an expiation." The Hebrew צְדָקָה תְרוֹמֵם־גּוֹי וְחֶסֶד לְאֻמִּים חַטָּאת: the KJV "Righteousness
    exalteth a nation: but sin is a reproach to any people", the BSB "Righteousness exalts a nation, but sin is a
    disgrace to any people" (no note), the NRSVue "Righteousness exalts a nation, but sin is a reproach to any people"
    (no footnote); the Vulgate *miseros autem facit populos peccatum*, Brenton's LXX ἐλασσονοῦσι δὲ φυλὰς ἁμαρτίαι.
    Castellio takes חֶסֶד in its common sense, "kindness" (the moderns: its rarer sense "reproach", as Lev 20:17), חַטָּאת
    as "sin offering" (the moderns: "sin"), and צְדָקָה as liberality; his margin *e) peccata expiat* (1554 *d. peccata
    expiat*, canvas 372, seen; 1573 *m peccata expiat*, canvas 431) makes the sense explicit: kindness atones for sins.
    **Castellio's own** in 1554, 1573 and 1738 (r4 flagged it). **Why it passes**: the verse turns from a warning that
    sin disgraces a people into a statement that kindness expiates, a doctrine the Hebrew line does not state, against
    the KJV, the BSB, the NRSVue, the Vulgate and the Greek alike; nobody calls the Hebrew uncertain. **Against it**: the
    Hebrew words do bear his senses elsewhere, and 16:6 (reader B) says mercy atones for iniquity. **Recommendation
    (Claude): accept.** The note gives the whole verse, since *līberālitās* for צְדָקָה belongs to the same reading.
    **Apply:** `Prov.14.34` la: `populōrumque benignitās est piāculum.` → `populōrumque benignitās est piāculum\f + \fr 14:34 \ft Hebraicē צְדָקָה תְרוֹמֵם־גּוֹי וְחֶסֶד לְאֻמִּים חַטָּאת, ‘jūstitia extollit gentem, at peccātum populīs probrō est’.\f*.`

## D. For Nathan with the draft fixes (the notes depend on them)

**Decision:** done: 10:1 restored (draft fix §1.10, `prov-orig-fixes.md` 3), 3:20 and 9:18 applied (draft fixes §5) (Nathan, 2026-12-02, "Accept all, settle", `prov1-31-edition.md` points 3–4)

11. **10:1's heading *Solomōnis sententiæ.*** The Hebrew begins the second collection with מִשְׁלֵי שְׁלֹמֹה, "The proverbs
    of Solomon" (the KJV, the BSB, the NRSVue all print it). Castellio translated it: **1554 prints *Solomonis
    sententiæ.*** under *CAPVT X.*, centred in italic above the drop capital of 10:1 (canvas 369, seen,
    `z369-prov10_1.jpg`; 1554 has no chapter summaries in Proverbs, so it cannot be one), **1573 the same** (canvas 429,
    hOCR *Solomonis ſententia.*), and **1738 prints it** too: the phase-1 reader read it, but took it for chapter 10's
    italic summary (`../prov1-31-transcription-readers.md`, leaf 724: *CAPVT X.* "and its summary (*Solomonis
    sententiæ.*, not in the vote)"), so it is in neither the read lines' text, the approved printed text
    (`text/orig/PRO.usfm`) nor the draft. It is a heading of the text, as 25:1 (*Hæ quoque sunt Solomonis sententiæ …*),
    30:1 and 31:1 are, which the printed text keeps. **Recommended**: restore it in the printed text and the draft as
    10:1's first words, set as 25:1 is (a heading line, `m`, unquoted; the printed text *Solomonis sententiæ.* with a
    paragraph after it, as 1738's drop capital *FIlius*); then no note. Claude to word the fixes (`prov-orig-fixes.md`
    item 3, draft fixes §1.10) and see the 1738 page (leaf 724, column 1, between rows 66 and 68). **Only if it is not
    restored**, a note, since the reader with any modern Bible meets the heading here:
    **Apply (only if the heading is not restored):** `Prov.10.1` la: `Fīlius sapiēns patrem exhilarat:` → `Fīlius\f + \fr 10:1 \ft Hebraicē præcēdit titulus מִשְׁלֵי שְׁלֹמֹה, ‘Solomōnis sententiæ’.\f* sapiēns patrem exhilarat:`

12. **3:20** *Ejusdem scientiā finduntur profunda, et rōre fluit æthera.* 1738 *æthera* (read on the page; r1 kept it as
    printed) and 1750 (OCR *fuitacthera*) give the accusative of *æther*, which leaves the clause without a subject;
    **1554 *& ore fluit æthra*** (canvas 367, seen: *æthra*, the clear sky, as subject; *ore* its own slip for *rore*)
    and **1573 *& rore fluit … æthra*** (canvas 426, hOCR). KJV "the clouds drop down the dew". Not a note matter.
    **Recommended**: a draft fix *æthera* → *æthra*, as Job's §5 readings where 1738 stands against 1554 and 1573 (here
    1750 follows 1738, so the standing recommendation, "1573 where 1750 agrees", does not cover it: the grammar does);
    the printed text keeps *æthera*. Draft fix line: `Prov.3.20` la: `et rore fluit aethera.` → `et rore fluit aethra.`
    (the forms row for 3:20, if any, follows).

13. **9:18** *ut aliēnam aquam* (draft fixes §5, waiting on Nathan): **1554 also *in*** (*tranſibis in alienam aquam*,
    canvas 369, seen), so *in* is Castellio's in his lifetime, 1573 and 1750 keep it, and 1738 alone has *vt*. This
    strengthens §5's recommendation. (1554 goes on *& alienũ fluuium*, where 1573 and 1738 have *alium*: a revision,
    not for the draft.)

14. **13:22** *Bonus nepōtēs relinquit hērēdēs* (the brief's candidate): **1554 *relinquet*** (canvas 371, hOCR), as
    1573 (canvas 431); 1738 and 1750 *relinquit*. "Leaves" and "will leave" say the same (the Hebrew's imperfect, the
    KJV "leaveth"): no note either way. The draft fixes keep 1738's word (§5, "Looked at and kept"); Nathan may prefer
    Castellio's *relinquet*, as at 3:20, but nothing turns on it. **Recommended**: keep.

## E. Places near the bar (recommended left out)

- **9:10** *Sapientiæ prīncipium est Jōvæ metus, et scientia sānctōrum est prūdentia*: the Hebrew קְדֹשִׁים, a plural
  the moderns take of God, "the Holy One" (the BSB; the NRSVue, by the fetch tool's summary, "the knowledge of the Holy
  One", no footnote), parallel to "the LORD". Castellio's *sānctōrum* is the plural as written, the Clementine Vulgate's
  *scientia sanctorum* word for word and the KJV's "the knowledge of the holy". A divine title read as "the holy", in a
  line that already names God; the KJV and the Vulgate the same, so the reader is not misled about the Hebrew's words.
  Left out (30:3 has the same word: reader B).
  **Apply (only if accepted against the recommendation):** `Prov.9.10` la: `et scientia sānctōrum est prūdentia.` → `et scientia sānctōrum\f + \fr 9:10 \ft Hebraicē קְדֹשִׁים, quod hodiē dē Deō accipitur, ‘Sānctī’.\f* est prūdentia.`
- **8:22** *Mē Jōva prīncipiō suī īnstitūtī habuit*: קָנָנִי, "possessed" (the KJV, the Vulgate *possedit*) against
  the BSB's and the NRSVue's "created" (Brenton's ἔκτισε); the BSB's own note gives "possessed". The moderns divided, a
  disputed word (the Arian question): no note.
- **8:30** *eī ego fidēlis aderam, cotīdiānā voluptāte fruēns*: the NRSVue "I was daily his delight" ("Gk: Heb lacks
  *his*"), the BSB "His delight day by day" (no version named; its note "Or *filled with His delight*"); the Hebrew
  "I was delights day by day", which Castellio construes as Wisdom's own joy, as the Vulgate (*et delectabar per
  singulos dies*); the KJV "daily his delight". אָמוֹן *fidēlis* (the NRSVue "master worker", "Or *little child*"; the BSB "skilled craftsman")
  is a disputed word. Left out.
- **8:16** *inlūstrēsque sunt omnēs orbis præsidēs*: "all the governors of the world", the KJV's "all the judges of the
  earth" (אֶרֶץ, the reading the BSB's note gives to "some Hebrew manuscripts and LXX"); the WLC, the BSB ("all nobles
  who govern justly") and the NRSVue ("all who govern rightly", no footnote) צֶדֶק. A variant the KJV follows, with no
  sense that matters (rulers rule by Wisdom either way): left out.
- **7:22** *aut compede cœrcētur īnsānus*: the Hebrew and the KJV ("as a fool to the correction of the stocks");
  the BSB "like a deer bounding into a trap" ("Probable reading (see LXX, Vulgate, Syriac)"), the NRSVue "and bounds like
  a stag toward the trap" ("Cn Compare Gk: Meaning of Heb uncertain"). Both moderns leave the Hebrew, but the NRSVue
  calls it uncertain, and the simile is the same (the young man led to his ruin): §3, no note.
- **1:19** *Ejusmodī est omnis avārī mōs*: the Hebrew's "ways" (אָרְחוֹת; the KJV, the Vulgate *semitæ*); the NRSVue
  "the end" ("Gk: Heb *are the ways*"), the BSB "the fate" (no note). The sense is the same: greed takes the life of
  its owner.
- **5:16** *scateant aquæ rīvīs fontēs tuī forīs vīcātim*: a command, as the KJV ("Let thy fountains be dispersed
  abroad"), where the BSB asks "Why should your springs flow in the streets?" (the NRSVue's wording not read; no
  footnote). The Hebrew has no
  question word; the moderns' question is a construal of 5:15–17, which Castellio's 5:17 (*quōs tū sōlus habeās*)
  reaches as well. r2's flag. Left out.
- **11:31** *Etiam jūstus in terrīs pūnītur, nēdum impius et improbus*: יְשֻׁלָּם "is repaid" read as punishment, near the
  Greek that 1 Pet 4:18 cites; the BSB and the NRSVue "repaid/receive their due". The *a fortiori* is the Hebrew's: no
  note.
- **12:28** *via dēvia dūcit ad mortem*: as the BSB ("another path leads to death"; the NRSVue no footnote), against the
  Hebrew's pointing אַל־מָוֶת, "no death" (the KJV "in the pathway thereof there is no death"). Castellio goes with
  the moderns: no note.

## F. Considered and left out

- **Castellio's own, odd but kept** (the brief's candidates): **1:18** *suam ipsōrum vītam īnsidentēs* (*īnsidere*,
  to beset or occupy, a variation on *īnsidiantur* in the same verse; 1554 *inſidentes*, canvas 366, search API; 1573,
  1738, 1750 the same) and **1:23** *Convertite vōs ad castīgātiōnem meam, quæ vōs adflābō spīritū meō* (*quæ* odd for
  *quā*, but 1554 *quæ uos afflabo* (canvas 366, search API), 1573 *que vos afflabo*, 1738 and 1750 the same). Both
  say what the Hebrew says ("they lurk for their own lives"; "I will pour out my spirit on you"). No note, no fix.
- **The NRSVue alone leaves the Hebrew** (the BSB with it, and Castellio with both): 3:24 (Gk "sit down"; Castellio
  *sī cubābis*), 5:7 (Gk Vg "my child"; *nātī*), 6:24 (Gk "the wife of another"; *ā malā fēminā*), 10:10 (Gk; *et
  stultus labiīs vāpulābit*), 11:16 (two Greek clauses added; Castellio has the Hebrew's two), 13:11 (Gk Vg "hastily
  gotten"; *opēs nēquitiæ*), 14:32 (Gk Syr "in their integrity"; *in morte suā spem habet*). **The BSB alone**: 9:11
  ("through wisdom", LXX Syr Tg; Castellio *per mē*, the Hebrew and the NRSVue).
- **The NRSVue's conjectures and uncertain passages** (§3): 2:18, 6:2, 6:5, 6:26, 7:22, 8:26, 11:28, 12:9, 12:26, 12:27,
  13:1, 13:15, 14:3, 14:9, 14:14, 14:24. In each Castellio's Latin was read beside the BSB: where he differs from both it
  is his construal of a hard line (6:26 *cum valeat ipsa ūnum pānem*, the NRSVue's sense; 12:26 *Excellit aliōs
  jūstus*; 12:27 *Nōn torrēbit ignāvia ferīnam suam*; 14:9 *Stultī crīmina loquuntur*).
- **The BSB's notes citing the New Testament** (3:11, 3:12, 3:34, 4:26, 11:31): Castellio translates the Hebrew, as the
  BSB and the NRSVue do; the Greek the NT quotes is a reader's question for those books, not a departure here. 9:1
  (*excīsīs*, the Hebrew's "hewn"; the LXX "set up"): as the moderns.
- **The verse readers' flags**, besides the items above: 6:11 *mōre viātōris aut hominis scūtātī* (the KJV's "as one
  that travelleth … as an armed man", the Hebrew's words; the BSB "robber … bandit"); 7:20 *ad sollemnem diem* (the
  KJV's "the day appointed" for כֶּסֶא, the full moon); 3:20 (§D); 3:8 *prōque membrōrum aspersiōne* (moistening of the
  bones); 11:22 *in rōstrō suis* (the swine, rightly); 13:23 *sed sunt, quæ inīquē percipiantur* (the BSB's "without
  justice it is swept away" in his words; his margin on it, *pauperum fructus interdum a diuitibus intercipiuntur*);
  11:15 1573's *muletatur* (hOCR noise for *mulctatur*; 1554 *mulctatur*, 1738 *multatur*: spelling); 10:1's missing
  title (§D).
- **His construals that keep the sense**: 1:5–6, 4:7 *Prīncipiō sapiendī*, 6:22 *in hāc meditātiōne experrēctus
  versāre*, 6:34 *obtrectātiōne*, 11:21 *Manus manum comitāns* (the KJV's "though hand join in hand"), 13:8, 14:7, 15:23.
- **The numbers**: none in the candidates for 1–15; 6:16 *Sex ac septem*, 6:31 *septuplum*, 9:1 *septem* checked: as
  the Hebrew.
- **Names**: none in 1–15 but *Solomōn*, *Dāvīd*, *Isrāēlītæ* (1:1) and *Jōva*.

## G. 1554: no annotations on Proverbs; its margins are 1738's footnotes (recommended: none printed)

**Decision:** none printed (Nathan, 2026-12-02, "Accept all, settle", `prov1-31-edition.md` point 6)

**No annotations.** Castellio's 1554 annotations at the end of the volume go from *IN PSALMOS* (its last note *EX PSAL.
CXXXVIII*, canvas 842) straight to *IN ECCLESIASTEN* (canvas 842; hOCR of canvases 836–846); the search API finds
*PROVERBIA* only in the running heads (canvases 366–379) and the index (canvas 10). 1573's hOCR of Proverbs has no
*ANNOTATIO*, and 1738 no asterisk in 1–15. So there is nothing of the kind of Job's or Samuel's annotations to read.

**The footnotes are Castellio's 1554 margins.** 1738 prints 66 lettered footnotes in chapters 1–15 (leaves 718–728).
Every one compared stands as a lettered margin in 1554 beside the same words, changed only in spelling (hOCR of
canvases 366–372; the four crops): 1:17 *ut auis uiſum rete uolatu, ſic tu malorum inſidias præmonitus facile potes
effugere*, 1:18 *Malum conſilium conſultori peſſimum*, 1:31 *dignas ſuis conatibus pœnas dabunt*, 2:17 *primum
maritum*, *fidei coniugalis*, 2:19 *mortem euadat*, 3:18 *ſalutaris*, 3:20 *terra fruges per meatus ſuos parit* (seen),
3:27 *Et benefaciendum, & cito benefaciendum eſt*, 4:17 *uiuunt impie*, 4:24 *prauam orationem*, 4:27 *Gr. mala uia*, 5:3
*mulieris non tuæ*, 5:15, 6:10 (*paululum …*), 6:26, 6:30, 6:31 (*ſeptuplo … grauiſsima pœna*), 7:9 *impudicæ*, 8:26,
8:27 *cœlum*, 9:1 *quid ſint hæ
columnæ, ego neſcio*, 10:6, 10:8, 10:12 *condonat*, 10:14, 10:15, 10:23, 10:32, 11:15, 11:17, 11:21, 11:25, 11:26
*annonam*, 11:29 (two), 12:12 (two), 12:23 (two), 12:27, 13:2, 13:8, 13:15, 13:19, 13:23, 14:3, 14:4, 14:7, 14:10, 14:14,
14:15, 14:19, 14:23, 14:26, 14:29, 14:33 (seen), 14:34 (seen), 15:15, 15:23 *docto*, 15:27: 63 of the 66 (verses in the
KJV's numbering; the transcription's notes give 1738's in chapters 1 and 6); the other three (6:11 *e) copiosa*, 6:31
*i) … quadruplum …*, 9:12 *o) vesanus homo …*) not found in the hOCR's broken margin lines; none found to differ. 1573 has them too where looked at (1:17, 1:18,
1:31, 3:18, 3:20, 4:17, 9:12, 13:19, 14:33, 14:34). 1738 leaves out the **cross-references** in both margins (1554: 1:7
*Pſal. 111*, *Eccl. 1*; 1:16 *Eſa. 59*; 3:7 *Rom. 12*; 3:9 *Tob. 4*, *Luc. 14*; 3:11 *Heb. 12*, *Apoc. 3*; 3:31 *Pſal.
36*; 10:12 *1. Pet. 4*; 1573: 1:24 *Eſa. 65.12*, *Ier. 7.13*; 14:31 *Infra 17.5*).

By kind: almost all are **glosses on the sense** of a terse proverb (10:12 *condonat* for *tegit*, 11:26 *annonam* for
*far*, 12:23 *arcana celat*, 14:10, 15:27 *integer et minime nummarius*); a few **give the moral** (1:18 *Malum consilium
consultori pessimum*, 3:27 *Et benefaciendum, et cito benefaciendum est*); one **confesses ignorance** (9:1 *quid sint
hæ columnæ, ego nescio*); one **explains his Latin** (8:26 *terram, quæ est in quoddam quasi caput et globum formata*);
and **two concern the text**: 4:27 *Gr. mala via* (the Greek's reading of *maleficio*) and 14:33 *negationem ex Græco
adieci* (§B, the only one that bears on a note). As in every book so far, the edition prints no glosses (brief.md);
14:33's is the evidence for item 9. **Recommendation (Claude):** print none.

## H. For `docs/editions.md`

Written there under **"Proverbs in 1738, 1554 and 1573 (phase 2 notes search, 2026-12-02)"** (reader B adds 16–31):
where Proverbs stands in 1554 and 1573; no annotations on Proverbs in either; the chapter summaries (1–8, and 1573's
notice at chapter 9 that the rest admit none) absent from 1554; 10:1's heading in all three printings; the eight
additions of 1–15 in 1554 with their marks; the 66 footnotes = 1554's margins, the cross-references dropped; and the
readings: 3:20 *æthra* (1554 *ore*, 1573) against 1738 and 1750 *æthera*; 4:17 1554 *inhumanitatis*, later
*iniustitiæ*; 9:18 1554 *in alienam aquam, & alienũ fluuium*; 10:3 1554 *Non ſinit famere Ioua uirum bonum* (seen),
later *fame laborare … hominem iustum*; 13:22 1554 and 1573 *relinquet*; 1554 and 1573's assimilated *allicient*,
*afflabo*, *assequatur*, *illiga* where 1738 prints *ad-*, *in-*.
