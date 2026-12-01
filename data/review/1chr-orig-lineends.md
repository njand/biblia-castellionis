# 1 Chronicles 3:1, 7:32: words broken at a line end with no hyphen (printed text)

*2026-11-28.* Nathan's rule of 2026-11-28, for 2 Chronicles, Ezra and Nehemiah (`2chr1-36-transcription.md` point 5,
`ezra1-10-transcription.md` point 4): a line end with nothing printed is not a word space, so the printed text joins
a word the page breaks there (*Solomo*, *homines*, *liberos*). 1 Chronicles' printed text, approved 2026-11-25 before
the rule, keeps two such breaks as two words; its draft fixes §3.2–3 already join them in the edited text, where the
phase 1 reader zoomed and found no hyphen printed (leaf 463, rows 224–225; leaf 468).

**Decision:** accept all (Nathan, 2026-11-30, "Yes, settle all three")

1. **3:1, printed text** (`text/orig/1CH.usfm`).
    **Apply:** `1Chr.3.1` la: `Iezrae litide` → `Iezraelitide`
2. **7:32, printed text**.
    **Apply:** `1Chr.7.32` la: `Some rum et` → `Somerum et`

Applied 2026-11-30: `python -m pipeline review apply data/review/1chr-orig-lineends.md --to text/orig/1CH.usfm
--write`.
