# Mark in the printed text: misreadings found by the final audit

*2026-12-09.* The final audit's readers (`data/review/audit/Mark/r1–r6`) listed three words in `text/orig/MRK.usfm`
that the 1573 OCR misread. Each is checked here on the 1573 page image (MDZ bsb10141277, canvas and pixel box given),
and a fourth was found while checking: 2:1, where the drop capital was read the same way as at 3:1. The edited text
(`text/MRK.usfm`) already has the right words, so only the printed text changes. Once accepted, apply with
`python -m pipeline review apply data/review/mark-orig-fixes.md --to text/orig/MRK.usfm --write`.

Checked and left alone: 7:10 and 3:29 *maledixerit* (1573 prints one word; the edited *male dīxerit* is the
edition's spelling, used in every book), 8:34 *sibimetipsi* (edited *sibimet ipsī*) and 14:5 *plusquam* (edited
*plūs quam*), which are word divisions; 8:1 *Per dies*, which matches the page text and the edited text; 5:3
*vincere* in 1573 and 1726 against *vincire* in the other printings (a misprint that the edited *vincīre* already
corrects; the printed text keeps it, decision 58). Drop-capital openings are written as the approved text already
writes 4:1 *Rursus* and 5:1 *Venerunt*: an initial capital, the rest in lower case.

**Decision:** accept (Nathan, 2026-12-11, ruling 10 on the NT audit: "Apply the recommendations")

1. **Mark 1:12** *Statiinque* → *Statimque*: canvas 775, box 344,2981–492,3036, printed *Statimq;* (the *q;*
   spelled *que*, as elsewhere in the printed text, e.g. 1:5 *eumque*). OCR read *m* as *in*.
    **Apply:** `Mark.1.12` la: `Statiinque` → `Statimque`
2. **Mark 2:1** *cùm autem* → *Cum autem*: canvas 776, near 150,920, printed with a drop capital *C* and *Vm*,
   with no accent. The OCR lost the initial and added the grave accent.
    **Apply:** `Mark.2.1` la: `cùm autem rursus post` → `Cum autem rursus post`
3. **Mark 3:1** *ingressus, est)* → *Ingressus est*: canvas 776, near 100,2960, printed *INgressus est autem
   rursus in collegiu[m]* (drop capital *I*). The OCR's comma and parenthesis are not on the page.
    **Apply:** `Mark.3.1` la: `ingressus, est) autem` → `Ingressus est autem`
4. **Mark 4:40** *habeatiss* → *habeatis?*: canvas 778, box 1563,632–1734,680, printed *habeatis?* at the column's
   edge. The OCR read the question mark as *s*.
    **Apply:** `Mark.4.40` la: `non habeatiss` → `non habeatis?`
