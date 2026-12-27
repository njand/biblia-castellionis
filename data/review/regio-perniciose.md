# Small slips: *rēgiō* for *regiō*, *perniciōsē* for *perniciōse*, two missing closing quotation marks

Found 2026-12-27 by the readers of `oracle-quotes/` (Zeph 1:18, Jer 51:25), then searched through all of `text/`. Applied 2026-12-27.

- The noun *regiō* (region) has a short *e*: Gaffiot *rĕgĭō*, and the macron database's *regiō* (nominative) against *Rēgiō* (Rhegium). *rēgiō* is right only
  as the ablative or dative of *rēgius* (royal). Of the 36 places with *rēgiō*, seven are the noun; the other 29 are *rēgius* and stay.
- *perniciōsē* is the adverb (right at Exod 32:12); at Jer 51:25 *mōns perniciōse* is a vocative, from *perniciōsus*.

**Decision:** accept all (Nathan, 2026-12-27: "Apply all ten")

1. **the noun *regiō***
   **Apply:** `Exod.8.14` la: `fētēret rēgiō.` → `fētēret regiō.`
   **Apply:** `Exod.8.24` la: `rēgiō dēvāstārētur` → `regiō dēvāstārētur`
   **Apply:** `1Chr.5.10` la: `Galaadītis rēgiō.` → `Galaadītis regiō.`
   **Apply:** `Ezek.27.17` la: `Isrāēlītica rēgiō,` → `Isrāēlītica regiō,`
   **Apply:** `Zeph.1.18` la: `tōta rēgiō` → `tōta regiō`
   **Apply:** `Jdt.1.13` la: `patet rēgiō.` → `patet regiō.`
   **Apply:** `Bar.2.23` la: `ista rēgiō` → `ista regiō`
2. **the vocative *perniciōse***
   **Apply:** `Jer.51.25` la: `mōns perniciōsē,` → `mōns perniciōse,`
3. **closing quotation marks missing** (found by running `oracle-quotes/check.py`'s test over every book, 2026-12-27): Abraham's plea opens at Gen 18:23
   and is never closed before Jova answers in 18:26; the Pharisees' answer opens at John 7:48 and is never closed before Nicodemus speaks
   in 7:50. One more stood behind Gen 18:25's (item 4).
   **Apply:** `Gen.18.25` la: `æquitāte nōn ūtātur.` → `æquitāte nōn ūtātur.”`
   **Apply:** `John.7.49` la: `nefāria est.` → `nefāria est.”`

## Found after the ten were applied

**Decision:** accept (Nathan, 2026-12-27: "Yes, fix and rebuild")

4. **Gen 27:29** Isaac's blessing opens at 27:27 (*“Hīc meī fīliī odor est*) and is never closed before the narrative of 27:30. With this one, no book has an
   unclosed “…” left.
   **Apply:** `Gen.27.29` la: `eī bene estō.` → `eī bene estō.”`
