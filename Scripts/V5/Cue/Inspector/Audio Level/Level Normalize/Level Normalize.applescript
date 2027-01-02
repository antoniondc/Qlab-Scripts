--------------------------------------------------------------------------------
-- 📄 Script metadata
--------------------------------------------------------------------------------
property SCRIPT_VERSION : "2024.8.1"
property SCRIPT_DESCRIPTION : "Measures loudness and adjusts selected audio and video cues to a reference LUFS level."
property SEPARATE_PROCESS : false
property SCRIPT_AUTHOR : "Mic pool + Refatorado por Antonio"
property URL : "https://github.com/antoniondc/Qlab-Scripts"
property QLAB_COMPATIBILITY : "5"
property REQUIRES_PERMISSIONS : "Automation (QLab)"
property DEPENDENCIES : "Applescript Utilities.scpt 1.16.0+, r128x-cli, FFmpeg (video), MediaTools.py, Python 3"

-- Calls r128x-cli to read LUFS, applies per-cue level correction, only for supported formats. Unsupported files can be auto-converted.
-- Previous macOS annotation: "10.15.7"

--------------------------------------------------------------------------------
-- 🔧 Globals configuráveis
--------------------------------------------------------------------------------
global AUTO_CONVERT_AUDIO, REFERENCE_LEVEL, LEVEL_MATRIX_LIST, RELATIVE_MODE
--------------------------------------------------------------------------------
-- 🔔 Helpers (notificação e utilidades de string)
--------------------------------------------------------------------------------
global EDIT_ONLY, QS_CONTEXT, QS_WORKSPACE, QS_LIBRARY
set modeUtils to my loadQLabUtilities()
set QS_LIBRARY to modeUtils
set QS_CONTEXT to modeUtils's beginExecution(5, true, false)
if QS_CONTEXT is missing value then return
set QS_WORKSPACE to item 3 of QS_CONTEXT

modeUtils's initAudioConfig()
modeUtils's initLevelConfig()
copy LEVEL_MATRIX_LIST to normalizeMatrix
set normalizeRelative to RELATIVE_MODE
set supportedExts to {"wav", "aiff", "aif", "flac", "ogg", "oga"}
set processedCues to 0
set reportLines to ""

tell application id "com.figure53.QLab.5" to tell QS_WORKSPACE
	set pickedCues to selected as list
	if pickedCues is {} then return
	QS_LIBRARY's uiNormalizeConfirm(REFERENCE_LEVEL)
end tell

repeat with pickedCue in pickedCues
	set targetCue to contents of pickedCue
	set cueLabel to "Cue"
	try
		tell application id "com.figure53.QLab.5"
			set cueKind to q type of targetCue
			set cueLabel to q number of targetCue & " " & q name of targetCue
		end tell
		if cueKind is in {"Audio", "Video"} then
			my checkContext()
			set mediaPath to my targetPath(targetCue)
			if cueKind is "Video" then
				set measuredDB to my videoLUFS(mediaPath)
			else
				try
					if not my supportedAudio(mediaPath, supportedExts) then error "Unsupported format."
					set measuredDB to my audioLUFS(mediaPath)
				on error why number errNum
					if errNum is -128 or not AUTO_CONVERT_AUDIO then error why number errNum
					tell application id "com.figure53.QLab.5" to set wsPath to path of QS_WORKSPACE
					set analysisPath to QS_LIBRARY's mediaOperation({"analysis", mediaPath, QS_LIBRARY's mediaFolderRoot(wsPath)})
					set measuredDB to my audioLUFS(analysisPath)
				end try
			end if

			my checkContext()
			considering case
				if my targetPath(targetCue) is not mediaPath then error "File changed during analysis."
			end considering
			set gainDB to REFERENCE_LEVEL - measuredDB
			my applyNormalization(targetCue, gainDB, normalizeMatrix, normalizeRelative)
			set processedCues to processedCues + 1
			try
				my writeMeasurement(targetCue, measuredDB, gainDB)
			on error why
				set reportLines to reportLines & return & cueLabel & " — level applied, notes update failed: " & why
			end try
		end if
	on error why number n
		if n is -128 then error number -128
		set reportLines to reportLines & return & cueLabel & " — " & why
	end try
