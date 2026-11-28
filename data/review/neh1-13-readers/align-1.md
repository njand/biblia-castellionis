# Nehemiah 1–13: aligner 1 (2026-11-27)

`data/versification/Neh.draft.edits.tsv`: **41 edits**, all `approved` (decision 30): **19 split, 20 merge, 2
chapter**; no `opens`, `range` or `absent`.

Tested on scratch copies of `text/draft/NEH.usfm` and `text/orig/draft/NEH.usfm` (`versify Neh --draft --to`): both
report *41 edits, 41 boundaries moved, 2 verses renumbered; checks passed (same words, KJV verse counts)*, and the
two renumbered copies divide every one of their 406 verses at the same word (one verse, 12:34, differs in word count
only by the draft's *Semeja,.Jeremia* against the printed *Semeia,. Ieremia*, a spacing already in both drafts).
**All thirteen chapters now have the KJV's counts** (11, 20, 32, 23, 19, 19, 73, 18, 38, 39, 36, 47, 31), and each
moved verse was read beside its KJV verse. `--draft` relays the BSB's paragraphs, so the break before 8:1 comes out
`\p` in the copy, not the `\nb` the `chapter` op sets.

## By chapter

- **3, 4, 6, 11**: no edits; 1738's numbers are the KJV's verse for verse.
- **1** (1 split, 1 merge): *Quae nos contra te, ego meaque domus patria, commisimus,* (KJV 6b) joins 6; 7 begins at
  *dum a te abhorrentes*.
- **1/2** (chapter): 1738's ch. 2 opens with *Eram autem regis praegustator.* (KJV 1:11b); the break moves to *Igitur
  in mense Nisan* and the clause joins 1:11 (as 2 Chr 29:2).
- **2** (4+4): 3 at *rex in perpetuum vive* (*Hic ego … territus:* joins 2); 9 at *et ego Syriae praetores* (*Tum rex
  mihi … illa dedit,* joins 8); 12 at *noctu surrexi* (1738's 12 *neque cuiquam* joined to it); 18 at *Quumque eis
  ostendissem* (*Itaque nobis instaurandos esse muros …* joins 17).
- **5** (1+1): 9 at *istud non recte facitis, inquam ego.* (1738's 9 *Nonne* joined to it).
- **7** (1+1): 65 at *vetiti ab Atersatha* (*sacerdotio privati sunt,* joins 64; as 1738 numbers Ezra 2:63).
- **7/8** (chapter): 1738's 8:1 opens with *Jamque propinquante mense septimo, quum Israelitae degerent in suis
  oppidis:* (KJV 7:73b); the break moves to the main clause *convenit totus* and the clause joins 7:73.
- **9** (5 split, 5 merge): 1738's 6 (*et tuum, o Jova, gloriosum nomen*, KJV 5b) joins 5; 1738's 8 split at *et
  expertus eum* (KJV 7–8), so 1738's numbers are the KJV's again from 9; 17 at *sed parere recusantes* (1738's 17
  *ducem sibi* joined); 26 at *contumaces in te rebellarunt* (1738's 26 *et tua lege* joined); 29 at *et admonebas*
  (1738's 29 *At illi, ut erant* joined); 37 at *quae tantos regibus edit proventus* (1738's 37 *quibus in nostra*
  joined). 9:38 (*Et tamen firmum foedus*, the Hebrew's 10:1) is 1738's 9:38; its 10:1 is the KJV's.
- **10** (1+1): *Malluchus,* moves from 1738's 26 to 27 (KJV 27 *Malluch, Harim, Baanah*). 1738 lists no second
  *Hanan* in 26 (KJV *Ahijah, Hanan, Anan*): for the notes pass.
- **12** (2+2): 25 at *ut Mathanias* (*custodiis inter sese ita comparatis,*, KJV 24's "ward over against ward", joins
  24); 45 at *et Dei sui lustrationisque disciplinam servare* (*Laetabantur enim Judaei, sacerdotes et Levitas adesse,*,
  KJV 44b, joins 44).
- **13** (4 split, 3 merge): 5 at *ingentem cellam fecerat* (*Tobiae, cui propinquus erat,* joins 4); 8 at *valde
  improbavi,* (1738's 8 *projectisque* joined); 19 at *Itaque quum primum* (*Et vos … augetis?*, KJV 18b, joins 18);
  **1738 prints no 13:31**: 30 split at *et de advehendis certis temporibus lignis* (KJV 31).

## Judgment calls

- **Left as Castellio divides** (introductions at a verse's end, as in Ezra and 2 Chronicles): 1:4 *hujusmodi precibus
  interpellavi:* (KJV 5 "And said"), 2:1 *ita me rex adlocutus est:* (KJV 2 "Wherefore the king said unto me"), 2:4
  *ita dixi:* (KJV 5), 2:6 *atque ita respondi:* (KJV 7), 5:7 *ita locutus sum:* (KJV 8), 6:5 *in hunc modum scriptam:*
  (KJV 6 "Wherein was written").
- **Left as Castellio divides** (one clause across two KJV verses): 13:7 *quum aliquanto post regis concessu
  Hierosolymam venissem*: KJV 6's end "and after certain days obtained I leave of the king" and KJV 7's "And I came to
  Jerusalem" are one *quum* clause; it stays in 7.
- **Splits inside one Latin sentence** (the KJV verse's words stand clear, so its start decides): 1:7 *dum a te*, 5:9
  at the main clause *istud non recte* after the *quum* clause, 9:8 *et expertus eum*, 9:17 *sed parere*, 9:26 at the
  main verb *contumaces in te rebellarunt* (as Ezra 6:15), 9:29 *et admonebas*, 9:37 at the relative *quae tantos
  regibus*, 12:25 at the result clause *ut Mathanias* (as Ezra 3:13), 13:5 *ingentem cellam fecerat* (the dative
  *Tobiae, cui propinquus erat,* stays with KJV 4's "was allied unto Tobiah"), 13:8 *valde improbavi*, 13:31 *et de
  advehendis*, and the two chapter breaks (*convenit totus* mid-sentence).
- **12:45** split at the second infinitive *et Dei sui lustrationisque disciplinam servare*, not (as reader 05 has it)
  at *cantoresque et janitores*: in Castellio the priests and Levites keep the ward and the singers and porters
  *manere*, but every word of KJV 45 ("kept the ward of their God, and the ward of the purification … the singers and
  the porters … according to the commandment of David, and of Solomon") is then in 45 and KJV 44b's "rejoiced for the
  priests and for the Levites that waited" (*Laetabantur … adesse,*) in 44. Worth a look.
- **No `absent`, no `opens`, no `range`.** Two **`chapter`**: Neh 2:1 *Igitur in mense* and 8:1 *convenit totus*,
  each followed by a merge of the clause left behind (as 2 Chr 29:2).
- Beyond the readers' notes, found by reading beside the KJV: 1:6/7, 7:64/65, 9:28/29, 10:26/27 (*Malluchus*),
  12:24/25.
