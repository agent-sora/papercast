#!/usr/bin/env python
"""Re-pull true upvote counts from the HF papers API for a day's fetched feed.

The selected-*.json shortlist carries stale/zero upvote counts (the snapshot
is taken at fetch time). This script re-pulls
https://huggingface.co/api/papers/<id> for every paper in the day's feed,
prints a ranked table, and writes the ranking to .tmp/upvotes-<date>.json.

Usage:
    .venv/bin/python debugging/upvote_rank.py [papers-date]
Defaults to today's feed file (episodes/feed/papers-YYYY-MM-DD.json).
"""
import json
import sys
import time
import urllib.request
from datetime import date
from pathlib import Path

PC = Path(__file__).resolve().parent.parent
DATE = sys.argv[1] if len(sys.argv) > 1 else date.today().isoformat()
feed_path = PC / f"episodes/feed/papers-{DATE}.json"

feed = json.load(open(feed_path))["papers"]
ids = [p["arxiv_id"] for p in feed]
titles = {p["arxiv_id"]: p["title"] for p in feed}
print(f"pulling {len(ids)} papers for {DATE}", file=sys.stderr)

res = {}
for pid in ids:
    try:
        req = urllib.request.Request(
            f"https://huggingface.co/api/papers/{pid}",
            headers={"User-Agent": "papercast/1.0 (nightly upvote refresh)"},
        )
        d = json.load(urllib.request.urlopen(req, timeout=20))
        res[pid] = int(d.get("upvotes", 0) or 0)
    except Exception as e:  # tolerate per-id failures; keep going
        res[pid] = -1
        print(f"  ERR {pid}: {e}", file=sys.stderr)
    time.sleep(0.5)

ranked = sorted(res.items(), key=lambda kv: -kv[1])
out = {"date": DATE, "ranking": [{"id": k, "upvotes": v, "title": titles[k]} for k, v in ranked]}
(PC / f".tmp/upvotes-{DATE}.json").write_text(json.dumps(out, indent=2))
for up, pid in ranked:
    print(f"{up!s:>5}  {pid}  {titles[pid][:95]}")
