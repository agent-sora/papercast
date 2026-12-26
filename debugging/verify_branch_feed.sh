#!/bin/bash
# Confirm the pushed gh-pages feed.xml (source of truth) contains the 8 new items.
set -u
PC=/home/patrick/papercast
git -C "$PC" cat-file -p origin/gh-pages:feed.xml > "$PC/.tmp/branch_feed.xml"
echo "branch feed items: $(grep -c '<item>' "$PC/.tmp/branch_feed.xml")"
echo "branch feed 12-26 items: $(grep -c '2026-12-26-2612' "$PC/.tmp/branch_feed.xml")"
echo "branch feed newest pubDate:"
grep -o -E '<pubDate>[^<]+' "$PC/.tmp/branch_feed.xml" | head -2
