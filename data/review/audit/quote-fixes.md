# Quotation marks that never close (audit `quote` flags)

Drafted from `data/review/audit/*-flags.md`. In each case a speech opens with “ and the verse that ends it carries no
closing ”; the fix adds the ” at the speech's last word. Two Gospel verses put indirect speech in ‘…’ outside any “…”.
Apply lines only; nothing is applied until Nathan accepts them.

### Gen.1.26
Reason: God's “Faciāmus hominem…” ends at *movētur.* (v. 26); the mark was never closed. Verses 28–30 are read as one speech (v. 28 “Fētificāte…, then the new paragraph's repeated “ and *inquit* in v. 29, closing at *dō.”* in v. 30), so they stay as they are.
**Apply:** `Gen.1.26` la: `in terrā movētur.` → `in terrā movētur.”`
**Decision:**

### Gen.6.22
Reason: God's speech to Noah (6:13–21) ends at *ad tē comportātō.* (v. 21); v. 22 is narrative.
**Apply:** `Gen.6.21` la: `ad tē comportātō.` → `ad tē comportātō.”`
**Decision:**

### Gen.9.29
Reason: Noah's curse and blessing (9:25–27, verse) never closes; it ends with the last line of v. 27, *et Chanaānem vectīgālem habeat.*
**Apply:** `Gen.9.27` la: `vectīgālem habeat.` → `vectīgālem habeat.”`
**Decision:**

### Gen.13.18
Reason: Abram's offer to Lot (13:8–9) ends at *abitūrus.* (v. 9); v. 10 is narrative.
**Apply:** `Gen.13.9` la: `ipse in dīversam abitūrus.` → `ipse in dīversam abitūrus.”`
**Decision:**

### Gen.15.21
Reason: two unclosed speeches. The Lord's words in the vision (15:1, verse) end at *præmium erō.*; the covenant speech of 15:18 ends with the list of peoples at *Jebūsæōs.* (v. 21).
**Apply:** `Gen.15.1` la: `magnum præmium erō.` → `magnum præmium erō.”`
**Apply:** `Gen.15.21` la: `et Jebūsæōs.` → `et Jebūsæōs.”`
**Decision:**

### Gen.16.16
Reason: the angel's words to Hagar (16:9–12) run on through the verse on Ishmael (11–12) and end at *cōnsistet.* (v. 12).
**Apply:** `Gen.16.12` la: `frātrēs suōs cōnsistet.` → `frātrēs suōs cōnsistet.”`
**Decision:**

### Gen.17.27
Reason: God's answer in 17:19 (“Immō Sara…, *inquit*, “pariet…) runs to the end of v. 21; v. 22 (*Hæc locūtus Deus*) is narrative.
**Apply:** `Gen.17.21` la: `fœdus faciam.` → `fœdus faciam.”`
**Decision:**

### Gen.21.34
Reason: Sara's words (21:6–7) never close; they end at *fīlium peperī.* (v. 7).
**Apply:** `Gen.21.7` la: `fīlium peperī.` → `fīlium peperī.”`
**Decision:**

### Gen.22.24
Reason: the angel's second speech (22:16–18) ends at *fuistī.* (v. 18); v. 19 is narrative.
**Apply:** `Gen.22.18` la: `audiēns fuistī.` → `audiēns fuistī.”`
**Decision:**

### Gen.23.20
Reason: Abraham's request to the Hittites (23:8–9) ends at *in ūsum sepulcrī.* (v. 9); v. 10 is narrative.
**Apply:** `Gen.23.9` la: `in ūsum sepulcrī.` → `in ūsum sepulcrī.”`
**Decision:**

### Gen.25.34
Reason: Esau's request (25:30) ends with the parenthesis explaining *Idūmī*, which is Esau's own aside inside the speech; the closing mark goes after the closing parenthesis. Verse 31 begins narrative (*Cui Jācōbus*).
**Apply:** `Gen.25.30` la: `nōmen invenit.)` → `nōmen invenit.)”`
**Decision:**

### Gen.26.35
Reason: the Lord's words to Isaac (26:2–5) end at *cōnservāvit.* (v. 5); v. 6 is narrative.
**Apply:** `Gen.26.5` la: `lēgēsque cōnservāvit.` → `lēgēsque cōnservāvit.”`
**Decision:**

### Luke.11.15
Reason: the crowd's remark is reported in ‘…’ with no “…” around it; the outer marks are “…” (compare Luke 11:17).
**Apply:** `Luke.11.15` la: `‘eum per Beelzebūlem dæmoniōrum prīncipem ējicere dæmonia.’` → `“eum per Beelzebūlem dæmoniōrum prīncipem ējicere dæmonia.”`
**Decision:**

### Matt.12.10
Reason: the question put to Jesus is in ‘…’ outside any “…”; the outer marks are “…”. The lowercase *quæsīvērunt* after *licet?”* is a speech tag and stays.
**Apply:** `Matt.12.10` la: `‘an Sabbatīs sānāre licet?’` → `“an Sabbatīs sānāre licet?”`
**Decision:**

## Edge cases

### 2Chr.33.25
Reason: no change proposed; this flag is an artifact of the audit. The prayer of Manasseh (33:13) runs over three paragraphs, each opening with “ and only the last closing with ” (*Āmēn.”*), as the edition sets a speech across paragraphs. `pipeline/parallel.py` (`parse_usfm`) drops a bare `\p` line inside a verse when the next line carries no marker, so the audit's gold row for 33:13 has no paragraph breaks and counts the two repeated “ as nested. The USFM is balanced as it stands. Worth fixing in the parser or the audit, not in the text.
**Decision:**

### Esth.4.17
Reason: no change proposed; the same artifact. Esther's prayer (4:17, in paragraphs) repeats “ at each paragraph start and closes once at the end (*…Domine.”* after the footnote); Mardochæus's prayer before it closes in its own paragraph. Balanced in the USFM.
**Decision:**

### Esth.8.17
Reason: no change proposed; the same artifact. Artaxerxes' letter (8:12, three paragraphs each opening with “) closes once, at the end of v. 13 (*adversāriōs.”*). Balanced in the USFM.
**Decision:**

## Claude's check (2026-12-09)

The eleven Genesis closings from 1:26 to 26:5, other than 25:30, are right: each speech ends at the verse's last
word and the next verse is narrative. Three drafts are wrong or need a decision:

- **Gen 25:30**: the parenthesis *(ex quō … nōmen invenit.)* is the narrator's, not Esau's. The speech closes before
  it: `dēfessus sum, (ex` → `dēfessus sum.” (Ex`, the parenthesis then a sentence of its own. Redraft.
- **Luke 11:15**: *dīcēbant eum … ējicere dæmonia* is reported speech, an accusative and infinitive. By `brief.md`
  it stands unmarked, with no quotation marks of either kind: drop the ‘…’ rather than turning them into “…”.
- **Matt 12:10**: *an Sabbatīs sānāre licet?*, with the indicative and the question mark, reads as Castellio's direct
  question. Then “An Sabbatīs sānāre licet?” with a capital. If read as indirect, unmarked. An edge case for Nathan.
