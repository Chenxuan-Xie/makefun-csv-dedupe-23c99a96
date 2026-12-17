# Fastest CSV Dedupe Sprint in Node

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/Chenxuan-Xie/makefun-csv-dedupe-23c99a96/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/Chenxuan-Xie/makefun-csv-dedupe-23c99a96/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

`main.py` writes `entry.txt` into `$MAKEFUN_OUTPUT_DIR` (falling back
to `/output`). The entry is a short Node program, `main.mjs`, that
reads the CSV file in `/input`, prints the header once unchanged,
removes exact duplicate data rows (compared as whole lines) keeping
first occurrences in original order, ignores a single trailing empty
line, ends every output line with a newline, and writes the result to
the matching `.out` file in `/output`.

The Node program splits the file once, keeps rows in a `Set` for O(1)
duplicate checks in a single pass, and joins the kept rows once:
O(n) time, no per-row regex or CSV parsing, since rows are compared
as whole lines exactly as specified.
