# Isaiah in the printed text: readings corrected after its approval

*2026-12-04.* Found in phase 2 after the printed text was approved for now (2026-12-04). Each was seen by Claude on the
page image. The read lines are corrected with it (`data/witnesses/read-1738/Isa1-66.tsv`, and the `read` column of
`Isa1-66.corrections.tsv`), and so is the draft (`text/draft/ISA.usfm`, the one word edited in place rather than
rebuilt, so that `isa1-66-draft-fixes.md` §1 stands). To apply once accepted: `python -m pipeline review apply
data/review/isa-orig-fixes.md --to text/orig/ISA.usfm --write`.

**Decision:** accept all (Nathan, 2026-12-04, "apply your recommendations"; recorded in `isa1-66-edition.md`); applied to `text/orig/ISA.usfm`

1. **Isa 10:14** *tridente* → *stridente*: leaf 827, column 0, line 37, *ſtridente roſtro. Securimne glo-* (seen by
   Claude at 3×). The line's first letters are the *ſt* ligature, the same shape as in *roſtro* beside it, with the long
   *ſ* half in the gutter's shadow. The phase-1 readers read *tridente*. Verse reader r2 found it: 1573 prints *ſtridente*
   (`isa1-66-phase2/r2.md`). The sense is "chirping" (KJV "peeped"); a "trident beak" makes none.
    **Apply:** `Isa.10.14` la: `vel aperto tridente rostro.` → `vel aperto stridente rostro.`
2. **Isa 27:8** *deferendo* → *deserendo*: leaf 840, column 1, line 75, *modice deſerendo obiurgabis, ſo-* (seen by Claude
   at 3×). The letter has its nub on the left only and no crossbar, the same shape as the *ſ* of *ſo-* at the line's end.
   The phase-1 readers and the OCR read *f*. Verse reader r5 found it: 1573 prints *deſerendo* (canvas 498, column 0,
   line 46, seen on the page; `isa1-66-phase2/r5.md`). The sense is "in sending her away" (KJV "when it shooteth
   forth", the BSB "by exile").
    **Apply:** `Isa.27.8` la: `modice deferendo obiurgabis` → `modice deserendo obiurgabis`
3. **Isa 33:14** *fontes* → *sontes*: leaf 846, column 0, line 23, *uent in Sione ſontes: inuadit pa-* (seen by Claude at
   2.5×; verse reader r6 at 5×). The letter's spur is on the left of the stem only; the *f* of *fortitudinem* on the line
   above has its bar right across. Verse reader r6 found it: 1573's hOCR has *ſontes* (canvas 501, `isa1-66-phase2/r6.md`).
   The sense is "the guilty" (KJV and BSB "sinners"), parallel to *impuros*; "springs" makes none. The ſ/f sweep (STATUS)
   had passed it, *fontes* being a word.
    **Apply:** `Isa.33.14` la: `Pauent in Sione fontes:` → `Pauent in Sione sontes:`
4. **Isa 42:22** *adferente* → *adserente*: leaf 854, column 1, line 58, *aut adſerente. Quis veſtrum hæ* (seen by Claude
   at 2.5×; verse reader r8 at 3×). The letter has its spur on the left only, the same shape as the *ſ* of *ſunt* on the
   line above; *defenden-* there has a barred *f*. 1573's hOCR has *aſſerente* (verse reader r8, `isa1-66-phase2/r8.md`).
   The sense is "with none to claim them back" (KJV "none saith, Restore"), beside *nullo defendente*. The ſ/f sweep had
   missed it: *adserente* is in no settled text.
    **Apply:** `Isa.42.22` la: `nullo defendente aut adferente.` → `nullo defendente aut adserente.`
