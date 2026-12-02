# Proverbs, phase 1: aligner 1 (KJV chapters 1–15)

*Claude, 2026-12-02, under `ALIGN.md`.* 33 rows appended to `data/versification/Prov.draft.edits.tsv` (the file
created here, with its header), all `approved` (decision 30's standing rule): **13 `split`, 20 `merge`**; no `chapter`,
`opens`, `range` or `absent`.

Tested on scratch copies in `/tmp/claude-1000/prov-align-1/` (`versify Prov --draft --to`): the draft and the printed
text both report "33 edits, 33 boundaries moved, 37 verses renumbered", with the same verse markers in both copies.
The problems left are all past 15 (17, 23–27, 30–31) and belong to aligner 2. **Chapters 1–15 now carry the
KJV's verses.** Every verse of 1–15 in the renumbered draft was then read beside the KJV. Chapters 3, 5 and 10–15
needed no edit: their 1738 numbers are the KJV's, verse for verse, with no hidden difference.

## The edits, by chapter

- **1** (32 → 33): split 25 at *ego vicissim* (KJV 26); merge 27 into 26 (1738's 26–27 = KJV 27); split 29 at *et
  meum renuentes* (KJV 30). 1738's 30–32 become 31–33.
- **2**: split 18 at *ita, ut eorum|ita, vt eorum*, and merge 19. The result clause that is the KJV's 19 ("None that
  go unto her") begins in 1738's 18.
- **4** (29 → 27): split 3 at *erudiebat me*, and merge 4. KJV 4 "He taught me also, and said" is the main clause of
  1738's *quum* sentence in 3, split off as 2 Chr 7:12's *adparuit ei* was. Merge 28 and 29, the addition, into 27.
- **6** (40 → 35): split 4 at *ne concede*, and merge 4 (*i, insta, urge alterum,* ends KJV 3). Merge 9–12 (the
  addition) into 8. Merge 16 (the addition) into 15, which is KJV 11. Split 18 at *oculis adnuit*, and merge 18: 17–18
  *Homo improbus … ore / perverso graditur,* = KJV 12. Split 28 at *(nam praeceptio|(nam præceptio*, and merge 28:
  *in hac meditatione experrectus versare,* ends KJV 22. 1738's 29–40 become 24–35.
- **7** (26 → 27): split 9 at *sub vespertinum*, and merge 9 (*et versus illius aedes gradientem* ends KJV 8). Split 19
  at *ferens secum* (KJV 20, which has no numeral in 1738). Split 20 at *ut se confestim|vt se confestim*, and merge
  21: KJV 22 "He goeth after her straightway" is the result clause, as 2 Chr 5:14's *ut prae ea*.
- **8**: split 30 at *ludens in orbe*, and merge 31 (KJV 31 "Rejoicing in the habitable part of his earth" is the
  second participle).
- **9** (20 → 18): merge 13 and 14 (the addition) into 12. Split 15 at *sedet pro foribus* (KJV 14, which has no
  numeral). Split 16 at *(qui incautus* (KJV 16, the parenthesis). Merge 19 and 20 (the addition) into 18.

## Castellio's additions (each where he set it, inside the KJV verse it follows; Nathan's rule for Esther, option (a))

| 1738 | First … last words, marks | Now in KJV | Septuagint (Brenton) |
|---|---|---|---|
| 3:28 (inside) | *G. nescis enim, … crastina pariet.*; the *H.* opens 3:29 | 3:28 | 3:28 end (οὐ γὰρ οἶδας τί τέξεται ἡ ἐπιοῦσα) |
| 4:10 (inside) | *G. ut multas habeas vivendi vias.*; the *H.* inside 4:11 (*Nam H. per*) | 4:10 | 4:10 end (ἵνα σοι γένωνται πολλαὶ ὁδοὶ βίου) |
| 4:28–29 | *G. L. Dextras enim vias novit Deus … feliciter promovebit. H.* | 4:27 | 4:27a–b; the Vulgate has it too (hence *L.*) |
| 6:9–12 | *G. Aut apem adi … sapientiae studio promovit.*; the *H.* opens KJV 6:9 (*H. Quousque*) | 6:8 | 6:8a–c (ἢ πορεύθητι πρὸς τὴν μέλισσαν …) |
| 6:16 | *G. L. Sin autem impiger fueris … ut cursor.*; the *H.* opens KJV 6:12 (*H. Homo improbus*) | 6:11 | 6:11a (ἐὰν δὲ ἄοκνος ᾖς …); the Vulgate has it too |
| 9:6 (inside) | *G. aeternumque regnabitis, … ut vivatis, H.* | 9:6 | 9:6 (ἵνα εἰς τὸν αἰῶνα βασιλεύσητε· καὶ ζητήσατε φρόνησιν) |
| 9:12 (inside) – 14 | *G. Filius eruditus sapiens erit … et manibus congerit sterilitatem.*; the *H.* opens KJV 9:13 (*H. Mulier*) | 9:12 | the first sentence is the Septuagint's 10:4a (υἱὸς πεπαιδευμένος σοφὸς ἔσται); 1738's 13–14 are 9:12a–c (ὃς ἐρείδεται ἐπὶ ψεύδεσιν …); the Vulgate has *Qui nititur mendaciis* at 10:4 |
| 9:18 (inside) – 20 | *G. Verum resili … multorumque annorum vitam consequare. H.* | 9:18 | 9:18a–d (ἀλλὰ ἀποπήδησον …) |

Every addition follows the last words of the KJV verse it sits in. None stands before a KJV verse's first words.
Four closing *H.* marks stand at the start of the next KJV verse, before its first words (3:29, 6:9, 6:12, 9:13),
because 1738 prints them there. They stay as printed.

## Judgment calls

- **Left as Castellio divides**: in 1:20–21, 1738's 20 ends *vicatim vocem edens apud frequentiores turbas:*. The
  phrase *apud frequentiores turbas* is the KJV's 21a "in the chief place of concourse", but it is construed with
  *edens* and has no verb of its own. 1738's 21 begins at *clamat*, the KJV's "She crieth", so it stays. In 8:2–3,
  *adstans apud portas* ends 1738's 2. Its participle is KJV 2's "She standeth" and its place is KJV 3's "at the
  gates", so it cannot be split, and it stays.
- **Split inside one Latin sentence** where the KJV verse's words begin a clause of their own: 2:18–19 (*ita, ut
  eorum*), 4:3–4 (*erudiebat me*, the main clause after *quum …*), 6:3–4 (*ne concede*), 6:22–23 (the parenthesis
  *(nam praeceptio …)*), 7:8–9 (*sub vespertinum*), 7:21–22 (*ut se confestim*), 8:30–31 (*ludens in orbe*), 9:13–14,
  9:15–16. The readers' tables already placed 1:25–26, 1:29–30, 4:4, 6:4, 7:19–20 and 9:14, 9:16 the same way.
- KJV verses with no numeral in 1738, now given one by a split: 7:20 (*ferens secum*), 9:14 (*sedet pro foribus*) and
  9:16 (the parenthesis).
