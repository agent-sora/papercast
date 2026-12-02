"""Extract text slices from arXiv PDFs for Papercast transcript drafting.

Usage: python debugging/extract_pdf_text.py <id> [<id> ...]
Downloads https://arxiv.org/pdf/<id>, writes episodes/feed/text/<id>.txt
(pages 0-7), <id>-more.txt (pages 8-15), and <id>-experiments.txt
(pages 19-28) when the paper has content past page 15. Uses pymupdf.
"""
import sys
import urllib.request
import fitz  # pymupdf


def extract(aid: str) -> None:
    url = f"https://arxiv.org/pdf/{aid}"
    raw = f".tmp/pdf-{aid}.bin"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (papercast research)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    with open(raw, "wb") as f:
        f.write(data)
    doc = fitz.open(raw)
    n = doc.page_count

    def slice_pages(lo: int, hi: int) -> str:
        return "\n\n".join(
            doc[i].get_text() for i in range(max(0, lo), min(n, hi))
        )

    open(f"episodes/feed/text/{aid}.txt", "w").write(slice_pages(0, 8))
    if n > 8:
        open(f"episodes/feed/text/{aid}-more.txt", "w").write(slice_pages(8, 16))
    if n > 19:
        open(f"episodes/feed/text/{aid}-experiments.txt", "w").write(slice_pages(19, 29))
    print(f"{aid}: {n} pages, {len(data)//1024} KB")


if __name__ == "__main__":
    for aid in sys.argv[1:]:
        extract(aid)
