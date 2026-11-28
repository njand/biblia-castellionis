# Fixes to settled books, found while making Ezra

Found 2026-11-27 by Ezra's phase 2 readers (`ezra1-10-phase2/names.md` § Noticed, `p2.md`), each checked by Claude in
`text/*.usfm`. As `settled-fixes-2chr.md`: settled chapters are never rewritten by code except to apply accepted
proposals; these wait for Nathan's **Decision**, then `python -m pipeline review apply` and `python -m pipeline gold`.
(`review check` passes on every Apply line below.)

## 1. First-declension ablatives of names left short (Num 26:23, 26:38, 26:44; Gen 36:10, 36:12, 36:16, 46:5)

Every other name in *-a* after *ā/ab/ex/dē* in a settled Old Testament book has the ablative *-ā* (2 Kings 42 times,
1 Kings 36, 1 Samuel 30, Joshua 53 …), and so do the neighbours of these six (*ā Thōlā* Num 26:23, *ā Berīā* 26:44,
*ex Basemathā* Gen 36:10). Ezra marks all 36 of its own (names reader).

**Decision:** accept (Nathan, 2026-11-28: "None, go ahead", after Claude's walk-through of the questions and its revision after the pull of the other workstation's 2026-11-28 work)

1. **Num 26:23, 26:38, 26:44**
    **Apply:** `Num.26.23` la: `ā Phuva Phuvāna` → `ā Phuvā Phuvāna`
    **Apply:** `Num.26.38` la: `ā Bela Belāna` → `ā Belā Belāna`
    **Apply:** `Num.26.44` la: `ā Imma Immāna` → `ā Immā Immāna`
2. **Gen 36:10, 36:12, 36:16** (Adah)
    **Apply:** `Gen.36.10` la: `ex Ada uxōre` → `ex Adā uxōre`
    **Apply:** `Gen.36.12` la: `ex Ada Ēsāī` → `ex Adā Ēsāī`
    **Apply:** `Gen.36.16` la: `ex Ada nātī` → `ex Adā nātī`
3. **Gen 46:5** *profectus est Jācōbus Bersaba*, "Jacob rose up from Beersheba": an ablative of place without a
   preposition, beside *ā Bersabā* (Gen 28:10, the same town) and *Bersabā* (2 Kgs 12:1) (Nehemiah's names reader).
    **Apply:** `Gen.46.5` la: `Jācōbus Bersaba` → `Jācōbus Bersabā`

## 2. *Mediā* → *Mēdiā* (2 Kgs 17:6)

Media, Gaffiot *Mēdĭa*; the settled *Mēdicæ* (2 Kgs 18:11), *Mēdī* (Acts 2:9) and Ezra's *Mēdiā* (6:2). The preview
took the common *mediā*, "middle" (names reader).

**Decision:** accept (Nathan, 2026-11-28: "None, go ahead", after Claude's walk-through of the questions and its revision after the pull of the other workstation's 2026-11-28 work)

1. **2 Kgs 17:6**
    **Apply:** `2Kgs.17.6` la: `in Mediā apud` → `in Mēdiā apud`

## 3. *cōrōs* → *corōs* (Luke 16:7)

The Hebrew measure *corus* (Greek κόρους): the settled Old Testament writes it short (*corōs* 1 Kgs 5:11, *corī* Lev
27:16), and so do 2 Chronicles (*corōrum*) and Ezra 7:22 (*corōs*, proofreader p2); *Cōrus* is the north-west wind
(proofreaders p1 of 2 Chronicles and p2 of Ezra).

**Decision:** accept (Nathan, 2026-11-28: "None, go ahead", after Claude's walk-through of the questions and its revision after the pull of the other workstation's 2026-11-28 work)

1. **Luke 16:7**
    **Apply:** `Luke.16.7` la: `frūmentī cōrōs.’` → `frūmentī corōs.’`
