# 2 Chronicles 1–36, phase 1: the transcription

*2026-11-26. Decision 85's phase 1 (PLAN.md §4), on Nathan's "Start work on 2 Chronicles" (2026-11-25; 1 Chronicles
is being done on the other workstation). Gate: the printed text `text/orig/draft/2CH.usfm` approved →
`text/orig/2CH.usfm`. The readers' own notes, with Claude's settlements at their head:
`2chr1-36-transcription-readers.md`; their rows, the readers' and aligners' briefs and reports, `STATUS.md` and the
merge script: `2chr1-36-readers/`.*

**Decision:** approved for now (Nathan, 2026-11-28: "None, go ahead", after Claude's walk-through of the questions and its revision after the pull of the other workstation's 2026-11-28 work); `text/orig/draft/2CH.usfm` moved to `text/orig/2CH.usfm`, its title set to *Paralipomenon / Liber Posterior* (as 1 Chronicles' *Liber Prior*). Point 2: the Prayer of Manasses stays inside 33:13 as printed (option a). Point 5: *Solomo* (2:1) and *homines* (2:17) joined: a line end with nothing printed is not a word space.

## For you

1. **Approve the printed text for now?** `text/orig/draft/2CH.usfm`: every word from the lines read on the page, on
   the KJV's numbering, 822 verse ids (the KJV's 822), the same words as the draft's verse for verse; 84 paragraphs
   (each chapter's start and 48 of 1738's indents, the six where the hOCR and the readers differed checked on the
   page, below). Castellio's marks are printed as 1738 has them; the footnotes are not.
