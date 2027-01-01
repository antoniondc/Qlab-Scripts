--------------------------------------------------------------------------------
-- 📄 Script metadata
--------------------------------------------------------------------------------
property SCRIPT_VERSION : "1.1.1"
property SCRIPT_DESCRIPTION : "Labels files referenced by the workspace in Finder."
property SEPARATE_PROCESS : true
property SCRIPT_AUTHOR : "Ben Smith"
property URL : "https://bensmithsound.uk"
property QLAB_COMPATIBILITY : "3"
property REQUIRES_PERMISSIONS : "Automation (QLab), Automation (Finder), Read/write access to project files"
property DEPENDENCIES : "Applescript Utilities.scpt 1.11.0+"

-- @source Rich Walsh (adapted)
-- @testedmacos 10.14.6
-- @testedqlab 4.6.10
-- @about Labels files referenced by the current qlab file in finder, in a colour of the user's choice

-- @changelog
--   v1.1  + runs as separate process


-- USER DEFINED VARIABLES -----------------

property defaultColor : "Red"

---------- END OF USER DEFINED VARIABLES --


-- RUN SCRIPT -----------------------------

global EDIT_ONLY, QS_CONTEXT, QS_WORKSPACE, QS_LIBRARY
set modeUtils to my loadQLabUtilities()
set QS_LIBRARY to modeUtils
set QS_CONTEXT to modeUtils's beginExecution(3, true, false)
if QS_CONTEXT is missing value then return
set QS_WORKSPACE to item 3 of QS_CONTEXT

set theColors to {"No color", "Orange", "Red", "Yellow", "Blue", "Purple", "Green", "Gray"}

set userColor to QS_LIBRARY's uiLabelColor(theColors, defaultColor)
repeat with n from 1 to (count theColors)
	if ((item n of theColors) as string) is equal to (userColor as string) then
		set labelColor to n - 1
	end if
end repeat

tell application id "com.figure53.QLab.3" to tell QS_WORKSPACE
	set mySel to cues
	repeat with myCue in mySel
		if q type of myCue is "Audio" or q type of myCue is "Video" then
			set theFile to file target of myCue
			tell application "Finder"
				set the label index of item theFile to labelColor
			end tell
		end if
	end repeat
end tell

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
