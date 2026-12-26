#!/bin/bash
# Live-verify the 2026-12-26 publish: feed count, new items, each MP3 status.
set -u
PC=/home/patrick/papercast
BASE="https://agent-sora.github.io/papercast"
IDS="31967 32186 35524 38897 39353 39578 41057 41368"
F="$PC/.tmp/feedcheck_live.xml"
curl -s "$BASE/feed.xml?cb=$RANDOM" -o "$F"
echo "total items: $(grep -c '<item>' "$F")"
echo "12-26 items: $(grep -c '2026-12-26-2612' "$F")"
echo "=== mp3 status ==="
for id in $IDS; do
  code=$(curl -s -o /dev/null -w "%{http_code} %{size_download}" "$BASE/episodes/2026-12-26-2612.$id.mp3?cb=$RANDOM")
  echo "2612.$id -> $code"
done