2. **The Prayer of Manasses** (ch. 33). 1738 prints it inside the chapter, after *et eum supplicauit in hunc modum:*,
   marked *L.* before it and *H.* after (*… gloria præditum sempiterna. Amen. H.*: Castellio's sign for words taken
   from the Latin, not in the Hebrew), and numbers it 33:13–25; its 33:26 *Itaque pacatus est ei Ioua* is the KJV's
   33:13b. The KJV has no verses for the prayer, so for now it stands **inside KJV 33:13**: the lead-in, the whole
   prayer with its marks, and *Itaque pacatus est … reduxit*, in one verse (aligner 4's table, `align-4.md`, gives
   where each of 1738's prayer verses began, so phase 2 can set it apart, e.g. as an indented block). The
   alternatives: (a) as now, recommended for the printed text, since it follows the page; (b) in the edited text,
   the prayer set apart inside 33:13 (phase 2's layout); (c) the prayer moved to the Apocrypha section (decision 55),
   with a pointer at 33:13. (Phase 2, 2026-11-26: 1554 prints it here too, inside ch. 33 after *in hunc modum:*,
   marked *L.* … *H.* with the side-head *Manaßis precatio* (canvases 256–257), and 1573 the same, numbered 13–25:
   `2chr1-36-phase2/notes-1554-b.md`; `2chr1-36-edition.md` point 3.)
3. **The versification** (244 edits, `data/versification/2Chr1-36.draft.edits.tsv`: 109 split, 127 merge, 7 chapter,
   1 opens; applied to the draft and the printed text; decision 30's standing rule). Made by four aligners one after
   another (1–9, 10–18, 19–27, 28–36; reports `2chr1-36-readers/align-1.md` … `align-4.md`), each tested on both texts;
   the checks pass (the same words, the KJV's verse counts). Calls you may want to see:
   - **Eight chapter breaks moved**, each where 1738's chapter opens with the end of the KJV's last verse before, as
     2 Kings 11/12:
     - 9/10: 1738's 10:1 *Defuncto vita Solomoni …* = KJV 9:31.
     - 12/13: 1738's 13:1 *Postquam Roboamus … Abias eius filius,* = KJV 12:16.
     - 18/19 (`opens`): 1738's 18:37 *Iosaphatus autem … rediit incolumis.* = KJV 19:1.
     - 22/23: 1738's 23:1 *Postquam is apud eos sex annos in fano … occultus fuit:* = KJV 22:12.
     - 24/25: *Ei successit in regno filius eius Amasias,* = KJV 24:27's last clause; ch. 25 opens at the age clause
       (aligner 3's call, not in the readers' lists; as 2 Kgs 22:1 and 23:31).
     - 26/27: 1738's 27:1 = KJV 26:23. 27/28: 1738's 28:1 = KJV 27:9. 28/29: 1738's 29:1 with *successit in regnum
       Ezechias eius filius,* = KJV 28:27; ch. 29 opens at *annum ætatis agens*.
     Each new chapter that begins mid-sentence has `\nb` in the draft; the printed text has no paragraph at the old
     chapter openings now inside a verse, as 2 Kings'. (Aligner 3 noticed ch. 25 opens with `\p` though the sentence
     runs on: phase 2's layout settles the edited text's.)
   - **1738's own extra verses**: ch. 18 has 37 (its 18:37 is KJV 19:1), 19 has 12, 21 has 22, 33 has 35 (the prayer);
     35's 26 holds KJV 26–27; 6:35–41 divided otherwise. Equal counts hide other divisions in most chapters.
   - Left as Castellio divides, one Latin sentence across two KJV verses with no clear place for the second: 3:11–12
     (the wings grouped otherwise), 6:1–2, 6:12, 11:3–4, 12:2–3 (*expeditionem … fecit* stays with 3), 22:5–6,
     34:10–11; speech introductions ending a verse stay there (6:3, 6:13, 9:4, 17:13, 18:18, 19:5, 19:8, 26:17, 28:9,
     28:12, 29:4, 32:6, 32:9).
4. **The title**: the drafts have the default *Paralipomenon liber 2* (1738: *PARALIPOMENON LIBER SECVNDVS.*).
   Recommended, as 2 Kings: `\h Paralipomenon II`, `\toc1 Paralipomenon Liber Posterior`, `\toc2 Paralipomenon II`,
   `\mt1 Paralipomenon`, `\mt2 Liber Posterior` (to match whatever 1 Chronicles takes), set on approval.
5. **Two words broken at a line end without a hyphen**: 2:1 *Solo / mo* (leaf 491 col. 1, lines 78–79) and 2:17
   *homi / nes* (leaf 492 col. 1, lines 61–62); reader 01 looked at both at 4× (nothing printed at the line end). The
   read lines keep the page, so the printed text has *Solo mo* and *homi nes* as two words. Recommended: join them
   (*Solomo*, *homines*) when the printed text is set in `text/orig/`, with the title (the line end is not a word
   space; `orig --read-lines` joins only at a printed hyphen). The draft's are fixed in phase 2 (draft fixes §3).
6. Nothing else waits on you in phase 1. Phase 2 has the misprints, the footnotes and asterisks, the accents, the
   numbers, and Castellio's marks (below).

## How the lines were read

- **Leaves**: 1738 (archive.org `bibliasacraexseb01cast`) leaves **490–528** (pp. 418–456). The book begins on leaf
  490 col. 0 line 75 under *PARALIPOMENON LIBER SECVNDVS.* and *CAPVT I.* (drop capital *ITA*), below the end of
  1 Chronicles; it ends on leaf 528 col. 1 (*secundo Ioua, eius Deo.*), above a woodcut tailpiece and the catchword
  *ESDRAE* (no rule, no *FINIS*). Ezra begins on leaf 529. Wikisource has no 2 Chronicles and `TXT/1` none; 1750 was
  the only other voter. No leaf was photographed twice.
- **Voted** with `python -m pipeline lines 2Chr 1-36 --leaves 490-528`: 3,704 lines; 1519 words the OCR's alone, 556
  from 1750; 0 doubts (one other witness). The vote found no `\c 4` (it read *CAPVT IIII.* as `\c 2`) and no `\c 24`.
- **Read** on the page by thirteen readers, three leaves each (four for the first, two for the last), one at a time
  (2026-11-25), with the quota checked before each; the four aligners ran one after another (2026-11-26).
- **Result**: `data/witnesses/read-1738/2Chr1-36.tsv`, 3,699 rows: 36 chapter rows, 10 lettered footnotes and the
  signatures and catchwords as `%` rows (48 `%` rows in all). `2Chr1-36.corrections.tsv`: 2,821 changed lines, 40
  added, 45 removed (running heads, the last lines of chapter summaries, three lines the OCR cut twice on leaf 502).
  The vote's verse numbers were placed again from 1738's margins throughout; `\c 4` (row 243) and `\c 24` (added at
  leaf 512 col. 0 line 51) set where the page's *CAPVT* stands. Lines the OCR lost, restored: leaf 509's first line
  (*aderit. Tum Iosaphatus submi-*), 9:8 *petuum stabiliendos prosequitur,*; words the vote dropped restored at 2135
  *adferretur*, 2220 *regum*, 2298, 2309–2311, 2665 *exportarunt*, 3606 *Ioachazus*, 3680 *combusta*.
- **Margins lost in the gutter or the fold** on many leaves (2:16–4:4, 5:9–6:5, 9:9–21, 16:5–14, 18:7–32, 20:10–17,
  24:12–22, 26:2–10, 28:14–23, 30:2–5, 31:2–9, 32:20–31, 33:32–35, 35:16–21, 36:18, 36:22–23): placed by slivers, the
  sequence, the sense and 1750's margins (which follow 1738's line for line). The aligners put every verse at the
  KJV's start in any case.

## Checked by Claude on the page

Every place a reader asked about the wording was looked at (`2chr1-36-transcription-readers.md`, its head). One
correction, in `merge.py`'s `FIXES`; the readers' files stay as they read:
- **4:4 *superincũmbebat*** (row 258): a tilde printed over the *u* (with the *m* after it as well), written as
  printed. The first tilde in the read books; the edited text has *superincumbēbat*.

Kept as read (looked at): 6:23 *fuis* (misprint for *suis*), 7:20 *cis* (for *eis*), 13:19 *Ieroboamumque*, 22:11 *in
cubi-*, 28:3 *adoleuit*, 33:13 *quî*, *mihî* (the prayer; circumflexes printed), 35:14 *et noctem vsque*; no accent at
30:1 *etiam-/que* (a blot) or on the *I* of 34:1's *Israelitarum* (a speck).

## Paragraphs (checked 2026-11-26)

`orig --read-lines` took the paragraphs from the hOCR's indents; the readers list the indents they saw. Every
difference was seen on the page (`data/decisions/2Chr.orig.tsv`):
- **Three indents the hOCR missed**: 6:12 *His dictis* (after a short line and a blank line's space), 16:11 *Ceterum de
  rebus Asæ*, 23:12 *Hic Athalia*.
- **Three it took for indents**: 22:9 *qui Samariæ* (flush; a margin numeral's fragment beside it), and the second
  lines beside two drop capitals, 22:12 *in fano* (1738's ch. 23, now inside KJV 22:12) and 24:1 *regnauit*.
- Four paragraphs begin inside a verse, each 1738's indent: 29:31 *Itaque adduxit*, 33:13 *Domine omnipotens* (the
  prayer), 34:29 *Hæc res postquam*, 36:8 *Ei successit in regnum Ioachin*.

## For phase 2 (found in phase 1, not decided here)

- **Footnotes** (10, kept as `%` rows, not printed): 6:13 *a) fecerat enim suggestum instar lauacri æneum,* (on
  *adstans*); 9:12 *b) quædam postulanti dedit, quædam vltro. Correxi autem hunc locum ex 3. Reg. 10, 19.* (on
  *voluit*; its last sentence may belong to the asterisk at 9:18's *fornix a tergo*); 9:18 *c) ea pars, quæ a tergo
  est, et fornicatur.* (on *solii*); 13:5 *d) inuiolabili.* (on *salito*; no call printed); 15:8 *e) nefarios deos.*
  (on *nefas*); 19:11 *a) in religionis caussis.* (on *pontifex*); 25:28 *b) Heb. Iudææ.* (on *Dauidis*, inside
  Castellio's *L. G. … H.*); 31:10 *a) quod Leuitis superfuerat, qui decumis vescebantur.*; 32:31 *b) quum solari
  vmbra retrocessit.* (on *ostento*); 36:9 *c) octauum decimum.* (on *octauum*).
