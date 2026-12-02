# Psalms 42–72 on the KJV's numbering (aligner 2, 2026-12-02)

49 rows appended to `data/versification/Ps.draft.edits.tsv` after aligner 1's 76 (all `approved`, decision 30's
standing rule), in book order, the file saved after each group of psalms (42–47, 48–52, 53–57, 58–61, 62–67, 68,
69–72). Tested on fresh copies of `text/draft/PSA.usfm` and `text/orig/draft/PSA.usfm` in
`%TEMP%\claude\ps-align-2\` with `python -m pipeline versify Ps --draft --to …`: both copies give the same report
(125 edits, 125 boundaries moved, 664 verses renumbered) and no count problem in Ps 1–72 (the first failure is Ps 75,
for the next aligner). In both renumbered copies every psalm's verse 0 is its title alone and verse 1 is the KJV's
verse 1 (43 has no title), and every verse of 42–72 was read against its KJV verse.

## The edits, by op

- **title** (29): a title numbered 1 alone (Hebrew numbering): 42, 44, 45, 46, 47, 48, 49, 51, 52, 53, 54, 55, 56,
  57, 58, 59, 60, 61, 62, 63, 64, 65, 67, 68, 69, 70; a title numbered 1 with the psalm's opening, after a `split` at
  the drop-capital word: 50 (*DEus deorum*), 66 (*SOnate Deum*), 72 (*DEus, iura*). 51, 52, 54 and 60, whose long
  titles the Hebrew numbers 1–2, have one number for the title in 1738 (its verse 2 is the KJV's 1), so a `title` row
  alone serves; 53 likewise.
- **split** (12): those 3 openings, and inside psalms 48:5 (KJV 4|5, at *simul ac urbem*), 52:7 (6|7, *en hominem*),
  54:5 (4|5, *malumque rependat*), 54:6 (KJV 5's end | 6, *ego ultro*), 55:6 (5|6, *ut ita loquar*), 58:5 (4|5,
  *ne magi vocem*), 60:5 (4|5, *ut evadant*), 60:9 (9|10, *quum tu nos*), 72:20 (KJV 19's end | 20, *Hactenus
  precationes*).
- **merge** (8): 54:6 and 72:20 (each a fragment rejoining the verse it ends, after its split); 42:7, 42:12, 42:15,
  43:6, 59:6, 68:33 (two of 1738's verses making one KJV verse).
- No `absent`, `range`, `chapter` or `opens`.

## The psalms that now match

All of 42–72 have the KJV's count, with titles as verse 0. Untouched: 71 (title unnumbered, `\v 0` already, in step).
43 has no title and needed only its merge. Only a title row: 44–47, 49, 51, 53, 56, 57, 61–65, 67, 69, 70.

## Judgment calls

- **42 and 43, the refrain**: 1738 numbers each half of the refrain (*Quid te abjicis/dejicis, anime mi …* | *spem
  habe in Deo …*) as a verse, at 42:6–7, 42:14–15 and 43:5–6; each pair is one KJV verse (42:5, 42:11, 43:5), merged.
  42:11–12 (*Nunc mihi sic ad Deum rupem meam conquerendum est: | cur ita mei immemor es? …*) is KJV 9, merged.
- **48:5**: one sentence (*Nam quum reges congregati simul processissent, simul ac urbem viderunt, attoniti,
  perturbati, trepidi,*) over KJV 4 and 5; split at its second clause *simul ac urbem*, which stands clear. Reader 08
  wondered whether 1738's numeral 6 stands at *simul ac vrbem* or at *tremore*; either way the KJV's starts are now
  *Nam quum reges* (4), *simul ac urbem* (5), *tremore correpti* (6).
- **54:4–6**: *malumque rependat meis adversariis* (KJV 5's first half) is the second verb of the relative clause
  *qui mihi vitam sustentet, malumque rependat …*; split there, as its words stand clear, and *Eos tu, Jova, pro tua
  fide disperde:* (KJV 5's second half, under 1738's 6) joined to it. 1738's 7 (*qui me ex omnibus rebus adversis …*,
  KJV 7) continues the sentence begun at *ego ultro* (KJV 6): Castellio's division kept.
- **55:6**: KJV 6's 'And I said' is Castellio's result clause *ut ita loquar:* after *et horror tantus obruit,*
  (KJV 5); split at *ut ita loquar*, so the dove's wish stays with its lead-in.
- **59:4–5**: KJV 5 opens with the vocative 'Thou therefore, O LORD God of hosts, the God of Israel, awake'. Castellio
  closes his 6 with *Jova Deus armipotens.* as the address of *adspice* (its full stop after it) and begins his 7 with
  *Deus Israelitarum, expergiscere*. The vocative is left in Castellio's sentence: 1738's 5–6 are merged as KJV 4,
  and its 7 is KJV 5 (reader 09 had 6 = 4b–5a).
- **60:5**: *Praesta tui metuentibus signum, ad arcus effugiendos,* | *ut evadant tui dilecti* split at the purpose
  clause (KJV 4|5); 1738 prints no *Sela* here (KJV 4 has *Selah*; reader 09 asked whether 60:4's *Sela* is on 674:
  it is not in the read lines). 60:9 split at *quum tu nos, Deus, rejeceris* (KJV 10's 'Wilt not thou, O God, which
  hadst cast us off?').
- **63:0**: the title keeps *1 Reg. 23, 14.*, printed with it (a reference, not a verse).
- **68:32–33**: *Advenient ex Aegypto laudissimi quique.* | *Aethiopia Deo manus suas curret.* is KJV 31, merged
  (reader 11's 32–33 = 31).
- **72:19–20**: 1738 numbers 20 at *etiam atque etiam.* (KJV 19's 'Amen, and Amen') and sets the colophon *Hactenus
  precationes Dauidis, Isæi filii.* below it unnumbered. Split at *Hactenus* and the *etiam atque etiam.* fragment
  merged back into 19: the colophon alone is verse 20, the psalm's last verse.

## Seen in passing (not changed)

- `versify --draft` re-lays the BSB's paragraphs (`collate.relay_paragraphs`), also on the printed-text copy: the
  printed draft's `\p` between 72:19's *etiam atque etiam.* and the colophon (1738's small-type line) is gone in the
  renumbered copy. The words are unchanged; whether 1738's paragraphs should survive the renumbering of
  `text/orig/draft/` is for whoever runs `--apply`.
- The draft's 66:1 keeps the drop capital in capitals (*SOnate*); 50:1 and 72:1 are already *Deus*. Draft 55:6
  *eolumba* (1750 and note s *columba*: reader 09's to-check), 68:32 *laudissimi* (1750 *lautissimi*: reader 11), 52:8
  *olca* (reader 08) are left for phase 2.
- KJV *Selah* with no *Sela* in 1738: 60:4 (above), 61:4, 66:4; 1738's *Sela* mid-verse, as the KJV's: 55:19 and
  57:3 (KJV numbering).
