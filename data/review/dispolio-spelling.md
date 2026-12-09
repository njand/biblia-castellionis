# *dispoliō*: 1738's *disspoli-* in four Minor Prophets

*2026-12-09.* 1738 prints the verb with a double *s* in Hosea 7:1 *disspoliant*, Micah 3:3 *disspoliatis*, Habakkuk 2:8 *disspolias* and Zechariah 2:8 *disspoliarunt*
(Habakkuk 2:8's *dispoliabunt*, beside it, has one *s*). Each was kept as the draft's word while the books were read, to be decided together (`hos1-14-edition.md`,
`mic1-7-edition.md`, `hab1-3-edition.md`, `zech1-14-transcription.md` item 8). The evidence:
- Gaffiot heads the verb *dispŏlĭō* (no *disspolio*); the edition takes Gaffiot's spelling (decision 42's practice).
- 1573 prints a single *s* in each place it was checked: Hosea 7:1 *dispoliant* (`hos1-14-edition.md`), Micah 3:3 *di-/spoliatis* (canvas 629, proofreader p1), Habakkuk 2:8
  *dispolias* (canvas 633, proofreader p1); 1750 *dispolias* (Habakkuk) and *dispoliarunt* (Zechariah, reader 01). Castellio's settled Luke 10:30 is *dispoliārunt*.
- 1738's *ss* is the printer's (it prints *disspergentur* in Zechariah 13:7 too, corrected in `zech-draft-fixes.md`).

The printed texts (`text/orig/`) keep 1738's *ss*. To apply the settled books' items: `python -m pipeline review apply data/review/dispolio-spelling.md --write`, then
`python -m pipeline gold Hos Mic Hab`. Zechariah is still a draft: the rule below respells it when `propose` runs.

**Decision:** accept (Claude, 2026-12-09, under Nathan's standing order of 2026-12-09).

1. **The rule**: `disspoli` → `dispoli`, stem, approved, added to `data/rules/orthography.tsv` the same day.
2. **Hosea 7:1** *disspoliant* → *dispoliant*.
    **Apply:** `Hos.7.1` la: `disspoliant` → `dispoliant`
3. **Micah 3:3** *disspoliātīs* → *dispoliātīs*.
    **Apply:** `Mic.3.3` la: `disspoliātīs` → `dispoliātīs`
4. **Habakkuk 2:8** *disspoliās* → *dispoliās*.
    **Apply:** `Hab.2.8` la: `disspoliās` → `dispoliās`
