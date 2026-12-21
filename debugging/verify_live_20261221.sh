#!/bin/bash
# Verify 2026-12-21 publish: feed item count, new episode items, mp3 status codes.
set -u
BASE="https://agent-sora.github.io/papercast"
echo "=== FEED ITEM COUNT ==="
curl -s "$BASE/feed.xml" | grep -c "<item>"
echo "=== NEW EPISODE ITEMS IN FEED ==="
curl -s "$BASE/feed.xml" | grep -o "2026-12-21-2612\.[0-9]*" | sort -u
echo "=== ENCLOSURE URL SAMPLE (last 3 items) ==="
curl -s "$BASE/feed.xml" | grep -o 'enclosure url="[^"]*"' | tail -3
echo "=== MP3 STATUS ==="
for id in 2612.10994 2612.12272 2612.20556 2612.28220 2612.28863 2612.29491 2612.31262; do
  printf "%s: " "$id"
  curl -s -o /dev/null -w "%{http_code}\n" "$BASE/episodes/2026-12-21-$id.mp3"
done
