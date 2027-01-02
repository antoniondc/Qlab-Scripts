#!/bin/bash
set -eu
umask 077
cd "$(dirname "$0")"
major=${1:-5}
case "$major" in 3|4|5) ;; *) echo "Use 3, 4 or 5" >&2; exit 2;; esac
lib="$HOME/Library/Script Libraries/Qlab"
runtime="$HOME/Library/Application Support/QLab Show Logger"
if [[ "$major" != 5 ]]; then runtime="$lib/V$major/Tools/Show Logger Runtime"; fi
test -f "$lib/Applescript Utilities.scpt" || { echo "Instale Utilities 1.24.0+ primeiro."; exit 1; }
if [[ "$major" == 3 ]]; then
    osascript - "$lib/Applescript Utilities.scpt" <<'AS'
on run argv
    set utils to load script POSIX file (item 1 of argv)
    if not (utils's requireLibraryVersion("1.24.0")) then error "Utilities 1.24.0 required"
end run
AS
fi
mkdir -p "$runtime" "$lib/V$major/Tools" "$lib/Recall Script"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
/usr/bin/clang -Os Native/marker.c -o "$tmp/marker-send"
sed "s/com.figure53.QLab.5/com.figure53.QLab.$major/g" Native/Setup.applescript > "$tmp/Setup.applescript"
for f in ../../Scripts/"Recall Script"/Show\ Logger\ -\ *.applescript "$tmp/Setup.applescript"; do
    osacompile -o "$tmp/$(basename "$f").scpt" "$f"
done
osacompile -o "$tmp/Show Logger.scpt" "../../Scripts/V$major/Tools/Show Logger.applescript"
/usr/bin/python3 -B Engine/control.py --help >/dev/null
install -m 700 "$tmp/marker-send" "$runtime/marker-send"
if [[ ! -e "$runtime/exports.json" ]]; then install -m 600 Engine/exports.json "$runtime/exports.json"; fi
for f in session_notes.py control.py timing.py logger.py event_writer.py recovery.py wire.py; do
    install -m 600 "Engine/$f" "$runtime/$f"
done
install -m 600 "$tmp/Show Logger.scpt" "$lib/V$major/Tools/Show Logger.scpt"
for f in ../../Scripts/"Recall Script"/Show\ Logger\ -\ *.applescript; do
    install -m 600 "$f" "$lib/Recall Script/$(basename "$f")"
done
install -m 600 Web/report.html Native/midi.swift "$runtime/"
bash Engine/helper.sh "$runtime"
echo "Show Logger instalado. Use Configurar Workspace.command $major em cada projeto."
