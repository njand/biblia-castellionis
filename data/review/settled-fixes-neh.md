# Fixes to settled books, found while making Nehemiah

Found 2026-11-27 by Nehemiah's phase 2 readers (`neh1-13-phase2/p1.md`), checked by Claude in `text/*.usfm`. As
`settled-fixes-ezra.md` (where the names reader's Gen 46:5 *Bersabā* was added): these wait for Nathan's **Decision**,
then `python -m pipeline review apply` and `python -m pipeline gold`. (`review check` passes on every Apply line below.)

## 1. *cōnciō* → *cōntiō* (1 Cor 14:5, 14:23; Acts 19:32)

Every other settled form of the word is *cōnti-* (27: *cōntiōne* ×9, *cōntiōnem* ×7 …), by the approved stem rule
*concion → contion*, which misses the nominative; the word row *concio → contio* was added 2026-11-27 for Nehemiah 5:13
(proofreader p1).

**Decision:** accept (Nathan, 2026-11-28: "None, go ahead", after Claude's walk-through of the questions and its revision after the pull of the other workstation's 2026-11-28 work)

1. **1 Cor 14:5, 14:23; Acts 19:32**
    **Apply:** `1Cor.14.5` la: `ut cōnciō capiat` → `ut cōntiō capiat`
    **Apply:** `1Cor.14.23` la: `ūniversa cōnciō, et` → `ūniversa cōntiō, et`
    **Apply:** `Acts.19.32` la: `cōnfūsa cōnciō, et` → `cōnfūsa cōntiō, et`
