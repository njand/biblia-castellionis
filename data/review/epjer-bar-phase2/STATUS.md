# The Letter of Jeremiah and Baruch, phase 2: status (every call)

*2026-12-14.* After the printed texts' approval (decision 113).

- **Code**: `parallel.aligned` reads the Letter from a text's own `EpJer.tsv` (Brenton, parsed now that `books.py` has
  `EpJer`) or its `Bar.tsv` chapter 6 (the Vulgate, the WEB; `parallel.CHAPTER_OF`), and drops chapter 6 from their Baruch.
- **Maps** (`maps.md`, maps reader): the Vulgate (31 Letter rows, 11 Baruch), the Greek (30, 11), the WEB (32, 10; its assumed
  KJV row replaced). Left out: the Greek's and the WEB's Letter 1, the heading 1738 prints as the title. Claude kept the rule
  (a verse goes where its content begins): the Letter 6 (the Vulgate) and Baruch 2:5 (all three) get no source text of their own.
- **Draft fixes** (`../epjer-bar-draft-fixes.md`): §1 the Letter's *L.* … *G.* pair at 33 dropped (decision 92); §2 Bar 1:4
  *audientibus*, 5:1 *Exue* (the draft's u/v step read the drop capital *EXue* as *Exve*), EpJer 52 *praestantiores*, EpJer 43
  the stray point.
- **Printed-text fix proposed** (`../epjer-orig-fixes.md` item 1): EpJer 52 *præstantiores*; the photograph cuts the line after
  *præſta* (Claude, leaf 940 cropped), 1750 *præstantiores*. Read lines corrected (`EpJer1.tsv` 940/1/24 *præstan-*).
- **Rule row** (decision 30 under decision 37): *intelligi → intellegi* (EpJer 41).
- **Verse readers** (`r1.md` the Letter, `r2.md` Baruch): 194 layout rows, 56 forms rows; merged, previews rebuilt.
  - r1: 13 paragraphs, each closed by the Letter's refrain, three opening inside a verse (15, 20, 54) where the refrain's *ne
    timete* heads the next verse (the Greek's sections the same); 6 quoted; 58 a paragraph of its own; *quum* lower case after
    *dii?* (28, 34, 45), as the settled books; commas at 5, 8, 47, 57.
  - r2: prose; 1:10–14 the letter from Babylon quoted (1:10's full stop → colon), closed at 1:14 *dicetis:”*; the prayer
    1:15–3:8 quoted, the Lord's words nested (2:21–23, 2:29–35); Jerusalem's speech 4:9b–29 quoted (4:19–20 feminine); 4:30–5:9
    unquoted; 21 paragraphs (the WEB's 2:27 moved to 2:24, one added at 3:30); 3:24 exclamations; 5:4 *nōmine: Pāx …*. Names:
    *Agārēnī* (1738 without *H*), *Balthasaris*, *Maasiæ*/*Asadiæ* unmarked as *Neriæ*, *Salōmī*, *Sībān*. 4:30 *Bono es animo*
    kept (the imperative *es*). 3:9–4:4 and 4:30–5:9 might read as verse (for Nathan).
- **The drop-capital slip** (*EXue* → *Exve*) looked for in the settled books (Claude, a grep for v before a consonant in `text/*.usfm`): none found.
- Proofreader p1 (14 forms rows, recommendations accepted); rule rows *appellāmus*, *adēmptus*, *sūmptam*; *pudefīent* kept unverified. Notes reader: five notes (all check ok), `docs/editions.md` 1554/1573 section. Summary `../epjer1-bar1-5-edition.md`.

## Settled (2026-12-14, decision 114)

Nathan: "Yes, as recommended". Notes 1–5 applied to the previews; titles `\mt1 Jēremīæ Epistola` and `\mt1 Bārūchus` (with `\h`,
`\toc1`, `\toc2`); `epjer-orig-fixes.md` item 1 applied to `text/orig/LJE.usfm`; the previews copied to `text/LJE.usfm` and
`text/BAR.usfm`, the drafts and previews removed; `gold EpJer Bar` (58 and 136 verses); ledger EpJer.1 and Bar.1–5 settled.
