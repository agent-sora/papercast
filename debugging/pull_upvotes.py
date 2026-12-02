"""Pull true HuggingFace upvote counts for a day's paper candidates.

Usage: python debugging/pull_upvotes.py <papers-<D>.json> <out-true-upvotes.json>
Fetches https://huggingface.co/api/papers/<id> for every arxiv id in the
day's feed with honest pacing; prints a ranked table (upvotes, id, title).
Network failures are recorded as null and the script still exits 0 so the
nightly flow can proceed with whatever came back.
"""
import json
import sys
import time
import urllib.request


def main():
    feed_path, out_path = sys.argv[1], sys.argv[2]
    feed = json.load(open(feed_path))
    ids = [p["arxiv_id"] for p in feed["papers"]]

    up = {}
    for aid in ids:
        url = f"https://huggingface.co/api/papers/{aid}"
        for attempt in range(3):
            try:
                req = urllib.request.Request(
                    url, headers={"User-Agent": "papercast-nightly/1.0"}
                )
                with urllib.request.urlopen(req, timeout=20) as r:
                    up[aid] = json.load(r).get("upvotes", 0)
                break
            except Exception:
                if attempt == 2:
                    up[aid] = None
                time.sleep(3)
        time.sleep(1.2)

    json.dump(up, open(out_path, "w"), indent=1)

    rows = [(up.get(i), p["title"][:80], i) for i, p in zip(ids, feed["papers"])]
    rows.sort(key=lambda r: -(r[0] or -1))
    for u, t, i in rows:
        print(u, i, t)
    ok = sum(1 for v in up.values() if v is not None)
    print("fetched ok:", ok, "/", len(ids))


if __name__ == "__main__":
    main()
