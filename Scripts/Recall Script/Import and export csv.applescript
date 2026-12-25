--------------------------------------------------------------------------------
-- Inicializa as Utilities
--------------------------------------------------------------------------------
global EDIT_ONLY
set EDIT_ONLY to true -- Run only in Edit mode

set utils to my loadQLabUtilities()


utils's runRecall("Files:Import and export csv.scpt")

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
property SCRIPT_ID : "qlab.recall.import-and-export-csv"
property SCRIPT_VERSION : "2.1"
property SCRIPT_DESCRIPTION : "Transfers cue data between QLab and delimited text files."
property SEPARATE_PROCESS : false
property SCRIPT_AUTHOR : "Antonio Nunes, ChatGPT"
property URL : "https://github.com/antoniondc/Qlab-Scripts"
property QLAB_COMPATIBILITY : "4, 5"
property REQUIRES_PERMISSIONS : "Automation (QLab), Automation (System Events), Read/write access to project files"
property DEPENDENCIES : "Applescript Utilities.scpt 1.9.0+, Import and export csv.scpt"
