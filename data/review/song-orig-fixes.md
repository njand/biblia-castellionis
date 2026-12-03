# The Song of Songs in the printed text: two readings corrected after its approval

*2026-12-03.* Found in phase 2 (1:13 by proofreader p1, `song1-8-phase2/p1.md`; 8:7 its doubt, settled by Claude),
after the printed text was approved for now (2026-12-03). Each was seen by Claude on the page image. The read lines are
corrected with it (`data/witnesses/read-1738/partial/fix.py`, `Song1-8.tsv`), and so is the draft (rebuilt from them and
versified again: only these two words changed). Claude then swept every *f*-word of the read lines whose *s*-form is a
known word: the others are *fe-/minæ*, *fi-/cus*, *Fe-/morum*, *fumi* and *fortissimis*, all *f* rightly. To apply once
accepted: `python -m pipeline review apply data/review/song-orig-fixes.md --to text/orig/SNG.usfm --write`.

**Decision:** accept all (Nathan, 2026-12-03, "Yes, as recommended", `song1-8-edition.md` point 4); applied to `text/orig/SNG.usfm`

1. **Song 1:13** *fertum* → *sertum*: leaf 751, column 1, line 75, *Myrrheum ſertum eſt mihi meus a-* (seen by Claude at
   2.2×): the letter has its nub on the left only and no crossbar to the right, the same shape as the *ſ* of *eſt* beside
   it; the phase-1 reader read it as *f*. 1573's hOCR reads *ſertuin* (proofreader p1), Wikisource *sertum*; "a garland
   of myrrh" (KJV "a bundle of myrrh"), where *fertum* (a sacrificial cake) makes no sense.
    **Apply:** `Song.1.13` la: `Myrrheum fertum est` → `Myrrheum sertum est`
2. **Song 8:7** *fit* → *sit*: leaf 755, column 1, line 43, *men y deſpectui ſit. Eſt nobis par-* (seen by Claude at 2.4×):
   the same *ſ* as *deſpectui*'s and *Eſt*'s on the line, no crossbar. Wikisource *sit*; the sense wants the subjunctive
   after *adeo vt si quis … impendat, tamen … sit*. Proofreader p1 had read a crossed *f*, less clearly than at 1:13,
   and 1573's hOCR has *fit* (an OCR reading, not seen on 1573's page).
    **Apply:** `Song.8.7` la: `tamen despectui fit.` → `tamen despectui sit.`
