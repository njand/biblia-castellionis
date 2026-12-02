# Proverbs, phase 1: aligner 2 (KJV chapters 16–31)

*Claude, 2026-12-02, under `ALIGN.md`.* 23 rows appended to `data/versification/Prov.draft.edits.tsv`, after aligner
1's 33, which are unchanged. All are `approved` (decision 30's standing rule): **9 `split`, 14 `merge`**. There is no
`chapter`, `opens`, `range` or `absent`.

Tested on scratch copies in `/tmp/claude-1000/prov-align-2/` (`versify Prov --draft --to`). The draft and the printed
text both report "56 edits, 56 boundaries moved, 162 verses renumbered; checks passed (same words, KJV verse counts)".
The two copies carry the same verse markers. **All 31 chapters now carry the KJV's verses.** Every verse of 16–31 in the
renumbered draft was then read beside the KJV. Chapters 16, 18–21, 28 and 29 needed no edit: their 1738 numbers
match the KJV's verse for verse, with no hidden difference.

## The edits, by chapter

- **17** (29 → 28): merge 17 (the addition) into 16. 1738's 18 *H. Semper diligit amicus* is KJV 17, and 1738's
  18–29 become 17–28.
- **22** (29, equal count, but divided differently): merge 10 (the addition) into 9. Split 27 at *ne, si
  solvendo|ne, si soluendo*: KJV 27 "If thou hast nothing to pay" is the *ne* clause of 1738's 27, whose first
  half is KJV 26. 1738's 11–26 become 10–25.
