#!/bin/bash
# Confirm the build + push contain the new 2026-12-21 batch:
#  local site/feed.xml item count + new ids, and origin/gh-pages tree after fetch.
cd /home/patrick/papercast || exit 1
echo "=== LOCAL site/feed.xml ==="
grep -c "<item>" site/feed.xml
grep -o "2026-12-21-2612\.[0-9]*" site/feed.xml | sort -u
echo "=== LOCAL site/ mp3s ==="
ls -1 site/episodes/2026-12-21-*.mp3 2>/dev/null | wc -l
echo "=== origin/gh-pages (fresh fetch) ==="
git fetch -q origin gh-pages
git ls-tree -r --name-only origin/gh-pages | grep "2026-12-21-2612" | sort
echo "=== origin/gh-pages feed item count ==="
git show origin/gh-pages:feed.xml 2>/dev/null | grep -c "<item>"
echo "=== newest item in origin/gh-pages feed ==="
git show origin/gh-pages:feed.xml 2>/dev/null | grep -o "episodes/20[0-9-]*-26[0-9.]*\.mp3" | head -3
