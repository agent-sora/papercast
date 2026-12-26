"""Re-pull true Hugging Face upvotes for the selected shortlist (stale/zero in selected-*.json).

Reads episodes/feed/selected-<D>.json, hits https://huggingface.co/api/papers/<id>
for every candidate, writes episodes/feed/true_upvotes-<D>.json, and prints the
ranking. Usage: .venv/bin/python debugging/true_upvotes.py 2026-12-25
"""
import json, sys, time, urllib.request

DAY = sys.argv[1] if len(sys.argv) > 1 else "2026-12-25"
SEL = f"episodes/feed/selected-{DAY}.json"
OUT = f"episodes/feed/true_upvotes-{DAY}.json"

def fetch(pid):
    req = urllib.request.Request(
        f"https://huggingface.co/api/papers/{pid}",
        headers={"User-Agent": "papercast-nightly/1.0 (personal feed)"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())

sel = json.load(open(SEL))
out = {}
for e in sel:
    pid = (e.get("arxiv_id") or e.get("id")) if isinstance(e, dict) else e
    title = e.get("title", "") if isinstance(e, dict) else ""
    for attempt in range(3):
        try:
            info = fetch(pid)
            out[pid] = {"upvotes": info.get("upvotes", 0), "title": info.get("title", title)}
            print(f"{pid} {info.get('upvotes')}  {info.get('title','')[:80]}")
            break
        except Exception as ex:
            print(f"{pid} attempt {attempt+1} failed: {ex}")
            time.sleep(3)
    time.sleep(1.5)

json.dump(out, open(OUT, "w"), indent=1)
ranked = sorted(out.items(), key=lambda kv: -kv[1]["upvotes"])
print("\nRANKED:")
for pid, v in ranked:
    print(f"{v['upvotes']:>5}  {pid}  {v['title'][:90]}")
