global EDIT_ONLY, LOG_ACTION, LOG_LABEL
set EDIT_ONLY to true
set LOG_ACTION to "create_marks"
set LOG_LABEL to ""

set utils to my loadQLabUtilities()
-- Blank in generic Recalls. Setup binds Script Cues to their own workspace.
set loggerWorkspaceID to ""
if loggerWorkspaceID is "" then
    utils's runRecall("Tools:Show Logger.scpt")
else
    set appID to "com.figure53.QLab.5"
    set wsRef to utils's getWorkspaceByID(appID, loggerWorkspaceID)
    set utils's libraryMajor to 5
    set targetScript to utils's getScriptFromLibrary("Tools:Show Logger.scpt")
    utils's runLinked(targetScript, {appID, loggerWorkspaceID, wsRef})
end if

on loadQLabUtilities()
	set rel to "Script Libraries:Qlab:Applescript Utilities.scpt"
	try
		set p to ((path to library folder from user domain as text) & rel) as alias
	on error
		set p to ((path to library folder from local domain as text) & rel) as alias
	end try
	set lib to load script p
	if not (lib's requireLibraryVersion("1.13.0")) then error "Utilities 1.13.0 required"
	return lib
end loadQLabUtilities

property SCRIPT_ID : "qlab.recall.show-logger-create-marks"
property SCRIPT_VERSION : "1.0.0"
property SCRIPT_DESCRIPTION : "Create numbered marks or START and END pairs in Edit mode."
property SEPARATE_PROCESS : true
property SCRIPT_AUTHOR : "Antonio Nunes"
property URL : "https://github.com/antoniondc/Qlab-Scripts"
property QLAB_COMPATIBILITY : "5"
property REQUIRES_PERMISSIONS : "Automation (QLab), Documents folder"
property DEPENDENCIES : "Applescript Utilities.scpt 1.13.0+, Show Logger.scpt, Show Logger runtime"
