"""Turn <Book>-verdicts.tsv into data/review/<book>-speakers.md, one Apply line per yes or move.
Usage (from the repo root): python data/review/audit/speakers/to_review.py Matt Mark …"""
import csv, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for book in sys.argv[1:]:
    rows = list(csv.DictReader(open(f"{HERE}/{book}-verdicts.tsv", encoding="utf-8"), delimiter="\t"))
    take = [r for r in rows if r["verdict"] in ("yes", "move") and r["old"] and r["new"]]
    seen, items = set(), []
    for r in take:
        if " \\p " in r["new"]:                     # keep a mid-verse break's context inside its own verse
            pre, post = r["new"].split(" \\p ", 1)
            if " \\v " in " " + post:
                post = (" " + post)[:(" " + post).index(" \\v ")].strip()
            if "\\v " in pre:
                pre = pre[pre.rindex("\\v "):]
            post = re.sub(r"\s*\\v\s*\d*$", "", post)
            pre = " ".join(pre.split()[-3:]) if not pre.split()[-3:][0].startswith("\\") else " ".join(pre.split()[-4:])
            post = " ".join(post.split()[:3])
            r["old"], r["new"] = f"{pre} {post}".strip(), f"{pre} \\p {post}".strip()
        key = (r["id"], r["old"])
        if key in seen:
            continue
        seen.add(key)
        items.append(r)
    n_no = sum(r["verdict"] == "no" for r in rows)
    out = [f"# {book}: a paragraph at each change of speaker (ruling 1)", "",
           f"*2026-12-11.* Nathan's ruling 1 on the NT audit: a new paragraph at every change of speaker, inside a "
           f"verse too (`docs/style-rules.md` §2.7). Candidates from `data/review/audit/speakers/find_speakers.py`, "
           f"judged by a reader against `data/review/audit/speakers/brief.md` (`{book}-verdicts.tsv`): "
           f"{len(rows)} candidates, {len(items)} breaks, {n_no} not a change of speaker. Only `\\p` is added; no word "
           f"or mark changes.", "",
           "**Decision:** accept (Nathan, 2026-12-11, ruling 1 on the NT audit: \"Yes, let's break for each speaker "
           "change. Allow breaks inside of verses.\")", ""]
    for i, r in enumerate(items, 1):
        cv = r["id"].split(".", 1)[1].replace(".", ":")
        out.append(f"{i}. **{cv}** ({r['verdict']}) {r['note']}")
        out.append(f"    **Apply:** `{r['id']}` la: `{r['old']}` → `{r['new']}`")
    path = f"data/review/{book.lower()}-speakers.md"
    open(path, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print(path, len(items), "breaks")
