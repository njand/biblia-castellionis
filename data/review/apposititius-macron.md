# *Apposititius* (the shewbread): one quantity across the edition

*2026-12-12.* The final audit of Numbers (`data/review/audit/Num/r1.tsv`, 4:7) found Castellio's *apposititius*
spelled two ways in the settled text:

- **long ī** (*appositītius*): Exodus 25:30 *appositītium*, 35:13 *appositītiō*, 39:36 *appositītiōs*, decided in
  `data/decisions/Exod.forms.tsv` (Exod.25.30: formed like *appositīcius*, whose -īcius/-ītius has a long ī).
- **unmarked i** (*apposititius*): Matthew 12:4, Mark 2:26, Luke 6:4 *apposititiōs* (the Gospels' form is
  Nathan's 2019 WordPress macrons: `data/witnesses/wordpress/` has *apposititiōs* three times), and after them
  1 Samuel 21:6 *apposititiōs*, 1 Kings 7:48 and 2 Chronicles 4:19 *apposititiī*. Numbers 4:7 *apposititiorum* has
  no macron at all; the Numbers audit proposes *appositītiōrum*.

Evidence: `python -m pipeline latin macron apposititius` → "no source knows this form";
`latin macron appositicius` → W *appositīcius* (long ī). Castellio's word is the -ītius spelling of the same
adjective (Late Latin *appositīcius*), and the suffix -īcius/-ītius has a long ī (as *adventīcius*,
*commendātīcius*).

**Recommendation:** the long ī everywhere, as Exodus and the Numbers proposal have it. The Gospels' 2019 form left
the syllable unmarked, which the later books copied; it is the only place the edition departs from the suffix's
quantity. The alternative is to drop the macron in Exodus and Numbers instead; that would be consistent but
wrong by the dictionaries.

**Decision:** accept all (Nathan, 2026-12-12: "Accept them")

1. **Matthew 12:4** *apposititiōs* → *appositītiōs*.
    **Apply:** `Matt.12.4` la: `et apposititiōs pānēs` → `et appositītiōs pānēs`
2. **Mark 2:26** *apposititiōs* → *appositītiōs*.
    **Apply:** `Mark.2.26` la: `pontifice, apposititiōs` → `pontifice, appositītiōs`
3. **Luke 6:4** *apposititiōs* → *appositītiōs*.
    **Apply:** `Luke.6.4` la: `ingressus, apposititiōs` → `ingressus, appositītiōs`
4. **1 Samuel 21:6** *apposititiōs* → *appositītiōs*.
    **Apply:** `1Sam.21.6` la: `pānēs apposititiōs,` → `pānēs appositītiōs,`
5. **1 Kings 7:48** *apposititiī* → *appositītiī*.
    **Apply:** `1Kgs.7.48` la: `essent apposititiī,` → `essent appositītiī,`
6. **2 Chronicles 4:19** *apposititiī* → *appositītiī*.
    **Apply:** `2Chr.4.19` la: `quibus apposititiī` → `quibus appositītiī`
