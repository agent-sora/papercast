"""Dump the full day feed (papers-<D>.json) to scan for standing-rule patterns."""
import json
f = json.load(open("/home/patrick/papercast/episodes/feed/papers-2026-12-25.json"))
for k, v in f.items():
    print("KEY:", repr(k), type(v), (len(v) if isinstance(v, (list, dict, str)) else ""))
    if isinstance(v, list) and v and isinstance(v[0], dict):
        for p in v:
            pid = p.get("arxiv_id") or p.get("id")
            t = p.get("title") or ""
            s = (p.get("summary") or "")[:400].replace("\n", " ")
            u = p.get("upvotes")
            print("=" * 100)
            print(pid, "| up:", u, "|", t)
            print(s)
