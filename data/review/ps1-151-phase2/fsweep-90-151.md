# Psalms 90–151: every *f* word against 1573 (ſ read as f?)

*2026-12-02. Done (all of 90–151, titles and Psalm 151's notice included). Scripts in the scratchpad `fsweep90/`
(`sweep.py`, `align.py`, `show.py` adapted from `fsweep/`; `vocab.py`, `rev.py`, `crop.py`, `pair.py` added).*

**Checked:** 471 words containing *f* in `text/orig/PSA.usfm`, Psalms 90–151 (343 distinct forms; titles `\d` and
Psalm 151's notice included). Each was set against 1573's hOCR (canvases 403–428) at the same place, anchored on the
words either side (404 found that way; the other 67, where the hOCR splits or garbles the neighbours, judged on sense
and by searching 1573's stream by hand). Three further passes:
- every distinct form with *s* put for each *f* in turn, looked up in every word of `text/*.usfm` and
  `text/orig/*.usfm`; the 22 forms whose *s*-variant is a real word were read in their verse (below);
- the reverse: every word of 1573's hOCR (canvases 403–428) with ſ or s, turned to *f*, looked up among 1738's
  *f*-words (`rev.py`): this found 119:88 *conſerua* and 142:5 *ſortem*;
- every distinct form read for sense with *s* in place of every *f*.

1573's OCR reads its own ſ as f most of the time (*fuum*, *fumus* for *sumus*), so its *f* proves nothing; its ſ
does. Wikisource's `Ps.tsv` stops at 20:10, so it is no witness here.

## Suspects

| Verse | Read line (`Ps1-150.tsv`) | 1573 (hOCR) | 1738 page | Verdict |
|---|---|---|---|---|
| 119:88 | leaf 705 col. 1 l. 110 *desero. #88 Pro tua clementia confer-* / l. 111 *ua me, et oris tui oraculo parebo.* | *conſerua me* (canvas 417) | leaf 705: *conſer-*: the nub on the left only, no bar to the right, the same letter as *deſero* at the start of the same line; *ficiunt* the line above has the barred fi | **misread** (new): *conserua* "preserve me" (KJV "quicken me"); *conferua* is no verb. Read line, `text/orig/PSA.usfm` 119:88 and the draft to correct |
| 142:5 | leaf 714 col. 1 l. 56 *ciam, te meam adpello fortem in* | *fortem* (canvas 423; OCR f for ſ), but *ſortem* elsewhere in 1573 (canvases 410, 419) | leaf 714: *ſortem*: a small nub on the left, nothing past the stem on the right; compare *fidu-* the line above, whose fi bar runs right into the *i*. Soft scan | **misread** (r22's finding, seen again here); *sortem* "portion" (KJV "my portion") |
| 144:10 | leaf 715 col. 0 l. 50 *dem tuum a noxio adferas gladio.* | *aſſeras* (canvas 423) | leaf 715: *adſeras*, the same letter as *ſalutem* the line above; in *falſilo-* (144:11, two lines down) the first f is barred and the ſ is not | **misread** (r22's finding, seen again here) |
| 101:6, 126:6 | *ferens* | *ferens* (canvas 409, 419) | not looked at | **f**: *in oculis ferens*, *semen ferens*, *manipulos ferens* (bearing); *serens* (1573's Proverbs 6:14) makes no sense here |
| 102:3 | *fumus* | *fumus* (canvas 409) | not looked at | **f**: *quasi fumus evanescit* (smoke) |
| 104:20 | *fit nox* | *fit nox* (canvas 410) | not looked at | **f**: "it becomes night" |
| 108:12 | *Fer nobis auxilium* | *Fer* (canvas 413) | not looked at | **f** |
| 105:24 | *fecundauit* | *fœcundauit* (canvas 410) | not looked at | **f**: "made fruitful" (KJV "increased"); also 107:38 *fecundans*, 132:15 *fecundabo*, 128:3 *fœcundæ* |

The other forms whose *s*-variant is a word all read rightly with *f*: 90:9 *finimus* (annos), 101:5 *feram*,
104:10 *fontes*, 104:32 *fumant*, 113:7 *fimo*, 114:3 *fugit*, 114:8 *fontem*, 119:28 *ferunt*, 119:41, 107, 124
*fert* (*vt fert … promissum*, 1573 the same), 119:29, 128 *falsam*, 119:78 *falso*, 119:87 *Fere*, 119:96 *finem*,
119:117 *Fulci*, 127:4 *fortis*, 136:12 *Forti*, 138:2 *fanum*, 143:7 *fiam*; 141:2 *pro ferto vespertino* (*fertum*,
the sacrificial cake; 1573 *ferto*, canvas 422).

**Every *adf-* word** (afficere, affligere, adesse, affulgere; none is *adserere* but 144:10): 136:10 *adfecit*
(1573 *affecit*), 146:7 *adfectis* (*affectis*), 106:4 *adfice* (*af-fice*), 119:17 *Adfice* (*Affice*; r18 saw it
barred), 109:5 *adficior* (*afficior*), 102:8 *adficiunt* (*afficiunt*), 116:6 *adflictum* (*afflictum*), 102:23
*adfligentem* (*affli-gentem*), 90:15 *adfligis* (*affligis*), 94:5 *adfligunt* (*affligunt*), 124:1–2 *adfuisset*
(*adfuiſſet*), 94:1 *adfulge* (*affulge*; r14 saw it barred), and 144:10 *adferas* (*aſſeras*): misread, above.

## 119:83's footnote d)

Leaf 705, foot of the page (seen at 3.5× and 8×): *d) arco et conta-* / *tabesco.* The hyphen falls after *conta*, and
the next line begins *tabesco*: 1738 prints the doubled *ta* (*conta-tabesco*), so the read line's *contatabesco* is
the page. The third letter of *arco* looks open like a *c* (no closed eye, against the *e* of *et* beside it), but the
footnote type is small and smudged at this scan: *arco* as printed is likely, not certain. 1573 has *areo, &
contabesco*; both are 1738's misprints, kept in the printed text (decision 58), for the notes reader if the note is
used.

## Psalm 151 in 1573

1573 prints it (canvas 425) straight after Psalm 150's *Haleluia.*, with no *PSAL.* heading in the OCR: the notice
*Hactenus ex Hebræo. Quod sequitur carmen, apud Græcos extat, extra centum quinquaginta carminum numerum, Dauidi
ascribitur, cum singulari certamine cum Golia pugnaßet.*, then verses 1–7 numbered, then *SOLOMONIS PROVERBIA*. Not
printed apart. Its *f*-words (151:1 *fratrum*, *familiæ*, *infimus*; 151:2 *feci*; 151:5 *fratres*, *forent*) are
all f (1573 the same). 1573's notice has no *et* before *Dauidi* where `text/orig/PSA.usfm` has *et Dauidi
adscribitur*; leaf 717 was not looked at for this.

## Noticed on the way

- Leaf 714 col. 0 (Psalm 141): the column's first 29 lines (141:1–10) are numbered 900–928 in `Ps1-150.tsv`, the range
  the file otherwise uses for footnotes (`% …`); about 80 more such non-footnote lines numbered 900+ stand on other
  leaves (713, 698, 661, 659, 704, 686 …). The printed text has the verses, so the builders read them; whoever owns the read lines may want to know.
- 119:88's voted OCR (`Ps1-150.voted.tsv` 705/1/110) has *dementia* for *clementia*; the read line is right.
- Nothing else on the lines viewed (705 col. 1 ll. 107–111 and its footnotes, 714 col. 1 ll. 55–57, 715 col. 0
  ll. 47–53) differs from the read lines.
