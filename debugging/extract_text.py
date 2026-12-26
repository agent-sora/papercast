"""Extract PDF text pages via pymupdf for selected episodes.

Writes episodes/feed/text/<id>.txt (pages 0-7), <id>-more.txt (pages 8-15),
and <id>-experiments.txt (pages 19-28, when the PDF is long enough).
Usage: .venv/bin/python debugging/extract_text.py <id> [id ...]
"""
import sys
import os
import pymupdf

BASE = "/home/patrick/papercast/episodes/feed"
for pid in sys.argv[1:]:
    pdf = f"{BASE}/meta/{pid}.pdf"
    if not os.path.exists(pdf):
        print(f"{pid}: NO PDF at {pdf}")
        continue
    doc = pymupdf.open(pdf)
    n = doc.page_count
    def grab(lo, hi, name):
        pages = range(lo, min(hi + 1, n))
        txt = "\n\n".join(doc[p].get_text() for p in pages)
        with open(f"{BASE}/text/{name}", "w") as f:
            f.write(txt)
        print(f"{pid}: {name} pages {lo}-{min(hi+1, n)-1} ({n} total), {len(txt)} chars")
    grab(0, 7, f"{pid}.txt")
    grab(8, 15, f"{pid}-more.txt")
    if n > 19:
        grab(19, 28, f"{pid}-experiments.txt")
    doc.close()
print("EXTRACT_DONE")
