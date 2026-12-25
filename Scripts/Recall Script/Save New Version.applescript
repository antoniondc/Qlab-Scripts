--------------------------------------------------------------------------------
-- Inicializa as Utilities
--------------------------------------------------------------------------------
global EDIT_ONLY
set EDIT_ONLY to true -- Run only in Edit mode

set utils to my loadQLabUtilities()
utils's runRecall("Files:Save New Version.scpt")

on loadQLabUtilities()
	set rel to "Script Libraries:Qlab:Applescript Utilities.scpt"
	try
		set p to ((path to library folder from user domain as text) & rel) as alias
	on error
		set p to ((path to library folder from local domain as text) & rel) as alias
	end try
	set lib to load script p
	if not (lib's requireLibraryVersion("1.9.0")) then error "Utilities 1.9.0 required"
	return lib
end loadQLabUtilities

--------------------------------------------------------------------------------
-- Script metadata
--------------------------------------------------------------------------------
property SCRIPT_ID : "qlab.recall.save-new-version"
property SCRIPT_VERSION : "3.0"
property SCRIPT_DESCRIPTION : "Saves a new workspace version with an incremented version number."
property SEPARATE_PROCESS : true
property SCRIPT_AUTHOR : "Ben Smith"
property URL : "https://bensmithsound.uk"
property QLAB_COMPATIBILITY : "4, 5"
property REQUIRES_PERMISSIONS : "Automation (QLab), Automation (Finder), Read/write access to project files"
property DEPENDENCIES : "Applescript Utilities.scpt 1.9.0+, Save New Version.scpt"