end repeat
set resultTitle to "✅ Level setting complete!"
if reportLines is not "" or processedCues = 0 then set resultTitle to "⚠️ Check normalization results"
QS_LIBRARY's uiNormalizeSummary(resultTitle, processedCues, reportLines)

on checkContext()
	if not (QS_LIBRARY's validateWorkspaceContext(QS_CONTEXT)) then error "Workspace closed."
	if not (QS_LIBRARY's isWorkspaceFrontmost(QS_CONTEXT)) then error "Workspace inactive."
	if not (item 1 of (QS_LIBRARY's evaluatePolicy(QS_CONTEXT, QS_LIBRARY's executionPolicy()))) then error "Execution mode changed."
end checkContext

on targetPath(c)
	tell application id "com.figure53.QLab.5" to return POSIX path of (file target of c as alias)
end targetPath

on supportedAudio(mediaPath, extensionsList)
	repeat with ext in extensionsList
		if mediaPath ends with ("." & (contents of ext)) then return true
	end repeat
	return false
end supportedAudio

on audioLUFS(mediaPath)
	set rawResult to do shell script ("LC_ALL=C " & my loudnessCommand() & quoted form of mediaPath)
	if rawResult is "" then error "No audio measurement."
	set resultLine to last paragraph of rawResult
	set cmd to "export LC_ALL=C; printf '%s' " & quoted form of resultLine & " | /usr/bin/awk '{for(i=1;i<=NF;i++) if ($i ~ /^-?[0-9]+([.][0-9]+)?$/ && ($i ~ /^-/ || $(i+1) == \"LUFS\")) { printf \"%.0f\", $i*100; exit }}'"
	set hundredths to do shell script cmd
	if hundredths is "" then error "Invalid LUFS or no measurable signal."
	return (hundredths as integer) / 100
end audioLUFS

on writeMeasurement(c, measuredDB, gainDB)
	set resultLine to "LUFS:: " & (measuredDB as text) & " / Adjust:: " & (gainDB as text)
	tell application id "com.figure53.QLab.5" to set previousNotes to notes of c
	if previousNotes is missing value then set previousNotes to ""
	set updatedNotes to previousNotes
	set foundLine to false
	repeat with noteLine in paragraphs of previousNotes
		set oldLine to contents of noteLine
		if (oldLine starts with "LUFS: " or oldLine starts with "LUFS:: ") and oldLine contains " / Adjust:" then
			set startPos to offset of oldLine in previousNotes
			if startPos > 1 then
				if character (startPos - 1) of previousNotes is not in {return, linefeed} then error "Ambiguous LUFS entry."
			end if
			set afterPos to startPos + (length of oldLine)
			set updatedNotes to resultLine
			if startPos > 1 then set updatedNotes to (text 1 thru (startPos - 1) of previousNotes) & resultLine
			if afterPos ≤ (length of previousNotes) then set updatedNotes to updatedNotes & (text afterPos thru -1 of previousNotes)
			set foundLine to true
			exit repeat
		end if
	end repeat
	if not foundLine then
		if previousNotes is not "" and previousNotes does not end with return and previousNotes does not end with linefeed then set updatedNotes to previousNotes & return
		set updatedNotes to updatedNotes & resultLine
	end if
	if updatedNotes is not previousNotes then
		tell application id "com.figure53.QLab.5" to set notes of c to updatedNotes
	end if
end writeMeasurement

on loadQLabUtilities()
	global QS_LINK_LIBRARY
	set linkedLib to missing value
	try
		set linkedLib to QS_LINK_LIBRARY
	end try
	if linkedLib is not missing value then
		linkedLib's requireLibraryVersion("1.16.0")
		return linkedLib
	end if
	set rel to "Script Libraries:Qlab:Applescript Utilities.scpt"
	try
		set p to ((path to library folder from user domain as text) & rel) as alias
	on error
		set p to ((path to library folder from local domain as text) & rel) as alias
	end try
	set lib to load script p
	if not (lib's requireLibraryVersion("1.16.0")) then error "Utilities 1.16.0 required"
	return lib
end loadQLabUtilities

-- Read only the first audio stream. Parse tenths as integers across locales.
on videoLUFS(mediaPath)
	set cmd to "export LC_ALL=C PATH=/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin
command -v ffmpeg >/dev/null || { echo 'FFmpeg not found.' >&2; exit 1; }
set -o pipefail
ffmpeg -nostdin -hide_banner -nostats -xerror -i " & quoted form of mediaPath & " -map 0:a:0 -vn -sn -dn -af ebur128=framelog=verbose -f null - 2>&1 | /usr/bin/awk '
/Integrated loudness:/ { integrated=1; next }
integrated && $1 == \"I:\" && $3 == \"LUFS\" { value=$2; integrated=0 }
END {
 if (value !~ /^-?[0-9]+[.][0-9]+$/ || value+0 <= -70) {
 print \"No measurable audio, missing stream or read error.\" > \"/dev/stderr\";
 exit 1
 }
 printf \"%.0f\", value*10
}'"
	with timeout of 3600 seconds
		set tenths to do shell script cmd
	end timeout
	return (tenths as integer) / 10
end videoLUFS

-- Read all requested positions before writing. Never redirect a missing input to master.
on applyNormalization(targetCue, gainDB, matrixPairs, useDelta)
	tell application id "com.figure53.QLab.5"
		set inputCount to audio input channels of targetCue
		set plan to {}
		repeat with coords in matrixPairs
			set {r, col} to contents of coords
			if r < 0 or col < 0 then error "Invalid matrix position."
			if r = 0 or r ≤ inputCount then
				set previousDB to getLevel targetCue row r column col
				if previousDB is missing value then error "Matrix level unavailable."
				set nextDB to gainDB
				if useDelta then set nextDB to previousDB + gainDB
				set end of plan to {r, col, previousDB, nextDB}
			end if
		end repeat
		if plan is {} then error "No valid matrix position for this cue."
		set applied to {}
		try
			repeat with entryData in plan
				set {r, col, previousDB, nextDB} to contents of entryData
				setLevel targetCue row r column col db nextDB
				set end of applied to contents of entryData
			end repeat
		on error why
			repeat with entryData in applied
				try
					setLevel targetCue row (item 1 of entryData) column (item 2 of entryData) db (item 3 of entryData)
				on error
					set why to why & " Restore failed. Check the matrix."
				end try
			end repeat
			error why
		end try
	end tell
end applyNormalization

-- BindRuntime replaces the legacy command when preparing a managed copy.
on loudnessCommand()
	set fallbackCommand to "/usr/local/bin/r128x-cli "
	if fallbackCommand contains "measure-lufs" then return fallbackCommand
	set scriptFile to POSIX path of (path to me)
	set resolvedTool to do shell script "scriptFile=" & quoted form of scriptFile & "
case \"$scriptFile\" in
  */Scripts/V[345]/Cue/Inspector/'Audio Level'/'Level Normalize'/Level\\ Normalize.*)
    tool=\"${scriptFile%/Scripts/V*/Cue/Inspector/*}/Tools/Shared/r128x-cli\"
    if [ -x \"$tool\" ]; then printf '%s' \"$tool\"; exit 0; fi ;;
esac
for base in \"$HOME/Library\" /Library; do
  tool=\"$base/Script Libraries/Qlab/Tools/Shared/r128x-cli\"
  if [ -x \"$tool\" ]; then printf '%s' \"$tool\"; exit 0; fi
done
exit 0"
	if resolvedTool is not "" then return (quoted form of resolvedTool) & " "
	return fallbackCommand
end loudnessCommand
