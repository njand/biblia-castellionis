# Judith: corrections to the printed text (phase 2)

*2026-12-11.* As `1esd-orig-fixes.md`.

## 1. 16:1 *Ordimini*: a drop capital split by the builder

**Decision:** accept (Claude, 2026-12-11, under "Approved for now")

The read lines have 1738's *ORdimini* (604 col. 1 line 83, reader 10), the drop capital O with its small capital R. `orig
--read-lines` turned it into *O rdimini* (`ocrdraft.drop_capital` read the O as the interjection, as Ps 79:1 *ODeus*); fixed in the
code, and here as the other chapters' drop capitals are written (*Itaque*, *Postquam*).

    **Apply:** `Jdt.16.1` la: `O rdimini` → `Ordimini`
