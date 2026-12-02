"""Verify the 2026-12-02 episode batch is live on GitHub Pages.

Checks, per the nightly STOP/VERIFY contract:
1. feed.xml contains the day's 9 episodes (count of "2026-12-02").
2. Every new mp3 returns HTTP 200 from the live base URL.
3. origin/gh-pages (fetched fresh) still carries .nojekyll and all 9 mp3s.
Prints a PASS/FAIL summary line; exit code 0 iff all pass.
"""
import re
import subprocess
import sys
import urllib.request

PC = "/home/patrick/papercast"
BASE = "https://agent-sora.github.io/papercast"
DAY = "2026-12-02"


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "papercast-verify/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def main() -> int:
    ids = [l.strip() for l in open(f"{PC}/episodes/feed/picks/ids-{DAY}.txt") if l.strip()]
    feed = get(f"{BASE}/feed.xml").decode("utf-8", "replace")
    feed_day_count = feed.count(DAY)
    feed_ok = feed_day_count >= len(ids) * 2  # each episode: link + enclosure date-ish

    mp3_ok = 0
    for i in ids:
        url = f"{BASE}/episodes/{DAY}-{i}.mp3"
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                code = r.status
        except Exception as e:
            code = f"ERR {e}"
        print(f"{i}: {code}")
        if code == 200:
            mp3_ok += 1

    subprocess.run(["git", "-C", PC, "fetch", "-q", "origin", "gh-pages"], check=False)
    tree = subprocess.run(
        ["git", "-C", PC, "ls-tree", "-r", "origin/gh-pages", "--name-only"],
        capture_output=True, text=True, check=True).stdout
    nojekyll = "nojekyll" in tree.split("\n")
    day_mp3s_in_branch = len(re.findall(rf"episodes/{DAY}-[0-9.]+\.mp3", tree))

    print(f"feed {DAY} mentions: {feed_day_count} (need >= {len(ids)*2})")
    print(f"mp3 live 200s: {mp3_ok}/{len(ids)}")
    print(f"gh-pages .nojekyll: {nojekyll}; gh-pages {DAY} mp3s: {day_mp3s_in_branch}")
    ok = feed_ok and mp3_ok == len(ids) and nojekyll and day_mp3s_in_branch == len(ids)
    print("ALL PASS" if ok else "VERIFY FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
