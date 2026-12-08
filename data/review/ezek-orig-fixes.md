# Ezekiel in the printed text: readings corrected after its approval

*2026-12-08.* Found in phase 2 (verse readers, notes reader and proofreaders p1–p4) after the printed text was approved for now (2026-12-08). Each is a
misreading of the page (a line-end split read as two words, a catchword read into the text, a long *ſ* read as *f*, a filled *c* read as *e*, a *ct* ligature
read as *c*), seen by the proofreader named on the page image, and 1573 agrees where it is named. The read lines are corrected with it
(`data/witnesses/read-1738/Ezek1-48.tsv`, rebuilt by `ezek1-48-readers/merge.py` `FIXES`) and the draft is rebuilt from them, so the two texts do not drift
apart. Printer's misprints stay as printed in `text/orig/` (decision 58): 11:2 *consilum*, 15:2 *ramoEs*, 18:9 *exmeis*, 18:30 *prosuis*, 18:31
*peccacommisistis*, 18:32 *reucate*, 41:1 *cubi orum*, 41:3 *cubi is*, 27:22 *Romani*, 39:15 *vallae*; the edition reads their words
(`ezek1-48-draft-fixes.md`). To apply once accepted: `python -m pipeline review apply data/review/ezek-orig-fixes.md --to text/orig/EZK.usfm --write`.

**Decision:** accept all (Nathan, 2026-12-08, "Apply your recommendations").

1. **Ezek 5:1** *truti na* → *trutina*: leaf 949, column 0, lines 6–7, *truti-* / *na,* (a line-end split; proofreader p1).
    **Apply:** `Ezek.5.1` la: `sumta truti na,` → `sumta trutina,`
2. **Ezek 7:15** *Forisarma* → *Foris arma*: leaf 950, column 1, lines 91–92, *Fo-* / *ris arma,* with a word space (proofreader p1).
    **Apply:** `Ezek.7.15` la: `Forisarma,` → `Foris arma,`
3. **Ezek 15:2** *arbo rum* → *arborum*: leaf 957, column 1, lines 88–89, *arbo-* / *rum* (proofreader p2).
    **Apply:** `Ezek.15.2` la: `in arbo rum silua?` → `in arborum silua?`
4. **Ezek 16:32** *fimilis* → *similis*: leaf 959, column 0, line 62, *ſi-* / *milis* (long *ſ*; proofreader p2).
    **Apply:** `Ezek.16.32` la: `meretricis fimilis es,` → `meretricis similis es,`
5. **Ezek 16:51** *infontes* → *insontes*: leaf 960, column 0, line 14, *inſontes* (proofreader p2; 1573 agrees).
    **Apply:** `Ezek.16.51` la: `tuas sorores, infontes reddideris.` → `tuas sorores, insontes reddideris.`
6. **Ezek 20:35** *solitulitudinem* → *solitudinem*: leaf 964's column 1 ends *so-* / *litu-*, and *litu-* is the catchword of leaf 965 (proofreader p2).
    **Apply:** `Ezek.20.35` la: `populorum solitulitudinem perducam,` → `populorum solitudinem perducam,`
7. **Ezek 21:12** *gla. gladius* → *gladius*: *gla.* is the catchword at the foot of leaf 965, column 1 (proofreader p2).
    **Apply:** `Ezek.21.12` la: `Gladius, gla. gladius et acutus` → `Gladius, gladius et acutus`
8. **Ezek 28:14** *facro* → *sacro*: leaf 974, column 1, lines 59–60, *ſa-* / *cro* (long *ſ*; reader r5 and the notes reader).
    **Apply:** `Ezek.28.14` la: `in facro Dei monte` → `in sacro Dei monte`
9. **Ezek 36:19** *dissipati* → *dissipaui*: leaf 983, column 1, line 61; the page and 1573 both show the *-ui* perfect (*dissipāvī*, "I scattered them"; proofreader p3).
    **Apply:** `Ezek.36.19` la: `atque terras dissipati.` → `atque terras dissipaui.`
10. **Ezek 39:27** *conspecu* → *conspectu*: leaf 987, column 1, line 98, the *ct* ligature (proofreader p4; 1573 *conspectu*).
    **Apply:** `Ezek.39.27` la: `gentium conspecu,` → `gentium conspectu,`
11. **Ezek 41:7** *eircuitus* → *circuitus*: leaf 990, column 0, line 51, a filled *c* (proofreader p4; 1573 *circuitus*).
    **Apply:** `Ezek.41.7` la: `maioris eircuitus:` → `maioris circuitus:`
12. **Ezek 45:1** *fortiemini* → *sortiemini*: leaf 994, column 1, line 81, no crossbar, like *ſacrum* beside it (reader r9 at 2x; the notes reader agrees). The sense is "you shall allot".
    **Apply:** `Ezek.45.1` la: `patrimonium fortiemini,` → `patrimonium sortiemini,`
