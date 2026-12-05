# Jeremiah 14–26: versification (versifier 2)

*Claude, 2026-12-05.* 35 rows appended to `data/versification/Jer.draft.edits.tsv` after versifier 1's 44 (left
untouched), all `approved` under decision 30's standing rule. Every draft verse of chapters 14–26 was compared with the
KJV's verse of that number, using the readers' notes `reader-05.md`–`reader-10.md` ("Against the KJV"). Anchors carry
1738's printed spelling after `|` where it differs (u/v, i/j, æ), taken from `data/witnesses/read-1738/Jer1-52.tsv`
(`ocrdraft.verses_of`); the other anchors are spelt the same in both.

**Check:** `python -m pipeline versify Jer --draft --to SCRATCH/JER.usfm` (79 edits, 79 boundaries moved) runs with no
word changed and no anchor missing. Chapters 14–26 then have the KJV's verse counts, numbered 1…n (22, 21, 21, 27, 23,
15, 18, 14, 30, 40, 10, 38, 24), and every moved boundary was read in the copy beside the KJV. The problems the check
still reports (chapters 28, 41, 48, 49) belong to later blocks.

## Per chapter

- **14** (22): no edit. 1738's margins all lost (888 col. 1 to the scan, 889 col. 0 in the gutter); the readers
  placed every start by sense at the KJV's (reader 05, 06).
- **15** (22 → 21): 16 merged (*Noli me tua lentitudine tollere …* is KJV 15b, the 16 clearly seen, reader 06); 22
  split at *teque ex malorum* (KJV 21 'And I will deliver thee out of the hand of the wicked', mid-sentence) and
  merged (*quippe cui ego conseruator et liberator adero, inquit Ioua,* is KJV 20's end 'for I am with thee to save
  thee … saith the LORD'). Not listed by the readers: 1738's 22 (= KJV 21 by count) begins half a verse early.
- **16** (21): 2 split at *vxorem ne ducito* and merged: *his verbis:* is KJV 1's 'saying' (*Item mecum Ioua locutus
  est his verbis:*). The numeral 2 stands beside the line *his verbis: vxorem*, so the read lines put 2 at the line's
  start; reader 06 placed it at *vxorem*. Not listed as a shift.
