#!/bin/bash
# Exercise the actual cross-process claim without running any cues.
set -euo pipefail
cd "$(dirname "$0")/../.."
scratch=$(mktemp -d)
trap 'rm -f "$scratch"/{claim.applescript,lib.scpt,result.*} ; rmdir "$scratch"' EXIT
osacompile -o "$scratch/lib.scpt" "Scripts/Applescript Utilities.applescript"
cat > "$scratch/claim.applescript" <<'APPLESCRIPT'
on run argv
	set lib to load script (POSIX file (item 1 of argv))
	return lib's claimKeyPress((item 2 of argv) as integer, item 3 of argv)
end run
APPLESCRIPT
# Negative test serials cannot collide with real key-downs.
first=$(( -1000000 - $$ * 2 ))
for serial in "$first" "$((first + 1))"; do
  for worker in 1 2 3 4; do
    osascript "$scratch/claim.applescript" "$scratch/lib.scpt" "$serial" "Cue:Add Cue.scpt" > "$scratch/result.$worker" &
  done
  wait
  test "$(osascript "$scratch/claim.applescript" "$scratch/lib.scpt" "$serial" "View:Undo Go.scpt")" = true
  test "$(cat "$scratch"/result.* | grep -cx true)" = 1
  test "$(cat "$scratch"/result.* | grep -cx false)" = 3
done
echo "PASS: one winner per event, two distinct events"
