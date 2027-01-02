#!/bin/bash
# No dialogs, workspaces or installed libraries required.
set -eu
cd "$(dirname "$0")/../.."
scratch=$(mktemp -d)
trap 'rm -f "$scratch/lib.scpt" "$scratch/test.applescript"; rmdir "$scratch"' EXIT
iconv -f UTF-16 -t UTF-8 "Scripts/Applescript Utilities.applescript" > "$scratch/test.applescript"
cat >> "$scratch/test.applescript" <<'PROBE'

on checkCleanup()
	if QS_PENDING is not missing value then error "Context leak"
	if QS_LINK_LIBRARY is not missing value then error "Library leak"
end checkCleanup
PROBE
osacompile -o "$scratch/lib.scpt" "$scratch/test.applescript"
osascript - "$scratch/lib.scpt" <<'AS'
on run argv
	set lib to load script (POSIX file (item 1 of argv))
	if lib's checkedChoice({"No"}) is not {"No"} then error "No"
	if lib's cancelButtonFor({"Cancel", "OK"}, missing value) is not "Cancel" then error "Cancel"
	if lib's numberFromDialog({text returned:"-6"}) is not -6 then error "Number"
	try
		lib's checkedChoice(false)
		error "Missed cancel"
	on error msg number n
		if n is not -128 then error msg number n
	end try
	script nested
		on run
			error number -128
		end run
	end script
	try
		lib's runLinked(nested, {"test"})
		error "Lost nested cancel"
	on error msg number n
		if n is not -128 then error msg number n
	end try
	lib's checkCleanup()
	try
		lib's numberFromDialog({text returned:"abc"})
		error "Accepted invalid number"
	on error msg number n
		if n is -128 or msg is "Accepted invalid number" then error msg number n
	end try
	return "PASS"
end run
AS
