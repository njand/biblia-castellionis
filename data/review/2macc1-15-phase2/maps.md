# 2 Maccabees: the numbering maps (2026-12-17)

Claude, phase 2 step 1 (decision 85). The Clementine Vulgate (558 verses), Brenton's Greek and the WEB (555 each, numbered alike)
mapped to 1738's own numbering (decision 90) in `data/versification/vulgate.map.tsv`, `lxx.map.tsv` and `web.map.tsv` (`2Macc`
rows; the WEB's old "assumed" row replaced). Method: every verse's length set beside 1738's, chapter by chapter, and every stretch
where they part read side by side (Latin, Greek, English); each source verse goes to the 1738 verse where its content begins.
Checked through `parallel.aligned` for all three: every remaining length difference is a verse holding two of the other's.

**1738 against the Vulgate:** the same division except
- 2:16–19: the Vulgate's 2:16 holds 1738's 2:16–17 (*bene ergo facietis* = *Itaque recte facietis*); its 2:17–18 are in 1738's 2:18
  (1738's 2:19 *nostri misertus … eripuerit* = the Vulgate's 2:19 *Eripuit enim nos*).
- 2:30–33: 1738's 2:31 = the Vulgate's 2:30's last clause (*ita æstimandum est et in nobis* = *sic arbitror et de nobis*) with its
  2:31–32; the Vulgate's 2:33 = 1738's 2:32–33.
- 4:19–25: 1738 divides the Vulgate's 4:19 (*quas tamen qui ferebant* begins its 4:20), so its 4:21–24 are the Vulgate's 4:20–23,
  and its 4:25 holds the Vulgate's 4:24–25.
- 5:2–3: the boundary falls a few words apart (1738's 5:2 ends at *quadraginta*); no row.
- 7:7: 1738's margin has none (its 7:6 runs on to 7:8). 1750 prints 7 at *Hoc pacto*, where the Vulgate's 7:7 begins; the edited
  text numbers it there (`2macc1-15-draft-fixes.md` 1), so no row.
- 11:36–12:1: 1738 divides the Vulgate's 11:36 (*et quamprimum aliquem mittite* is its 11:37), so its 11:38 is the Vulgate's 11:37
  with *Valete*; the Vulgate's 11:38's date (*Anno centesimo quadragesimo octavo*) opens 1738's 12:1.

**Brenton and the WEB** divide as the Vulgate in 4, 5, 7 and 11–12 (the same rows), and further: in 2 they join the Vulgate's 2:19
to 2:18 and its 2:32–33, so their 2:19–30 are 1738's 2:20–31, their 2:31 the end of 1738's 2:31, their 2:32 1738's 2:32–33; 1738's
12:46 is in their 12:45; and their 15:36 holds 1738's 15:36–37 (the date *Adar … the day before Mordecai's day*), so their
15:37–39 are 1738's 15:38–40.

Isolated length differences left without rows (a translation's wording, no shift on either side): 1:24, 2:2, 3:23, 8:7, 10:36,
11:4, 11:14, 14:8, 14:25 (Greek/WEB).
