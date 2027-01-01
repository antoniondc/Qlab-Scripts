--------------------------------------------------------------------------------
-- 📄 Script metadata
--------------------------------------------------------------------------------
property SCRIPT_VERSION : "2.1.1"
property SCRIPT_DESCRIPTION : "Transfers cue data between QLab and delimited text files."
property SEPARATE_PROCESS : false
property SCRIPT_AUTHOR : "Antonio Nunes, ChatGPT"
property URL : "https://github.com/antoniondc/Qlab-Scripts"
property QLAB_COMPATIBILITY : "3"
property REQUIRES_PERMISSIONS : "Automation (QLab), Automation (System Events), Read/write access to project files"
property DEPENDENCIES : "Applescript Utilities.scpt 1.11.0+"

-- Hybrid exporter with workspace picker and enhanced level export.

--------------------------------------------------------------------------------

global EDIT_ONLY, QS_CONTEXT, QS_WORKSPACE, QS_LIBRARY
set modeUtils to my loadQLabUtilities()
set QS_LIBRARY to modeUtils
set QS_CONTEXT to modeUtils's beginExecution(3, true, false)
if QS_CONTEXT is missing value then return
set QS_WORKSPACE to item 3 of QS_CONTEXT

set dialogTitle to "QLab Hybrid Exporter"