- **Castellio's marks**: 25:28 *in vrbe L. G. Dauidis. H.* (the Hebrew "city of Judah", footnote b); the prayer's *L.*
  … *H.* (33:13).
- **Asterisks without a footnote** (taken out, for the notes): 4:11 (before *Faciebat item Hiramus*), 9:17 and 9:18
  (*fornix a tergo*), 13:3 (Castellio's 40,000 and 80,000 against the Hebrew's 400,000 and 800,000), 20:1 (*Idumæorum
  pars*; the Hebrew "Ammonites"), 21:3, 22:6 (*Ochozias*; the Hebrew Azariah), 28:16 (*auxilium*), 29:19 (*parasse*),
  36:8 (*præditus*).
- **Numbers against the Hebrew**: 13:17 *quinquaginta millibus* (500,000), 15:11 *sexcentos* (700), 27:8 *decimo
  quinto* (27:1 and the Hebrew 25), 36:11 *vndecimo* (21): all printed so, 1750 the same where read.
- **Misprints kept in the printed text** (for the draft fixes): 2:7 *eloborandi*, 4:11 *Solomni*, 6:23 *fuis*, 7:20
  *cis*, 12:13 *Hierosololymis*, 13:7 *iuuenes* (sing. sense), 21:19 *biennnii*, 35:14 *noctem* (1750 *ad noctem*).
- **Wording against 1750**: 3:8 *ædem sanctioris sanctuarii … quam* (1750 *aedis sanctius sanctuarium … quod*), 4:4
  *omnium partibus* (1750 *omnibus*), 18:34 *Sed simpliciter* (1750's OCR *similiter*), 28:15 *parum irarum* (1750
  *iratum*), 32:10 *qua tandem re freti* (1750 *qua re tandem re freti*), 33:19 *meis tot peccatis et vitiis* printed
  twice (1750 too). The printed text keeps 1738 throughout.
- **Omissions noticed against the Hebrew** (1738 and 1750 alike): 29:22 lacks the lambs; 30:24 *et primarii totidem*
  for the princes' 1,000 bullocks and 10,000 sheep.
