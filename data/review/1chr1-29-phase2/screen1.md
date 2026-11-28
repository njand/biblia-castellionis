# The whole Bible's names, screen 1 of 3: one spelling per person or place (reader S1, 2026-11-28)

Decision 88 (Nathan, 2026-11-27: "Unify spellings for names that refer to the same person/place"), carried over the
whole Bible after unify1–3: every group of `name-clusters-1.tsv` (keys *abel* – *efraimina*, 162 groups: capitalized
words a script found spelled more than one way in the settled books, `text/*.usfm`, and 1 Chronicles' preview) read in
its verses. The printed texts (`text/orig/`) are not touched.

**Rules followed** (as unify1–3 and `names-settled-2026-11-27.md`): for one person or place, the settled form most used
wins (M), if tied the one nearer the Hebrew (H); for an OT person or place, the OT's form over the NT's; people or
places who merely share a name are not unified, but the same name does not differ in **marks** without reason (so marks
only are unified there, by M, then H); Castellio's deliberate distinctions are kept; case endings follow the syntax.
The Hebrew was read by script from `sources/parallel/wlc/`, the Greek from `sources/parallel/tr/`;
`python -m pipeline latin macron` knows none of the names below (*Dodān, Dūma, Hebræus, Hebræō, Edreī*: "no source
knows this form").

**Most groups needed nothing**: different cases of one name (*Abīā/Ābīa, Achīra/Achīrā, Amāsa/Amāsā, Balā, Belā,
Bersabā, Bēthlehemā, Dēborā, Dīnā, Asiā, Baptistā, Cōrā* … each checked in its verse: the long vowel is an ablative
every time), adjectives and peoples beside the name (*Aharōniīs, Daniīs, Corinthiī, Ephesiī, Azōtiī, Hebrōniīs,
Ammonītis* nom. sg. fem. beside *Ammonītīs*), Abram beside Abraham, or different Hebrew names that look alike in Latin
(Abel הֶבֶל / Abel אָבֵל; Achish / Ikkesh; Adoram / Hadoram; Ahiam, Ahijah / Aiah; Ai / Ahi; Amon / Hammon; Hanani /
Anani; Haran הָרָן / Aran אֲרָן, Oren אֹרֶן; Asahel / Hazael / Azel; Asher / Hazerim; Asriel / Azriel; Azubah /
Hashubah; Asshur / Ashhur; Hazor / Azor; Ahaziah's mother Athaliah / Attalia; Baanah / Binea; Bera / Baara; Beer /
Beera; Hepher / Epher; Bilhah's Kanah / Cana; Hebron / Ebron עֶבְרֹן; Chenaanah / Canaan; Kareah / Charræ; Hara /
Aharah; Kiriathaim קִרְיָתַיִם / Kirjath קִרְיַת). Groups already decided: *Amālēch-* (the people) / *Amālēc-* (the
man), unify1 question 3; Reuben's son *Carmis* / Achan's father *Charmis*, unify1; *Hadad-* for the kings of Edom,
unify1.

## a. The groups unified

| Person / place | Hebrew · Greek | Forms | Winner | Why |
|---|---|---|---|---|
| Kenaz, the duke of Edom | קְנַז (Gen 36:42, as 36:15) | *Cenasus* (Gen 36:42), *Cenazus* (1 Chr 1:53, the same list) | *Cenazus* | the same duke in both lists; *Cenaz-* is the name's form in every other place (Gen 36:11, 15, 1 Chr 1:36, 1:53: 4 to 1), and his neighbour in the list, Teman, is the *Thēmān* of 36:15 (unify1 §d left whether he is Eliphaz's son open; the spelling is the same either way) |
| the Kenizzite (Caleb's epithet) | הַקְּנִזִּי | *Cenezeō* (Num 32:12), *Cenezæus, Cenezæō* (Josh 14:6, 14), *Cenezæōs* (Gen 15:19) | *Cenezæ-* | M, 3 to 1 |
| the Hebrews | עִבְרִי | *Ebræus, Ebræōrum, Ebræīs* (Gen 39:14, 40:15, 43:32); *Hebræ-* everywhere else (Gen 10:21, 14:13, Exodus, Deuteronomy, 1 Samuel, the NT: some ninety places) | *Hebræ-* | M; and Gen 14:13's dative *Hebræo* takes its *-ō* (*Abrāmō Hebræō*, as Acts 26:14 *Hebræō sermōne*) |
| Hebron (the ablative) | חֶבְרוֹן | *in Hebrōnē* (Gen 13:18), *Hebrōne* (2 Sam ×10, 1 Chr ×4, 1 Kgs, Josh) | *Hebrōne* | the third declension's ablative *-e* is short; M |
| Dedan (Raamah's son and Jokshan's son, two men) | דְדָן, דְּדָן (qamets) | *Dodanem* (Gen 10:7, 1 Chr 1:9), *Dodānem, Dodān* (Gen 25:3, 1 Chr 1:32) | *Dodān-* | the same name: marks only; M (settled 2 to 1) and the Hebrew's qamets |
| Dumah (Ishmael's son; the town of Judah) | דּוּמָה (Gen 25:14), רוּמָה (Josh 15:52, KJV Dumah) | *Duma* (Gen 25:14, 1 Chr 1:30), *Dūma* (Josh 15:52) | *Dūma* | the same name: marks only; settled tied 1–1, H: the shureq of both |
| Arad (the Canaanite king's town; Beriah's son) | עֲרָד (qamets, all) | *Aradus* (Num 21:1, 33:40), *Aradī* (Josh 12:14, Judg 1:16), *Arādus* (1 Chr 8:15, r4's row) | *Arad-* | the same name: marks only; M (settled 4 to 0); §d 2 |
| Caiaphas | Καϊάφας | *Cajāphās* (Acts 4:6), *Caiāph-* (Matt 26:3, 57, Luke 3:2, John 11:49, 18:13, 14, 24, 28: 8 places) | *Caiāphās* | the same man; M, and the Greek's diaeresis (a vocalic *i*, as *Ēsāiās*, names-settled §5) |

## c. Settled-book edits (against `text/<BOOK>.usfm`, marks as there)

**Decision:** accept (Claude, under decision 88: Nathan, 2026-11-27, "I do want a complete screen, including the New Testament, to unify names")

1. **Gen 36:42** Kenaz the duke: *Cenasus* → *Cenazus*.
    **Apply:** `Gen.36.42` la: `Cenasus, Thēmān,` → `Cenazus, Thēmān,`
2. **Num 32:12** the Kenizzite: *Cenezeō* → *Cenezæō*.
    **Apply:** `Num.32.12` la: `fīliō, Cenezeō, et` → `fīliō, Cenezæō, et`
3. **Gen 39:14, 40:15, 43:32** the Hebrews: *Ebr-* → *Hebr-*; **Gen 14:13** *Hebræo* → *Hebræō*.
    **Apply:** `Gen.39.14` la: `iste Ebræus ad` → `iste Hebræus ad`
    **Apply:** `Gen.40.15` la: `ex Ebræōrum fīnibus` → `ex Hebræōrum fīnibus`
    **Apply:** `Gen.43.32` la: `cum Ebræīs cibum` → `cum Hebræīs cibum`
    **Apply:** `Gen.14.13` la: `Abrāmō Hebræo per` → `Abrāmō Hebræō per`
4. **Gen 13:18** Hebron's ablative: *Hebrōnē* → *Hebrōne*.
    **Apply:** `Gen.13.18` la: `in Hebrōnē, migrāvit` → `in Hebrōne, migrāvit`
5. **Gen 10:7** Dedan: *Dodanem* → *Dodānem* (1 Chr 1:9 follows in its forms row).
    **Apply:** `Gen.10.7` la: `Sabam et Dodanem.` → `Sabam et Dodānem.`
6. **Gen 25:14** Dumah: *Duma* → *Dūma* (1 Chr 1:30 follows in its forms row).
    **Apply:** `Gen.25.14` la: `Masma, Duma, Massa,` → `Masma, Dūma, Massa,`
7. **Acts 4:6** Caiaphas: *Cajāphās* → *Caiāphās*.
    **Apply:** `Acts.4.6` la: `et Cajāphās, et` → `et Caiāphās, et`

## b. 1 Chronicles

No draft fix (the letters of 1 Chronicles' words already agree). Three forms rows, `screen1-forms.tsv`, marks only:
1:9 *Dodānem* (replaces unify1's *Dodanem* row), 1:30 *Dūma*, 8:15 *Aradus* (replaces r4's *Arādus* row in
`r4-forms.tsv` and `data/decisions/1Chr.forms.tsv`).

## d. Groups left, and doubts (nothing applied)

1. **The same name, different people or places, spelled with other letters** (the rule unifies marks only there; for
   Nathan, if the spelling of a name should be one even across referents):
   - Hadad: the Edomite of 1 Kgs 11:14–25 *Adadum, Adadus, Adadō* beside the kings of Edom *Hadadus, Hadadō* (Gen 36, 1 Chr
     1, unify1). 1 Kgs 11:17's Hebrew writes him אֲדַד (no *h*), 11:14, 19, 21, 25 הֲדַד: Castellio's *Adad-* has a
     ground in the chapter. Left; *Hadad-* if one form is wanted.
   - Assir: Korah's son *Assir* (Exod 6:24, 1 Chr 6:22–23) and Jeconiah's son *Asir* (1 Chr 3:17, אַסִּר, the same
     doubled *s*). Left.
   - Ataroth: Gad's *Atārōtha* (Num 32:3, 34) and Ephraim's *Athārōtha* (Josh 16:7), both עֲטָרוֹת. Left.
   - Edrei: Bashan's *Edreī, Edreīm* (Num 21:33, Deut 1:4, 3:1, 10, Josh 12:4, 13:12, 31) and Naphtali's *Hedreī* (Josh 19:37),
     both אֶדְרֶעִי. Left; *Edreī* if one form is wanted (the *H* has no ground in the Hebrew).
   - Baalath: *Baalath* (Josh 19:8, the compound Baalath-beer) and Dan's *Balaāth* (Josh 19:44), בַּעֲלַת, בַּעֲלָת. Left.
   - Bela: the city *Balæ* (Gen 14:2, which is Zoar) and the king *Bel-* (Gen 36:32–33, 1 Chr 1:43–44), both בֶּלַע;
     Benjamin's son *Bela* agrees with the king. Left.
   - Cabul: the town *Cābūl* (Josh 19:27) and the land *Chābūl* (1 Kgs 9:13, where Hiram names it "ā displicendō").
     Left (perhaps Castellio's own for the wordplay).
   - Adar / Addar: the town *Adār* (Josh 15:3, אַדָּרָה) and Bela's son *Addār* (1 Chr 8:3, אַדָּר). Left.
   - Azarel: *Azareēl* (1 Chr 12:6) and *Azarēl* (1 Chr 25:18, 27:22), three men, all עֲזַרְאֵל. Left (1 Chronicles
     only; *Azarēl* if one form is wanted, the book's two of three).
   - Adam: the man *Ādam-* (Gen, the NT) and the city *Ādāmā* (Josh 3:16), both אָדָם. Left.
2. **Arad's marks.** The rule (settled form most used) gives the unmarked *Arad-* of Numbers, Joshua and Judges; the
   Hebrew's qamets (עֲרָד in all five places) would give *Arād-*, as reader r4 marked 1 Chr 8:15 on the Hebrew alone.
   The other way: keep 1 Chr 8:15 *Arādus* and change the four settled places (Num 21:1, 33:40 *Aradus*, Josh 12:14,
   Judg 1:16 *Aradī*). Nathan's call; as written, *Aradus*.
3. **Bilhah's marks, kept apart on purpose:** Bilhah the handmaid *Bala, Balam* (Gen 29–46, 1 Chr 7:13) and the town
   of Simeon *Bālam* (1 Chr 4:29, בִּלְהָה, the same name) differ in marks, but the town is the *Bāla* of Josh 19:3
   (בָּלָה), the same place, whose form it keeps. Left.

## Check

`python -m pipeline review check` on a copy of this file with the Decision line set to `accept`, `--all`: 7 items, 10 Apply lines, **10 `ok`** (all against the settled books), 2026-11-28.