-- 1. Choose format
set formatChoice to button returned of (QS_LIBRARY's uiExportFormat(dialogTitle))
if formatChoice is "CSV (comma)" then
	set delimiter to ","
	set fileExt to ".csv"
else
	set delimiter to tab
	set fileExt to ".tsv"
end if

-- 2. Check QLab running
try
	tell application "System Events"
		set qLabIsRunning to count (every process whose name is "QLab")
	end tell
	if qLabIsRunning is 0 then
		QS_LIBRARY's uiExportNoApp(dialogTitle)
		return
	end if
on error why number n
	if n is -128 then error number -128
end try

-- 3. Export only the workspace captured at entry.
set ws to QS_WORKSPACE
using terms from application id "com.figure53.QLab.3"
	tell application id (item 1 of QS_CONTEXT)
	set projectName to q number of ws
	if projectName ends with ".cues" then
		set projectName to text 1 thru -6 of projectName
	else if projectName ends with ".qlab" then
		set projectName to text 1 thru -6 of projectName
	end if
	
	set wsPath to path of ws
	set AppleScript's text item delimiters to "/"
	set wsPathParts to every text item of wsPath
	set AppleScript's text item delimiters to ""
	set wsFolder to "/" & (my joinBy(items 2 thru -2 of wsPathParts, "/"))
	set exportFolder to wsFolder
	end tell
end using terms from

-- 4. Try using workspace folder, fallback to choose folder if error
set useDefaultFolder to true
try
	tell application "System Events"
		if not (exists folder exportFolder) then set useDefaultFolder to false
	end tell
on error
	set useDefaultFolder to false
end try
if not useDefaultFolder then
	set exportFolder to QS_LIBRARY's uiExportFolder()
	set exportFolder to exportFolder as string
end if

-- 5. Unique file name logic
set fileCounter to 0
repeat
	if fileCounter = 0 then
		set fileSuffix to ""
	else
		set fileSuffix to "_" & fileCounter
	end if
	set exportName to projectName & fileSuffix & fileExt
	set fullPath to exportFolder & "/" & exportName
	tell application "System Events"
		if not (exists file fullPath) then
			exit repeat
		end if
	end tell
	set fileCounter to fileCounter + 1
end repeat

-- 6. Header (added "Levels")
set headerList to {"ERROR/FLAG", "Number", "Cue Type", "Cue Name", "Target", "Pre Wait", "Duration", "Post Wait", "Continue Mode", "Armed", "Auto load", "Color", "Notes", "File Path", "Unique ID", "Parent Group", "Levels"}
set headerLine to my joinBy(headerList, delimiter)
set outputText to headerLine & return

-- 7. Main loop: collect cues and info

using terms from application id "com.figure53.QLab.3"
	tell application id (item 1 of QS_CONTEXT)
	tell ws
		-- Seleciona só os cues selecionados, ou todos se nada selecionado
		set selCues to selected
		if (count of selCues) is 0 then
			set selCues to cues
		end if
		
		repeat with c in selCues
			set cueError to ""
			-- [All your original info gathering try/on error blocks]
			try
				set cNum to q number of c as string
			on error
				set cNum to ""
				set cueError to cueError & "[No number]"
			end try
			try
				set cTarget to q number of cue target of c as string
			on error
				set cTarget to ""
			end try
			try
				set cType to q type of c as string
			on error
				set cType to ""
			end try
			set cFilePath to ""
			try
				if cType is "Audio" or cType is "Video" or cType is "Camera" then
					try
						set fileTarget to file target of c
						if fileTarget is not missing value then
							set cFilePath to (fileTarget as text)
						end if
					on error
						set cFilePath to ""
						set cueError to cueError & "[File missing]"
					end try
				end if
			on error
				set cFilePath to ""
			end try
			try
				set cName to q name of c as string
				if (cName is "" or cName is missing value) then
					if cType is "Audio" or cType is "Video" then
						if cFilePath is not "" then
							set AppleScript's text item delimiters to ":"
							set pathSegments to every text item of cFilePath
							set cName to item -1 of pathSegments
							set AppleScript's text item delimiters to ""
						else
							set cName to cType & " " & cTarget
						end if
					else
						set cName to cType & " " & cTarget
					end if
				end if
			on error
				set cName to cType & " " & cTarget
			end try
			try
				set cPreWait to pre wait of c
			on error
				set cPreWait to ""
			end try
			try
				set cDuration to duration of c
			on error
				set cDuration to ""
			end try
			try
				set cPostWait to post wait of c
			on error
				set cPostWait to ""
			end try
			try
				set cCont to continue mode of c as string
			on error
				set cCont to ""
			end try
			try
				set cArmed to armed of c as boolean
				if cArmed then
					set cArmedStr to "true"
				else
					set cArmedStr to "false"
				end if
			on error
				set cArmedStr to "false"
			end try
			try
				set cAutoLoad to autoload of c as boolean
				if cAutoLoad then
					set cAutoLoadStr to "true"
				else
					set cAutoLoadStr to "false"
				end if
			on error
				set cAutoLoadStr to "false"
			end try
			-- Color (com proteção para cues sem color)
			try
				if cType is "Audio" or cType is "Video" or cType is "Fade" or cType is "Group" then
					set cColor to color of c as string
					if cColor is missing value then set cColor to "none"
				else
					set cColor to "none"
				end if
			on error
				set cColor to "none"
			end try
			try
				set cFlagged to flagged of c
				if cFlagged is true then
					set cFlag to "[FLAGGED]"
				else
					set cFlag to ""
				end if
			on error
				set cFlag to ""
			end try
			try
				set cNotes to notes of c as string
				set cNotes to my replaceText(cNotes, return, "|")
				set cNotes to my replaceText(cNotes, linefeed, "|")
			on error
				set cNotes to ""
			end try
			try
				set cID to uniqueID of c as string
			on error
				set cID to ""
			end try
			try
				set cParent to q number of parent of c as string
			on error
				set cParent to ""
			end try
			
			-- Nome da lista do cue
			set cListName to ""
			try
				set par to parent of c
				if (q type of par) is "Cue List" then
					set cListName to q name of par
				end if
			on error
				set cListName to ""
			end try
			
			-- Levels export logic
			set cLevels to ""
			try
				if cType is "Audio" or cType is "Video" or cType is "Fade" then
					set faderLevels to levels of c
					set levelsStr to "["
					repeat with row in faderLevels
						set levelsStr to levelsStr & "[" & (my joinBy(row, ", ")) & "],"
					end repeat
					if levelsStr ends with "," then
						set levelsStr to text 1 thru -2 of levelsStr -- remove last comma
					end if
					set cLevels to levelsStr & "]"
				end if
			on error
				set cLevels to ""
			end try
			
			set rowList to {cueError & cFlag, cNum, cType, cName, cTarget, cPreWait, cDuration, cPostWait, cCont, cArmedStr, cAutoLoadStr, cColor, cNotes, cFilePath, cID, cParent, cLevels, cListName}
			
			if delimiter is "," then
				set rowListEscaped to {}
				repeat with i from 1 to (count of rowList)
					set end of rowListEscaped to my csvEscape(item i of rowList, delimiter)
				end repeat
				set outputText to outputText & my joinBy(rowListEscaped, delimiter) & return
			else
				set outputText to outputText & my joinBy(rowList, delimiter) & return
			end if
		end repeat
	end tell
	end tell
end using terms from

-- 8. Write to UTF-8 file
try
	set fileObj to (POSIX file (POSIX path of fullPath))
	set fRef to open for access fileObj with write permission
	set eof of fRef to 0
	write outputText as «class utf8» to fRef
	close access fRef
	QS_LIBRARY's uiExportComplete(fullPath, dialogTitle)
on error errMsg number errNum
	if errNum is -128 then error number -128
	QS_LIBRARY's uiExportError(errMsg, dialogTitle)
end try

--------------------------------------------------------------------------------
-- Utility Handlers
--------------------------------------------------------------------------------
on joinBy(listItems, delim)
	set AppleScript's text item delimiters to delim
	set outText to listItems as text
	set AppleScript's text item delimiters to ""
	return outText
end joinBy

on replaceText(theText, theSearch, theReplace)
	if theText is missing value then set theText to ""
	set AppleScript's text item delimiters to theSearch
	set textList to every text item of theText
	set AppleScript's text item delimiters to theReplace
	set newText to textList as text
	set AppleScript's text item delimiters to ""
	return newText
end replaceText

on csvEscape(theText, delim)
	if theText is missing value then set theText to ""
	set theText to theText as string
	set theText to my replaceText(theText, return, "|")
	set theText to my replaceText(theText, linefeed, "|")
	set theText to my replaceText(theText, "\"", "\"\"")
	if ((theText contains delim) or (theText contains "\"") or (theText contains "|")) then
		set theText to "\"" & theText & "\""
	end if
	return theText
end csvEscape
--------------------------------------------------------------------------------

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
	set rel to "Script Libraries:Qlab3:Applescript Utilities.scpt"
	try
		set p to ((path to library folder from user domain as text) & rel) as alias
	on error
		set p to ((path to library folder from local domain as text) & rel) as alias
	end try
	set lib to load script p
	if not (lib's requireLibraryVersion("1.11.0")) then error "Utilities 1.11.0 required"
	return lib
end loadQLabUtilities
