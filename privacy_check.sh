#!/usr/bin/env bash
# Reelmind privacy check: run in the repo folder BEFORE every push.
# Looks for things that must never be public: e-mail addresses, API keys,
# login/cookie data, share-link tokens, and downloaded media files.
# Exit code 1 means something was found.

set -u
found=0

echo "Checking for sensitive content in: $(pwd)"

check_pattern() {
  local label="$1" pattern="$2"
  local hits
  hits=$(grep -rIEn --exclude-dir=.git --exclude=privacy_check.sh "$pattern" . 2>/dev/null)
  if [ -n "$hits" ]; then
    echo "FOUND ($label):"
    echo "$hits" | head -n 10
    found=1
  fi
}

check_pattern "e-mail address"        '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
check_pattern "API key or token"      '(sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AIza[0-9A-Za-z_-]{20,}|xox[baprs]-[A-Za-z0-9-]{10,})'
check_pattern "cookie or session"     '(sessionid|csrftoken|cookies?\.txt|Authorization: *Bearer)'
check_pattern "share-link token"      'stkn='
check_pattern "private path"          '(/Users/[A-Za-z0-9_-]+|/home/[A-Za-z0-9_-]+|C:\\Users\\)'

media=$(find . -path ./.git -prune -o -type f \( -iname '*.mp4' -o -iname '*.mov' -o -iname '*.mp3' -o -iname '*.m4a' -o -iname '*.wav' -o -iname '*.webm' -o -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.png' -o -iname '.env' -o -iname 'cookies*' \) -print)
if [ -n "$media" ]; then
  echo "FOUND (media or secret files):"
  echo "$media" | head -n 20
  found=1
fi

if [ "$found" -eq 0 ]; then
  echo "OK: nothing sensitive found. Still read your files once before pushing."
else
  echo "STOP: remove or git-ignore the items above before you publish."
  exit 1
fi