- **23** (36 → 35): merge 31 (the addition) into 30. 1738's 32–36 become 31–35.
- **24** (37 → 34): merge 23, 24 and 25 (the addition) into 22. Split 26 at *Haec quoque|Hæc quoqué*: the indented,
  unnumbered line *Haec quoque sunt sapientum.* opens KJV 23. Merge 26 (the addition's close, *Mea dicta … H.*) into 22.
  Merge 27 (*Habere personarum rationem, in judicio nefas.*, KJV 23b) into the new 23. Split 37 at *veniet tibi* (KJV 34
  "So shall thy poverty come"). 1738's 28–36 become 24–32.
- **25** (30 → 28): merge 11 (the addition) into 10, and merge 24 (the addition) into 23, which is KJV 22. 1738's 12–23
  become 11–22, and 25–30 become 23–28.
- **26** (27 → 28): split 18 at *talis est, qui alterum*, the correlative clause that is KJV 19 "So is the man that
  deceiveth his neighbour". 1738's 19–27 become 20–28.
- **27** (29 → 27): merge 11 (*Potior est propinquus vicinus, quam remotus frater.*, KJV 10b "for better is a
  neighbour that is near") into 10. Merge 23 (the addition) into 22, which is KJV 21. 1738's 12–22 become 11–21, and
  24–29 become 22–27.
- **30** (31 → 33): split 2 at *equidem sum*, and merge 2, so that *Ait vir Ithieli, Ithieli et Uchali:* (KJV 1b) joins
  *Dicta Aguris Jacae filii, oraculum.* Split 16 at *Orcus, contracta*, and merge 16, so that *Tria quatuorve sunt
  insatiabilia, quae numquam dicunt esse satis.* (KJV 15b) joins 15. Split 18 at *aquilae vestigium|aquilæ vestigium*
  (KJV 19). Split 21 at *invisam nuptam|inuisam nuptam* (KJV 23 "For an odious woman when she is married"). 1738's
  19–20 become 20–21, and 22–31 become 24–33.
- **31** (30 → 31): split 6 at *ut potus|vt potus*, the purpose clause that is KJV 7 "Let him drink, and forget his
  poverty". 1738's 7–30 become 8–31.

The readers' findings in `ALIGN.md` hold. For ch. 30 and 31 the edits follow them exactly (reader 08). 1738's 23:32–36
are KJV 31–35. 1738's 24:27–34 are KJV 23–30 (the heading line joins 27), and 35–37 are KJV 31–34 (reader 07).

## Castellio's additions (each where he set it, inside the KJV verse it follows; Nathan's rule for Esther, option (a))

| 1738 | First … last words, marks | Now in KJV | Septuagint (Brenton) |
|---|---|---|---|
| 17:17 | *G. L. Qui altam facit domum suam, … incidet in mala.*; the *H.* opens KJV 17:17 (*H. Semper*) | 17:16 | 17:16a (ὃς ὑψηλὸν ποιεῖ τὸν ἑαυτοῦ οἶκον, ζητεῖ συντριβήν); the Vulgate has it at 17:16 (*Qui altum facit domum suam quaerit ruinam*) |
| 22:10 | *G. L. Victoriam honoremque parit, … animam aufert accipientium. H.* | 22:9 | 22:9a (νίκην καὶ τιμὴν περιποιεῖται ὁ δῶρα δοὺς); the Vulgate has it at 22:9 (*Victoriam et honorem acquiret qui dat munera*) |
| 23:31 | *G. Nolite vino inebriari, sed cum bonis viris H. et se probe gerentibus, G. consuetudinem habete ac versamini. H.* | 23:30 | the end of 23:30 (μὴ μεθύσκεσθε ἐν οἴνοις, ἀλλὰ ὁμιλεῖτε ἀνθρώποις δικαίοις καὶ ὁμιλεῖτε ἐν περιπάτοις) |
| 24:16 (inside) | *G. L. in die H.*, inside *Nam licet septies … cadat justus* | 24:16 (no marker moved) | not in Brenton's 24:16, nor in the repo's Clementine Vulgate (*Septies enim cadet justus*) |
| 24:23–26 | *G. Praecepta servans filius … Mea dicta, fili, reveretor, iisque admissis mores corrige. H.* | 24:22 | 24:22a–e (Λόγον φυλασσόμενος υἱὸς … τοὺς ἐμοὺς λόγους υἱὲ φοβήθητι, καὶ δεξάμενος αὐτοὺς μετανόει) |
| 25:11 | *G. L. Gratia et amicitia defendunt, … ne fias infamis.*; the *H* opens KJV 25:11 (*H, Aurea mala*, comma as printed) | 25:10 | 25:10a (χάρις καὶ φιλία ἐλευθεροῖ, ἃς τήρησον σεαυτῷ); the Vulgate has it at 25:10 (*Gratia et amicitia liberant*) |
| 25:24 | *G. L. Ut tinea pannum et teredo lignum, … mentem laedit.*; it has no *H.* | 25:22 | 25:20a (ὥσπερ σὴς ἐν ἱματίῳ καὶ σκώληξ ξύλῳ); the Vulgate has it at 25:20 (*Sicut tinea vestimento, et vermis ligno*). Castellio sets it two verses later, after KJV 22. |
| 27:23 | *G. L. Improbi mens sceleribus, proba mens scientiae studet.*; the *H.* opens KJV 27:22 (*H. Stultum*) | 27:21 | 27:21a (καρδία ἀνόμου ἐκζητεῖ κακὰ, καρδία δὲ εὐθὴς ζητεῖ γνῶσιν); the Vulgate has it at 27:21 (*Cor iniqui inquirit mala*) |

Every addition follows the last words of the KJV verse it sits in. None stands before a KJV verse's first words.
Three closing *H.* marks stand at the start of the next KJV verse, before its first words (17:17, 25:11, 27:22), because
1738 prints them there. They stay as printed. 24:16's *G. L. in die H.* is two words inside a Hebrew verse, so no marker
moves. Neither Brenton nor the repo's Clementine Vulgate has *in die* there. The draft found no other passage without
marks that is not in the Hebrew.

## Judgment calls

- **Split inside one Latin sentence**, each where the KJV verse's words begin a clause or a list member of their own:
  - 22:26–27 at the *ne* clause.
  - 24:33–34 at *veniet tibi*, the main clause after the gerunds, as at KJV 6:10–11.
  - 26:18–19 at the correlative *talis est*.
  - 30:1–2 at *equidem sum*. The lead-in *Ait vir Ithieli, …:* is KJV 1b and stays with verse 1.
  - 30:15–16 at *Orcus*, after *Tria quatuorve sunt insatiabilia, … satis.* (KJV 15b).
  - 30:18–19 at the list *aquilae vestigium …*.
  - 30:22–23 at the list's second pair, *invisam nuptam*.
  - 31:6–7 at the purpose clause *ut potus*.

  The readers' tables already divide these places the same way.
- **24:23**: the heading line *Haec quoque sunt sapientum.* has no numeral in 1738. It now opens KJV 24:23, and 1738's
  27 (*Habere personarum rationem …*) joins it. In the printed text the line keeps its `\p` before the new `\v 23`
  (reader 06's question 2 is answered this way).
- **Left as Castellio divides**: nothing in 16–31 needed it. No KJV verse lacks Latin, so there is no `absent`. No
  chapter break moves.
