#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/../../../Tools/QLab Advanced Scripts Manager /Source"
t="$(mktemp -d /tmp/qlab-manager-logger.XXXXXX)"
trap 'rm -rf "$t"' EXIT
export QLAB_MANAGER_TEST_ONLY=1
for major in 3 4 5; do
 repo="$t/repo-$major"
 mkdir -p "$repo/Scripts/V$major/Tools" "$repo/Tools"
 touch "$repo/Scripts/V$major/Tools/Show Logger.applescript"
 for name in QLabLogger "Show Logger"; do
  for sub in Engine Native Web; do
   mkdir -p "$repo/Tools/$name/$sub"
   for f in "../../QLabLogger/$sub/"*; do
    if [[ -f "$f" ]]; then cp "$f" "$repo/Tools/$name/$sub/"; fi
   done
  done
  bash ./ManagerBackend.sh download "$t/state" "$t/lib" local local "$repo"
  snapshot="$(cat "$t/state/source-current")/Show Logger Runtime Source"
  for f in Engine/logger.py Web/report.html Native/marker.c; do
   cmp "$repo/Tools/$name/$f" "$snapshot/${f##*/}"
  done
  mv "$repo/Tools/$name" "$t/$major-$name"
 done
done
echo 'Logger sources OK'
