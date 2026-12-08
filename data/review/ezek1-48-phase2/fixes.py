"""Claude's word fixes to the versified draft and to the verse readers' layout rows (2026-12-08, Nathan: "Apply your recommendations").

(verse id in the KJV's numbering, old words, new words). The first group came from corrections to the read lines (they reach the rebuilt draft by
itself and are carried here into the layout rows only); the rest are changes to the draft's words: see data/review/ezek1-48-draft-fixes.md.
Used by merge.py (layout rows) and apply_draft_fixes.py (text/draft/EZK.usfm).
"""
FIXES = [
    # read-line corrections (already in the rebuilt draft)
    ("Ezek.5.1", "truti na", "trutina"),
    ("Ezek.7.15", "Forisarma", "Foris arma"),
    ("Ezek.15.2", "arbo rum", "arborum"),
    ("Ezek.16.31", "fimilis", "similis"),
    ("Ezek.16.51", "infontes", "insontes"),
    ("Ezek.20.35", "solitulitudinem", "solitudinem"),
    ("Ezek.21.9", "gla. gladius", "gladius"),
    ("Ezek.28.14", "facro", "sacro"),
    ("Ezek.36.19", "dissipati", "dissipavi"),
    ("Ezek.39.27", "conspecu", "conspectu"),
    ("Ezek.41.7", "eircuitus", "circuitus"),
    ("Ezek.45.1", "fortiemini", "sortiemini"),
    # the draft's own words
    ("Ezek.9.9", "deservisse", "deseruisse"),
    ("Ezek.11.1", "Banajae", "Banaiae"),
    ("Ezek.11.13", "Banajae", "Banaiae"),
    ("Ezek.11.2", "consilum", "consilium"),
    ("Ezek.15.2", "ramoEs", "ramosis"),
    ("Ezek.18.9", "exmeis", "ex meis"),
    ("Ezek.18.30", "prosuis", "pro suis"),
    ("Ezek.18.31", "peccacommisistis", "peccata commisistis"),
    ("Ezek.18.32", "reucate", "revocate"),
    ("Ezek.20.18", "stercoreisue", "stercoreisve"),
    ("Ezek.28.13", "iaspidem", "jaspidem"),
    ("Ezek.41.1", "cubi orum", "cubitorum"),
    ("Ezek.41.3", "cubi is", "cubitis"),
    ("Ezek.41.24", "valua", "valva"),
    ("Ezek.13.18", "puluinulos", "pulvinulos"),
    ("Ezek.13.20", "puluinulos", "pulvinulos"),
    ("Ezek.13.21", "puluinulis", "pulvinulis"),
    ("Ezek.27.22", "Romani", "Ramani"),
    ("Ezek.39.15", "vallae", "valle"),
]

# changes to a layout row's stops and capitals only (the words are the draft's): 8:4 1738's full stop before *qua* is a misprint, the relative
# clause *qua forma videram* (like the vision I had seen) goes with *gloriam*; 24:22 *Sīc faciētis, sīcut ego facio: nōn …* the colon 1573 prints.
LAYOUT_ONLY = [
    ("Ezek.8.4", "gloriam. Qua", "gloriam, qua"),
    ("Ezek.24.22", "facio. Non", "facio: non"),
]
