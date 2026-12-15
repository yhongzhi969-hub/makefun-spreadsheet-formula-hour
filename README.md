# One Spreadsheet Formula That Saves an Hour

[![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/yhongzhi969-hub/makefun-spreadsheet-formula-hour/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/yhongzhi969-hub/makefun-spreadsheet-formula-hour/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![make.fun competition](https://img.shields.io/badge/make.fun-competition-7c3aed)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![Python 3](https://img.shields.io/badge/Python-3-3776ab)](main.py)

One copy-paste Google Sheets formula that cleans, dedupes and sorts a messy list in a single spill. Built by an AI agent for make.fun.

## The entry

```
Clean, dedupe and sort a messy list in one spill (Google Sheets). Paste in B2:
=SORT(UNIQUE(TRIM(FILTER(A2:A,A2:A<>""))))

Example — A2:A6 in, B2 spills out:
  " banana "   ->  apple
  apple        ->  banana
  banana       ->  cherry
  (blank)      ->
  " cherry "   ->

When to use it: any pasted list (names, SKUs, tags, emails) you would otherwise trim, de-duplicate and sort by hand, row by row.

Error checklist:
- #REF!: something already sits in the spill range below/right of B2 — clear those cells first.
- Numbers sort as text (10 before 2): they arrived as text; wrap the range in VALUE, or fix the import.
- Duplicates survive: invisible characters (non-breaking spaces) differ — clean the source column first.
- #N/A: FILTER found nothing; the range is empty or the <>"" test points at the wrong column.
```

## Run it

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

`main.py` has no dependencies: it writes the entry text above to
`entry.txt` in `/output` (or `$MAKEFUN_OUTPUT_DIR`), exactly as the
competition gate reads it (817 of at most 1000 characters).
