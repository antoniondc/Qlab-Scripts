use AppleScript version "2.5"
use framework "Foundation"
use framework "AppKit"
use scripting additions

--------------------------------------------------------------------------------
-- 📄 Script metadata
--------------------------------------------------------------------------------
property SCRIPT_VERSION : "2.1.1"
property SCRIPT_DESCRIPTION : "Copies or moves workspace media into organized folders."
property SEPARATE_PROCESS : true
property SCRIPT_AUTHOR : "Antonio Nunes"
property URL : "https://github.com/antoniondc/Qlab-Scripts"
property QLAB_COMPATIBILITY : "5"
property REQUIRES_PERMISSIONS : "Automation (QLab), Read/write access to project files"
property DEPENDENCIES : "Applescript Utilities.scpt 1.11.0+"


on run
    global QS_LINK_LIBRARY
    set lib to my loadQLabUtilities()
    set ctx to lib's beginExecution(5, true, false)
    if ctx is missing value then return
    try
        my bundleShow(item 1 of ctx, item 3 of ctx)
    on error msg number n
        if n ≠ -128 then display alert "Bundle interrompido" message (msg & return & "Confira as alterações parciais.")
    end try
end run

on ns(t)
	return current application's NSString's stringWithString:t
end ns

on bucket(k)
	if k is "Audio" then return "Audio"
	if k is "Video" then return "Video"
	if k is in {"MIDI File", "MIDI file", "MIDIFile"} then return "MIDI"
	return ""
end bucket

