# Daniel in the printed text: readings corrected after its approval

*2026-12-09.* Found in phase 2 (proofreaders p1 and p3) after the printed text was approved for now (2026-12-08): four long *ſ* read as *f*, each seen on the page
image by the proofreader. The read lines (`data/witnesses/read-1738/Dan1-14.tsv`), the draft and the readers' rows are already corrected; `text/orig/DAN.usfm` waits
for your acceptance (it is never rewritten by code otherwise). To apply once accepted: `python -m pipeline review apply data/review/dan-orig-fixes.md --to text/orig/DAN.usfm --write`.
Printer's misprints stay as printed (decision 58): *Domi num*, *euestigio*, *terrestribusesse*, *exqui, rere*, *incollo*, *regniPersici*, *inPerside*, *temporre*.

**Decision:** accept all (Nathan, 2026-12-09, "Accept all").

1. **Dan 3:49 (1738's numbering; the KJV's 3:23)** *fociis* → *sociis*: leaf 1004, column 1, lines 55–56, *ſo-* / *ciis* (long *ſ*; proofreader p1).
    **Apply:** `Dan.3.49` la: `vna cum Azaria et fociis in caminum,` → `vna cum Azaria et sociis in caminum,`
2. **Dan 4:15** *fortem* → *sortem*: leaf 1006, column 1, line 72, *ſortem* (proofreader p1).
    **Apply:** `Dan.4.15` la: `cum pecoribus fortem in graminoso` → `cum pecoribus sortem in graminoso`
3. **Dan 4:23** *fortis* → *sortis*: leaf 1007, column 0, line 15, *ſortis* (proofreader p1).
    **Apply:** `Dan.4.23` la: `terrestribusesse fortis, donec` → `terrestribusesse sortis, donec`
4. **Dan 9:12** *præsuere* → *præfuere*: leaf 1013, column 1, lines 63–64, *præfue-* / *re* (proofreader p3).
    **Apply:** `Dan.9.12` la: `qui nobis præsuere, minatus` → `qui nobis præfuere, minatus`
