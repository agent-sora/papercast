"""Re-date the 5 orphaned 2026-12-25 drafts to TODAY (2026-12-26) per R1,
rename the files, and refresh their stale front-matter Upvotes to the true HF
values. Body text is preserved verbatim.
Usage: .venv/bin/python debugging/redate_batch.py
"""
import os, re, shutil

BASE = "/home/patrick/papercast/episodes"
OLD_DAY = "2026-12-25"
NEW_DAY = "2026-12-26"
# id -> true upvotes (re-pulled from HF API this run)
UPS = {
    "2612.31967": 79,
    "2612.32186": 73,
    "2612.39353": 47,
    "2612.39578": 36,
    "2612.41368": 31,
}

for pid, up in UPS.items():
    src = f"{BASE}/{OLD_DAY}-{pid}.md"
    dst = f"{BASE}/{NEW_DAY}-{pid}.md"
    if not os.path.exists(src):
        print(f"MISSING {src}")
        continue
    text = open(src).read()
    # Day line
    text = re.sub(r"^Day: " + re.escape(OLD_DAY) + r"\s*$", f"Day: {NEW_DAY}", text, flags=re.M)
    # Upvotes line (whatever stale value -> true)
    text = re.sub(r"^Upvotes: \d+\s*$", f"Upvotes: {up}", text, flags=re.M)
    # safety: ensure no leftover OLD_DAY in front matter Day
    open(dst, "w").write(text)
    os.remove(src)
    # verify
    head = open(dst).read().split("---")[1]
    day = [l for l in head.splitlines() if l.startswith("Day:")]
    uv = [l for l in head.splitlines() if l.startswith("Upvotes:")]
    print(f"OK {pid}: {os.path.basename(dst)} | {day} | {uv}")
print("REDATE_DONE")
