"""Extract arXiv PDF text for the 2026-12-11 batch into episodes/feed/text/.

For each id in episodes/feed/picks/ids-2026-12-11.txt:
  <id>.txt        pages 0-7   (intro/method)
  <id>-more.txt   pages 8-15  (experiments start)
  <id>-experiments.txt pages 19-28 (benchmark tables, only if paper has >20 pages)
Uses pymupdf (NOT fitz). Skips already-extracted files.
"""
import os, glob, sys
import pymupdf

PC = os.environ.get("PC", "/home/patrick/papercast")
picks = open(f"{PC}/episodes/feed/picks/ids-2026-12-11.txt").read().split()
outdir = f"{PC}/episodes/feed/text"
os.makedirs(outdir, exist_ok=True)

for aid in picks:
    p = f"{PC}/episodes/feed/meta/{aid}.pdf"
    if not os.path.exists(p):
        cands = glob.glob(f"{PC}/episodes/feed/meta/{aid}*.pdf")
        if cands:
            p = cands[0]
        else:
            print(f"{aid}: NO PDF at {p}", file=sys.stderr)
            continue
    doc = pymupdf.open(p)
    n = doc.page_count
    jobs = [
        (f"{aid}.txt", 0, min(8, n)),
        (f"{aid}-more.txt", 8, min(16, n)),
    ]
    if n > 20:
        jobs.append((f"{aid}-experiments.txt", 19, min(29, n)))
    for name, a, b in jobs:
        out = f"{outdir}/{name}"
        if os.path.exists(out) and os.path.getsize(out) > 500:
            print(f"{aid}: skip {name} (exists)")
            continue
        if a >= n:
            continue
        txt = "\n\n".join(doc[i].get_text() for i in range(a, b))
        open(out, "w").write(txt)
        print(f"{aid}: wrote {name} pages {a}-{b-1} of {n} ({len(txt)} chars)")
    doc.close()
print("EXTRACT_DONE")
