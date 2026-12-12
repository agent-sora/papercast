#!/usr/bin/env bash
# Live-verify the 2026-12-12 publish on the agent-sora.github.io CDN.
# Checks: live feed item count, banner, and HTTP status of the 3 new mp3s.
# The CDN may still be propagating (known Pages lag); the gh-pages branch
# is authoritative and was already verified separately.
set -u
BASE="https://agent-sora.github.io/papercast"
curl -s --max-time 25 "$BASE/feed.xml" -o /home/patrick/papercast/.tmp/live_now.xml
echo "live bytes: $(wc -c < /home/patrick/papercast/.tmp/live_now.xml)"
echo "live items: $(grep -c '<item>' /home/patrick/papercast/.tmp/live_now.xml)"
echo -n "live banner: "; grep -oE 'Last updated[^<]*' /home/patrick/papercast/.tmp/live_now.xml | head -1
echo "=== live mp3 HTTP status ==="
for id in 2612.15230 2612.05288 2612.15170; do
  code=$(curl -s -o /dev/null -w "%{http_code}" --max-time 20 "$BASE/episodes/2026-12-12-$id.mp3")
  echo "$id.mp3 -> HTTP $code"
done
