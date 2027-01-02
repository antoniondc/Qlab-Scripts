#!/bin/bash
# Regression test: uses only a disposable library and source under /tmp.
set -euo pipefail
BACKEND="$(cd "$(dirname "$0")/../../../Tools/QLab Advanced Scripts Manager /Source" && pwd)/ManagerBackend.sh"
T="$(mktemp -d /tmp/qlab-manager-partial.XXXXXX)"
trap 'rm -rf "$T"' EXIT
export QLAB_MANAGER_TEST_ONLY=1
S="$T/state"; D="$T/library"; R="$T/repo"
mkdir -p "$R/Scripts/V5/Tools" "$D/V5/Tools"
run(){ /bin/bash "$BACKEND" "$1" "$S" "$D" "${@:2}"; }
assert(){ if ! "$@"; then printf 'FAIL: %s\n' "$*" >&2; exit 1; fi; }
# Establish a managed installed version, then turn its source into an invalid script.
printf 'return "original"\n' > "$R/Scripts/V5/Tools/Existing Bad.applescript"
printf 'return "unchanged"\n' > "$R/Scripts/V5/Tools/Unchanged.applescript"
run download local master "$R"
run prepare 5
run apply no
OLD="$(awk -F '\t' '$1=="V5/Tools/Existing Bad.scpt"{print}' "$D/.qlab-manager-manifest.tsv")"
printf 'return "legacy"\n' > "$T/legacy.applescript"
osacompile -o "$D/V5/Tools/Legacy Bad.scpt" "$T/legacy.applescript"
printf 'set to\n' > "$R/Scripts/V5/Tools/Existing Bad.applescript"
printf 'set to\n' > "$R/Scripts/V5/Tools/Legacy Bad.applescript"
printf 'set to\n' > "$R/Scripts/V5/Tools/[DEV]Show Selection.applescript"
printf 'return "success one"\n' > "$R/Scripts/V5/Tools/A Valid.applescript"
printf 'return "success two"\n' > "$R/Scripts/V5/Tools/Z Valid.applescript"
run download local master "$R"
run prepare 5 | tee "$T/prepare.txt"
PLAN="$(cat "$S/plan-current")"
assert grep -Fq 'Compiled successfully: 2' "$T/prepare.txt"
assert grep -Fq 'Compilation failed: 3' "$T/prepare.txt"
assert grep -Fq 'Reused unchanged: 1' "$T/prepare.txt"
assert grep -Fq 'V5/Tools/[DEV]Show Selection.applescript' "$T/prepare.txt"
assert grep -Fq 'COMPILE_FAILED' "$PLAN/plan.tsv"
assert test "$(awk -F '\t' '$1=="COMPILE_FAILED"{n++} END{print n+0}' "$PLAN/plan.tsv")" = 3
assert test "$(awk -F '\t' '$1=="RETIRED"{n++} END{print n+0}' "$PLAN/plan.tsv")" = 0
assert test ! -e "$PLAN/tree/V5/Tools/[DEV]Show Selection.scpt"
assert test ! -e "$PLAN/tree/V5/Tools/Existing Bad.scpt"
assert test ! -e "$D/V5/Tools/A Valid.scpt"
assert test "$(osascript "$D/V5/Tools/Existing Bad.scpt")" = original
run apply yes | tee "$T/apply.txt"
assert grep -Fq 'Skipped compilation failures: 3' "$T/apply.txt"
assert test "$(osascript "$D/V5/Tools/A Valid.scpt")" = 'success one'
assert test "$(osascript "$D/V5/Tools/Z Valid.scpt")" = 'success two'
assert test "$(osascript "$D/V5/Tools/Existing Bad.scpt")" = original
assert test "$(osascript "$D/V5/Tools/Legacy Bad.scpt")" = legacy
assert test ! -e "$D/V5/Tools/[DEV]Show Selection.scpt"
assert test "$(awk -F '\t' '$1=="V5/Tools/Existing Bad.scpt"{print}' "$D/.qlab-manager-manifest.tsv")" = "$OLD"
assert test "$(awk -F '\t' '$1=="V5/Tools/Legacy Bad.scpt"{n++} END{print n+0}' "$D/.qlab-manager-manifest.tsv")" = 0
# Subsequent compile attempts still report failures, but don't mutate the library.
HASH="$(shasum -a 256 "$D/.qlab-manager-manifest.tsv")"
run prepare 5 > "$T/retry.txt"
assert grep -Fq 'Compilation failed: 3' "$T/retry.txt"
run apply no > "$T/no-changes.txt"
assert grep -Fq 'No eligible changes' "$T/no-changes.txt"
assert test "$(shasum -a 256 "$D/.qlab-manager-manifest.tsv")" = "$HASH"
# A fresh library with only failing sources must not be created/installed.
D="$T/empty-library"; S="$T/empty-state"; R="$T/empty-repo"
mkdir -p "$R/Scripts/V5/Tools"
printf 'set to\n' > "$R/Scripts/V5/Tools/Broken.applescript"
run download local master "$R"
run prepare 5 > "$T/all-failed.txt"
assert grep -Fq 'Compilation failed: 1' "$T/all-failed.txt"
run apply no > "$T/all-skipped.txt"
assert grep -Fq 'No eligible changes' "$T/all-skipped.txt"
assert test ! -e "$D"
echo 'PASS: partial compilation; managed and legacy failures preserved; newer valid outputs installed; failed new outputs absent; all-failed apply leaves library untouched.'
