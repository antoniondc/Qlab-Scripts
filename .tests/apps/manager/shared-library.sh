#!/bin/bash
set -euo pipefail
backend="$(cd "$(dirname "$0")/../../../Tools/QLab Advanced Scripts Manager /Source" && pwd)/ManagerBackend.sh"
t="$(mktemp -d /tmp/qlab-shared-library.XXXXXX)"
trap 'rm -rf "$t"' EXIT
export QLAB_MANAGER_TEST_ONLY=1
manager(){ bash "$backend" "$1" "$t/state" "$t/library" "${@:2}"; }
mkdir -p "$t/library" "$t/repo/Scripts/Recall Script"
echo 'return true' > "$t/repo/Scripts/Recall Script/Test.applescript"
for major in 3 4 5; do
  mkdir -p "$t/repo/Scripts/V$major/Tools"
  echo "return $major" > "$t/repo/Scripts/V$major/Tools/Test.applescript"
done
manager download local master "$t/repo"
for major in 4 3 5 3; do
  manager prepare "$major" yes >/dev/null
  manager apply no "$(cat "$t/state/plan-current")" >/dev/null
done
test ! -e "$t/library/Tools/Test.scpt"
cmp "$t/repo/Scripts/Recall Script/Test.applescript" "$t/library/Recall Script/Test.applescript"
for major in 3 4 5; do
  osadecompile "$t/library/V$major/Tools/Test.scpt" | grep -Fx "return $major"
done
