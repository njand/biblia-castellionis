Sebastian Castellio's Latin Bible (Basel, 1551) in a reader's edition: Gaffiot 2016 orthography with full macrons,
modern paragraphs, poetry set as verse, quotation marks, and verses numbered as in the King James Version. Edited by
Nathan Anderson.

**This release**: the whole Bible, with the Apocrypha. New since v2.1:

- The rest of the Old Testament, Leviticus to Malachi. Where Wikisource has no text for a book, or only a loose
  one, the chapters were read line by line from the pages of the 1738 Leipzig edition.
- The Apocrypha, in a section of their own and in the King James Version's order: 3 and 4 Esdras, Tobit, Judith,
  Wisdom, Sirach, Baruch, the Letter of Jeremiah, Susanna, Bel and the Dragon, and 1 and 2 Maccabees. They mostly
  keep the 1738 edition's verse numbers, which follow neither the Vulgate nor the Greek. Castellio set some passages
  that the King James Version prints in its Apocrypha inside the canonical books: the Prayer of Manasses in
  2 Chronicles 33, the Greek additions to Esther, and the Song of the Three in Daniel 3. They stay where he put them,
  marked ⸢ ⸣. Psalm 151 is included.
- A final audit of every book. Paragraphs break at each change of speaker, and punctuation and capitals are modern,
  with the NRSVue as the guide for paragraphs and quotation marks. Slips are fixed (misprints, long s misread as f,
  missing macrons), many of them checked on the pages of Castellio's 1554 and 1573 editions. His own readings stay
  where they differ from the Hebrew or the Greek, and a short footnote gives the original where the difference
  matters.
- Castellio's text as printed, for every book, on the website and as plain text, TSV and JSON downloads.
- The edition without macrons is no longer built.

The New Testament follows the Basel edition of 1573, with Castellio's last lifetime edition (1556) as the reference;
the Old Testament follows the Leipzig edition of 1738. The chapters taken through the pipeline since November 2026
are approved for now; the editor's full read-through is still to come, and corrections will appear in later releases.

**Files**: `castellio.epub`, `castellio.pdf` (A5, for print) and `castellio.txt` (plain text), each also for the Old
Testament, the Apocrypha and the New Testament on their own; `castellio.tsv` and `castellio.json` (one row per
verse); `castellio-printed.txt`, `.tsv` and `.json` (Castellio's text as the 1573 and 1738 editions print it, numbered
as they number it in a few chapters); `castellio-site.zip` (the website, also at
https://njand.github.io/biblia-castellionis/).

Licensed CC BY-SA 4.0. The text of Genesis 1–35 and the Gospels began as the editor's own transcription (2019); many
of the other books draw on the transcription by the contributors to Latin Wikisource, used under
CC BY-SA 4.0 (the pages and revisions used: data/witnesses/wikisource/MANIFEST.tsv). Source files, data and the record of every
editorial decision: https://github.com/njand/biblia-castellionis
