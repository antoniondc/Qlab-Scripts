#!/bin/bash
# Build from tracked sources in a fresh directory. Never overwrite working apps.
set -euo pipefail
out="${1:?Provide a new absolute output directory}"
[[ "$out" == /* ]] || exit 2
mkdir "$out"
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
root="$stage/QLab-Scripts"
mkdir "$root"
git ls-files -z -- Scripts Templates Tools README.md CHANGELOG.md Docs/QLab3 \
  'Dev/QLab3/Applescript Utilities.applescript' 'Dev/QLab3/Recall Script' \
  ':(exclude)Tools/QLab Advanced Scripts Manager /*.app/**' \
  ':(exclude)Tools/QLabRemote/QLab Remote.app/**' | tar -cf - --null -T - | tar -xf - -C "$root"
python3 .tests/catalog.py "$out/inventory.json"
cd "$root"
manager='Tools/QLab Advanced Scripts Manager '
app='QLab Advanced Scripts Manager.app'
bash "$manager/Source/Build.sh" "$root/$manager/$app"
zsh Tools/QLabRemote/Build.command
bash Tools/QLabExchange/build.command
for bundle in "$manager/$app" 'Tools/QLabRemote/QLab Remote.app' 'Tools/QLabExchange/QLab Exchange.app'; do
  codesign --verify --strict "$bundle"
done

# Preserve Unix modes, including the executable bits of applets and helpers.
export COPYFILE_DISABLE=1
archive() {
  local name=$1
  shift
  zip -qry "$out/$name.zip" "$@" -x '*/.DS_Store' '*/__pycache__/*' '*.pyc'
  unzip -tq "$out/$name.zip"
}
arch=$(uname -m)
archive QLab-Manager "$manager/$app"
archive "QLab-Remote-$arch" Tools/QLabRemote
archive QLab-Exchange 'Tools/QLabExchange/QLab Exchange.app' Tools/QLabExchange/README.md
archive QLab-Logger Tools/QLabLogger
for v in 4 5; do
  archive "QLab-Scripts-V$v" "Scripts/V$v" 'Scripts/Recall Script' 'Scripts/Applescript Utilities.applescript' Tools/Shared
done
archive QLab-Scripts-V3-Alpha Scripts/V3 Dev/QLab3 Docs/QLab3
mv Scripts/V3 "$stage/V3"
mv Dev "$stage/Dev"
mv Docs/QLab3 "$stage/QLab3"
cd "$stage"
archive "QLab-Scripts-$arch" QLab-Scripts
cd "$out"
shasum -a 256 *.zip inventory.json > SHA256SUMS.txt
shasum -a 256 -c SHA256SUMS.txt
