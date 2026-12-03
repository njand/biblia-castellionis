FIX["143"] = ["752", "1", "94", "\c 4"]
# 754 l. 83: the footnote letters are t) and u) (Claude at 2.5x and Song-754c0.notes.md; x) y) z) follow on 755)
FIX["331"] = rows["331"][:3] + [rows["331"][3].replace("% l) velocissimam. n)", "% t) velocissimam. u)")]
# 754 col. 0 l. 15: kept 'legans.' (reader 2): a full stop with a smudge under it, as the capital 'Is' after it shows
# (Nathan, 2026-12-03; the 753 check and Claude had read a comma)
# 755 (Song-755.notes.md; Claude checked 362 and 364 at 3x)
# 334 kept 'punicæ.' (reader 3): a full stop; the tail under it is the spotting under other letters on the line,
# and the capital 'Illic' follows (Claude at 3x, on Nathan's 5:16 call, 2026-12-03; the 755 check read a comma)
FIX["362"] = rows["362"][:3] + [rows["362"][3].replace("riferis.", "riferos.")]  # odo-/riferos. (Claude: confirmed)
FIX["341"] = None   # the last line of chapter 8's summary: not text
FIX["331a"] = rows["284"]; FIX["284"] = None   # footnote t)-u) goes on at 754 l. 84
# kept: 364 'læderet.' (Claude at 2.5x: final t; the 755 check read 'læderes')
# footnote marks q) and r) on 751, read into the text by reader 1: left out of the read lines, as Ruth's
FIX["29"] = rows["29"][:3] + [rows["29"][3].replace("pro q velata", "pro velata")]
FIX["44"] = rows["44"][:3] + [rows["44"][3].replace("Vua r cypria", "Vua cypria")]
# long s read as f in phase 1, found by proofreader p1 (1:13) and its doubt (8:7), seen by Claude at 2.2-2.4x
# (leaf 751 l. 75 'ſertum', leaf 755 l. 43 'ſit': the nub on the left only, as the ſ of 'eſt' and 'deſpectui'
# beside them; data/review/song-orig-fixes.md)
FIX["42"] = rows["42"][:3] + [rows["42"][3].replace("Myrrheum fertum", "Myrrheum sertum")]
FIX["374"] = rows["374"][:3] + [rows["374"][3].replace("despectui fit.", "despectui sit.")]
