property SCRIPT_ID : "qlab.action.playhead-selected-cue"
property SCRIPT_VERSION : "1.0.0"
property SCRIPT_DESCRIPTION : "Moves the playhead to the single selected cue."
property SEPARATE_PROCESS : false
property SCRIPT_AUTHOR : "Antonio Nunes"
property URL : "https://github.com/antoniondc/Qlab-Scripts"
property QLAB_COMPATIBILITY : "5"
property REQUIRES_PERMISSIONS : "Automation (QLab)"
property DEPENDENCIES : "Applescript Utilities.scpt 1.15.1+"

on run
	set modeUtils to my loadQLabUtilities()
	set actionContext to modeUtils's beginExecution(5, true, false)
	if actionContext is missing value then return
	set boundWorkspace to item 3 of actionContext
	tell application id "com.figure53.QLab.5"
		tell boundWorkspace
		set chosenCues to selected as list
		if (count of chosenCues) is 1 then
			set playhead of current cue list to item 1 of chosenCues
		end if
	end tell
end tell
end run

on loadQLabUtilities()
	global QS_LINK_LIBRARY
	set linkedLib to missing value
	try
		set linkedLib to QS_LINK_LIBRARY
	end try
	if linkedLib is not missing value then
		linkedLib's requireLibraryVersion("1.15.1")
		return linkedLib
	end if
	set rel to "Script Libraries:Qlab:Applescript Utilities.scpt"
	try
		set p to ((path to library folder from user domain as text) & rel) as alias
	on error
		set p to ((path to library folder from local domain as text) & rel) as alias
	end try
	set lib to load script p
	if not (lib's requireLibraryVersion("1.15.1")) then error "Utilities 1.15.1 required"
	return lib
end loadQLabUtilities
