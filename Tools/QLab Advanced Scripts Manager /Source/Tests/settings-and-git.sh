#!/bin/bash
# Uses an isolated Git repo and URL rewrite. No network or production changes.
set -euo pipefail
BACKEND="$(cd "$(dirname "$0")/.." && pwd)/ManagerBackend.sh"
T="$(mktemp -d /tmp/qlab-manager-settings.XXXXXX)"
trap 'rm -rf "$T"' EXIT
export QLAB_MANAGER_TEST_ONLY=1
S="$T/state"; D="$T/library"; R="$T/repo"
URL=https://github.com/example/fixture.git
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0="url.file://$R.insteadOf" GIT_CONFIG_VALUE_0="$URL"
run(){ /bin/bash "$BACKEND" "$1" "$S" "$D" "${@:2}"; }
mkdir -p "$R/Scripts/V5/Tools" "$R/Scripts/Recall Scripts"
git -C "$R" init -q -b master
git -C "$R" config user.name Fixture
git -C "$R" config user.email fixture@example.invalid
printf 'return "tag"\n' > "$R/Scripts/V5/Tools/Test.applescript"
printf 'return "recall"\n' > "$R/Scripts/Recall Scripts/Recall.applescript"
git -C "$R" add .
git -C "$R" commit -qm 'Tag version'
git -C "$R" tag -a same -m 'Annotated tag'
git -C "$R" switch -qc same
printf 'return "branch"\n' > "$R/Scripts/V5/Tools/Test.applescript"
git -C "$R" commit -qam 'Branch version'
run refs "$URL" > "$T/refs"
grep -Fxq refs/heads/master "$T/refs"
grep -Fxq refs/heads/same "$T/refs"
grep -Fxq refs/tags/same "$T/refs"
test "$(wc -l < "$T/refs" | tr -d ' ')" = 3
run download github refs/tags/same "$URL"
run prepare 5 yes
run apply no
test "$(osascript "$D/V5/Tools/Test.scpt")" = tag
test -f "$D/Recall Script/Recall.applescript"
run download github refs/heads/same "$URL"
run prepare 5 no | tee "$T/skip"
grep -Fq 'EXCLUDED' "$T/skip"
if run apply no "$T/not-reviewed" > "$T/stale" 2>&1; then echo 'FAIL: stale review accepted'; exit 1; fi
grep -Fq 'Reviewed plan was replaced' "$T/stale"
run apply no "$(cat "$S/plan-current")"
test "$(osascript "$D/V5/Tools/Test.scpt")" = branch
test -f "$D/Recall Script/Recall.applescript"
run status > "$T/status"
grep -Fq 'Installed scripts: 2' "$T/status"
printf 'custom\n' > "$D/custom.txt"
run uninstall-preview > "$T/uninstall"
grep -Fq 'REMOVE    V5/Tools/Test.scpt' "$T/uninstall"
run uninstall
test ! -e "$D/V5/Tools/Test.scpt"
test -f "$D/custom.txt"
run rollback
test "$(osascript "$D/V5/Tools/Test.scpt")" = branch
test -f "$D/custom.txt"
echo 'PASS: branch/tag disambiguation, annotated tag filtering, Recall exclusion, status, managed uninstall and rollback.'
