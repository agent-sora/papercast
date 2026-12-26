#!/usr/bin/env python3
"""Rank selected papers by TRUE upvotes from the HF papers API.

Fetches https://huggingface.co/api/papers/<id> for every entry in the given
selected-*.json shortlist (parallel, 3 retries, 2s backoff) and prints
`arxiv_id <TAB> true_upvotes <TAB> title`, sorted descending by upvotes.
Used by the nightly cron to rebuild the picks list from live counts, since
the cached upvotes in the snapshot are stale (often zero).
"""
import json
import sys
import time
import urllib.request
import concurrent.futures


def fetch(i):
    for attempt in range(3):
        try:
            req = urllib.request.Request(
                f"https://huggingface.co/api/papers/{i}",
                headers={"User-Agent": "papercast-nightly/1.0"},
            )
            with urllib.request.urlopen(req, timeout=20) as r:
                data = json.load(r)
            return i, data.get("upvotes"), data.get("title", "")
        except Exception as e:  # noqa: BLE001
            if attempt == 2:
                return i, None, f"ERR {e}"
            time.sleep(2)


def main():
    path = sys.argv[1]
    d = json.load(open(path))
    ids = [p["arxiv_id"] for p in d]
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for i, u, t in ex.map(fetch, ids):
            results[i] = (u, t)
    rows = sorted(results.items(), key=lambda kv: -(kv[1][0] or -1))
    for i, (u, t) in rows:
        print(f"{i}\t{u}\t{t[:100]}")


if __name__ == "__main__":
    main()
