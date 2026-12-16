# Job in the printed text: a reading corrected after its approval

*2026-12-16.* Found in the final audit (reader r2, `data/review/audit/Job/r2.md`, asked for the page): leaf 622, column 0,
line 13 prints *deſerunt*, with a long *ſ* (no crossbar; the *f* of *fit* in the line above has one), read by Claude on
archive.org's page image (crop `sources/archive/crops/job-zoom-622c.jpg`). Phase 1 read *deferunt*; the Hebrew ("forsakes
the fear of the Almighty") wants *deserunt*. The read line (`data/witnesses/read-1738/Job1-42.tsv`) is corrected with it;
the edited text by the audit (`data/review/job-audit.md`). To apply: `python -m pipeline review apply
data/review/job-orig-fixes.md --to text/orig/JOB.usfm --write`.

**Decision:** accept (Nathan, 2026-12-16: "Accept them", on the recommendation in `data/review/job-audit.md`). Applied 2026-12-16.

1. **Job 6:14** *deferunt* → *deserunt*.
    **Apply:** `Job.6.14` la: `deferunt` → `deserunt`
