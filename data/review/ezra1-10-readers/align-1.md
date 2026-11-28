# Ezra 1–10: aligner 1 (2026-11-27)

`data/versification/Ezra.draft.edits.tsv`: **62 edits**, all `approved` (decision 30): **31 split, 30 merge, 1
chapter**; no `opens`, `range` or `absent`.

Tested on scratch copies of `text/draft/EZR.usfm` and `text/orig/draft/EZR.usfm` (`versify Ezra --draft --to`): both
report *62 edits, 62 boundaries moved, 91 verses renumbered; checks passed (same words, KJV verse counts)*, and the
two renumbered copies divide every one of their 280 verses at the same word. **All ten chapters now have the KJV's
counts** (11, 70, 13, 24, 17, 22, 28, 36, 15, 44), and each renumbered verse was read beside its KJV verse.

## By chapter

- **1, 5, 9**: no edits; 1738's numbers are the KJV's.
- **2** (8 split, 8 merge): 17 (*A Jora*) and 25 (*Machmantini*) split; the Nethinims' list lines 47–51 are re-cut
  so each name lands on its KJV verse (Asna 50, Bacbuco 51, Baslutho 52, Barcomo 53, Nasia 54); 52+53, 54b+55, 57+58,
  60+61 joined. 1738's numbers are the KJV's again from 62.
- **3** (1+1): *rursumque multi … clamorem edebant,* joins 12; 13 begins at *ita ut hominum*.
- **4** (4+4): *Elamitae* joins 9's list; 15 begins at *ut librum … inspicias*; 16 (no numeral in 1738) at
  *Igitur hoc tibi*; 18–19 split at *meoque jussu*; 18+19 and 22+23 joined.
- **6** (1+1): 15 split at the main verb *egerunt Israelitae* (KJV 16); 16+17 joined (KJV 17).
- **7** (7+5): 1738's 7:1, the genealogy, split into KJV 1–5 at *Sellumum*, *Amariam*, *Zarajam*, *Abisuam*;
  2+3 = KJV 6; 5 split at *quum primo die* and 6 joined (KJV 9); 8+9 = KJV 11; 13 split at *sed etiam quidquid*
  (KJV 16); 18+19 = KJV 21 and 22 at *usque ad argenti*; 22+23 = KJV 25.
- **7/8** (chapter): 1738's 8:1–2 end ch. 7 as KJV 27–28 (8:1 split at *mihique regis*, 8:2 joined); the break moves
  to before 1738's 8:3 *Atque hi* (= KJV 8:1), its empty marker merged, as 2 Chr 10:2.
- **8** (6+6 more): 19+20 = KJV 17; 22 split at *et Hasabiam* (KJV 19); 25+26 = KJV 22; 27 split at *delegi ex*
  (KJV 24); 28 at *quibus argentum* (KJV 25); 29 at *idque in manum* (KJV 26); 30 at *crateres aureos* (KJV 27); 33 at
  *profecti ab Ahava* (KJV 31).
- **10** (3+3): *Et magnum populo ploratum edente,* joins 1 (as 2 Chr 5:6); *Atque ubi jurarunt,* joins 5; 15 split
  at *paruerunt exsules* (KJV 16), 16 joined. The name lists 18–44 are verse for verse as printed.

## Judgment calls

- **Left as Castellio divides** (one clause across two KJV verses, not separable):
  - 2:68/69: *fuere, | qui ad fanum … sua sponte conferrent pro viribus ad operis impensas*: KJV 68's "offered freely
    … to set it up" and 69's "They gave after their ability" are one relative clause.
  - 4:9: *Exemplar epistolae, quam tum ad eum miserunt*, KJV 11's "This is the copy of the letter", brought forward
    by Castellio as the head of 9's list; stays in 9.
  - 7:1: *ad Aharonem pontificem* (KJV 5's "the son of Aaron the chief priest") stands at the head of the genealogy
    in 7:1.
  - 8:32: KJV 31's end "the hand of our God was upon us, and he delivered us…" is *a Deo nostro adjuti, … defensi,*
    inside 1738's *Eo postquam … pervenimus* clause (KJV 32); stays in 32.
  - Introductions at a verse's end, as in 2 Chronicles: 1:8 *quorum quidem numerus hic est:* (KJV 9's "And this is
    the number of them"), 5:6 *miserunt scriptum in hanc sententiam:* (KJV 7a), 5:14 *ei imperavit,* (KJV 15 "And
    said unto him"), 9:5 *ita dicebam:* (KJV 6 "And said").
- **Splits inside one Latin sentence** (the KJV verse's words stand clear, so its start decides): 7:1 into five
  (the genealogy's names onto KJV 1–5), 7:5 at the *quum* clause (KJV 9), 7:13 at *sed etiam* (KJV 16), 8:1 at
  *mihique regis* (KJV 7:28), 8:29 at *idque in manum* (KJV 26), 4:14 at *ut librum* (KJV 15), 3:13 at *ita ut
  hominum*, 6:15 at *egerunt*, 10:15 at *paruerunt exsules*.
- **No `absent`, no `opens`.** One **`chapter`**: Ezra 8:3 *Atque hi* (the break before 1738's 8:1 moves there).