- **17** (27): 14 split at *Illi quidem sic* (KJV 15); 18 split at *atque eis ita dicito* (KJV 20 'And say unto them')
  and 19 merged; 21 split at *qui sane non obediuerunt* (KJV 23, mid-sentence, the relative clause) and 22 merged; 25
  split at *venientque ex* (KJV 26) and merged (*habitabiturque hæc vrbs in perpetuum,* is KJV 25's end); 26 merged
  (*qui victimas …* is KJV 26's end). 27 = KJV 27. As readers 06–07 found.
- **18** (23): no edit. 1738's 1–5 and 18–20 placed as 1750 and the sense (margins cut, reader 07).
- **19** (15): 2 split at *atque ita dicito* (KJV 3 'And say') and 3 merged; 5 split at *exstructis Baali* (KJV 5
  'They have built also the high places of Baal', mid-sentence, the ablative absolute) and merged (*eumque locum
  sanguine repleuerunt innocentum,* is KJV 4b); 10 split at *et eis ita dices* (KJV 11 'And shalt say unto them') and
  11 merged.
- **20** (18): no edit. Reader 07's numerals a line high or low at 20:3–5 and 20:10 placed at the KJV's starts.
- **21** (14): no edit; see doubt 1 (*dauidica familia.*).
- **22** (30): 1 split at *ita dicens* (KJV 2 'And say') and 2 merged; 16 split at *et inopum pauperumque* (KJV 16 'He
  judged the cause of the poor') and merged (*Pater tuus nonne habebat … ei bene erat,* is KJV 15b).
- **23** (40): 3 split at *colligamque mearum* (KJV 3 'And I will gather', mid-sentence) and merged (*ego in vos
  ingenii vestri prauitatem vindicabo, inquit Ioua,* is KJV 2b).
- **24** (10): no edit. 24:4 *Tum adloquens me Ioua, sic dicit:* is KJV 4 ('saying'), 24:5 *Ioua, Deus Israelitarum,
  inquit:* KJV 5 ('Thus saith the LORD, the God of Israel'): left.
- **25** (38): 4 split at *qui vos ita monerent* (KJV 5 'They said', mid-sentence, the relative clause) and 5 merged;
  26 split at *aquilonaresque reges* (KJV 26 'And all the kings of the north') and merged (*omnes Mediæ* is KJV 25's
  'all the kings of the Medes'). 25:3–4: see doubt 2.
- **26** (24): 5 split at *et meorum vatum* (KJV 5 'To hearken to the words of my servants the prophets') and merged
  (*obsequendo,* is KJV 4's 'to walk in my law'); 10 split at *principes Iudæi* (KJV 10 'When the princes of Judah
  heard') and merged (*Igitur quum congregaretur … in æde Iouæ,* is KJV 9's end 'And all the people were gathered');
  11 split at *dicebant sacerdotes* (KJV 11 'Then spake the priests') and merged (*Atque vbi hi ante portam Iouæ nouam
  constiterunt,* is KJV 10's end 'and sat down in the entry of the new gate').

## Doubts

1. **21:11–12, no edit.** 1738's 11 ends *audite, quid Ioua dicat, dauidica familia.*; the KJV puts 'O house of David'
   at the head of its 12 ('O house of David, thus saith the LORD'). In Castellio the vocative is addressed to *audite*
   and closed by a full stop, so a split would cut it from its verb and leave verse 12 opening *dauidica familia.*
   before a new sentence. 1738's boundary kept (reader 08 noted the difference; margins legible).
2. **25:3–4, no edit.** The KJV's 4 ends 'but ye have not hearkened, nor inclined your ear to hear'; Castellio sets
   that before the sending, at the end of 1738's 3 (*nec audiuistis, nec obediuistis, aut aures ad audiendum
   præbuistis,*), and 1738's 4 *quum mitteret ad vos Ioua …* begins where the KJV's 4 does ('And the LORD hath sent').
   The order cannot be followed by moving markers; kept.
3. **Subordinate clauses cut from their main clause** (each part keeps its own verb, as Isaiah's 63:8–9 and 66:3–4):
   26:9–10 (*Igitur quum congregaretur …,* | *principes Iudæi … adscenderunt*) and 26:10–11 (*Atque vbi hi … constiterunt,*
   | *dicebant sacerdotes*). Verses 9 and 10 now end on a dangling *quum*/*vbi* clause. The alternative is 1738's
   boundaries (KJV 9b in 26:10, KJV 10b in 26:11); 1738's 11 at *Atque vbi* rests on 1750 and sense (901 col. 0's
   gutter, reader 10), its 10 at *Igitur quum* on a fragment seen (reader 09).
4. **25:25–26 mid-phrase**: *omnes Mediæ | aquilonaresque reges* share *reges*, so KJV 25 ends on *omnes Mediæ*
   without its noun (as Isaiah 37:18–19's shared verb). The alternative is no edit (the Medes in 26).
5. **Speech openings moved with their introducer**: 16:2 (*his verbis:* to 1), 17:20 (*atque eis ita dicito:*), 19:3
   (*atque ita dicito:*), 19:11 (*et eis ita dices:*), 22:2 (*ita dicens:*, a participle on *eloquere*), 25:5 (*qui
   vos ita monerent:*): each follows the KJV's 'saying'/'And say' placement, as versifier 1's 7:28 and 11:22.
6. **Other mid-sentence breaks**, each at the word that opens the KJV's clause: 15:21 *teque ex malorum*, 17:23 *qui
   sane non*, 19:5 *exstructis Baali*, 22:16 *et inopum*, 23:3 *colligamque*, 26:5 *et meorum vatum*.
7. **Shifts the readers did not list**: 15:20–21 (*quippe cui … inquit Ioua,*), 16:1–2, 17:25–26's *habitabiturque*
   (reader 07 did note 25 = KJV 25b–26a), 22:1–2's *ita dicens* (reader 08 noted it in passing), 26:4–5's
   *obsequendo* (reader 09 noted it).
8. **Margins lost**, so 1738's own numbers there rest on fragments, 1750 or sense: 14:1–22, 16:4–21, 18:1–23 (in part),
   22:12–18 (a line high), 25:2–9, 25:37–38, 26:2–15. The edits follow the KJV's sense in any case.
