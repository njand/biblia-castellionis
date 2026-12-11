"""edge.txt + edge-calls.tsv → data/review/nt-audit-edge-rulings.md (accepted items whole, kept lines of the rest)."""
import csv, re, sys, os
S = r"C:/Users/nathanjamesanderson/AppData/Local/Temp/claude/s/720078489384/scratchpad"
os.chdir(r"C:/Users/nathanjamesanderson/Documents/biblia-castellionis")
items, cur = {}, None
for line in open(f"{S}/edge.txt", encoding="utf-8"):
    line = line.rstrip("\n")
    m = re.match(r"^@@ (\S+) (\d+)\. (.*)$", line)
    if m:
        cur = (m.group(1), m.group(2)); items[cur] = {"head": m.group(3), "apply": []}
    elif "**Apply" in line and cur:
        items[cur]["apply"].append(line.strip())
calls = list(csv.DictReader(open(f"{S}/edge-calls.tsv", encoding="utf-8"), delimiter="\t"))
drop = set(sys.argv[1:])            # "file:item:pos" lines to leave out (failed to match after the speaker pass)
out, n_items, n_lines = [], 0, 0
book = None
for c in calls:
    k = (c["file"], c["item"]); it = items[k]
    if c["call"] == "accept":
        keep = list(range(1, len(it["apply"]) + 1))
    elif c["call"] in ("split", "speaker", "open") and c["keep"].strip():
        keep = [int(x) for x in c["keep"].split(",") if x.strip()]
    else:
        continue
    keep = [p for p in keep if f"{c['file']}:{c['item']}:{p}" not in drop]
    if not keep:
        continue
    if c["file"] != book:
        book = c["file"]; out += ["", f"## `{book}.md`, edge cases", ""]
    n_items += 1
    verse = re.match(r"\*\*([^*]+)\*\*", it["head"]).group(1)
    what = "whole" if c["call"] == "accept" else f"lines {', '.join(map(str, keep))} of {len(it['apply'])}"
    out.append(f"{n_items}. **{verse}** (item {c['item']}, {c['call']}, {what}) {c['reason']}")
    for p in keep:
        out.append("    " + it["apply"][p - 1]); n_lines += 1
head = f"""# The New Testament audit: edge cases settled by Nathan's rulings

*2026-12-11.* The 721 edge cases of the NT audit (the "Edge cases, for Nathan" sections of `data/review/<book>-audit.md`)
sorted against Nathan's rulings of 2026-12-11. The rulings are 1 (a paragraph at each change of speaker), 2C (a single
TR-only word bracketed when it is a content word; verbs count, Nathan: "shouldn't *scrībō* count as a content word?",
and adjectives and adverbs with them), 3 (a semicolon or full stop before *nam*/*enim*), 4B (commas in short lists),
5A (no comma after a conjunction before a nested clause), 7C and 8. The sorting was done by an agent and checked by
Claude (`edge-calls`, kept in the run log). The calls were:

- **accept**, the whole item (every part high or settled by a ruling);
- **split**, its good lines only;
- **speaker**, its non-paragraph lines (the break itself was placed by the speaker pass, `data/review/<book>-speakers.md`);
- **open**, the lines that stand as high-confidence on their own (the doubtful part waits for Nathan, decision 11);
- **reject**, nothing;
- **done**, applied earlier today.

Here: {n_items} items, {n_lines} Apply lines. Not here: 38 rejected, 38 done, and the open parts of the open items.

**Decision:** accept (Nathan, 2026-12-11: rulings 1, 2C, 3, 4B, 5A on the NT audit; the high-confidence lines under the standing order of 2026-12-09, "Fix anything that you have high confidence in. Present only edge cases to me.")
"""
open("data/review/nt-audit-edge-rulings.md", "w", encoding="utf-8", newline="\n").write(head + "\n".join(out) + "\n")
print(n_items, "items", n_lines, "lines")
