"""Re-pull true HF upvotes for the 2026-12-11 batch candidates.

Fetches https://huggingface.co/api/papers/<id> for every candidate, prints a
ranking, and verifies which papers make the top-6 cut.
"""
import json, urllib.request, time

ids = [
 "2612.15230","2612.17246","2612.15466","2612.17172","2612.16321","2612.15631",
 "2612.17119","2611.40844","2612.16984","2612.14377","2612.15910","2612.05288",
 "2612.13611","2612.13730","2612.16310",
]
res = {}
for i in ids:
    try:
        req = urllib.request.Request(f"https://huggingface.co/api/papers/{i}",
            headers={"User-Agent": "Mozilla/5.0 (papercast-nightly)"})
        with urllib.request.urlopen(req, timeout=30) as r:
            d = json.loads(r.read())
        res[i] = (d.get("upvotes", 0) or 0, d.get("title", "")[:80])
    except Exception as e:
        res[i] = (None, f"ERR {e}")
    time.sleep(1.5)

for i, (u, t) in sorted(res.items(), key=lambda kv: (kv[1][0] is None, -(kv[1][0] or 0))):
    print(i, u, "|", t)
