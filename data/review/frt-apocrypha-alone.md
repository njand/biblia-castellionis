# The front matter of the Apocrypha's own edition (2026-12-19)

The Apocrypha's PDF, EPUB and text (`castellio-libri-apocryphi`) are built with no book of either Testament, so
`text/FRT.usfm`'s `\zvt` and `\znt` both drop out and two sentences lose a word (found in the PDF audit of 2026-12-19):

- Ratiō hujus ēditiōnis: *item notās quibus verba ex addita indicāvit; ipsa verba retinuī.*
- Notæ, the row ᵃ: *ubi Castelliōnis ēditiōnēs ā textū discēdunt. Ubi sōla verba adnotantur, Castelliō aliter vertit*

The other three editions (whole Bible, Old, New) are right and are not changed by what follows: checked by building
all four prefaces from a draft copy (only the Apocrypha's differs from today's).

**Evidence for the words.** In the Apocrypha Castellio marked what he took from the Latin with *L.* … *G.* (the head
notes of Judith 1:1 "quæ autem amplius in Vulgātā invēnit, ea interseruit et litterā L notāvit", Wisdom 1:1, Sirach
1:1, the Letter of Jeremiah 1:1); Tobit, which he translated from the Hebrew, has both *G* and *L* (Tobit 1:0's note:
"quæ in Græcō aut Latīnō … invēnit nec in Hebræō erant, ea litterīs G et L notāvit"). So *ex Græcō aut Vulgātā*, the
words the ⸢ ⸣ row of the Notæ already uses. The notes compare Castellio with the Greek (*Græcē …*, 1 Esdras 1:38,
Judith 7:17, 2 Maccabees 4:40 and others), and the one note that gives the Greek words alone, 1 Esdras 5:52 (*Græcē
οὔπω ᾠκοδόμητο, ‘nōndum exstrūctum erat’*), is the case the second sentence describes: so *Græcō*, *Græca*. Every
word is already in the front matter with these macrons; nothing new was looked up. (4 Esdras, extant only in Latin,
has notes against the modern versions, not the Greek; the sentence does not claim every note is against the Greek.)

## 1. A marker for the Apocrypha alone

`pipeline/frontmatter.py`: a condition `\zaponly …\zaponly*`, kept only when the selection holds Apocrypha and no book
of either Testament (as `\zntonly` is for the New alone): `CONDITION` gains `aponly`, `flags()` gains
`"aponly": apoc and not vetus and not novum`, the docstring names it; tested in `test_frontmatter.py`.

**Decision:** accept (Nathan, 2026-12-19: "Apply as drafted"); applied the same day

## 2. Ratiō hujus ēditiōnis: the marks

Result in the Apocrypha's edition: *item notās quibus verba ex Græcō aut Vulgātā addita indicāvit; ipsa verba retinuī.*

`text/FRT.usfm` line 23: `\zboth  aut ex \zboth*\znt Vulgātā\znt* addita` →
`\zboth  aut ex \zboth*\znt Vulgātā\znt*\zaponly Græcō aut Vulgātā\zaponly* addita`

**Decision:** accept (Nathan, 2026-12-19: "Apply as drafted"); applied the same day

## 3. Notæ, ᵃ: the text the notes compare with

Result in the Apocrypha's edition: *Adnotātiōnēs īmā pāginā, ubi Castelliōnis ēditiōnēs ā textū Græcō discēdunt. Ubi
sōla verba Græca adnotantur, Castelliō aliter vertit, nec ejus verba mūtāvī.*

`text/FRT.usfm` line 31: `\znt Græcō\znt* discēdunt` → `\znt Græcō\znt*\zaponly Græcō\zaponly* discēdunt`, and
`\znt Græca\znt* adnotantur` → `\znt Græca\znt*\zaponly Græca\zaponly* adnotantur`

**Decision:** accept (Nathan, 2026-12-19: "Apply as drafted"); applied the same day
