"""One spreadsheet formula that saves an hour, written to entry.txt.

FILTER drops blanks, TRIM cleans the padding, UNIQUE dedupes and SORT
orders the spill: four chores that used to be an hour of clicking.
"""

import os
from pathlib import Path

ENTRY = """Clean, dedupe and sort a messy list in one spill (Google Sheets). Paste in B2:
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
- #N/A: FILTER found nothing; the range is empty or the <>"" test points at the wrong column."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
