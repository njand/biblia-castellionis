# The Letter of Jeremiah and Baruch: fixes to the drafts (phase 2)

*2026-12-14.* Fixes to `text/draft/LJE.usfm` and `text/draft/BAR.usfm` before the verse readers start. Applied with
`python -m pipeline review apply data/review/epjer-bar-draft-fixes.md --write --all`. The printed texts (`text/orig/LJE.usfm`,
`BAR.usfm`) keep everything as 1738 prints it.

## 1. Castellio's marks dropped, their words kept (the Letter 33)

**Decision:** accept (Claude, 2026-12-14, under "Approved for now": Tobit's decision 92, applied to Judith, Wisdom and Sirach;
to confirm in the edition summary)

The Letter's one *L.* … *G.* pair (33, *sunt L. istorum numina G. lignea*) brackets words Castellio took from the Latin. The marks
go and the words stay, as in Tobit, Judith, Wisdom and Sirach; whether a note explains them (with the *G. L.* above the title) is
for the notes search. Baruch has no marks.

    **Apply:** `EpJer.1.33` la: `sunt L. istorum numina G. lignea` → `sunt istorum numina lignea`

## 2. Misprints and slips (the verse readers, checked by Claude)

**Decision:** accept (Claude, 2026-12-14, under "Approved for now")

1. **Bar 1:4** *audientibns* → *audientibus*: 1738's turned *u* (phase 1 reader 02; kept in the printed text, decision 58).
2. **Bar 5:1** *Exve* → *Exue*: 1738's drop capital prints *EXue* (`text/orig/BAR.usfm` *Exue*); the draft's u/v step read the
   capital's *V* as consonantal. *Exue* (put off), the imperative of *exuō*.
3. **EpJer 52** *praestatiores* → *praestantiores*: the photograph cuts the line after *præſta*; 1750 *præstantiores*
   (`epjer-orig-fixes.md` item 1, which proposes the same for the printed text).
4. **EpJer 43** *pendentes. inter* → *pendentes inter*: a point between two words of one clause, perhaps a speck (phase 1
   reader 01); 1750 none.

    **Apply:** `Bar.1.4` la: `audientibns` → `audientibus`
    **Apply:** `Bar.5.1` la: `Exve` → `Exue`
    **Apply:** `EpJer.1.52` la: `praestatiores` → `praestantiores`
    **Apply:** `EpJer.1.43` la: `pendentes. inter` → `pendentes inter`
