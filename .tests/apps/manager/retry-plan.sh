#!/bin/bash
set -euo pipefail
backend="$(cd "$(dirname "$0")/../../../Tools/QLab Advanced Scripts Manager /Source" && pwd)/ManagerBackend.sh"
t="$(mktemp -d /tmp/qlab-manager-retry.XXXXXX)"
trap 'rm -rf "$t"' EXIT
export QLAB_MANAGER_TEST_ONLY=1
manager(){ bash "$backend" "$1" "$t/state" "$t/library" "${@:2}"; }
mkdir -p "$t/repo/Scripts/V5/Tools" "$t/library"
echo 'return true' > "$t/repo/Scripts/V5/Tools/X.applescript"
manager download local master "$t/repo"
manager prepare 5 > /dev/null
plan=$(cat "$t/state/plan-current")
touch "$t/library/change"
if manager apply no "$plan" 2>/dev/null; then exit 1; fi
manager status | grep -F "Prepared plan: $plan"
rm "$t/library/change"
manager apply no "$plan"
test ! -e "$t/state/plan-current"
manager prepare 5 >/dev/null
plan=$(cat "$t/state/plan-current")
if manager discard wrong 2>/dev/null; then exit 1; fi
manager discard "$plan"
test ! -e "$t/state/plan-current"
echo PASS
