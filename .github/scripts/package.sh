#!/bin/bash
# Build from tracked sources in a fresh directory. Never overwrite working apps.
set -euo pipefail
out="${1:?Provide a new absolute output directory}"
[[ "$out" == /* ]] || exit 2
mkdir -p "$out"
shift
if (( $# == 0 )); then set -- manager remote exchange logger; fi
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
root="$stage/QLab-Scripts"
mkdir "$root"
git ls-files -z -- Templates Tools 'Scripts/V*/Tools/Show Logger.applescript' 'Scripts/Recall Script/Show Logger - *.applescript' \
  ':(exclude)Tools/QLab Advanced Scripts Manager /*.app/**' \
  ':(exclude)Tools/QLabRemote/QLab Remote.app/**' | tar -cf - --null -T - | tar -xf - -C "$root"
cd "$root"
manager='Tools/QLab Advanced Scripts Manager '
app='QLab Advanced Scripts Manager.app'
# Preserve Unix modes, including the executable bits of applets and helpers.
export COPYFILE_DISABLE=1
archive() {
  local name=$1
  shift
  zip -qry "$out/$name.zip" "$@" -x '*/.DS_Store' '*/__pycache__/*' '*.pyc'
  unzip -tq "$out/$name.zip"
}
for component in "$@"; do
  case "$component" in
    manager)
      bash "$manager/Source/Build.sh" "$root/$manager/$app"
      codesign --verify --deep --strict "$manager/$app"
      cd "$manager"
      archive QLab-Manager "$app"
      cd "$root"
      ;;
    remote)
      zsh Tools/QLabRemote/Build.command
      codesign --verify --strict 'Tools/QLabRemote/QLab Remote.app'
      archive "QLab-Remote-$(uname -m)" Tools/QLabRemote
      ;;
    exchange)
      bash Tools/QLabExchange/build.command
      cd Tools/QLabExchange
      codesign --verify --strict 'QLab Exchange.app'
      archive QLab-Exchange 'QLab Exchange.app' README.md
      cd "$root"
      ;;
    logger)
      archive QLab-Logger Tools/QLabLogger Scripts/V*/Tools/"Show Logger.applescript" Scripts/"Recall Script"/Show\ Logger\ -\ *.applescript
      ;;
    *) exit 2 ;;
  esac
done
