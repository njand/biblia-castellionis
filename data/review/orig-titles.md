# The printed texts' titles, read on the page

*2026-11-28, Nathan's "Yes, add them"* (the titles as printed in the site's "As printed" view). Every title read by
Claude on the page image: 1573 (MDZ bsb10141277) for the New Testament, 1738 (archive.org `bibliasacraexseb01cast`) for
the Old. Until now `text/orig/` carried the edition's own titles, some with macrons (*Matthæō*), against decision 58.

Proposed: only the `\mt` lines of the 43 files change; `\h` and `\toc` stay (they name the file, nothing printed).
Capitals, V for U, I for J, points and commas as printed; a word divided at a line's end joined (as the text's), its
pieces' line breaks with it; lines otherwise kept, the larger as `\mt1`, the smaller as `\mt2`. 1573's letters are widely
spaced, but its Æ is one sort (the A and E touch); 1738's AE are two letters.

**Decision:** accept all (Nathan, 2026-11-28, "Yes, approve and push"); the `\mt` lines set by hand-run script as listed.

| Book | Page | As printed (`\mt1` / *`\mt2`*) | Now | Note |
|---|---|---|---|---|
| Gen | leaf 61 | GENESIS. | Genesis |  |
| Exod | leaf 114 | EXODVS. | Exodus |  |
| Lev | leaf 156 | LEVITICVS. | Lēvīticus |  |
| Num | leaf 187 | NVMERI. | Numerī |  |
| Deut | leaf 227 | DEVTERONOMIVM. | Deuteronomium |  |
| Josh | leaf 267 | IOSVA. | Jōsua |  |
| Judg | leaf 292 | IVDICES. | Jūdicēs |  |
| Ruth | leaf 318 | RVTHA. | Rutha |  |
| 1Sam | leaf 322 | REGVM LIBER I. | Samuelis / *Liber Prior* |  |
| 2Sam | leaf 357 | REGVM LIBER II. | Samuelis / *Liber Posterior* |  |
| 1Kgs | leaf 385 | REGVM LIBER III. | Regum / *Liber Prior* |  |
| 2Kgs | leaf 429 | REGVM LIBER IIII. | Regum / *Liber Posterior* |  |
| 1Chr | leaf 461 | PARALIPOMENON, / *QVI HEBRAEIS* / ANNALES / *DICVNTVR,* / *LIBER PRIMVS.* | Paralipomenon / *Liber Prior* | five lines, A and E apart |
| 2Chr | leaf 490 | PARALIPOMENON / *LIBER SECVNDVS.* | Paralipomenon / *Liber Posterior* |  |
| Ezra | leaf 529 | ESDRAE LIBER I. | Esdrae / *Liber Primus* | A and E apart |
| Neh | leaf 539 | ESDRAE LIBER II. | Esdrae / *Liber Secundus* | A and E apart |
| Matt | canvas 749 | EVANGELIVM / *AVTHORE MATTHÆO.* | *Euangelium Auctōre* / Matthæō | Æ one sort |
| Mark | canvas 775 | EVANGELIVM / *AVTHORE MARCO.* | *Euangelium Auctōre* / Mārcō |  |
| Luke | canvas 789 | EVANGELIVM / *AVTHORE LVCA.* | *Euangelium Auctōre* / Lūcā |  |
| John | canvas 813 | EVANGELIVM / *AVTHORE IOHANNE.* | *Euangelium Auctōre* / Jōhanne |  |
| Acts | canvas 832 | ACTA APOSTOLORVM. | Ācta Apostolōrum | printed *ACTA APOSTO- / LORVM.*, the second line smaller |
| Rom | canvas 855 | PAVLI EPISTOLA / *AD ROMANOS.* | *Paulī Apostolī Epistula* / ad Rōmānōs | no *APOSTOLI* |
| 1Cor | canvas 867 | PAVLI APOSTOLI / *EPISTOLA PRIMA AD* / *CORINTHIOS.* | *Paulī Apostolī Epistula Prior* / ad Corinthiōs |  |
| 2Cor | canvas 879 | PAVLI APOSTOLI / *EPISTOLA SECVNDA* / *AD CORINTHIOS.* | *Paulī Apostolī Epistula Posterior* / ad Corinthiōs |  |
| Gal | canvas 889 | PAVLI APOSTOLI / *EPISTOLA AD* / *GALATAS.* | *Paulī Apostolī Epistula* / ad Galatās |  |
| Eph | canvas 894 | PAVLI APOSTOLI / *EPISTOLA AD* / *EPHESIOS.* | *Paulī Apostolī Epistula* / ad Ephesiōs |  |
| Phil | canvas 898 | PAVLI APOSTOLI / *EPISTOLA AD PHILIPPENSES.* | *Paulī Apostolī Epistula* / ad Philippēnsēs | printed *AD PHI- / LIPPENSES.* |
| Col | canvas 901 | PAVLI APOSTOLI / *EPISTOLA AD COLOSSENSES.* | *Paulī Apostolī Epistula* / ad Colossēnsēs | printed *AD CO- / LOSSENSES.* |
| 1Thess | canvas 904 | PAVLI APOSTOLI / *EPISTOLA PRIMA AD* / *THESSALONICENSES.* | *Paulī Apostolī Epistula Prior* / ad Thessalonīcēnsēs |  |
| 2Thess | canvas 907 | PAVLI APOSTOLI / *EPISTOLA SECVNDA AD* / *THESSALONICENSES.* | *Paulī Apostolī Epistula Posterior* / ad Thessalonīcēnsēs |  |
| 1Tim | canvas 909 | PAVLI APOSTOLI / *EPISTOLA PRIMA AD* / *TIMOTHEVM.* | *Paulī Apostolī Epistula Prior* / ad Tīmotheum |  |
| 2Tim | canvas 912 | PAVLI APOSTOLI / *EPISTOLA SECVNDA* / *AD TIMOTHEVM.* | *Paulī Apostolī Epistula Posterior* / ad Tīmotheum |  |
| Titus | canvas 914 | PAVLI APOSTOLI / *EPISTOLA AD TITVM.* | *Paulī Apostolī Epistula* / ad Titum |  |
| Phlm | canvas 916 | PAVLI APOSTOLI / *EPISTOLA AD PHILEMONEM.* | *Paulī Apostolī Epistula* / ad Philēmonem | printed *AD PHI- / LEMONEM.* |
| Heb | canvas 929 | EPISTOLA AD / *HEBRÆOS.* | *Epistula* / ad Hebræōs | Æ one sort |
| Jas | canvas 916 | IACOBI APOSTOLI / *EPISTOLA.* | Jācōbī Apostolī / *Epistula* | printed *APOSTO- / LI EPISTOLA.* |
| 1Pet | canvas 919 | PETRI APOSTOLI / *EPISTOLA PRIMA.* | Petrī Apostolī / *Epistula Prior* |  |
| 2Pet | canvas 922 | PETRI APOSTOLI / *EPISTOLA SECVNDA.* | Petrī Apostolī / *Epistula Posterior* |  |
| 1John | canvas 924 | IOHAN. APOSTOLI / *EPISTOLA PRIMA.* | Jōhannis Apostolī / *Epistula Prīma* | *IOHAN.* abbreviated (a triangular point); printed *APOSTO- / LI EPISTOLA PRIMA.*; a dot before *IOHAN.* taken as a speck |
| 2John | canvas 927 | IOHAN. APOSTOLI / *EPISTOLA SECVNDA.* | Jōhannis Apostolī / *Epistula Secunda* | *IOHAN.* as 1 John |
| 3John | canvas 928 | IOHAN. APOSTOLI / *EPISTOLA TERTIA.* | Jōhannis Apostolī / *Epistula Tertia* | *IOHAN.* as 1 John |
| Jude | canvas 928 | IVDÆ APOSTOLI / *EPISTOLA.* | Jūdæ Apostolī / *Epistula* | Æ one sort; printed *APOSTO- / LI EPISTOLA.* |
| Rev | canvas 937 | APOCALYPSIS / *IOHANNIS THEOLOGI,* / *HOC EST, PATEFACTIO.* | Apocalypsis / *Jōhannis Theologī, hoc est, Patefactiō* |  |

