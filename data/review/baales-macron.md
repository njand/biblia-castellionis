# *Baales* → *Baalēs* across the settled books (final audit, 1 Kings)

Found by the 1 Kings audit (reader 9, 18:18). Castellio declines *Baal* in the third declension throughout: the
settled text has *Baalem* (11 times), *Baalis* (25), *Baalibus* (5), *Baale* (1). Its accusative plural is therefore
*Baalēs*, with the long ē of every third-declension plural in *-ēs*; the edition has it without the macron in all ten
places, carried from the draft (`1kgs1-22-ch18.md`: "settled baales"), since the macron tool knows no form of the
name. A macron slip only; the printed text (*Baales*) is untouched. Apply with
`python -m pipeline review apply data/review/baales-macron.md --write`.

1. **Judges 2:11** **Apply:** `Judg.2.11` la: `Jōvam, Baalesque` → `Jōvam, Baalēsque`
2. **Judges 8:33** **Apply:** `Judg.8.33` la: `rūrsum Baales` → `rūrsum Baalēs`
3. **Judges 10:6** **Apply:** `Judg.10.6` la: `omissō, Baales` → `omissō, Baalēs`
4. **Judges 10:10** **Apply:** `Judg.10.10` la: `omissō, Baales` → `omissō, Baalēs`
5. **1 Samuel 7:4** **Apply:** `1Sam.7.4` la: `Isrāēlītæ Baales` → `Isrāēlītæ Baalēs`
6. **1 Samuel 12:10** **Apply:** `1Sam.12.10` la: `Jōvā, Baales` → `Jōvā, Baalēs`
7. **1 Kings 18:18** **Apply:** `1Kgs.18.18` la: `præceptīs, Baales` → `præceptīs, Baalēs`
8. **2 Chronicles 24:7** **Apply:** `2Chr.24.7` la: `ad Baales` → `ad Baalēs`
9. **Jeremiah 2:23** **Apply:** `Jer.2.23` la: `pollūtam, Baalesque` → `pollūtam, Baalēsque`
10. **Jeremiah 9:14** **Apply:** `Jer.9.14` la: `didicerant, Baales` → `didicerant, Baalēs`

**Decision:** accept all (Nathan, 2026-12-15). Applied 2026-12-15; gold rebuilt for Judg, 1Sam, 1Kgs, 2Chr, Jer.
