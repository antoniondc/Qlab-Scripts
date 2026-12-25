#!/bin/bash
set -eu
base="$HOME/Library/Application Support/QLab Advanced Scripts Manager/backup-dispatch-RAdYkkQu"
cd "$(dirname "$0")"
if [[ ! -r "$base/changes.txt" ]]; then echo "Backup desta instalação indisponível."; exit 1; fi
/usr/bin/osascript - "$base" apply <<'APP'
on getText(p)
	return read (POSIX file p) as «class utf8»
end getText
on getDestination(wid, cid)
	tell application id "com.figure53.QLab.5"
		set matches to every workspace whose unique id is wid
		if (count matches) is not 1 then error "Ambiguous workspace"
		set w to item 1 of matches
		if show mode of w or (count active cues of w) > 0 then error "Workspace not idle"
		set c to cue id cid of w
		if (uniqueID of c is not cid) or (q type of c is not "Script") then error "Cue identity changed"
		return c
	end tell
end getDestination
on run argv
	set base to item 1 of argv
	set changes to {}
	set availableIDs to {"E32B4E9A-1558-4740-BD67-D9B90E073833"}
	tell application id "com.figure53.QLab.5"
		set dests to every workspace whose unique id is (item 1 of availableIDs)
		if (count dests) is not 1 then error "Abra o Default v5 original."
		if q number of item 1 of dests is not "Default v5.qlab5" then error "Nome do projeto diferente."
	end tell
	set lib to load script file ((path to library folder from user domain as text) & "Script Libraries:Qlab:Applescript Utilities.scpt")
	lib's requireLibraryVersion("1.9.3")
	repeat with stem in paragraphs of my getText(base & "/changes.txt")
		if length of stem is 73 and (text 1 thru 36 of stem) is in availableIDs then
			set wid to text 1 thru 36 of stem
			set cid to text 38 thru -1 of stem
			set oldCode to my getText(base & "/" & stem & ".src")
			set newCode to my getText(base & "/staged/" & stem & ".applescript")
			if (item 2 of argv) is "restore" then set {oldCode, newCode} to {newCode, oldCode}
			set c to my getDestination(wid, cid)
			tell application id "com.figure53.QLab.5" to set currentCode to script source of c
			considering case, diacriticals, punctuation, white space
				if currentCode is not oldCode and currentCode is not newCode then error "Local edits detected: " & stem
				if currentCode is oldCode then set end of changes to {wid, cid, oldCode, newCode}
			end considering
		end if
	end repeat
	set changed to {}
	try
		repeat with rowData in changes
			set {wid, cid, oldCode, newCode} to contents of rowData
			set c to my getDestination(wid, cid)
			tell application id "com.figure53.QLab.5"
				considering case, diacriticals, punctuation, white space
					if script source of c is not oldCode then error "Code changed"
				end considering
				set script source of c to newCode
			end tell
			set end of changed to contents of rowData
		end repeat
	on error why
		repeat with rowData in changed
			set {wid, cid, oldCode, newCode} to contents of rowData
			try
				set c to my getDestination(wid, cid)
				tell application id "com.figure53.QLab.5"
					if script source of c is newCode then set script source of c to oldCode
				end tell
			end try
		end repeat
		error why
	end try
	return "Script Cues atualizados no Default v5: " & (count changed) & ". Confira antes de salvar."
end run
APP
