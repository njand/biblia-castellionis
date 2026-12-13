# *Galaādī* (Gilead's genitive): one quantity across the edition

*2026-12-13.* The final audit of Judges (`data/review/audit/Judg/r5.tsv`, 11:1) found *Galaadī* beside
*Galaādō* in the same verse. In the settled text the name of Gilead (the man and the region, גִּלְעָד) is marked
two ways:

- **long ā** (*Galaād-*) in every case but the genitive: *Galaādus* 6×, *Galaādum* 6×, *Galaādō* 10×, in Genesis,
  Numbers, Deuteronomy, Judges, 1 Chronicles, the Psalms, the Song of Songs, Jeremiah and Hosea. The reason is
  recorded at `data/decisions/Gen.forms.tsv` Gen.37.25: "Hebrew Gilʿāḏ, qamets long" (Claude, 2026-11-08), and
  followed since (Ps.60.7 *Galaādus*, "the settled *Galaādus* (Gen 31:48)").
- **unmarked a** in the genitive *Galaadī*, nine times: Numbers 26:30, 27:1, 36:1; Deuteronomy 3:12; Joshua 17:1,
  17:3; 1 Chronicles 2:21, 7:14; and Judges 11:1 (corrected in the Judges audit, `data/review/judg-audit.md`).
  `data/decisions/Num.forms.tsv` Num.36.1 left it unmarked "as your settled *Galaadum*, *Galaadus*"; those
  settled forms now read *Galaādum*, *Galaādus*, so that reason no longer holds.

The derived *Galaadīta*, *Galaadītis* (the Gileadite, Gilead's land) keep their short a throughout and are not
touched here. `python -m pipeline latin macron Galaad` gives only M *Galaad* (no quantity), so the Hebrew qamets
is the evidence, as in Genesis.

**Recommendation:** the long ā in the genitive too, as every other case has it. The alternative, dropping the
macron in the 22 other forms, would go against the Genesis decision the rest of the edition follows.

**Decision:** accept all, as Claude recommended (Nathan, 2026-12-13: "Accept them")

1. **Numbers 26:30** *Galaadī* → *Galaādī*.
    **Apply:** `Num.26.30` la: `\v 30 Galaadī fīliī` → `\v 30 Galaādī fīliī`
2. **Numbers 27:1** *Galaadī* → *Galaādī*.
    **Apply:** `Num.27.1` la: `fīliī Galaadī,` → `fīliī Galaādī,`
3. **Numbers 36:1** *Galaadī* → *Galaādī*.
    **Apply:** `Num.36.1` la: `prōgnātōrum Galaadī,` → `prōgnātōrum Galaādī,`
4. **Deuteronomy 3:12** *Galaadī* → *Galaādī*.
    **Apply:** `Deut.3.12` la: `montis Galaadī,` → `montis Galaādī,`
5. **Joshua 17:1** *Galaadī* → *Galaādī*.
    **Apply:** `Josh.17.1` la: `Galaadī patris,` → `Galaādī patris,`
6. **Joshua 17:3** *Galaadī* → *Galaādī*.
    **Apply:** `Josh.17.3` la: `Galaadī nepōs,` → `Galaādī nepōs,`
7. **1 Chronicles 2:21** *Galaadī* → *Galaādī*.
    **Apply:** `1Chr.2.21` la: `patris Galaadī fīliā,` → `patris Galaādī fīliā,`
8. **1 Chronicles 7:14** *Galaadī* → *Galaādī*.
    **Apply:** `1Chr.7.14` la: `Māchīrem, Galaadī patrem.` → `Māchīrem, Galaādī patrem.`

On acceptance, `data/decisions/Num.forms.tsv` Num.26.30, Num.27.1 and Num.36.1 change to *Galaādī* with a note
pointing here, so a rebuilt preview keeps the long ā.
