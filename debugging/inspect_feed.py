"""Dump the schema of the selected shortlist and the full day feed (titles only)."""
import json
d = json.load(open("/home/patrick/papercast/episodes/feed/selected-2026-12-25.json"))
print("selected:", len(d), "entries; keys:", sorted(d[0].keys()) if d else None)
print(json.dumps(d[:3], indent=1)[:1200])
f = json.load(open("/home/patrick/papercast/episodes/feed/papers-2026-12-25.json"))
print("\nfeed:", len(f), "papers")
for p in f:
    print(p.get("id") or p.get("paper", {}).get("id"), "|", (p.get("title") or p.get("paper", {}).get("title", ""))[:100], "| up:", p.get("upvotes") or p.get("paper", {}).get("upvotes"))
