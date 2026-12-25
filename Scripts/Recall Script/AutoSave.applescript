--------------------------------------------------------------------------------
-- Inicializa as Utilities
--------------------------------------------------------------------------------
global EDIT_ONLY
--set EDIT_ONLY to true -- Run only in Edit mode

set utils to my loadQLabUtilities()

if (utils's qlabIdentifier(missing value)) is not "com.figure53.QLab.4" then error "AutoSave requires QLab 4."
utils's runRecall("Files:AutoSave.scpt")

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
property SCRIPT_ID : "qlab.recall.autosave"
property SCRIPT_VERSION : "1.1"
property SCRIPT_DESCRIPTION : "Creates a backup of the current QLab workspace."
property SEPARATE_PROCESS : false
property SCRIPT_AUTHOR : "Antonio Nunes"
property URL : "https://github.com/antoniondc/Qlab-Scripts"
property QLAB_COMPATIBILITY : "4"
property REQUIRES_PERMISSIONS : "Automation (QLab), Automation (Finder), Read/write access to project files"
property DEPENDENCIES : "Applescript Utilities.scpt 1.9.0+, AutoSave.scpt"