on prepareFolder(d, iconKey)
	do shell script "d=" & quoted form of d & "; test ! -L \"$d\" && /bin/mkdir -p \"$d\" && test -d \"$d\" || exit 1"
	if iconKey = "" then return true
	try
		set finderWS to current application's NSWorkspace's sharedWorkspace()
		set appPath to finderWS's absolutePathForAppBundleWithIdentifier:"com.figure53.QLab.5"
		if appPath is missing value then set appPath to "/Applications/QLab.app"
		set resources to current application's NSBundle's bundleWithPath:appPath
		set pic to resources's imageForResource:(((my ns(iconKey))'s lowercaseString() as text) & "_folder")
		if pic is missing value then return false
		return (finderWS's setIcon:pic forFile:d options:0) as boolean
	on error
		return false
	end try
end prepareFolder

on showStep(msg)
	set progress additional description to msg
	log msg
end showStep

on checkedCopy(src, d)
	set fm to current application's NSFileManager's defaultManager()
	set leaf to (my ns(src))'s lastPathComponent()
	set stem to (leaf's stringByDeletingPathExtension()) as text
	set suffix to (leaf's pathExtension()) as text
	if suffix ≠ "" then set suffix to "." & suffix
	set dst to d & "/" & (leaf as text)
	if (do shell script "if [ " & quoted form of src & " -ef " & quoted form of dst & " ]; then echo same; fi") = "same" then return src
	set idx to 1
	repeat while (fm's fileExistsAtPath:dst) as boolean
		if (my ns(src))'s isEqualToString:dst then return src
		if (do shell script "test -f " & quoted form of dst & " && test ! -L " & quoted form of dst & " && echo regular || echo skip") = "regular" then
			my showStep("Comparando — " & leaf)
			set rc to do shell script "/usr/bin/cmp -s " & quoted form of src & " " & quoted form of dst & "; echo $?"
			if rc = "0" then return dst
			if rc ≠ "1" then error "Erro de leitura ao comparar arquivos."
		end if
		set idx to idx + 1
		set dst to d & "/" & stem & " (" & idx & ")" & suffix
	end repeat
	my showStep("Copiando — " & leaf)
	set {ok, e} to fm's copyItemAtPath:src toPath:dst |error|:(reference)
	if not ok then error (e's localizedDescription() as text)
	my showStep("Verificando — " & leaf)
	my compareFiles(src, dst)
	return dst
end checkedCopy

on compareFiles(src, dst)
	do shell script "/usr/bin/cmp -s " & quoted form of src & " " & quoted form of dst & " || exit 1"
end compareFiles

on toTrash(src, dst)
	my compareFiles(src, dst)
	set u to current application's NSURL's fileURLWithPath:src
	set fm to current application's NSFileManager's defaultManager()
	set {ok, e} to fm's trashItemAtURL:u resultingItemURL:(missing value) |error|:(reference)
	if not ok then error (e's localizedDescription() as text)
end toTrash

on bundleShow(appID, ws)
	my showStep("Analisando as cues…")
	set indexMap to current application's NSMutableDictionary's dictionary()
	set jobs to {}
	set issues to ""
	set movedPairs to {}
	set changed to 0
	set copied to 0
	set trashed to 0
	using terms from application id "com.figure53.QLab.5"
		tell application id appID
			set wid to unique id of ws
			if not (edit mode of ws) then error "Ative o modo Edit."
			set docPath to path of ws
			if docPath is missing value or docPath = "" then error "Salve a workspace primeiro."
			set allRefs to cues of ws
			set kinds to q type of every cue of ws
			set targets to file target of every cue of ws
			if (count kinds) ≠ (count allRefs) or (count targets) ≠ (count allRefs) then error "A lista de cues mudou."
		end tell
		if docPath starts with "/" then
			set docFile to (POSIX file docPath) as alias
		else
			set docFile to docPath as alias
		end if
		set rootDir to ((my ns(POSIX path of docFile))'s stringByDeletingLastPathComponent()) as text
		repeat with i from 1 to count allRefs
			set c to item i of allRefs
			set kindName to item i of kinds
			set groupName to my bucket(kindName)
			if groupName ≠ "" then
				try
					set f to item i of targets
					if f is missing value then error "Sem arquivo"
					set src to POSIX path of f
					do shell script "test -f " & quoted form of src & " && test ! -L " & quoted form of src & " || exit 1"
					set slot to indexMap's objectForKey:src
					if slot is missing value then
						set end of jobs to {src, groupName, {c}}
						indexMap's setObject:(count jobs) forKey:src
					else
						set rowData to item (slot as integer) of jobs
						set end of (item 3 of rowData) to c
					end if
				on error msg number errNo
				if errNo = -128 then error number -128
					tell application id appID to set labelText to q list name of c
					set issues to issues & return & kindName & " • " & labelText & " — " & msg
				end try
			end if
		end repeat
		set summaryText to "Bundle 2.1.1" & return & docPath & return & (count jobs) & " arquivo(s) distintos. Destino em " & rootDir & return & "Mover salva a workspace inteira e envia os originais à Lixeira. Outros projetos podem perder vínculos."
		set choices to {"Cancelar", "Mover", "Copiar"}
		if issues ≠ "" then
			set choices to {"Cancelar", "Copiar"}
			set summaryText to summaryText & return & "Mover indisponível. Verifique estas cues" & issues
		end if
		set shouldMove to (button returned of (display dialog summaryText buttons choices default button "Copiar" cancel button "Cancelar")) = "Mover"
		tell application id appID
			if (path of ws) ≠ docPath or not (edit mode of ws) then error "A workspace mudou."
		end tell
		set iconNote to ""
		repeat with folderName in {"Audio", "Video", "Backups"}
			if not my prepareFolder(rootDir & "/" & folderName, folderName as text) then set iconNote to iconNote & " " & folderName
		end repeat
		set progress total steps to count jobs
		set progress completed steps to 0
		set j to 0
		repeat with job in jobs
			set j to j + 1
			set progress description to "Bundle " & j & "/" & (count jobs)
			my showStep("[" & j & "/" & (count jobs) & "] " & item 1 of job)
			set {src, groupName, refs} to contents of job
			try
				set d to rootDir & "/" & groupName
				if groupName = "MIDI" then my prepareFolder(d, "")
				set d to POSIX path of ((POSIX file d) as alias)
				if d ends with "/" then set d to text 1 thru -2 of d
				set dst to my checkedCopy(src, d)
				if not ((my ns(src))'s isEqualToString:dst) then
					set copied to copied + 1
					set newFile to (POSIX file dst) as alias
					repeat with oneRef in refs
						set c to contents of oneRef
						tell application id appID
							if not (edit mode of ws) then error "Modo Edit desativado"
							set oldFile to file target of c
							if not ((my ns(POSIX path of oldFile))'s isEqualToString:src) then error "O arquivo da cue mudou"
							set file target of c to newFile
							set actualFile to file target of c
							if (actualFile as alias) ≠ newFile then error "Vínculo não confirmado"
						end tell
						set changed to changed + 1
					end repeat
					set end of movedPairs to {src, dst}
				end if
			on error msg number errNo
				if errNo = -128 then error number -128
				set issues to issues & return & src & " — " & msg
			end try
			set progress completed steps to j
		end repeat
		if shouldMove and issues = "" and copied > 0 then
			tell application id appID
				if (path of ws) ≠ docPath or not (edit mode of ws) then error "A workspace mudou."
				save ws
				if modified of ws then error "Não foi possível confirmar o salvamento."
				repeat with r in (get cues of ws)
					if my bucket(q type of r) ≠ "" then
						set currentFile to file target of r
						set currentPath to POSIX path of currentFile
						repeat with pairData in movedPairs
							if currentPath = item 1 of pairData then error "Ainda há uma cue usando o original."
						end repeat
					end if
				end repeat
			end tell
			repeat with pairData in movedPairs
				my toTrash(item 1 of pairData, item 2 of pairData)
				set trashed to trashed + 1
			end repeat
		end if
	end using terms from
	set resultText to (copied as text) & " destino(s) verificado(s), " & changed & " cue(s) atualizada(s), " & trashed & " original(is) na Lixeira."
	if not shouldMove or issues ≠ "" then set resultText to resultText & return & "Confira e salve a workspace."
	if iconNote ≠ "" then set resultText to resultText & return & "Ícones indisponíveis em" & iconNote
	if issues ≠ "" then set resultText to resultText & return & "Pendências" & issues
	display alert "Bundle" message resultText
end bundleShow

on loadQLabUtilities()
	global QS_LINK_LIBRARY
	set linkedLib to missing value
	try
		set linkedLib to QS_LINK_LIBRARY
	end try
	if linkedLib is not missing value then
		linkedLib's requireLibraryVersion("1.11.0")
		return linkedLib
	end if
	set rel to "Script Libraries:Qlab:Applescript Utilities.scpt"
	try
		set p to ((path to library folder from user domain as text) & rel) as alias
	on error
		set p to ((path to library folder from local domain as text) & rel) as alias
	end try
	set lib to load script p
	if not (lib's requireLibraryVersion("1.11.0")) then error "Utilities 1.11.0 required"
	return lib
end loadQLabUtilities
