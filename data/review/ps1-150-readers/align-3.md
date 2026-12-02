# Psalms 73–106 on the KJV's numbering (aligner 3, 2026-12-02)

50 rows appended to `data/versification/Ps.draft.edits.tsv` after aligners 1 and 2's 125 (all `approved`, decision
30's standing rule), in book order, the file saved after each group (73–77, 78, 80–81, 82–85, 86–88, 89, 90–92,
95–101, 102, 104–105, 106). Tested on fresh copies of `text/draft/PSA.usfm` and `text/orig/draft/PSA.usfm` in
`%TEMP%\claude\ps-align-3\` with `python -m pipeline versify Ps --draft --to …`: both copies give the same report
(175 edits, 173 boundaries moved, 1013 verses renumbered; the two `range` rows move no boundary) and the same `\c`/`\v`
sequence, and no count problem in Ps 1–106 (the first failure is Ps 107, for the next aligner). In both renumbered
copies every psalm's verse 0 is its title alone and verse 1 is the KJV's verse 1 (105 has no title), and every verse of
73–106 was read against its KJV verse.

## The edits, by op

- **title** (21): a title numbered 1 alone (Hebrew numbering): 75, 76, 77, 80, 81, 83, 84, 85, 87, 88, 89, 92, 100,
  102; a title numbered 1 with the psalm's opening, after a `split` at the drop-capital word: 73 (*Est quidem*), 74
  (*Cur, o Deus*), 78 (*Audite, mei*), 82 (*Deus adstat*), 86 (*Praebe mihi*), 90 (*Domine, tu nobis*), 101
  (*Clementiam jusque*).
- **split** (21): those 7 openings, and inside psalms 77:13 (KJV 11|12, at *tuaque tot facinora*), 83:6 (5|6,
  *tabernacula Idumaeorum*), 84:9 (8|9, *Propugnaculum nostrum*), 86:10 (10|11, *Erudi me*), 87:2 (1|2, *amat Jova*),
  89:25 (23|24, *tantaque eum fide*), 92:8 (7|8, *te in sempiternum excellente*), 98:8 (8|9, *in adventum Jovae*),
  100:2 (1|2, *servite Jovae*), 104:9 (10|11, *unde omnia*), 105:20 (20|21, *et domus suae dominum*), 106:34 (34|35,
  *sed cum ceteris*), 106:35 (36|37, *suosque filios*), 106:37 (39|40, *ut, iratus*). 1738's numbers in each case.
- **merge** (6): 77:14 (a fragment rejoining the split before it); 77:10, 78:6, 87:5, 89:21, 95:8 (two of 1738's verses
  making one KJV verse).
- **range** (2): 102:28 numbered 27–28, 104:7 numbered 7–8 (below).
- No `absent`, `chapter` or `opens`.

## The psalms that now match

All of 73–106 have the KJV's count, with titles as verse 0. Untouched: 79, 91, 93, 94, 96, 97, 99, 103 (title
unnumbered, `\v 0` already, in step) and 105's verses before 20 (no title). Only a title row: 75, 76, 80, 81, 85, 88;
only the opening split and title: 73, 74, 82, 90, 101.

## Judgment calls

- **Two `range` verses**, where Castellio sets one KJV verse inside another's sentence and no split can give each its
  own words in order:
  - **102:27–28**: *At tuorum cultorum nati, (qui annorum es infinitorum) perdurabunt, eorumque stirps erit apud te
    stabilis.* KJV 27 'But thou art the same, and thy years shall have no end' is the parenthesis inside KJV 28 'The
    children of thy servants shall continue'. Numbered `\v 27-28` (reader 17's 28 = 27–28).
  - **104:7–8**: *te increpante fugerunt: et ad tui tonitrui sonum, in locum sibi a te destinatum,(adscendentibus
    montibus, descendentibusque vallibus,) praecipitaverunt.* KJV 8 (the mountains, the valleys, the place founded
    for them) sits between KJV 7's *ad tui tonitrui sonum* and its verb *praecipitaverunt*. Numbered `\v 7-8`.
  An `absent` would not do in either: it numbers the next verse one short (KJV 102:28's words would be verse 27).
- **Sentences split across verses** (the second verse's words standing clear): 77:11–12 (*memoria repetebam … ,*
  | *tuaque tot facinora recogitans, de tuo sic ratiocinabar ingenio.*; 1738 had put its 14 at *de tuo*, merged back);
  87:1–2 (relative clause *Cujus fundamentum …,* | main clause *amat Jova portas Sionis …*); 92:7–8 (the closing
  ablative absolute *te in sempiternum excellente, Jova.* as KJV 8); 98:8–9 (*simulque montes ovent* | *in adventum
  Jovae: qui venit …*, where 1738 itself begins 96:13 at *In adventum Jovae*); 104:10–11 (relative *unde omnia
  terrestria bibant animalia*); 106:39–40 (result clause *ut, iratus suo populo Jova, suam abhorruerit hereditatem,*).
- **Left as Castellio divides**: 73:23–24, *Quum apud te … ut tu me dextra mea prehensum, tuo consilio ducas,* |
  *deinde ad honorem cooptes?*: KJV 24's 'Thou shalt guide me with thy counsel' is the verb of 23's clause, so its
  first words stay in 23 (both verses keep 1738's numbers). 94:10–11: *qui scire docet homines,* (end of KJV 10) | *Jova
  scit, hominum cogitationes esse vanas.* (KJV 11) in step; KJV 10's 'shall not he know?' is folded into 11's *Jova scit*.
- **106's title *Halleluja.***: 1738 sets it as the title, unnumbered (`\v 0`, reader 18), where the KJV's 106:1 begins
  'Praise ye the LORD.' Left as verse 0, as 1738 sets it: the tool has no op to move a title into verse 1, and the
  counts are the same either way. For Nathan (the same will arise in the later Halleluia psalms).
- 89:52 and 106:48, the doxologies closing Books III and IV, are each the psalm's last verse (*Laudandus Jova in
  perpetuum; etiam atque etiam.*; *Collaudetur Jova Deus Israelitarum … amen. Halleluja.*).

## Seen in passing (not changed)

- KJV *Selah* with no *Sela* in 1738: 83:8, 88:10, 89:48 (KJV numbering).
- `versify --draft` re-lays the BSB's paragraphs in both copies, as expected; ignored.
- Draft spellings left for phase 2: 79:1 *Odeus*, 80:1 *Opastor*, 83:1 *Odeus*, 84:1 *Oamabiles* (the drop-capital
  O run into the next word), 80:8 *saluti* (reader 13: for *salvi*), 74:2 *vindieasti*, 77:10 (now 8) *Defieruntne*,
  84:3 (now 2) *Jonae* (turned u, reader 14), 89:23 (now 21) *lacer to*, 93:0 *G,* (reader 15's to-check).
