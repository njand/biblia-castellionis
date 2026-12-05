# Jeremiah 1–13: versification (versifier 1)

*Claude, 2026-12-05.* 44 rows in `data/versification/Jer.draft.edits.tsv` (the file created with this block), all
`approved` under decision 30's standing rule. Every draft verse of chapters 1–13 was compared with the KJV's verse of
that number (BSB and Vulgate beside it where the sense was close), using the readers' notes `reader-01.md`–`reader-05.md`
("Against the KJV"). Anchors carry 1738's printed spelling after `|` where it differs (u/v, i/j), taken from
`data/witnesses/read-1738/Jer1-52.tsv` (`ocrdraft.verses_of`).

**Check:** `python -m pipeline versify Jer --draft --to SCRATCH/JER.usfm` runs with no word changed and no anchor
missing. Chapters 1–13 then have the KJV's verse counts (19, 37, 25, 31, 31, 30, 34, 22, 26, 25, 23, 17, 27), and
every moved boundary was read in the copy beside the KJV. The problems the check still reports (chapters 15, 28, 41,
48, 49) belong to later blocks.

## Per chapter

- **1** (16 → 19): 1738's 1 (the heading *Verba Ieremiæ … mense quinto.*) is split at *cum quo verba fecit* (KJV 2,
  mid-sentence, at the relative clause, as the KJV's own 'To whom') and *Fuit autem tempore* (KJV 3). 1738's 2 is split at
  *Ego te, priusquam* (KJV 5; *IOVA mecum verba fecit in hunc modum.* is KJV 4). 1738's 13 *et vndique ad omnes … muros,*
  is KJV 15's end: split at *ab eisque tanti* (KJV 16) and merged. 1738's 14–16 = KJV 17–19.
- **2** (37): 14 split at *rugientibus in eum* (KJV 15, mid-sentence: the lions' participle clause) and 15 merged; 16
  split at *cuius rei tu* (KJV 17 'Hast thou not procured this unto thyself'); 19–20 merged (KJV 20, one sentence);
  24 split at *adsueta siluis onagra* and merged (*Adspice tuam in valle viam … vias,* is KJV 23b); 26 split at *qui
  lignum patrem* (KJV 27a, mid-sentence) and 27 merged. Margins 2:9–16 were in the gutter (reader 01: fragments and
  sense); the edits follow the KJV's sense either way.
- **3** (25): 9 split at *ne sic quidem* (KJV 10); 11–12 merged (KJV 12 'Go and proclaim … Return'); 13 split at
  *Tantum recognosce* and merged (*quippe qui … iniuriæ.* is KJV 12's end). Reader 01 saw no numeral beside *Tantum*
  and asked to look: whatever 1738 prints there, the edit gives the KJV's start (Wikisource starts its 13 there too).
- **4** (31): 11–12 merged (KJV 11); 13 split at *Ecce autem adscendit* (KJV 13); 16 split at *eam vndique* and 17
  merged (see doubt 2); 24 split at *video neminem adesse* (KJV 25); 28–29 merged (KJV 29). 1738's 25–29 rest on
  1750's numbering, the margin being cut (reader 02); the edits match the KJV in any case.
- **5** (31): 23 split at *nec ita suis* (KJV 24 'Neither say they in their heart', mid-sentence) and 24 merged.
  Not listed by the reader.
- **6** (30): 12 split at *transferenturque eorum* and merged (*Nam viri iuxta ac feminæ … capientur,* is KJV 11b).
- **7** (34): 27 split at *et sic adloqueris* (KJV 28 'But thou shalt say unto them') and 28 merged.
- **8** (22): no edit; every start matches the KJV (1738's 8:1–11 margins all lost, placed by sense at the KJV's
  starts, reader 03).
- **9** (26): 5 split at *suumque quisque proximum* and merged (*Nam omnis et frater circumuenit, et proximus
  calumniatorem agit:* is KJV 4b 'for every brother will utterly supplant'; not listed by the reader); 25 split at
  *in Aegyptios* and 26 merged (KJV 26 begins with 'Egypt'; 1738's 26 stands at *in Ammonitas*, reader 04).
- **10** (25): no edit.
- **11** (22 → 23): 21 split at *sic, inquam, dicit* (KJV 22 'Therefore thus saith the LORD of hosts'); 22 split at
  *nec ex eis supersint* (KJV 23, mid-sentence) and merged. 1738 has no 23 (reader 05).
- **12** (17): 2 split at *et a te plantati* (KJV 2 'Thou hast planted them', mid-sentence) and merged; 8 split at
  *Habeone tale patrimonium* (KJV 9 'Mine heritage is unto me as a speckled bird') and 9 merged.
- **13** (27): 8 split at *sic dicit Ioua* (KJV 9) and *efficiamque* (KJV 10), 9 merged; 11–12 merged (KJV 12); 13–27
  = KJV.

## Doubts

1. **13:10 at *efficiamque*** (reader 05 asked: *efficiamque* or *vt homines*). The margin's 9 stands beside the line
   *pam, efficiamque, vt homines isti*, so the page allows either. I put KJV 10 at *efficiamque*, the verb its *vt*
   clause depends on ('shall even be as this girdle' = *efficiamque, vt … similes sint*), so the clause keeps its
   verb; KJV 9 then ends *… fastum corrumpam,*.
2. **4:17 at *eam vndique*** (reader 02 put 1738's 17 at *tamquam*, and asked). *eam vndique* is the object of
   *circumdantes* ('against her round about'), so I moved the start to *eam*, which is also the first word of the line
   the numeral stands beside.
3. **Mid-sentence breaks**, each at the word that opens the KJV's clause: 1:2 *cum quo*, 2:15 *rugientibus*, 2:27
   *qui lignum*, 5:24 *nec ita*, 9:26 *in Aegyptios* (mid-list), 11:23 *nec ex eis*, 12:2 *et a te plantati*.
4. **Shifts the readers did not list**: 5:23–24 and 9:4–5. Both are clear in the sense, but no reader flagged them,
   so they deserve a look.
5. **Margins lost**, so 1738's own numbers there rest on fragments, 1750 or sense: 1:11–16, 2:2–4, 2:9–16, 3:10–13
   (first digits only), 3:18–24, 4:25–29, 5:2–18, 6:13–30, 7:1–9, 8:1–22, 10:2–5 and 15–18, 12:9–17, 13:1–4. The edits
   follow the KJV's sense in any case.
