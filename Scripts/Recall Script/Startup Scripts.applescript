global STARTUP_MODE, STARTUP_QNUMBER, STARTUP_CONFIG_NUMBER, TARGET_LIST_NAME, STARTUP_LIST_NAME, STARTUP_INTERVAL, STARTUP_SHOW_ERRORS
global EDIT_ONLY
set EDIT_ONLY to false
set STARTUP_MODE to "RUN" -- RUN | CONFIG (create or reveal Memo)
-- set STARTUP_INTERVAL to 0.2
-- set STARTUP_SHOW_ERRORS to true
-- set TARGET_LIST_NAME to "Script Files" -- Memo destination; default Script Files
-- STARTUP_LIST_NAME remains supported for older customized Recalls.
-- set STARTUP_QNUMBER to "Startup Scripts"
-- set STARTUP_CONFIG_NUMBER to "Startup Scripts|Config"

set utils to my loadQLabUtilities()
try
	utils's runRecall("Tools:Startup Scripts.scpt")
on error errMsg number errNum
	if errNum is not -128 then utils's uiRecallError(errMsg)
end try

on loadQLabUtilities()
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

property SCRIPT_ID : "qlab.recall.startup-scripts"
property SCRIPT_VERSION : "1.0.2"
property SCRIPT_DESCRIPTION : "Starts configured scripts or reveals their configuration Memo."
property SEPARATE_PROCESS : true
property SCRIPT_AUTHOR : "Antonio Nunes"
property URL : "https://github.com/antoniondc/Qlab-Scripts"
property QLAB_COMPATIBILITY : "4, 5"
property REQUIRES_PERMISSIONS : "Automation (QLab)"
property DEPENDENCIES : "Applescript Utilities.scpt 1.15.1+, Startup Scripts.scpt"
