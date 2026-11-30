"""Referee helper: extract text of a PDF page range (1-based, inclusive) and print lines matching a pattern window.
Usage: python -I ref_pdftext.py <pdf> <first> <last> [needle]"""
import sys
import pymupdf
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

pdf, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
needle = sys.argv[4] if len(sys.argv) > 4 else None
doc = pymupdf.open(pdf)
print("pages:", doc.page_count)
for i in range(a - 1, min(b, doc.page_count)):
    txt = doc[i].get_text()
    if needle is None or needle.lower() in txt.lower():
        print("===== page", i + 1)
        print(txt)
