# Why the edition has 3 and 4 Esdras but no 1 and 2 (2026-12-18)

*Proposal for Nathan, on his question of 2026-12-18 ("Do you think we need to do anything to justify having 3 and 4
Ezra without 2? What does the KJV do?").*

## The problem

Castellio follows the Vulgate's count of four books of Esdras: I = Ezra, II = Nehemiah, III = the Greek Esdras, IV =
the Latin apocalypse. 1738 prints them so: *ESDRAE LIBER I.* and *ESDRAE LIBER II.* for Ezra and Nehemiah (`text/orig/EZR.usfm`,
`NEH.usfm`, as the pages print them), *ESDRAE LIBER III.* and *ESDRAE LIBER IIII.* for the other two. 1554 does the
same: its *ESDRAE LIBER II* begins Nehemiah (canvas 265, hOCR; `docs/editions.md`, Ezra in 1554 and 1573). The
edited text names the first two *Esdrās* and *Nehemīās* (`text/EZR.usfm`, `text/NEH.usfm`) and keeps *Esdræ Liber
Tertius* and *Quārtus* for the others. So a reader sees a third and fourth book with no first or second.

The King James Version (after the Geneva Bible of 1560) renumbers instead. Ezra and Nehemiah go only by those names, and
the Vulgate's III and IV become its Apocrypha's 1 and 2 Esdras. Its 2 Esdras takes in the same sixteen chapters as
Castellio's IV, including chapters 1–2 and 15–16.

Renaming the two books to the KJV's numbers (*Esdræ Prior*, *Posterior*) would go against Castellio's own titles and
1738's running heads. It would also go against the Latin citations, which the edition already gives as `3Esd` and
`4Esd` (`pipeline/publish.py`, `CITATION`). So the proposal keeps the titles and explains them.

## 1. One sentence in the *Ratiō*

`text/FRT.usfm`, at the end of the `\zapoc` sentences on the Apocrypha's order (decision 152), so it is printed only
in an edition that has the Apocrypha:

> old: `quod ejus auctōrem vātem dūceret.\zapoc*` (Malachi's name has since become *Malāchīās* in the edition; the sentence before keeps up with it)
>
> new: `quod ejus auctōrem vātem dūceret. Esdrās et Nehemīās apud Castelliōnem, ut in Vulgātā, Esdræ librī prīmus et secundus īnscrībuntur; itaque quī inter apocryphōs sunt tertius et quārtus dīcuntur, quōs Biblia Anglica prīmum et secundum appellant.\zapoc*`

In English: "Ezra and Nehemiah are titled in Castellio, as in the Vulgate, the first and second books of Esdras; so
those among the Apocrypha are called the third and fourth, which the English Bible calls the first and second."

Macrons: `python -m pipeline latin macron-check` on the sentence found nothing to check. Its three unknown words
are the edition's own forms: *Castelliōnem* is used in the front matter already, *Esdræ* is the books' titles, and
*Nehemīās* is Nehemiah's title (`text/NEH.usfm`). Spot-checked with `latin macron`: *īnscrībuntur*, *apocryphōs*,
*quārtus*, *appellant*.

On acceptance, Claude also updates `docs/front-matter.md` (the Latin quoted there, its English translation, and the
"Decided" entry on the Apocrypha), and checks that `test_frontmatter` passes.

**Decision:** accept (Nathan, 2026-12-18, "Yes, add it"); applied 2026-12-18

## 2. A note under the titles (not recommended)

The site and EPUB could add a line under each title, such as *(Biblia Anglica: 1 Esdras)*. The front-matter sentence
covers this, and none of the edition's other titles carries such a line (Samuel and Kings are named as the Nova
Vulgata names them, without one). So it isn't proposed. Say if you want it.

**Decision:** not wanted (the sentence alone)
