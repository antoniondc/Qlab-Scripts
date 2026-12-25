--------------------------------------------------------------------------------
-- 📄 Script metadata
--------------------------------------------------------------------------------
property SCRIPT_VERSION : "1.1.0"
property SCRIPT_DESCRIPTION : "Toggles the active workspace between Show Mode and Edit Mode."
-- Set either property to missing value to leave that mode unchanged.
property LOCK_PLAYHEAD_EDIT : true
property LOCK_PLAYHEAD_SHOW : false
property OSC_TEXT_PORT : 53535
property SEPARATE_PROCESS : false
property SCRIPT_AUTHOR : "Antonio Nunes"
property URL : "https://github.com/antoniondc/Qlab-Scripts"
property QLAB_COMPATIBILITY : "5"
property REQUIRES_PERMISSIONS : "Automation (QLab), local OSC control"
property DEPENDENCIES : "Applescript Utilities.scpt 1.11.0+"

--------------------------------------------------------------------------------
-- Main execution
--------------------------------------------------------------------------------
global EDIT_ONLY, QS_CONTEXT, QS_WORKSPACE, QS_LIBRARY
set modeUtils to my loadQLabUtilities()
set QS_LIBRARY to modeUtils
set QS_CONTEXT to modeUtils's beginExecution(5, true, true)
if QS_CONTEXT is missing value then return
set QS_WORKSPACE to item 3 of QS_CONTEXT

try
	tell application id "com.figure53.QLab.5"

		if (count of workspaces) is 0 then return

		-- Identify the active workspace
		set workspaceID to item 2 of QS_CONTEXT

		-- Toggle between Show Mode and Edit Mode
		tell (first workspace whose unique id is workspaceID)
			set show mode to not (show mode)
			set inShow to show mode
		end tell

	end tell

	my applyPlayheadLock(workspaceID, inShow)

on error errMsg number errNum
	QS_LIBRARY's uiShowModeError(errMsg)
end try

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

on applyPlayheadLock(wsID, inShow)
	set lockValue to LOCK_PLAYHEAD_EDIT
	if inShow then set lockValue to LOCK_PLAYHEAD_SHOW
	if lockValue is missing value then return
	set flag to "0"
	if lockValue then set flag to "1"
	set msg to "/workspace/" & wsID & "/settings/general/selectionIsPlayhead " & flag
	do shell script "/usr/bin/printf %s " & quoted form of msg & " | /usr/bin/nc -u -w 1 127.0.0.1 " & (OSC_TEXT_PORT as integer)
end applyPlayheadLock
