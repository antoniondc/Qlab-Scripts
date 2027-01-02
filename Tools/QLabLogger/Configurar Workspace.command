#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
major=${1:-5}
case "$major" in 3|4|5) ;; *) echo "Use 3, 4 or 5" >&2; exit 2;; esac
sed "s/com.figure53.QLab.5/com.figure53.QLab.$major/g; s/QLab 5[.]/QLab $major./g" Native/Setup.applescript | /usr/bin/osascript -