## Found on the way

- **Isaiah's leaf 819 prints a part title above the book's**: an ornament, *VATES.* ("The Prophets", large spaced capitals), a rule, then *ESAIAS.* Set as `\mt2 VATES.` and `\mt1 ESAIAS.` in `text/orig/ISA.usfm` (Nathan, 2026-12-04, `isa1-66-transcription.md` point 3), so the book's own name stays the main title.
- **1738's title of 1 Chronicles is longer than recorded**: *PARALIPOMENON, QVI HEBRAEIS ANNALES DICVNTVR, LIBER PRIMVS.*
  ("which among the Hebrews are called the Annals"; leaf 461; `1chr1-29-transcription.md` gave it as *PARALIPOMENON … LIBER
  PRIMVS*). It is Castellio's: 1554 (canvas 221) and 1573 (canvas 266) have it by their OCR. Added to `docs/editions.md`.
- 1573 titles its letters *PRIMA, SECVNDA* where the edition has *Prior, Posterior*, spells *AVTHORE* and *EPISTOLA*
  (the edition *Auctōre, Epistula*), and gives Romans no *APOSTOLI*.
- **Jeremiah's leaf 874 prints** *IEREMIAS.* under its ornamental head: `\mt1 IEREMIAS.` in `text/orig/JER.usfm` (Claude, 2026-12-05, `jer1-52-transcription.md` point 3, on Nathan's 2026-12-04 instruction to apply the recommendations).
