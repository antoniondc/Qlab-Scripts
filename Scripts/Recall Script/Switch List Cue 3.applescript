--------------------------------------------------------------------------------
-- Switch List Cue
--------------------------------------------------------------------------------
global EDIT_ONLY
global TARGET_LIST_NAME, USER_CUE_LIST_INDEX, PRESERVE_PLAYHEAD
--set EDIT_ONLY to true -- Run only in Edit mode

set TARGET_LIST_NAME to ""
set USER_CUE_LIST_INDEX to 3
--set PRESERVE_PLAYHEAD to false


--------------------------------------------------------------------------------
-- Inicializa as Utilities
--------------------------------------------------------------------------------
set utils to my loadQLabUtilities()
utils's runRecall("View:Switch List Cue.scpt")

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
property SCRIPT_ID : "qlab.recall.switch-list-cue-3"
property SCRIPT_VERSION : "1.1"
property SCRIPT_DESCRIPTION : "Switches to cue list 3."
property SEPARATE_PROCESS : false
property SCRIPT_AUTHOR : "Antonio Nunes"
property URL : "https://github.com/antoniondc/Qlab-Scripts"
property QLAB_COMPATIBILITY : "4, 5"
property REQUIRES_PERMISSIONS : "Automation (QLab)"
property DEPENDENCIES : "Applescript Utilities.scpt 1.9.0+, Switch List Cue.scpt"
