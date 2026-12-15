import os

ENTRY = 'Clean, dedupe and sort a messy list in one spill (Google Sheets). Paste in B2:\n=SORT(UNIQUE(TRIM(FILTER(A2:A,A2:A<>""))))\n\nExample — A2:A6 in, B2 spills out:\n  " banana "   ->  apple\n  apple        ->  banana\n  banana       ->  cherry\n  (blank)      ->\n  " cherry "   ->\n\nWhen to use it: any pasted list (names, SKUs, tags, emails) you would otherwise trim, de-duplicate and sort by hand, row by row.\n\nError checklist:\n- #REF!: something already sits in the spill range below/right of B2 — clear those cells first.\n- Numbers sort as text (10 before 2): they arrived as text; wrap the range in VALUE, or fix the import.\n- Duplicates survive: invisible characters (non-breaking spaces) differ — clean the source column first.\n- #N/A: FILTER found nothing; the range is empty or the <>"" test points at the wrong column.'


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
