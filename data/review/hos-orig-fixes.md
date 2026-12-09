# Hosea in the printed text: readings corrected after its approval

*2026-12-09.* Found in phase 2 (verse readers r1 and r2) after the printed text was approved for now (2026-12-09), each checked by Claude
on the page image. `text/orig/HOS.usfm` keeps 1738's numbering (its 6:2 is the KJV's 6:1). To apply once accepted:
`python -m pipeline review apply data/review/hos-orig-fixes.md --to text/orig/HOS.usfm --write`. Printer's misprints stay as printed
(decision 58).

**Decision:** accept all (Claude, 2026-12-09, under Nathan's standing order of 2026-12-09 to adopt the best recommendation; each seen on the page).

1. **Hos 4:1** a stray paragraph after *Israelitæ:*. Leaf 1023, column 0, lines 48–50: *AVdite Iouæ dicta, Israelitæ:* / *nam Iouæ lis eſt
   cum terræ* / *incolis: …*, the drop capital *A* beside all three lines, no indent at *nam* (reader r1). The read lines have no paragraph there.
    **Apply:** `Hos.4.1` la: `Israelitæ: \p nam Iouæ lis est` → `Israelitæ: nam Iouæ lis est`
2. **Hos 6:2 (1738's numbering; the KJV's 6:1)** *fauciauit* → *sauciauit*: leaf 1024, column 1, line 79, *ſanabit: idem et ſauciauit, et cura-*,
   the same long *ſ* as *ſanabit* at the line's start, no crossbar (reader r2).
    **Apply:** `Hos.6.2` la: `idem et fauciauit, et curabit` → `idem et sauciauit, et curabit`
