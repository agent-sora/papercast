#!/usr/bin/env python3
"""Fetch TRUE upvotes from the HF API for a set of candidate arXiv ids.

The upvote counts stored in selected-*.json snapshots are often stale or
zero, so nightly picks must be re-ranked against the live API
(https://huggingface.co/api/papers/<id>). This script re-pulls every id in
the given list with honest pacing (1s), tolerates per-id failures, and
writes episodes/feed/true_upvotes-<date>.json.

Usage: debugging/fetch_true_upvotes.py <selected-json> <out-json>
"""
import json, sys, time, urllib.request

PC = "/home/patrick/papercast"

def fetch(id):
    req = urllib.request.Request(
        f"https://huggingface.co/api/papers/{id}",
        headers={"User-Agent": "papercast-nightly/1.0 (contact: patrick)"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read())

def main():
    sel_path, out_path = sys.argv[1], sys.argv[2]
    sel = json.load(open(sel_path))
    results = {}
    for p in sel:
        pid = p.get("arxiv_id") or p.get("id")
        try:
            d = fetch(pid)
            results[pid] = {"upvotes": d.get("upvotes"), "title": d.get("title")}
            time.sleep(1.0)
        except Exception as e:
            results[pid] = {"upvotes": None, "title": p.get("title"), "error": str(e)}
            time.sleep(3)
    for pid, r in sorted(results.items(), key=lambda kv: (kv[1].get("upvotes") is None,
                                                          -(kv[1].get("upvotes") or 0))):
        print(pid, r.get("upvotes"), "|", (r.get("title") or "")[:70])
    json.dump(results, open(out_path, "w"), indent=1)
    print("saved", out_path)

if __name__ == "__main__":
    main()
