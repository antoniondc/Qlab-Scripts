#!/bin/bash
set -euo pipefail
backend="$(cd "$(dirname "$0")/../../../Tools/QLab Advanced Scripts Manager /Source" && pwd)/ManagerBackend.sh"
tmp="$(mktemp -d /tmp/qlab-archive.XXXXXX)"
trap 'rm -rf "$tmp"' EXIT
export QLAB_MANAGER_TEST_ONLY=1
run(){ bash "$backend" "$1" "$tmp/state" "$tmp/library" "${@:2}"; }
prepare(){ run download local master "$tmp/source"; run prepare 5 > "$tmp/summary"; }
s="$tmp/source/Scripts"
mkdir -p "$s/V5/Files/AutoSave.app" "$s/V5/Cue/Inspector/Audio Level" "$s/Recall Script" "$tmp/library"
items=('V5/Files/AutoSave.app' 'V5/Files/AutoSave.scpt' 'Recall Script/Audio convertion.applescript' 'V5/Cue/Inspector/Audio Level/Route cues to template.scpt')
echo data > "$s/V5/Files/AutoSave.app/test"
for item in "${items[@]:1}" 'Recall Script/Media Convert.applescript' 'V5/Cue/Inspector/Audio Level/Apply Cue Template.scpt'; do echo original > "$s/$item"; done
prepare
run apply no
for item in "${items[@]}"; do rm -rf "$s/$item"; done
prepare
grep -q '^ARCHIVE: 4' "$tmp/summary"
run apply no
for item in "${items[@]}"; do
 test ! -e "$tmp/library/$item"
 test -e "$(cat "$tmp/state/last-transaction")/previous/$item"
done
prepare
! grep -E '^(RETIRED|ARCHIVE)' "$tmp/summary"
run rollback
for item in "${items[@]}"; do test -e "$tmp/library/$item"; done
echo edited > "$tmp/library/V5/Files/AutoSave.scpt"
prepare
grep -q '^CONFLICT .*AutoSave.scpt' "$tmp/summary"
run apply no
grep -q edited "$tmp/library/V5/Files/AutoSave.scpt"
echo PASS
