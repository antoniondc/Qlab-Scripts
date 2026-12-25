use framework "Foundation"
use scripting additions

on run argv
	set {op, major} to items 1 thru 2 of argv
	set appID to "com.figure53.QLab." & major
	set rows to current application's NSMutableArray's array()
	using terms from application "/Applications/QLab.app"
		tell application id appID
			if op = "front" then
				set w to front workspace
				if not (edit mode of w) then error "Ative o modo Edit."
				return path of w
			end if
			set docPath to item 3 of argv
			set w to first workspace whose path is docPath
			set wid to unique id of w
			set w to first workspace whose unique id is wid
			if op = "scan" then
				repeat with c in (get cues of w)
					set k to q type of c
					if k is in {"Audio", "Video", "MIDI File", "MIDIFile"} then
						set p to ""
						try
							set f to file target of c
							if f is not missing value then set p to POSIX path of f
						end try
						set cueID to uniqueID of c
						set nm to q list name of c
						(rows's addObject:{cueID, k, nm, p}) 
					end if
				end repeat
			else
				if not (edit mode of w) or (unique id of front workspace) ≠ wid then error "Verifique a workspace ativa e o modo Edit."
				set dst to item 4 of argv
				set newFile to (POSIX file dst) as alias
				if op = "import" then
					set k to item 5 of argv
					set priorIDs to uniqueID of every cue of w
					tell w to make type k
					set c to last item of (get selected of w)
					if (uniqueID of c) is in priorIDs or q type of c ≠ k then error "Confira a nova cue."
				else if op = "repair" then
					set targetID to item 5 of argv
					set c to first cue of w whose uniqueID is targetID
					set oldPath to ""
					try
						set oldFile to file target of c
						if oldFile is not missing value then set oldPath to POSIX path of oldFile
					end try
					if oldPath ≠ item 6 of argv then error "O vínculo mudou."
				else
					error "Ação desconhecida."
				end if
				set file target of c to newFile
				if (POSIX path of (get file target of c)) ≠ dst then error "Confira o vínculo."
				return "OK"
			end if
		end tell
	end using terms from
	set dataJSON to current application's NSJSONSerialization's dataWithJSONObject:rows options:0 |error|:(missing value)
	return (current application's NSString's alloc()'s initWithData:dataJSON encoding:4) as text
end run
